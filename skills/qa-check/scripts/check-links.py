#!/usr/bin/env python3
"""check-links.py — check every link in a built small-business site.

Usage:
    python3 scripts/check-links.py path/to/index.html

What it checks:
- Every href (and every script/img src) in index.html.
- The MVP template keeps its links in SITE_CONFIG at the top of
  script.js, so when script.js sits next to the page, this script
  also reads the real tel:, mailto:, booking and map links from it.
  Without that, a config-driven page would look empty to a checker.

How each link is reported:
- http(s) links are fetched (HEAD first, GET as fallback) and reported
  OK, BROKEN (HTTP error or connection failure) or SLOW (took longer
  than 3 seconds).
- tel: and mailto: links are listed as SKIPPED (not fetched).
- #anchor links are checked against ids in the page.
- relative links (styles.css, other pages) are checked on disk.

Output is a plain text report. Exit codes:
    0  no broken links
    1  at least one broken link
    2  bad usage or unreadable file

Python 3 standard library only — nothing to install.
"""

import re
import sys
import time
from html.parser import HTMLParser
from pathlib import Path
from urllib import error as urlerror
from urllib import request as urlrequest
from urllib.parse import quote

SLOW_AFTER_SECONDS = 3.0
FETCH_TIMEOUT_SECONDS = 10.0
USER_AGENT = "small-business-site-link-checker/1.0"

CONFIG_KEYS = ("phoneDisplay", "phoneTel", "email", "bookingUrl", "address")


class LinkCollector(HTMLParser):
    """Collect every href, every script/img src and every id in the page."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.hrefs = []
        self.srcs = []
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if "href" in values:
            self.hrefs.append(values["href"].strip())
        if tag in ("script", "img") and "src" in values:
            self.srcs.append(values["src"].strip())
        if values.get("id"):
            self.ids.add(values["id"])


def read_config_links(page_dir):
    """Return links stored in SITE_CONFIG in script.js next to the page."""
    js_path = page_dir / "script.js"
    if not js_path.is_file():
        return []
    try:
        text = js_path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []

    values = {}
    for key in CONFIG_KEYS:
        match = re.search(key + r"\s*:\s*[\"']([^\"']*)[\"']", text)
        if match:
            values[key] = match.group(1).strip()

    links = []
    if values.get("phoneTel"):
        links.append(values["phoneTel"])
    if values.get("email"):
        links.append("mailto:" + values["email"])
    booking = values.get("bookingUrl", "")
    if booking and not booking.startswith("#"):
        links.append(booking)
    if values.get("address"):
        links.append(
            "https://www.google.com/maps/search/?api=1&query="
            + quote(values["address"])
        )
    return links


def fetch_http(url):
    """Fetch an http(s) URL. Returns (status_code_or_None, problem_or_None, elapsed)."""
    started = time.monotonic()
    problem = None
    status_code = None
    for method in ("HEAD", "GET"):
        request = urlrequest.Request(
            url,
            method=method,
            headers={"User-Agent": USER_AGENT, "Accept": "*/*"},
        )
        try:
            with urlrequest.urlopen(request, timeout=FETCH_TIMEOUT_SECONDS) as response:
                status_code = response.status
                if method == "GET":
                    response.read(512)
                problem = None
                break
        except urlerror.HTTPError as exc:
            problem = "HTTP " + str(exc.code)
            if exc.code in (405, 501) and method == "HEAD":
                continue  # server refuses HEAD — retry with GET
            break
        except (urlerror.URLError, TimeoutError, ConnectionError, OSError, ValueError) as exc:
            problem = "connection failed (" + exc.__class__.__name__ + ")"
            break
    elapsed = time.monotonic() - started
    return status_code, problem, elapsed


def check_http(url):
    status_code, problem, elapsed = fetch_http(url)
    detail_parts = []
    if status_code is not None:
        detail_parts.append("HTTP " + str(status_code))
    detail_parts.append("{:.2f}s".format(elapsed))
    detail = ", ".join(detail_parts)
    if problem:
        return "BROKEN", url, problem + " (" + detail + ")"
    if elapsed > SLOW_AFTER_SECONDS:
        return "SLOW", url, detail + " — over {:.0f}s".format(SLOW_AFTER_SECONDS)
    return "OK", url, detail


def check_anchor(href, ids):
    name = href[1:]
    if not name:
        return "SKIPPED", href, "bare placeholder anchor — script.js fills it at runtime"
    if name in ids:
        return "OK", href, "anchor found in the page"
    return "BROKEN", href, 'no id="' + name + '" in the page'


def check_local(href, page_dir):
    clean = href.split("#", 1)[0].split("?", 1)[0].strip()
    if not clean:
        return "BROKEN", href, "no target after removing the fragment"
    if clean.startswith("/"):
        return "SKIPPED", href, "site-absolute path — cannot be resolved from a single folder"
    candidate = page_dir / clean
    if candidate.is_file():
        return "OK", href, "file found next to index.html"
    return "BROKEN", href, "file not found next to index.html"


def classify(href, ids, page_dir):
    if href == "":
        return "BROKEN", "(empty href)", "empty href attribute"
    if href.startswith(("http://", "https://")):
        return check_http(href)
    if href.startswith(("tel:", "mailto:")):
        scheme, _, target = href.partition(":")
        if target.strip():
            return "SKIPPED", href, scheme + ": link, not fetched"
        return "BROKEN", href, "no address after the colon"
    if href.startswith("#"):
        return check_anchor(href, ids)
    if "://" in href:
        return "SKIPPED", href, "non-web scheme, not fetched"
    return check_local(href, page_dir)


def main(argv):
    if len(argv) != 2:
        print("Usage: python3 scripts/check-links.py path/to/index.html")
        return 2
    if argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        return 0

    page = Path(argv[1])
    if not page.is_file():
        print("ERROR: " + str(page) + " is not a readable file")
        return 2
    try:
        html_text = page.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        print("ERROR: cannot read " + str(page) + ": " + str(exc))
        return 2

    collector = LinkCollector()
    collector.feed(html_text)
    collector.close()

    page_dir = page.resolve().parent

    seen = set()
    unique = []
    for href in collector.hrefs + collector.srcs:
        if href not in seen:
            seen.add(href)
            unique.append(href)

    config_links = []
    for link in read_config_links(page_dir):
        if link not in seen:
            seen.add(link)
            config_links.append(link)

    results = [classify(href, collector.ids, page_dir) for href in unique]
    results += [classify(href, collector.ids, page_dir) for href in config_links]

    counts = {"OK": 0, "BROKEN": 0, "SLOW": 0, "SKIPPED": 0}
    print("Link check report for " + str(page))
    print(
        "Found " + str(len(unique)) + " unique link(s) in the page and "
        + str(len(config_links)) + " link(s) in SITE_CONFIG (script.js); "
        + str(len(collector.ids)) + " id(s) available for anchor checks"
    )
    print("")
    for label, target, detail in results:
        counts[label] += 1
        print("[{:7}] {} — {}".format(label, target, detail))
    if config_links:
        print("")
        print("Note: SITE_CONFIG link(s) above were read from script.js next to the page.")
    print("")
    print(
        "Summary: {} OK, {} BROKEN, {} SLOW, {} SKIPPED".format(
            counts["OK"], counts["BROKEN"], counts["SLOW"], counts["SKIPPED"]
        )
    )
    if counts["BROKEN"]:
        print("RESULT: FAILED — " + str(counts["BROKEN"]) + " broken link(s).")
        return 1
    print("RESULT: PASSED — no broken links.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
