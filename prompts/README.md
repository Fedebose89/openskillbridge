# Prompt aperti

Prompt riutilizzabili del progetto, pensati per qualsiasi motore AI collegato dall'utente (OpenRouter, endpoint compatibile OpenAI, modello locale). Sono parte del software open source (MIT): copiali, modificali, migliorali con una pull request.

| File | Scopo | Output |
| --- | --- | --- |
| [cv_analysis.md](cv_analysis.md) | Estrarre profilo strutturato dal CV | JSON |
| [job_matching.md](job_matching.md) | Valutare compatibilità CV ↔ offerta | JSON |
| [job_duties_recap.md](job_duties_recap.md) | Recap mansioni dell'offerta | Markdown |
| [compatibility_recap.md](compatibility_recap.md) | Recap compatibilità con verdetto | Markdown |
| [study_plan.md](study_plan.md) | Piano di studi dettagliato | Markdown |


## Regole comuni (valgono per tutti i prompt)

- Usa **solo** le informazioni presenti negli input. Non inventare esperienze, titoli, offerte, scadenze o requisiti.
- Distingui sempre: **fatto nel CV**, **richiesto dall'offerta**, **inferenza** (etichettala come tale).
- Segnala i **blocchi reali** separatamente dalle semplici lacune: permesso/domicilio, titolo riconosciuto, laurea obbligatoria, lingua richiesta, patente, anni minimi.
- Non includere dati personali diretti (email, telefono, indirizzo) negli output.
- Se un'informazione manca, scrivi `non specificato` invece di indovinare.
- Lingua di output: quella dell'utente (default italiano), termini tecnici standard in inglese dove è normale.
