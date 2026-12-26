# Template connettore — {nome fonte}

## Dichiarazione fonte

- **Nome / URL:**
- **Copertura:** Paese/regione, settori, lingue
- **Metodo di accesso:** API ufficiale / feed pubblico / pagine carriere-ATS / servizio pubblico / link utente
- **Termini d'uso:** link + sintesi (accesso automatizzato consentito? riuso annunci? attribuzione richiesta? rate limit?)
- **Autenticazione:** nessuna / chiave dell'utente (BYOK) / chiave del connettore (mai segreti nel repo)

## Input

```json
{
  "query_terms": ["ruoli e skill dal profilo"],
  "location": "Canton Ticino",
  "radius_km": 30,
  "remote": "any|remote|hybrid|onsite",
  "contract_types": ["permanent", "temporary", "part_time"],
  "languages": ["it", "en"],
  "max_results": 50,
  "published_after": "2026-12-01"
}
```

## Output normalizzato (una offerta)

```json
{
  "id": "stable-id-from-source",
  "title": "",
  "company": "",
  "place": "",
  "work_mode": "remote|hybrid|onsite|unknown",
  "contract": "",
  "workload_pct": null,
  "published_at": "YYYY-MM-DD|null",
  "deadline": "YYYY-MM-DD|null",
  "description": "testo completo o sintesi fedele",
  "requirements": ["requisiti espliciti"],
  "source_name": "",
  "source_url": "link originale dell'annuncio",
  "language": "it",
  "status": "open|expired|unconfirmed"
}
```

## Regole obbligatorie

- Rispetta termini d'uso e rate limit della fonte; niente aggiramento di protezioni o login.
- `source_url` sempre presente e puntato all'annuncio originale, non a una pagina di ricerca.
- Scadenza e stato onesti: scaduta o non confermata va etichettata, mai presentata come aperta.
- Deduplica a carico del core tramite ID stabile + titolo/azienda/sede.
- Nessun dato personale di candidati; il connettore legge solo annunci pubblici.
- Test con fixture inventate o risposte registrate anonimizzate, mai con chiavi reali.
