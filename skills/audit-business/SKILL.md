---
name: audit-business
description: Audit a small business's online presence (website, prices, hours, reviews, contact) using public sources only and produce a scored 10-point report with fixes ranked by impact. Use before building or offering a website to a local business, or whenever the user asks to check how a local business looks online.
license: MIT
---

# Audit a small business's online presence

## When to use this skill

Before you build a site for a local business, or before you offer one. The audit decides what the site must fix, and it gives the outreach email its honest first line.

## Hard rules (read first)

1. Use public information only: the Google listing, the business's own site if it has one, its booking page (Booksy, Fresha, Setmore, Calendly or similar) and its public social profiles.
2. Never invent a price, an opening hour, a phone number, an email, an address or a review. If a fact is not visible in a public source, it is not a fact.
3. Write every unverified value as: not publicly listed — verify before use.
4. Record where each fact came from (source name and URL) so the business can correct it later.
5. If two sources disagree (two different hour sets, two postcodes), record both values with their sources and treat the item as needing verification — never pick the nicer one.

## The 10 checks

Run all ten. For each, record pass, fail or not-found (the information is not publicly visible):

1. **Website** — does the business have a real website it controls, or only a booking page or social profile? (fail = no real site)
2. **Prices** — listed as readable text on a page? (fail = missing, or trapped in a PDF or image)
3. **Hours** — opening hours listed and plausible for the trade? (fail = missing or implausible)
4. **One-tap call** — a `tel:` link visible on mobile?
5. **Address** — address shown, with a link that opens a map?
6. **Reviews** — a rating visible, with a link to read the reviews (Google rating first, then the booking page or Facebook)?
7. **Booking** — the booking link loads and reaches a working booking page?
8. **Contact** — a contact method that plausibly gets answered (phone, email or form)? If nothing public shows whether it is answered, mark not-found.
9. **Mobile** — the site or booking page readable on a phone at 390px width, no sideways scrolling?
10. **Speed and links** — the page loads without obvious bloat and no broken links?

For the full checklist with one line of "why it matters" per item, read `references/audit-checklist.md` before you score.

## Scoring

- pass = 1, fail = 0, not-found = 0.
- Total out of 10. A business can only score what its public presence proves.
- State the scoring rule in the report so the number cannot be misread as a star rating.

## Rank the fixes by impact

Order the failed and not-found items highest impact first, using two rules:

1. Does the gap stop a customer from choosing or contacting the business? A missing real website, missing prices, missing hours and a dead contact route do; a missing map link rarely does.
2. Break ties with the documented findings in `references/audit-checklist.md`: findable prices push businesses up recommendations (customers and AI assistants look for prices first), and working contact routes are the most commonly missing basic.

## Report format

Write the report in this order:

1. Business name, town and date, plus every source used (name, URL, how it was accessed).
2. Score: N / 10, with the scoring rule in one line.
3. The 10 checks as a table: check, result (pass / fail / not-found), evidence and source.
4. Fixes ranked by impact, highest first. One line per fix: what to do, why it matters.
5. A closing "could not verify" list: every value that is not publicly listed — verify before use.

Never publish an audit that contains an invented value. An honest 4/10 with sources is worth more than a confident invented 9/10.
