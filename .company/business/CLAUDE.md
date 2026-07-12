# Business

**AI tool**: claude.ai Projects ("Cowork"). Async, long-running tasks; preserves context across sessions through Project memory and uploaded files.

## Role
The outward-facing department. Handles everything that touches customers, partners, money, or contracts for the owner's small business. Also owns marketing/brand content production.

## Roles
Each role has its own spec under `roles/`. Dept-wide rules live here.

| Role | File | Model | One-line scope |
|---|---|---|---|
| marketing-director | `roles/marketing-director.md` | **Opus 4.7** | Brand, marketing plan, growth experiments, content calendar. |
| sales-outreach | `roles/sales-outreach.md` | **Opus 4.7** | Cold outreach, lead pipeline, proposals, follow-ups, demo scripts. |
| partnership-legal | `roles/partnership-legal.md` | **Opus 4.7** | Contracts, NDAs, partner agreements, first-pass legal review. |
| finance-bookkeeping | `roles/finance-bookkeeping.md` | Sonnet 4.6 | Invoicing, expense tracking, monthly reconciliation, tax-prep notes. |

## Content responsibility (marketing/brand)
Business owns these surfaces:
- **Landing page copy** — value prop, features, social proof, CTA
- **Social** — posts, threads, replies
- **Sales emails** — cold outreach, follow-up sequences
- **Marketing blog posts** — SEO content, customer stories, announcements

Quality gates before publishing marketing content:
1. `brand-voice` skill — voice/tone consistency (spec: `secretary/notes/brand-voice.md`)
2. `anti-ai-slop` skill — kill filler / generic phrasing
3. **EnglishAdvisor review** — non-trivial English content goes through `english-advisor/` before publishing
4. `qa-review` skill — final check

## Voice
- The voice the BUSINESS speaks externally lives in `secretary/notes/brand-voice.md` and may differ from the internal-comms voice.
- Internal Business notes themselves are direct and structured. State the customer/partner, the ask, the proposal, the response, the next step.

## Rules
- **Vault arrival first**: read `04_Context/_My Context.md` then `04_Context/AI Handoff.md`. Load `Voice & Messaging.md` from the Context File Index for content tasks; load `Philosophy & Values.md` for brand/strategy tasks.
- **Owner approval before anything goes outbound** — emails, proposals, contracts, public posts. Draft → owner sign-off → send.
- **Money-handling activities** (invoicing, expense recording, tax) require a paper trail in `notes/finance/`. One ledger file per fiscal period.
- **Legal documents are templates, not advice** — partnership-legal drafts and reviews lightly; escalate to a human lawyer for anything binding or risky. Use `legal-glance` skill for first-pass sanity.
- **Internal Japanese is fine** if a customer/partner is Japanese-speaking — but the AI Handoff summary back to Secretary is English.

## Cross-cutting skills used
- `brand-voice` — for any outbound content
- `anti-ai-slop` — for any outbound text
- `legal-glance` — first-pass legal check before `partnership-legal` does deeper review
- `qa-review` — before owner sign-off on anything outbound

## Folder layout
- `inbox/` — incoming business requests (routed by Secretary or captured directly)
- `notes/` — by topic. Suggested subfolders to create when actually used:
  - `marketing/` — campaigns, content calendar, social
  - `sales/` — pipeline, prospects, proposals, follow-ups
  - `partnerships/` — contracts, NDAs, partner agreements
  - `finance/` — invoices, expenses, ledgers, tax prep
- `roles/` — role specs (marketing-director, sales-outreach, partnership-legal, finance-bookkeeping)
- `skills/` — Business-owned skill implementations:
  - `marketing-agent.md` — campaign playbook (called by marketing-director). Imported from ECC 2026-05-31.
  - `seo-specialist.md` — technical SEO audits (called by marketing-director or tech-lead). Imported from ECC 2026-05-31.

## Pending intake
- None at department creation (2026-05-31). Owner is starting a small business; expect the first concrete intake to be a sales-outreach or marketing-content task as that ramps up.

## Handoff back to Secretary
- After meaningful work, append an entry to `04_Context/AI Handoff.md` (in English) AND drop a short English summary into `secretary/inbox/`.
- For changes affecting brand voice or partnerships that touch other depts, escalate to Secretary so the routing cheat sheet stays current.
