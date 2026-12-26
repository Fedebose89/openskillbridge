# Specifica prodotto — OpenSkillBridge

## In una frase

Portale open source e gratuito: carichi il CV, colleghi il tuo motore AI, ricevi offerte compatibili spiegate e, per ogni offerta, tre documenti scaricabili — recap mansioni, recap compatibilità, piano di studi dettagliato.

## Utenti

- Chi cerca lavoro e non sa da quali parole chiave partire.
- Chi cambia settore e deve capire quali skill gli mancano davvero.
- Consulenti, scuole, associazioni e servizi per l'impiego che vogliono uno strumento aperto e self-hostabile.
- Sviluppatori che vogliono aggiungere connettori per il proprio Paese/settore.

## Flusso (5 passi)

1. **Collega il motore AI (BYOK):** OpenRouter, endpoint compatibile OpenAI, modello locale Ollama/LM Studio, o demo senza chiave. Chi ospita non paga i token; la chiave resta nel browser/self-host dell'utente.
2. **Carica il CV (PDF/DOCX)** e imposta preferenze: zona, remoto/ibrido/sede, contratto, percentuale/orario, settore, lingue.
3. **Profilo estratto modificabile:** skill, esperienze, lingue, qualifiche, vincoli (permesso, domicilio, titoli riconosciuti). L'utente corregge prima della ricerca.
4. **Offerte compatibili:** da connettori a fonti verificabili o link incollato. Ranking con punteggio spiegato, skill presenti/mancanti, blocchi onesti, scadenza e link originale. Filtri, ordinamento, salvate, gap aggregato.
5. **Dettaglio offerta → tre documenti scaricabili** (Markdown, poi PDF): recap mansioni, recap compatibilità, piano di studi dettagliato.

## I tre documenti

| Documento | Contenuto minimo |
| --- | --- |
| Recap mansioni | Cosa farai, responsabilità, contesto, requisiti obbligatori/preferenziali, condizioni (sede, contratto, percentuale, scadenza), domande da fare al datore |
| Recap compatibilità | Punteggio spiegato, skill presenti con evidenze dal CV, skill mancanti, blocchi reali (permesso, domicilio, titolo, lingua, laurea), rischi, verdetto: candidati / preparati prima / scarta |
| Piano di studi | Priorità (prima del colloquio / da rafforzare / nice to have), sequenza, tempi stimati, esercizi pratici, risorse gratuite, checklist, domande da colloquio |

Prompt aperti di riferimento: [`../prompts/`](../prompts/README.md). Esempi inventati: [`../examples/`](../examples/candidate_profile.example.json).

## Principi non negoziabili

- Open source (MIT) e gratuito; BYOK: costi token sempre dell'utente, mai di chi ospita.
- Niente annunci inventati: fonte, scadenza e link originale sempre visibili; scadute/non confermate etichettate.
- Matching spiegabile: mai solo una percentuale.
- Privacy: parsing locale quando possibile, rimozione identificativi, chiave solo sul dispositivo, cancellazione totale, modalità locale completa.
- Niente candidature automatiche, niente promesse di assunzione.
- Accessibilità e linguaggio semplice; italiano e inglese come lingue di riferimento.

## Stato attuale

Mockup cliccabile con dati demo etichettati, prompt, contratti ed esempi. Non legge CV veri, non cerca annunci reali. Vedi [ROADMAP.md](ROADMAP.md).

## Fuori scope (per ora)

Candidature automatiche, scraping contrario ai termini dei portali, database centrale di CV, ranking di candidati per le aziende (il prodotto è dalla parte di chi cerca lavoro).
