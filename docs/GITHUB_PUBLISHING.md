# Guida pubblicazione su GitHub (per Federico)

## Nome e descrizione consigliati

- **Repository:** `openskillbridge`
- **Descrizione (inglese, consigliata):** `Open source BYOK portal: upload your CV, connect your own AI engine, get compatible job offers plus a duties recap, compatibility recap and detailed study plan. Free, privacy-first.`
- **Descrizione (italiano):** `Portale open source e gratuito: carica il CV, collega il tuo motore AI (BYOK), ricevi offerte compatibili e tre documenti scaricabili — recap mansioni, recap compatibilità e piano di studi.`
- **Topics consigliati:** `open-source`, `job-search`, `cv-analysis`, `skill-gap`, `byok`, `openrouter`, `ollama`, `career-tools`, `privacy-first`, `italy`, `ticino`

## Checklist prima della pubblicazione

- [ ] Verifica che i link puntino a `Fedebose89/openskillbridge` in README, CITATION.cff e `.github/ISSUE_TEMPLATE/config.yml`.
- [ ] Controlla che non ci siano chiavi vere o dati personali: `python3 scripts/check_repo.py`.
- [ ] Apri `mockup/index.html` e prova tutto il flusso demo.
- [ ] Decidi la licenza definitiva: i file sono **MIT**; se vuoi obbligare i fork a condividere le modifiche, valuta AGPL **prima** di accettare contributi esterni.
- [ ] Verifica screenshot in `docs/assets/` e didascalie nei README.

## Comandi per pubblicare

Crea prima una repository vuota su github.com (nome `openskillbridge`, pubblica, **senza** README/licenza iniziali, così non ci sono conflitti), poi dalla cartella del progetto:

```bash
cd openskillbridge
git init
git add .
git commit -m "feat: initial open source release — BYOK mockup, prompts, connector contract and docs"
git branch -M main
git remote add origin https://github.com/Fedebose89/openskillbridge.git
git push -u origin main
```

## Impostazioni consigliate su GitHub

- **About:** descrizione inglese + topics sopra + link alla demo se pubblichi GitHub Pages.
- **Issues:** attivi (i template sono già pronti). **Discussions:** opzionali, utili per domande e idee.
- **GitHub Pages (demo mockup):** Settings → Pages → Deploy from branch → `main` / root, poi il mockup sarà a `https://Fedebose89.github.io/openskillbridge/mockup/`. In alternativa pubblica solo la cartella `mockup/` con un workflow dedicato.
- **Branch protection** (dopo il primo push): Settings → Branches → proteggi `main`, richiedi pull request e CI verde per i contributi esterni.
- **Releases:** quando la MVP reale è pronta, crea la release `v0.1.0` con note dal CHANGELOG e ZIP allegato.
- **Social preview:** Settings → Social preview → carica `docs/assets/01-connect-ai-engine.png`.

## Dopo la pubblicazione

- Se in futuro cambi username o nome repository, aggiorna i link `Fedebose89/openskillbridge`.
- Rispondi alle prime issue con gentilezza: sono i primi contributori.
- Non accettare mai CV reali o chiavi API nelle issue: chiedi di rimuoverli subito.
