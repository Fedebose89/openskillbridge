# Mockup cliccabile (demo)

`index.html` è un mockup statico e autonomo del flusso OpenSkillBridge: collega il tuo motore AI (simulato) → carica CV demo → preferenze → profilo skill → ricerca simulata → 6 offerte demo → dettaglio con tre documenti scaricabili → gap aggregato.

**È una demo:** aziende e offerte sono inventate ed etichettate, nessuna chiave vera viene chiesta/salvata/inviata, nessun CV viene letto, nessuna ricerca reale viene effettuata.

## Aprirlo

```bash
# direttamente nel browser
open index.html            # macOS — Linux: xdg-open index.html, Windows: start index.html
# oppure servito in locale dalla root del repo
python3 -m http.server 8080 --directory mockup
# oppure Docker dalla root del repo
docker compose up
```

Poi visita http://localhost:8080 e usa "Usa un CV demo".
