# Roadmap

## Stato attuale — mockup e specifiche ✅

- Mockup cliccabile BYOK con dati demo etichettati (`mockup/index.html`).
- Prompt aperti, contratto connettori, esempi inventati, documentazione completa.
- Nessuna lettura reale di CV, nessuna ricerca reale di annunci.

## MVP reale — prima versione utile 🎯

- [ ] Parsing CV nel browser (PDF/DOCX → testo) con redazione identificativi.
- [ ] Profilo skill modificabile con normalizzazione ESCO.
- [ ] Collegamento motore BYOK reale: OpenRouter (OAuth/chiave), endpoint compatibile OpenAI, Ollama/LM Studio locale.
- [ ] 2–3 connettori legali a fonti offerte (Italia/Ticino prima) + link incollato dall'utente.
- [ ] Ranking spiegabile con blocchi e deduplica; filtri e salvate in locale.
- [ ] Tre documenti scaricabili (Markdown + PDF): recap mansioni, recap compatibilità, piano di studi.
- [ ] Stima costi e gestione errori provider in linguaggio semplice.
- [ ] Pubblicazione statica (GitHub Pages) e immagine Docker self-host.

## Dopo la MVP

- [ ] Avvisi su nuove offerte compatibili e scadenze.
- [ ] Vista gap aggregato avanzata con piano di studi multi-offerta.
- [ ] Più connettori (Paesi/settori) dalla community.
- [ ] Traduzioni UI, accessibilità audit, test con utenti reali.
- [ ] Export profilo Europass/JSON Resume.

## Principi che non cambiano

Gratuito e open source (MIT), BYOK senza costi per chi ospita, niente annunci inventati, niente candidature automatiche, privacy locale prima di tutto.
