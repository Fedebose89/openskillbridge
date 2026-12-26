# OpenSkillBridge

**Carica il CV. Collega il tuo motore AI. Ricevi offerte di lavoro davvero compatibili — e un piano di studi per colmare le lacune.**

[▶ Demo dal vivo](https://fedebose89.github.io/openskillbridge/) · [Read in English](README.md) · [Specifica prodotto](docs/PRODUCT_SPEC.md) · [Architettura](docs/ARCHITECTURE.md) · [Roadmap](docs/ROADMAP.md) · [Contribuire](CONTRIBUTING.md)

![Mockup OpenSkillBridge: collega il tuo motore AI (BYOK) prima di caricare il CV](docs/assets/01-connect-ai-engine.png)

*Passo 1 del mockup cliccabile: colleghi **il tuo** motore AI — OpenRouter, un endpoint compatibile OpenAI, un modello locale Ollama/LM Studio, oppure la modalità demo senza chiave. Il progetto non paga mai i tuoi token e la tua chiave non passa da nessun server del progetto.*

> **Stato onesto del progetto:** oggi questa repository contiene un **mockup cliccabile con dati demo chiaramente etichettati**, prompt aperti, contratti per i connettori, esempi e documentazione completa. **Non** legge ancora CV veri e **non** cerca ancora annunci reali. La MVP reale è progettata in [docs/ROADMAP.md](docs/ROADMAP.md) ed è la prima cosa che i contributori possono aiutare a costruire.

## Il problema

Chi cerca lavoro parte da parole chiave da indovinare. I portali generici restituiscono centinaia di annunci, quasi tutti irrilevanti, scaduti o bloccati da un requisito nascosto (permesso di lavoro, domicilio, titolo riconosciuto, livello di lingua, laurea). E quando finalmente trovi un'offerta buona, nessuno ti dice cosa studiare prima del colloquio.

## La soluzione

OpenSkillBridge parte dal tuo curriculum:

1. **Collega il tuo motore AI (BYOK).** OpenRouter, il tuo endpoint compatibile OpenAI, un modello locale (Ollama / LM Studio) o la modalità demo senza chiave.
2. **Carica il CV.** Il tuo motore estrae skill, esperienze, lingue e qualifiche. Puoi correggere il profilo prima della ricerca.
3. **Ricevi offerte compatibili.** Gli annunci arrivano da connettori a fonti verificabili o da un link incollato da te: l'AI li ordina e li spiega, non li inventa. Ogni offerta mostra punteggio spiegato, skill presenti, skill mancanti e blocchi reali.
4. **Apri un'offerta e ottieni tre documenti scaricabili:**
   - **Recap mansioni** — cosa farai davvero, requisiti obbligatori e preferenziali, condizioni, domande da fare al datore.
   - **Recap compatibilità** — punteggio spiegato con evidenze dal CV, skill mancanti, blocchi reali, verdetto: candidati / preparati prima / scarta.
   - **Piano di studi dettagliato** — cosa studiare, in che ordine, con tempi stimati, esercizi pratici, risorse gratuite e possibili domande da colloquio.
5. **Guarda il gap aggregato.** Se una skill mancante compare in 12 delle tue migliori offerte, il portale te lo dice: studia prima quella.

![Offerte compatibili con punteggio spiegato, skill mancanti e blocchi onesti](docs/assets/02-compatible-offers.png)

*Passo 4: offerte demo ordinate per compatibilità. Ogni scheda mostra perché è adatta, cosa manca e i blocchi (permesso, lingua, laurea) invece di nasconderli.*

![Dettaglio offerta con i tre documenti generati: recap mansioni, recap compatibilità e piano di studi](docs/assets/03-offer-detail-documents.png)

*Passo 5: aprendo un'offerta si generano tre documenti separati e scaricabili — recap mansioni, recap compatibilità e piano di studi dettagliato.*

![OpenSkillBridge su mobile](docs/assets/04-mobile.png)

*Il mockup è responsive: tutto il flusso funziona da telefono, perché è lì che la maggior parte delle persone cerca lavoro.*

## Perché BYOK (porta la tua chiave)?

OpenSkillBridge è **gratuito e open source**, e chi lo ospita non deve pagare i token AI di tutti. Quindi ogni utente collega il proprio motore:

| Opzione | Costo per l'utente | Note |
| --- | --- | --- |
| OpenRouter | Modelli gratuiti (`:free`, limiti giornalieri) o pagamento a token sui propri crediti | Partenza più semplice, un account per tanti modelli, OAuth o chiave personale |
| Endpoint compatibile OpenAI | Prezzi del proprio provider | OpenAI, Claude, Gemini, Groq, Mistral… tramite base URL + modello + chiave |
| Modello locale (Ollama / LM Studio) | Costo token zero | Privacy massima: il CV non lascia il tuo computer |
| Modalità demo | Gratis, senza chiave | Solo per provare il mockup con dati inventati |

La chiave API resta **nel tuo browser o nella tua installazione self-host**, mai su un server del progetto. Quando possibile le chiamate vanno dirette dal browser al provider. Imposta un tetto di spesa sulla chiave e controlla la stima dei costi prima delle generazioni lunghe. Dettagli: [docs/BYOK_AI_ENGINES.md](docs/BYOK_AI_ENGINES.md).

## Prova subito il mockup

Nessuna build, nessun account, nessuna chiave:

```bash
git clone https://github.com/Fedebose89/openskillbridge.git
cd openskillbridge
# opzione A: apri il file
open mockup/index.html        # macOS — Linux: xdg-open, Windows: start
# opzione B: servilo in locale
python3 -m http.server 8080 --directory mockup
# poi visita http://localhost:8080
# opzione C: Docker
docker compose up             # poi visita http://localhost:8080
```

Usa **"Usa un CV demo"** e clicca tutto il flusso: motore → CV → preferenze → profilo → offerte → dettaglio → tre documenti. Aziende e offerte sono inventate ed etichettate *demo*.

## Come funzionerà la MVP reale

```text
Browser / app self-host
  ├─ Upload CV + estrazione testo locale (PDF/DOCX), rimozione dati personali
  ├─ Il tuo motore AI (BYOK): OpenRouter · compatibile OpenAI · Ollama/LM Studio
  ├─ Connettori fonti offerte: feed/API ufficiali, pagine carriere, ATS,
  │  servizi pubblici per l'impiego, o link incollato dall'utente
  ├─ Matching spiegabile: skill (tassonomia ESCO), vincoli duri, blocchi
  └─ Generazione documenti: recap mansioni · recap compatibilità · piano studi
```

Niente candidature automatiche. Niente annunci inventati: ogni offerta conserva fonte, scadenza e link originale; le offerte scadute o non confermate sono etichettate onestamente. Progetto completo: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), [docs/DATA_SOURCES_AND_CONNECTORS.md](docs/DATA_SOURCES_AND_CONNECTORS.md), [docs/PRIVACY_AND_SECURITY.md](docs/PRIVACY_AND_SECURITY.md).

## Privacy in un paragrafo

Il CV è un dato sensibile. Il design prevede parsing locale quando possibile, rimozione degli identificativi diretti prima di inviare testo a un modello cloud, chiave API solo sul tuo dispositivo, cancellazione totale dei dati e una modalità completamente locale. Leggi [docs/PRIVACY_AND_SECURITY.md](docs/PRIVACY_AND_SECURITY.md) prima di fidarti di qualsiasi copia ospitata — inclusa la nostra.

## Roadmap

- **Ora:** mockup cliccabile, prompt aperti, contratto connettori, esempi, documentazione.
- **MVP:** parsing CV reale, chiamate BYOK dal browser, 2–3 connettori legali a fonti di offerte, ranking spiegabile, tre documenti scaricabili (Markdown/PDF).
- **Dopo:** offerte salvate e avvisi, vista gap aggregato, più connettori (prima Italia / Ticino), immagine Docker self-host, traduzioni.

Dettagli: [docs/ROADMAP.md](docs/ROADMAP.md).

## Contribuire — è davvero aperto

Chiunque può scaricare, usare, modificare e redistribuire questo progetto con [licenza MIT](LICENSE). Contributi benvenuti: codice, connettori per il tuo Paese o settore, prompt, traduzioni, documentazione, design, test con CV reali anonimizzati.

Parti da [CONTRIBUTING.md](CONTRIBUTING.md), prendi una issue o proponi un connettore con il [template dedicato](.github/ISSUE_TEMPLATE/connector_request.yml). Leggi il [Codice di condotta](CODE_OF_CONDUCT.md).

## Cosa significa MIT in pratica

Puoi usare, copiare, modificare, unire, pubblicare, distribuire, sublicenziare e persino vendere copie di questo software, anche per scopi commerciali. Le uniche condizioni: mantenere l'avviso di copyright e il testo della licenza nelle tue copie. Il software è fornito "così com'è", senza garanzie. Nota per il maintainer: prima della prima pubblicazione è ancora possibile valutare una licenza copyleft come AGPL se l'obiettivo diventa obbligare i fork a condividere le modifiche; i file di questa repository oggi sono MIT, senza ambiguità.

## Avvertenze

- **Nessuna promessa di assunzione.** Il punteggio di compatibilità è un aiuto, non una decisione di selezione.
- **Verifica ogni offerta alla fonte** prima di candidarti: scadenze, requisiti e condizioni cambiano.
- **Mai committare chiavi API.** Le chiavi stanno nel browser o in un `.env` locale ignorato da git. Vedi [SECURITY.md](SECURITY.md).

## Licenza

[MIT](LICENSE) © 2026 Federico Bosetti. Libero e gratuito.
