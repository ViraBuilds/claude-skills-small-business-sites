# Audit — Forresters Traditional Barber Shop, Barnstaple, Devon, UK

Produced with the `audit-business` skill. Public information only; every fact below names the source it came from. Anything not verifiable from a public source is written as "not publicly listed — verify before use".

- Date: December 2026
- Scoring: pass = 1, fail = 0, not-found = 0. Total out of 10.
- Presence checked: the business's booking page, its social profiles, directory listings, and a web search for an own website.

## Sources consulted (December 2026)

| # | Source | How it was accessed | What it provided |
|---|---|---|---|
| S1 | Setmore booking page — https://forresterstraditionalbarbershop.setmore.com | Opened directly | Address, phone number, opening hours, services with prices, review rating, Book button |
| S2 | Fresha listing — https://www.fresha.com/lvp/forresters-traditional-barber-shop-butchers-row-58vRg2 | Opened directly | Address, opening hours, "Call to book" |
| S3 | Facebook page — https://www.facebook.com/Forresters.barbers | Seen in web-search results (page not opened directly) | Opening hours; an older post carrying a previous price list |
| S4 | Instagram posts — https://www.instagram.com/p/DTiz4BDDC1k and https://www.instagram.com/p/Df7o6PVDCiy | Seen in web-search results (posts not opened directly) | Phone number, a postcode, prices, "walk-ins or book" |
| S5 | Web search for an own website (queries: "Forresters Traditional Barber Shop" Barnstaple; "Forresters barber Barnstaple website") | Web search | No own-domain website found; the public presence is a booking page, social profiles and directory listings |

## Score: 6 / 10

Scoring rule: pass = 1, fail = 0, not-found = 0. A business can only score what its public presence proves.

## The 10 checks

| # | Check | Result | Evidence and source |
|---|---|---|---|
| 1 | Real website | fail | No own-domain website found in public search (S5). The public presence is a Setmore booking page (S1), a Facebook page (S3), Instagram posts (S4) and a Fresha directory listing (S2). This matches the pack's documented finding for this business: no proper website — just a booking page. |
| 2 | Prices as readable text | pass | The Setmore booking page lists every service with a price as readable text (S1): Haircut £11, Over 65 haircut £9, Under 12's haircut £9, Clipper cut £8, Hot towel beard shape up £12, Beard clippers only £6, Hot towel wet shave £11, and Haircut and Shave (double appointment) at a price dependent on service requirements. Caution: an older Facebook post still shows a previous price list — Kids & OAPs £7, Adults £9, hot towel shaves £10 (S3). |
| 3 | Opening hours listed and plausible | pass | Setmore lists Thursday 9:00–13:00, Friday 9:00–15:00, Saturday 9:00–13:00, closed Sunday to Wednesday (S1). Plausible for a traditional barber. Caution: Fresha lists Friday as 9:30–15:00 (S2) — one source says 9:00, the other 9:30. |
| 4 | One-tap call on mobile | pass | The Setmore page shows the phone number +44 7578 855977 as a clickable link (S1). Verified on the booking page only — there is no own site to check. |
| 5 | Address with map link | pass | Setmore shows "Butcher's Row Barnstaple EX31 1BW" (S1); Fresha shows "7a Butchers Row, Barnstaple EX31 1BW" with directions (S2). Caution: an Instagram caption shows postcode "EX31 1BA" (S4) — one character off from the booking page's EX31 1BW. |
| 6 | Reviews visible | pass | The Setmore page shows a 5.0 rating with 2 reviews (S1, at fetch time). No Google rating was found in the public sources checked. |
| 7 | Booking link works | pass | The Setmore booking page loaded, with services listed and a Book button (S1). |
| 8 | Contact method that gets answered | not-found | A phone number is published (S1, S4) and the booking page is live, but nothing public shows whether calls or bookings get answered. |
| 9 | Readable on a phone at 390px | not-found | The booking page's mobile rendering could not be verified from public sources alone. |
| 10 | Loads fast, no broken links | not-found | The booking page loaded during the audit, but load speed and link integrity were not measured. |

## Fixes ranked by impact (highest first)

1. **Get a real one-page website.** This is the failing check and the biggest gap: prices, hours and the call button are scattered across a booking widget and social profiles instead of living on a page the business controls. The documented findings behind the checklist: prices are what customers and AI assistants look for first, and businesses with findable prices get recommended first. Forresters' prices are findable (good) — but only on a third-party booking page. The `build-mvp-site` skill exists for exactly this fix.
2. **Reconcile the conflicting public details.** Friday opening: 9:00 (S1) vs 9:30 (S2). Postcode: EX31 1BW (S1, S2) vs EX31 1BA (S4). An old Facebook price list — £7, £9, £10 — still circulates next to the current prices (S3). Wrong hours and stale prices cost bookings directly.
3. **Put the reviews where customers look first.** The 5.0 rating (2 reviews) lives on the booking page's widget (S1); no Google rating was found in the public sources. Getting the same rating visible on the Google listing would put the trust signal where people actually search.
4. **Confirm the contact route is answered.** The phone number is public (S1, S4), but "answered" cannot be verified from outside (check 8). The owner confirming the number is monitored — and, once the site exists, a visible call button plus the booking link — closes this.
5. **Run mobile and speed checks on whatever ships.** Checks 9 and 10 could not be verified from public sources; the `qa-check` skill covers both on the built site.

## Could not verify (not publicly listed — verify before use)

- Whether the phone number is answered (check 8).
- Mobile rendering of the booking page at a 390px viewport (check 9).
- Load speed and link integrity (check 10).
- A Google rating for the business (check 6 relies on the booking page's review widget).
- The Friday opening time: 9:00 vs 9:30 across sources — confirm with the owner before publishing.
- The postcode in the Instagram caption (EX31 1BA) — confirm before reuse.

## Rule note

No price, hour, phone number, address or review in this report was invented. Every value above carries the source it came from; everything else is marked "not publicly listed — verify before use". Sources were checked in December 2026; prices and hours change — re-check them before publishing anything.
