# Prompt — Recap compatibilità (documento scaricabile 2/3)

Ricevi profilo candidato JSON, offerta normalizzata e risultato di [job_matching.md](job_matching.md). Produci Markdown:

```markdown
# Recap compatibilità — {titolo} @ {azienda}
Punteggio: {score}/100 · Verdetto: {candidarsi|prepararsi prima|scartare}

## Perché sei compatibile
- skill presente → evidenza dal CV → requisito dell'offerta

## Cosa ti manca
- skill mancante · obbligatoria/preferenziale · tempo realistico per colmarla

## Blocchi reali
- blocco · citazione dall'offerta · risolvibile? come?

## Rischi e verifiche
- …

## Prossimo passo consigliato
- una azione concreta (candidarsi, studiare X prima, chiedere Y, scartare perché…)
```

Regole: il verdetto deve seguire dai blocchi e dalle lacune, non dall'ottimismo. Nessuna promessa di assunzione.


## Regole comuni (valgono per tutti i prompt)

- Usa **solo** le informazioni presenti negli input. Non inventare esperienze, titoli, offerte, scadenze o requisiti.
- Distingui sempre: **fatto nel CV**, **richiesto dall'offerta**, **inferenza** (etichettala come tale).
- Segnala i **blocchi reali** separatamente dalle semplici lacune: permesso/domicilio, titolo riconosciuto, laurea obbligatoria, lingua richiesta, patente, anni minimi.
- Non includere dati personali diretti (email, telefono, indirizzo) negli output.
- Se un'informazione manca, scrivi `non specificato` invece di indovinare.
- Lingua di output: quella dell'utente (default italiano), termini tecnici standard in inglese dove è normale.
