# QA checklist

Score each area pass / fail. One fail anywhere means QA failed — fix and re-run before the site is shown to anyone.

## 1. Mobile — browser at a 390px viewport

| Check | Pass looks like |
|---|---|
| Horizontal overflow | No sideways scrolling; nothing clipped at the edges. |
| Text size | Body text 16px or larger, readable without zooming. |
| Tap targets | Call button, booking button and links at least 44px tall. |
| One-tap call | The `tel:` link has the right number and no spaces (e.g. `tel:+441271123456`). |
| Booking button | Opens the business's real booking page, or the `tel:` link, or scrolls to contact when the business has no booking page. |

## 2. Speed

| Check | Pass looks like |
|---|---|
| Images | No image over ~200KB. The template ships with none; check any real photos the owner added. |
| Third-party scripts | None — no analytics, no trackers, no widget embeds, nothing render-blocking. |
| Files | Exactly one CSS file and one JS file. |

## 3. Links — run the script

```
python3 scripts/check-links.py path/to/index.html
```

What each label means:

- `OK` — fetched and healthy (http(s), with status and time), anchor found in the page, or file found next to `index.html`.
- `BROKEN` — HTTP error or connection failure, missing anchor, missing file, empty link. Any BROKEN fails the run (exit code 1).
- `SLOW` — loaded but took over 3 seconds. Fix or note it.
- `SKIPPED` — `tel:` and `mailto:` (listed, not fetched), bare placeholder anchors that `script.js` fills at runtime, and site-absolute paths that cannot be resolved from a single folder.

The script also reads `SITE_CONFIG` from `script.js` next to the page and checks the real `tel:`, `mailto:`, booking and map links stored there — so a config-driven site still gets every link checked.

Fix every BROKEN, re-run until the result line says PASSED (exit code 0).

## 4. Content

| Check | Pass looks like |
|---|---|
| Prices | Match the business's real prices, confirmed by the owner or a public source. Never publish example prices. |
| Hours | Current — owner-confirmed or audit-verified. |
| Phone | Dials the business; matches a public listing character by character. |
| Leftover placeholders | Nothing left in `index.html` or `script.js`. Search both files for: "lorem", "TODO", "Forresters Barbers" (the example business name), "1 Example Street" (example address), "hello@example.com" (example email), "01271 000 000" and "tel:+441271000000" (example phone). Also check the rendered page for stray "undefined" or "NaN". |
| Unverified values | Every value the audit marked "not publicly listed — verify before use" is either confirmed by the owner or clearly listed as unverified in the handover notes. |

## Final gates

1. QA passed on all four areas.
2. The business owner reviewed and approved the content before the site goes live. QA passing does not replace owner approval.
