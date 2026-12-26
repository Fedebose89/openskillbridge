# Motori AI BYOK — chi paga i token? L'utente, mai chi ospita

OpenSkillBridge è gratuito e open source. Per non far ricadere i costi AI su chi ospita il portale, **ogni utente collega il proprio motore** (BYOK = Bring Your Own Key). Il progetto non ha una chiave centrale e non deve mai riceverne una.

## Opzioni supportate (design)

### 1. OpenRouter — consigliato per iniziare
- Un account, tanti modelli, API compatibile OpenAI (`https://openrouter.ai/api/v1`).
- Collegamento via **OAuth** (l'utente autorizza l'app sul sito OpenRouter e può impostare un tetto di spesa e revocare) oppure chiave API personale incollata nel browser.
- Modelli con suffisso `:free` a costo zero con limiti giornalieri; modelli a pagamento addebitati sui crediti dell'utente.
- Strategia costi: modello economico/gratuito per analisi e ranking in batch, modello migliore solo per i tre documenti finali.

### 2. Endpoint compatibile OpenAI personale
- Campi: base URL, nome modello, chiave personale. Funziona con OpenAI, Claude, Gemini, Groq, Mistral e altri provider compatibili.
- Se il provider blocca le chiamate dirette dal browser (CORS), l'utente può usare la versione self-host con un proxy locale sotto il suo controllo. Mai un proxy del progetto che veda le chiavi.

### 3. Modello locale — Ollama / LM Studio
- Base URL locale (es. Ollama `http://localhost:11434/v1`), nessuna chiave, costo token zero, CV che non lascia il computer.
- Da una pagina https il browser può richiedere di autorizzare l'origine locale (es. `OLLAMA_ORIGINS` con l'origine esatta del sito). Documentare sempre il rischio di `*`.

### 4. Demo senza chiave
- Solo mockup con dati inventati etichettati. Nessuna chiamata AI reale.

## Regole per chi sviluppa

- La chiave vive **solo** nel browser dell'utente (storage locale) o nella sua installazione self-host (`.env` ignorato da git). Mai log, mai analytics, mai invio a server del progetto.
- Pulsante visibile per **cancellare la chiave** e per revocarla dal provider.
- **Stima dei costi** prima di operazioni lunghe; avviso se il modello scelto è a pagamento; default su modelli gratuiti/economici.
- Errori del provider mostrati in linguaggio semplice (chiave non valida, credito esaurito, limite free raggiunto, modello non disponibile).
- Nessun fallback silenzioso su una chiave del progetto: se l'utente non ha collegato un motore, si usa la demo o ci si ferma.

## Per l'utente, in breve

Crei il tuo account (es. OpenRouter), imposti un tetto di spesa basso, colleghi il motore e paghi solo il tuo uso — oppure usi modelli gratuiti o locali e paghi zero. Puoi revocare l'accesso in qualsiasi momento dal provider.
