# OpenSkillBridge

**Upload your CV. Bring your own AI engine. Get job offers that actually fit — and a study plan for the gaps.**

[▶ Live demo](https://fedebose89.github.io/openskillbridge/) · [Leggi in italiano](README.it.md) · [Product spec](docs/PRODUCT_SPEC.md) · [Architecture](docs/ARCHITECTURE.md) · [Roadmap](docs/ROADMAP.md) · [Contributing](CONTRIBUTING.md)

![OpenSkillBridge mockup: choose your own AI engine (BYOK) before uploading a CV](docs/assets/01-connect-ai-engine.png)

*Step 1 of the clickable mockup: you connect **your own** AI engine — OpenRouter, any OpenAI-compatible endpoint, a local Ollama/LM Studio model, or a no-key demo mode. The project never pays for your tokens, and your key never touches a project server.*

> **Honest status:** today this repository contains a **clickable mockup with clearly labelled demo data**, open prompts, connector contracts, examples and full documentation. It does **not** yet read real CVs or search real job boards. The real MVP is designed in [docs/ROADMAP.md](docs/ROADMAP.md) and is the first thing contributors can help build.

## The problem

Job seekers start from keywords they have to guess. Generic job boards return hundreds of postings, most of them irrelevant, expired, or blocked by a hidden requirement (work permit, domicile, recognised qualification, language level, degree). And when you finally find a good posting, nobody tells you what to study before the interview.

## The solution

OpenSkillBridge starts from your CV:

1. **Connect your AI engine (BYOK).** OpenRouter, your own OpenAI-compatible endpoint, a local model (Ollama / LM Studio), or demo mode without a key.
2. **Upload your CV.** Your engine extracts skills, experience, languages and qualifications. You can correct the profile before searching.
3. **Get compatible offers.** Postings come from verifiable source connectors or a link you paste — the AI ranks and explains them, it does not invent listings. Every offer shows an explained match score, skills you have, skills you miss, and hard blockers.
4. **Open an offer, get three downloadable documents:**
   - **Duties recap** — what you would actually do, must-have vs nice-to-have, conditions, questions to ask the employer.
   - **Compatibility recap** — score explained with evidence from your CV, missing skills, real blockers, verdict: apply / prepare first / skip.
   - **Detailed study plan** — what to study, in which order, with time estimates, practical exercises, free resources and likely interview questions.
5. **See the aggregate gap.** If one missing skill appears in 12 of your best offers, the portal tells you: study that first.

![Compatible job offers with explained match scores, missing skills and honest blockers](docs/assets/02-compatible-offers.png)

*Step 4: demo offers ranked by compatibility. Each card shows why it fits, what is missing, and blockers (permit, language, degree) instead of hiding them.*

![Offer detail with the three generated documents: duties recap, compatibility recap and study plan](docs/assets/03-offer-detail-documents.png)

*Step 5: opening an offer generates three separate downloadable documents — duties recap, compatibility recap and a detailed study plan.*

![OpenSkillBridge on mobile](docs/assets/04-mobile.png)

*The mockup is responsive: the whole flow works on a phone, because that is where most people look for work.*

## Why BYOK (bring your own key)?

OpenSkillBridge is **free and open source**, and whoever hosts it should not pay for everyone else's AI tokens. So each user connects their own engine:

| Option | Cost for the user | Notes |
| --- | --- | --- |
| OpenRouter | Free models available (`:free`, daily limits) or pay-per-token on your own credits | Easiest start, one account for many models, OAuth or personal API key |
| OpenAI-compatible endpoint | Your provider's pricing | OpenAI, Claude, Gemini, Groq, Mistral, … via base URL + model + key |
| Local model (Ollama / LM Studio) | Zero token cost | Maximum privacy: the CV never leaves your computer |
| Demo mode | Free, no key | Only to try the mockup with invented data |

Your API key stays **in your browser or in your self-hosted install** — never on a project server. Calls go directly from your browser to your provider where possible. Set a spending cap on your key and check the cost estimate before long generations. Details: [docs/BYOK_AI_ENGINES.md](docs/BYOK_AI_ENGINES.md).

## Try the mockup now

No build, no account, no key:

```bash
git clone https://github.com/Fedebose89/openskillbridge.git
cd openskillbridge
# option A: just open the file
open mockup/index.html        # macOS — on Linux: xdg-open, on Windows: start
# option B: serve it locally
python3 -m http.server 8080 --directory mockup
# then visit http://localhost:8080
# option C: Docker
docker compose up             # then visit http://localhost:8080
```

Use **"Usa un CV demo"** (use a demo CV) and click through: engine → CV → preferences → profile → offers → offer detail → three documents. All companies and offers are invented and labelled *demo*.

## How it will work (real MVP architecture)

```text
Browser / self-hosted app
  ├─ CV upload + local text extraction (PDF/DOCX), personal data redaction
  ├─ Your AI engine (BYOK): OpenRouter · OpenAI-compatible · Ollama/LM Studio
  ├─ Job source connectors: official feeds/APIs, employer career pages, ATS,
  │  public employment services, or a link pasted by the user
  ├─ Explainable matching: skills (ESCO taxonomy), hard constraints, blockers
  └─ Document generation: duties recap · compatibility recap · study plan
```

No automatic applications. No invented listings: every offer keeps its source, deadline and original link, and expired or unconfirmed postings are labelled honestly. Full design: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), [docs/DATA_SOURCES_AND_CONNECTORS.md](docs/DATA_SOURCES_AND_CONNECTORS.md), [docs/PRIVACY_AND_SECURITY.md](docs/PRIVACY_AND_SECURITY.md).

## Privacy in one paragraph

Your CV is sensitive data. The design keeps parsing local where possible, removes direct identifiers before sending text to a cloud model, stores the API key only on your device, lets you delete everything, and offers a fully local mode. Read [docs/PRIVACY_AND_SECURITY.md](docs/PRIVACY_AND_SECURITY.md) before trusting any hosted copy — including ours.

## Roadmap

- **Now:** clickable mockup, open prompts, connector contract, examples, docs.
- **MVP:** real CV parsing, BYOK engine calls from the browser, 2–3 legal job-source connectors, explainable ranking, three downloadable documents (Markdown/PDF).
- **Next:** saved offers and alerts, aggregate skill-gap view, more connectors (Italy / Ticino first), self-host Docker image, translations.

Details and milestones: [docs/ROADMAP.md](docs/ROADMAP.md).

## Contributing — it is genuinely open

Anyone can download, use, modify and redistribute this project under the [MIT License](LICENSE). Contributions are welcome: code, connectors for your country or sector, prompts, translations, documentation, design, testing with real CVs (anonymised).

Start with [CONTRIBUTING.md](CONTRIBUTING.md), pick an issue, or propose a connector with the [connector request template](.github/ISSUE_TEMPLATE/connector_request.yml). Please read the [Code of Conduct](CODE_OF_CONDUCT.md).

## What MIT means in practice

You may use, copy, modify, merge, publish, distribute, sublicense and even sell copies of this software, including for commercial purposes. The only conditions: keep the copyright notice and the license text in your copies. The software is provided "as is", without warranty. Note for the maintainer: before the first public release it is still possible to reconsider a copyleft license such as AGPL if obliging downstream forks to share changes becomes a goal; the files in this repository are MIT today, with no ambiguity.

## Warnings

- **No job promises.** A match score is an aid, not a hiring decision.
- **Verify every offer at the source** before applying: deadlines, requirements and conditions change.
- **Never commit API keys.** Keys belong in your browser or in a local `.env` that git ignores. See [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE) © 2026 Federico Bosetti. Free as in freedom, and free as in price.
