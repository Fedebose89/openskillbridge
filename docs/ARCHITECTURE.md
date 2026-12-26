# Architettura — OpenSkillBridge

## Obiettivo

Un'app web statica o self-hostabile, senza backend obbligatorio del progetto: il browser dell'utente parla con il suo motore AI (BYOK) e con connettori di fonti offerte. Chi ospita una copia pubblica serve solo file statici e non paga token.

```text
┌──────────────────────── Browser / self-host ────────────────────────┐
│ Upload CV → estrazione testo locale → redazione identificativi      │
│ Profilo skill (modificabile) ←→ Motore AI utente (BYOK)             │
│ Preferenze + vincoli duri                                            │
│ Connettori fonti offerte → offerte normalizzate → deduplica         │
│ Matching spiegabile (skill ESCO + vincoli + blocchi)                 │
│ Generazione 3 documenti (Markdown/PDF) · salvate · gap aggregato    │
└──────────────────────────────────────────────────────────────────────┘
        │ chiamate dirette (quando CORS lo consente)
        ▼
  OpenRouter · endpoint OpenAI-compatible · Ollama/LM Studio locale
```

## Componenti

| Componente | Ruolo | Stato |
| --- | --- | --- |
| `mockup/` | Mockup cliccabile statico, dati demo | ✅ presente |
| `apps/web/` | Futura app reale (frontend) | 📋 scaffold documentale |
| `packages/core/` | Modelli dati, matching, deduplica, gap aggregato | 📋 scaffold documentale |
| `packages/ai-providers/` | Adapter BYOK: OpenRouter, OpenAI-compatible, locale | 📋 scaffold documentale |
| `connectors/` | Contratto e template connettori fonti offerte | ✅ contratto |
| `prompts/` | Prompt aperti per analisi CV, matching, 3 documenti | ✅ presente |
| `examples/` | Dati demo inventati ed etichettati | ✅ presente |

## Scelte tecniche per la MVP reale (proposta)

- **Frontend statico** (es. TypeScript + framework leggero) pubblicabile su GitHub Pages o self-host; nessun account obbligatorio.
- **Parsing CV nel browser** (PDF/DOCX → testo) con rimozione di email/telefono/indirizzo prima di qualsiasi invio a un modello cloud.
- **Adapter AI unico** in stile OpenAI Chat Completions: cambia solo base URL, modello e chiave. OpenRouter via OAuth PKCE o chiave personale; locale via `http://localhost:11434/v1` (Ollama) o LM Studio.
- **Tassonomia skill ESCO** per normalizzare competenze e ruoli in più lingue.
- **Matching deterministico + AI:** vincoli duri e blocchi con regole verificabili; l'AI spiega, riassume e genera documenti, non decide da sola l'ammissibilità.
- **Storage locale** (IndexedDB/localStorage) per profilo, salvate e documenti; export/import JSON. Backend opzionale solo per chi vuole sincronizzare, mai per le chiavi.
- **Connettori** come moduli con contratto comune: vedi [DATA_SOURCES_AND_CONNECTORS.md](DATA_SOURCES_AND_CONNECTORS.md).

## Flusso dati e costi

1. Il CV viene letto localmente; solo il testo necessario (redatto) va al motore scelto dall'utente.
2. Le offerte arrivano dai connettori; l'AI dell'utente le valuta in batch con modello economico e genera i documenti finali, se vuole, con un modello migliore.
3. Stima costi prima delle generazioni lunghe; tetto di spesa sulla chiave consigliato.
4. Nessun dato passa da server del progetto nella configurazione standard.

## Sicurezza

Vedi [PRIVACY_AND_SECURITY.md](PRIVACY_AND_SECURITY.md) e [../SECURITY.md](../SECURITY.md).
