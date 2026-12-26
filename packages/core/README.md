# packages/core — logica condivisa (scaffold documentale)

Qui vivrà la logica indipendente dall'interfaccia. **Oggi è solo documentazione di design**, nessun codice funzionante da fingere.

Responsabilità previste:

- Modelli dati: profilo candidato, offerta normalizzata, risultato matching, documenti generati (vedi [`../../examples/`](../../examples/candidate_profile.example.json)).
- Normalizzazione skill con tassonomia ESCO e sinonimi multilingua.
- Matching spiegabile: vincoli duri, blocchi, punteggio motivato.
- Deduplica offerte multi-fonte e stato scadenza.
- Gap aggregato multi-offerta e priorità di studio.
- Validazione output AI (JSON schema) e gestione errori provider.
