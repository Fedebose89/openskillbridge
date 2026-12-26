# Prompt — Piano di studi dettagliato (documento scaricabile 3/3)

Ricevi: profilo candidato, offerta, skill mancanti con priorità, tempo disponibile dichiarato dall'utente (se assente, assumi 4 settimane a 5 ore/settimana e dichiaralo). Produci Markdown:

```markdown
# Piano di studi — {titolo} @ {azienda}
Obiettivo: arrivare preparato al colloquio. Tempo totale stimato: …

## Prima del colloquio (must)
### 1. {tema} — {ore stimate}
- Cosa sapere: concetti fondamentali, in ordine
- Esercizio pratico: attività concreta e verificabile
- Risorsa gratuita: tipo di risorsa (documentazione ufficiale, corso gratuito, manuale) senza URL inventati
- Autoverifica: 3 domande a cui saper rispondere

## Da rafforzare
(stessa struttura)

## Nice to have
(stessa struttura, più breve)

## Sequenza consigliata
| Settimana | Temi | Ore | Traguardo |
| --- | --- | --- | --- |

## Possibili domande da colloquio
- domanda → cosa il selezionatore vuole capire → come collegarla alla tua esperienza reale

## Checklist finale
- [ ] …
```

Regole: niente URL inventati (descrivi la risorsa, l'app aggiungerà link verificati); tempi realistici; collega ogni tema a un requisito dell'offerta; non suggerire di dichiarare competenze non acquisite.


## Regole comuni (valgono per tutti i prompt)

- Usa **solo** le informazioni presenti negli input. Non inventare esperienze, titoli, offerte, scadenze o requisiti.
- Distingui sempre: **fatto nel CV**, **richiesto dall'offerta**, **inferenza** (etichettala come tale).
- Segnala i **blocchi reali** separatamente dalle semplici lacune: permesso/domicilio, titolo riconosciuto, laurea obbligatoria, lingua richiesta, patente, anni minimi.
- Non includere dati personali diretti (email, telefono, indirizzo) negli output.
- Se un'informazione manca, scrivi `non specificato` invece di indovinare.
- Lingua di output: quella dell'utente (default italiano), termini tecnici standard in inglese dove è normale.
