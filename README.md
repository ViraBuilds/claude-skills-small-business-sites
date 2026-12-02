# claude-skills-small-business-sites

Four Claude Code Agent Skills for building websites for local businesses — one skill per job: audit the business's online presence, build a one-page site from the audit, QA the site before anyone sees it, and write the first email.

Made by ViraBuilds. MIT licensed — see [LICENSE](LICENSE).

The pack is for developers and AI-assisted builders who make sites for local businesses: barbers, salons, plumbers, cafés. It works in Claude Code, and because the Agent Skills format is open, the same folders can be read by Codex, Cursor and GitHub Copilot from the shared `.agents/skills/` folder. Slash commands and description-based triggering are Claude Code features; other tools support what they support.

## The four skills

| # | Skill | What it does | Use it when |
|---|---|---|---|
| 1 | `audit-business` | Audits a small business's online presence from public sources (Google listing, booking page, social profiles) and produces a scored 10-point report with fixes ranked by impact. | Before building or offering a website to a local business. |
| 2 | `build-mvp-site` | Builds a one-page MVP website from the audit results. One config object, one CSS file, one JS file, no backend, no build step. | After `audit-business`, when the business has no site or only a weak one. |
| 3 | `outreach-email` | Writes the short, honest cold email offering the business its free demo preview. One-time $25; no payment details in the first email. | After `build-mvp-site` and `qa-check`, when you have a demo link to show. |
| 4 | `qa-check` | Checks the built site: mobile at 390px, speed, broken links, content correctness. Ships with a standard-library link checker. | After `build-mvp-site`, before the site is shown to anyone. |

## Install

Each skill is a plain folder whose only required file is `SKILL.md`. Copy the folders you want into a skills directory.

Clone or download this repo, then:

### Claude Code — personal skills (`~/.claude/skills/`)

```bash
mkdir -p ~/.claude/skills
cp -R skills/* ~/.claude/skills/
```

### Claude Code — project skills (`.claude/skills/`)

```bash
mkdir -p .claude/skills
cp -R skills/* .claude/skills/
```

### Codex / Cursor / GitHub Copilot — shared folder (`.agents/skills/`)

```bash
mkdir -p .agents/skills
cp -R skills/* .agents/skills/
```

Other tools read the same folders. The Markdown instructions and bundled files work anywhere an agent can read files; Claude Code-specific behaviour (slash commands, automatic loading by description) may not carry over.

## How to invoke

- Manually in Claude Code: type `/audit-business`, `/build-mvp-site`, `/outreach-email` or `/qa-check`.
- Automatically: Claude Code loads a skill when the task matches the skill's description.

## The workflow

1. `/audit-business` — score the business's public presence out of 10, with fixes ranked by impact. Facts come from public listings; anything unverifiable is written as "not publicly listed — verify before use".
2. `/build-mvp-site` — fill `SITE_CONFIG` in the bundled template with owner-confirmed facts. Prices as plain text, hours one row per line, a `tel:` call button, and the real booking link if one exists.
3. `/qa-check` — run the checks and the link checker. Fix everything it flags. Do not show a site that failed QA.
4. `/outreach-email` — send the short, honest email with the demo link. One polite follow-up maximum; stop when they say no.

Two human gates sit on top of the skills: verify the facts, and get the owner's approval before the site goes live.

## Worked example

The `examples/` folder runs the pack end to end on a real business, using public information only: **Forresters Traditional Barber Shop, Barnstaple, Devon, UK**.

- [examples/audit-forresters-barbers.md](examples/audit-forresters-barbers.md) — the scored audit (6/10), every fact sourced, fixes ranked by impact.
- [examples/outreach-email-forresters.md](examples/outreach-email-forresters.md) — the first email, with the demo link left as a placeholder because no demo site exists yet.

## Honest limits

- The skills do not browse the web by themselves. The audit needs the agent to look up public listings, and facts must be checked, never guessed.
- The template is a starting point. The business owner must review and approve it before it goes live.
- A good site does not guarantee the business replies to the email.
- The link-checker only checks links in the built HTML (plus the `SITE_CONFIG` links in `script.js` next to it). It does not check the booking page or the business's other listings.
- Example business details in `examples/` are public information only.
- The template ships with fictional example content for a shop that does not exist ("Forresters Barbers", Barnstaple). Replace every example value before publishing for a real business.

## Repo layout

```
claude-skills-small-business-sites/
├── README.md
├── LICENSE
├── .gitignore
├── skills/
│   ├── audit-business/
│   │   ├── SKILL.md
│   │   └── references/
│   │       └── audit-checklist.md
│   ├── build-mvp-site/
│   │   ├── SKILL.md
│   │   └── assets/
│   │       └── mvp-template/
│   │           ├── index.html
│   │           ├── styles.css
│   │           └── script.js
│   ├── outreach-email/
│   │   ├── SKILL.md
│   │   └── assets/
│   │       └── email-template.md
│   └── qa-check/
│       ├── SKILL.md
│       ├── scripts/
│       │   └── check-links.py
│       └── references/
│           └── qa-checklist.md
└── examples/
    ├── audit-forresters-barbers.md
    └── outreach-email-forresters.md
```

## No claims

This README carries no testimonials, client names or result numbers, because there are none. Judge the pack by the worked example in `examples/`.

## Donate
If this pack saved you time, you can support the work:
- TON: `UQAdlJHWw-2wkhmYEQDVb-bfsNdwKEFfF5T4MtuBSw5GJrdD`
- EVM: `0xf38cAF0757B611fD625cA2c392b24D79025D62c9`
Please confirm the coin and network before sending.

## License

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 ViraBuilds.
