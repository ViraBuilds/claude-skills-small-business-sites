---
name: qa-check
description: Check a built small-business site before it is shown to anyone — mobile at 390px, speed, working links and content correctness. Use after build-mvp-site and before sending any outreach email or publishing the site.
license: MIT
---

# QA check before anyone sees the site

## When to use this skill

After `build-mvp-site`, before the site is shown to the business owner, added to an outreach email or published. Do not skip it — a dead booking button or a wrong phone number in front of a business owner ends the conversation.

Run the four areas in order. For the full checklist, read `references/qa-checklist.md`.

## 1. Mobile (browser at 390px)

- Viewport 390px wide: no horizontal scrolling, nothing clipped at the edges.
- Body text readable without zooming (16px or larger).
- Tap targets big enough to press: call button, booking button, links — at least 44px tall.
- The one-tap call button works: its `tel:` link has the right number and no spaces.

## 2. Speed

- No image over ~200KB (the template ships with none; check any the owner added).
- No render-blocking third-party scripts — no analytics, no trackers, no widget embeds.
- Exactly one CSS file and one JS file.

## 3. Links (run the script)

```
python3 scripts/check-links.py path/to/index.html
```

- Checks every link in `index.html`: http(s) links are fetched and reported OK, BROKEN or SLOW (over 3 seconds); `tel:` and `mailto:` are listed as SKIPPED (not fetched); `#anchor` links are checked against ids in the page; relative links are checked on disk.
- The template keeps its links in `SITE_CONFIG` in `script.js`, so the script also reads `SITE_CONFIG` from `script.js` next to the page and checks the real `tel:`, `mailto:`, booking and map links. Without that, a config-driven page would look empty to the checker.
- Exit code 1 means at least one broken link — fix and re-run until exit code 0.

## 4. Content correctness (read the files and the rendered page)

- Prices in `SITE_CONFIG` match the business's real prices, confirmed by the owner or a public source. Never publish example prices.
- Hours are current (ask the owner if the audit could not verify them).
- The phone number dials the business — the owner confirms it, or compare it character by character with a public listing.
- No placeholder text left anywhere in `index.html` or `script.js`. Search both files for: "lorem", "TODO", the example business name "Forresters Barbers", the example address "1 Example Street", the example email "hello@example.com", the example phone "01271 000 000" and "tel:+441271000000". Any hit means example content survived — replace it with real, owner-confirmed values or mark it unverified.
- Also check the rendered page for stray "undefined" or "NaN" — a script slip leaves them visible.

## Report format

A table: area, check, result (pass / fail), note. End with one line: "QA passed — safe to show" or "QA failed — N fixes needed". Never show a site that failed QA.

## Honest limits

- The script checks links in the built HTML and `SITE_CONFIG` only. It does not check the booking page's own content, the business's other listings, or whether a phone number is answered.
- The mobile check needs a browser (real or emulated at 390px); the script does not render pages.
- QA passing does not replace the owner's approval. The owner reviews and approves the site before it goes live.
