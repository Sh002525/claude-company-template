# Contributing

Thanks for considering a contribution to `claude-company-template`.

## What's welcome

- **Generic improvements** to department specs, role files, skills registry, or vault protocol
  descriptions
- **New department examples** that others might adapt (e.g., `research/`, `content-creator/`,
  `product-manager/`) — as generic templates, not tied to your own project
- **README clarifications** — the getting-started experience is critical
- **Bug fixes** in the generator script (`generate_template.py`) if you're working on the source
  repo, not the template itself

## What's NOT welcome

- **Your own personal data** — real names, employer info, projects, financial decisions, career
  applications. The point of the template is that it stays generic and safe to fork.
- **Framework opinions your own project needs** but that most users won't. Fork and adapt for
  yourself instead of asking upstream to change.
- **Skill/routine implementations tied to one specific tool version** — the registry stays as a
  spec; implementations live in your own fork.

## Redaction checklist (if you're changing anything referring to a real workflow)

Before opening a PR that adds an example or scenario, make sure:

- [ ] No real person names
- [ ] No real employer / school / client names
- [ ] No real project codenames
- [ ] No real email addresses / phone numbers / URLs
- [ ] No financial account details
- [ ] No sensitive dates (birthdays, employment start/end, contract expiration)
- [ ] Any concrete example uses obvious placeholder names like `{{OWNER_NAME}}`, `{{EMPLOYER}}`,
      `Acme Corp`, `alice@example.com`, etc.

## PR guidelines

- Keep changes focused. One conceptual improvement per PR.
- Update the README section that changed. If you add a department, add it to the structure diagram.
- Explain the motivation in the PR description: what problem does this solve for template users?

## Questions

Open an issue with the "question" label. The maintainer is one person doing this in their spare
time, so response time may be slow.
