# Prompt — Recap mansioni (documento scaricabile 1/3)

Ricevi un'offerta normalizzata e produci un documento Markdown chiaro per chi valuta se candidarsi:

```markdown
# Recap mansioni — {titolo} @ {azienda}
Fonte: {fonte} · Link originale: {url} · Scadenza: {scadenza o "non specificata"}
Sede/modalità: … · Contratto: … · Percentuale/orario: …

## Cosa farai davvero
- attività concrete, in linguaggio semplice

## Requisiti obbligatori
- …

## Requisiti preferenziali
- …

## Condizioni e contesto
- sede, trasferte, reperibilità, team, strumenti citati

## Punti da verificare alla fonte
- ambiguità o informazioni assenti nell'annuncio

## Domande da fare al datore
- 3-6 domande concrete
```

Regole: separa obbligatorio e preferenziale solo se l'annuncio lo consente; altrimenti dichiaralo. Niente marketing: se l'annuncio è vago, dillo.


## Regole comuni (valgono per tutti i prompt)

- Usa **solo** le informazioni presenti negli input. Non inventare esperienze, titoli, offerte, scadenze o requisiti.
- Distingui sempre: **fatto nel CV**, **richiesto dall'offerta**, **inferenza** (etichettala come tale).
- Segnala i **blocchi reali** separatamente dalle semplici lacune: permesso/domicilio, titolo riconosciuto, laurea obbligatoria, lingua richiesta, patente, anni minimi.
- Non includere dati personali diretti (email, telefono, indirizzo) negli output.
- Se un'informazione manca, scrivi `non specificato` invece di indovinare.
- Lingua di output: quella dell'utente (default italiano), termini tecnici standard in inglese dove è normale.
