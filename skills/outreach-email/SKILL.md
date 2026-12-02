---
name: outreach-email
description: Write the short, honest cold email offering a small business its free demo website preview. Use after build-mvp-site, when the demo exists and QA has passed, and you have a demo link to show.
license: MIT
---

# Write the outreach email

## When to use this skill

After `build-mvp-site` produced a demo and `qa-check` passed. No demo link, no email. And never send a first email that contains payment details.

## The template

Read `assets/email-template.md` and fill it in. The placeholders are exactly:

- `[Business name]`
- `[what you found]`
- `[demo link]`
- `[your name]`
- `[your email]`

No other placeholders. `[Business name]` and `[what you found]` come from the audit; `[your name]` and `[your email]` are yours.

## Hard rules

1. Subject line, exactly: `I built you a free website preview — [Business name]` — with the real business name filled in.
2. Keep the body under ~120 words.
3. The first line names honestly what you found, from the audit — e.g. "you don't have a proper website yet — just a booking page".
4. Link the demo preview and say in one line what it shows (services, prices, opening hours, mobile-friendly). Never promise anything the demo does not show.
5. Price: one-time $25. Never $75 — that was an old price.
6. Never include a wallet address, payment link or payment details in the first email. Payment details go only after the business replies with interest.
7. Never claim the business asked for the site. Never invent prices, hours or reviews.
8. One polite follow-up maximum, days later. Never spam. Stop immediately if they say no.

## Before sending

- Confirm `qa-check` passed and the demo link works.
- Confirm every fact in the email matches the audit. The demo uses clearly-marked example values until the owner confirms real ones — never present the example values as the business's real details.
- A good email and a good site still do not guarantee a reply. One follow-up, then stop.
