# packages/ai-providers — adapter BYOK (scaffold documentale)

Qui vivranno gli adapter verso i motori AI scelti dall'utente. **Oggi è solo documentazione di design.**

Adapter previsti, tutti in stile OpenAI Chat Completions dove possibile:

| Adapter | Base URL | Chiave |
| --- | --- | --- |
| OpenRouter | `https://openrouter.ai/api/v1` | OAuth utente o chiave personale |
| OpenAI-compatible | fornita dall'utente | chiave personale |
| Ollama locale | `http://localhost:11434/v1` | nessuna |
| LM Studio locale | `http://localhost:1234/v1` | nessuna |
| Demo | — | nessuna, dati inventati |

Regole: chiave solo nel browser/self-host dell'utente, mai loggata o inviata a server del progetto; stima costi prima delle generazioni lunghe; errori tradotti in linguaggio semplice. Dettagli: [../../docs/BYOK_AI_ENGINES.md](../../docs/BYOK_AI_ENGINES.md).
