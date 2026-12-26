# Fonti offerte e connettori

## Regola base

**L'AI non inventa annunci.** Le offerte arrivano da fonti verificabili tramite connettori, oppure da un link/testo incollato dall'utente. Il motore AI dell'utente le normalizza, le ordina e le spiega.

## Fonti ammesse

- API ufficiali di job board e servizi pubblici per l'impiego (es. EURES, job-room.ch per la Svizzera).
- Feed pubblici RSS/XML/JSON dichiarati riutilizzabili.
- Pagine carriere delle aziende e sistemi ATS con annunci pubblici (Greenhouse, Lever, Workable, ecc.), nel rispetto dei termini.
- Link o testo incollato dall'utente per una singola offerta.

## Fonti non ammesse

- Scraping contrario ai termini d'uso del portale, aggiramento di rate limit, login o protezioni anti-bot.
- Database di annunci copiati senza diritto di riuso.
- Offerte senza fonte identificabile o senza link originale.

## Contratto connettore (sintesi)

Ogni connettore dichiara: nome, copertura (Paese/settore/lingue), metodo di accesso, termini d'uso e limiti, e restituisce offerte normalizzate con: titolo, azienda, sede/modalità, contratto, percentuale/orario, scadenza, data pubblicazione, descrizione, requisiti, fonte, URL originale, lingua, ID stabile per deduplica.

Dettaglio e template: [`../connectors/TEMPLATE.md`](../connectors/TEMPLATE.md).

## Qualità dei dati

- **Deduplica** della stessa offerta su più fonti, tenendo il link più autorevole (datore > servizio pubblico > aggregatore).
- **Scadenze** verificate alla fonte; offerte scadute o non confermate etichettate, mai presentate come aperte.
- **Requisiti bloccanti** estratti esplicitamente: permesso/domicilio, titolo riconosciuto, laurea, lingua, anni di esperienza, patente.
- **Attribuzione** della fonte sempre visibile; rispetto di eventuali obblighi di citazione.

## Priorità geografica iniziale

Italia e Canton Ticino / provincia di Varese, dove i blocchi reali (permessi, titoli riconosciuti tipo SEFRI, lingue) rendono il matching spiegato particolarmente utile. La community può aggiungere Paesi e settori con nuovi connettori.
