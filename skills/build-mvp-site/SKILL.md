---
name: build-mvp-site
description: Build a one-page MVP website for a small business from audit results by editing one config object in the bundled template. Use after audit-business, when the business has no site or only a weak one (booking page or social profile only) and the owner wants a simple, fast site.
license: MIT
---

# Build a one-page MVP website

## When to use this skill

After `audit-business` produced a scored report. Best fit: the business has no site or only a weak one, and needs a page that carries name, services, prices, hours and contact in one place.

## What the MVP is (and is not)

- Single page: `index.html`, `styles.css`, `script.js`. No build step, no backend, no database, no analytics, no cookies, no tracking. Open `index.html` in a browser and it works.
- All content is rendered from one config object, `SITE_CONFIG`, at the top of `script.js`. Editing the site means editing that one object — nothing else.
- The brand colour is one CSS variable, `--accent`, at the top of `styles.css`. `SITE_CONFIG.accent` overrides it at runtime; keep both set to the same value so the page matches even before the script runs.
- The rules below come from real demo builds for barbers, salons, plumbers and cafés.

## Steps

1. Read the audit report first. Build only from facts the audit verified. Anything the audit marked "not publicly listed — verify before use" stays unverified until the business owner confirms it; keep those items on the handover list.
2. Copy `assets/mvp-template/` (index.html, styles.css, script.js) into the project folder.
3. Edit `SITE_CONFIG` at the top of `script.js` only:
   - `name`, `tagline` — the real business name and a plain one-line description.
   - `services` — each entry as `{ name: "Classic cut", price: "£18" }` style text lines.
   - `hours` — one row per day; use `"Closed"` for shut days.
   - `phoneDisplay`, `phoneTel` — the number shown as text, and the `tel:` link with no spaces, e.g. `tel:+441271123456`.
   - `email` — rendered as a `mailto:` link.
   - `address` — shown as text; the page builds the map link from it.
   - `bookingUrl` — the business's real booking page (Booksy, Fresha, Calendly or similar). If there is no booking page, use the `tel:` link or keep `"#contact"` so the button scrolls to the contact section.
   - `bookingLabel` — the button text; keep it honest (if it scrolls to contact, "Book now" is only right when booking happens by phone or in person).
   - `accent` — the brand colour.
4. Leave `styles.css` and `index.html` alone unless the business needs a real change; the template already handles mobile layout, text size, tap targets and contrast.

## Hard rules

- Prices as plain text lines. Never put prices in an image or a PDF — findable prices are the single highest-impact fix in the audit.
- Hours one row per line, `"Closed"` for shut days.
- Phone as a `tel:` link with no spaces; email as a `mailto:` link.
- No photos unless they are real photos of the actual business. Never use stock photos and present them as the business's shop. The template ships with no images at all; add real ones only with the owner's permission.
- No booking backend, no contact-form backend, no analytics, no cookies, no tracking. Contact is links: call, email, map, booking page.
- Mobile-first: no horizontal overflow at a 390px viewport, text readable without zooming, tap targets at least 44px tall.
- Never publish the example content. The template ships with fictional example data for a shop that does not exist ("Forresters Barbers", Barnstaple; phone 01271 000 000; email hello@example.com; address 1 Example Street). Replace every value before publishing for a real business.

## Before you hand it over

1. Run the `qa-check` skill on the built site. Fix everything it flags.
2. Show the site to the business owner for review and approval. The owner must approve the content — prices, hours, wording — before the site goes live. No exceptions.
3. Hand over three things: the three files, the list of values that still need the owner's confirmation (from the audit's "could not verify" list), and a one-line explanation that editing the site means editing `SITE_CONFIG`.

The template is a starting point, not a finished product. Say that plainly to the owner.
