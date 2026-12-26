# Contributing to OpenSkillBridge

Thanks for helping build a free, open tool for job seekers. Anyone can download, use, modify and redistribute this project under the [MIT License](LICENSE) — contributing back is welcome but never required.

## Ways to contribute

- **Code** — turn the mockup into the real MVP (see [docs/ROADMAP.md](docs/ROADMAP.md)).
- **Connectors** — a legal, verifiable job source for your country or sector. Read the [connector contract](connectors/TEMPLATE.md) first: no scraping that violates a site's terms of service.
- **Prompts** — improve the open prompts in [`prompts/`](prompts/README.md): anti-invention rules, evidence from the CV, blocker detection.
- **Translations** — README and UI strings. Italian and English are the reference languages.
- **Docs, design, testing** — clearer explanations, accessibility, testing the flow with anonymised CVs.

## Ground rules

1. **Honesty about state.** Never present demo data or planned features as real. Label demo data as demo.
2. **No invented job listings.** Offers come from verifiable sources with source, deadline and original link.
3. **BYOK stays.** No feature may require the project or the host to pay for users' AI tokens, and no API key may ever be sent to a project server or committed to git.
4. **Privacy first.** CVs are sensitive. No personal data in issues, tests or examples — use invented data.
5. **No automatic applications** and no promises of employment, in code or in copy.

## Workflow

1. Open or pick an issue. For a new connector, use the connector request template first so the source's legality can be checked.
2. Fork, branch from `main` (`feat/...`, `fix/...`, `docs/...`, `connector/...`).
3. Keep changes small and focused. Update docs and `CHANGELOG.md` (Unreleased) when behaviour or specs change.
4. Run the local checks: validate JSON/YAML you touched and internal Markdown links (CI does the same, see `.github/workflows/ci.yml`).
5. Open a pull request using the template; describe what changed, how you tested it, and screenshots for UI changes.

## Commit messages

Short imperative subject, optional body explaining why. Example: `docs: explain OpenRouter free-model limits in BYOK guide`.

## Code of conduct

Participation is governed by [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
