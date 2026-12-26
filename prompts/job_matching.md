# Prompt — Matching CV ↔ offerta

Ricevi: (1) profilo candidato JSON da [cv_analysis.md](cv_analysis.md), (2) offerta normalizzata (titolo, azienda, sede, contratto, scadenza, descrizione, requisiti, fonte, URL).
Restituisci **solo JSON valido**:

```json
{
  "score": 0,
  "verdict": "candidarsi|prepararsi_prima|scartare",
  "matched_skills": [{"skill": "", "evidence_cv": "", "required_by": "obbligatorio|preferenziale"}],
  "missing_skills": [{"skill": "", "required_by": "obbligatorio|preferenziale", "learnable_in": "giorni|settimane|mesi|anni"}],
  "blockers": [{"type": "permesso|domicilio|titolo|laurea|lingua|patente|esperienza|altro", "detail": "", "source_quote": "citazione dall'offerta"}],
  "risks": ["punti da verificare alla fonte"],
  "questions_for_employer": ["domande concrete"],
  "explanation": "3-5 frasi in linguaggio semplice: perché questo punteggio"
}
```

Regole:
- Il punteggio deve essere coerente con blocchi e skill mancanti: un blocco obbligatorio non risolvibile abbassa drasticamente il punteggio e porta a `scartare` o `prepararsi_prima`.
- Cita l'offerta per ogni blocco; cita il CV per ogni skill presente.
- Non considerare presente una skill solo perché simile: segnala le affinità come inferenze in `explanation`.
- Non inventare requisiti non presenti nell'offerta.


## Regole comuni (valgono per tutti i prompt)

- Usa **solo** le informazioni presenti negli input. Non inventare esperienze, titoli, offerte, scadenze o requisiti.
- Distingui sempre: **fatto nel CV**, **richiesto dall'offerta**, **inferenza** (etichettala come tale).
- Segnala i **blocchi reali** separatamente dalle semplici lacune: permesso/domicilio, titolo riconosciuto, laurea obbligatoria, lingua richiesta, patente, anni minimi.
- Non includere dati personali diretti (email, telefono, indirizzo) negli output.
- Se un'informazione manca, scrivi `non specificato` invece di indovinare.
- Lingua di output: quella dell'utente (default italiano), termini tecnici standard in inglese dove è normale.
