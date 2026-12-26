# Privacy e sicurezza

## Dati in gioco

- **Curriculum:** nome, contatti, storia lavorativa, qualifiche. Dato sensibile.
- **Chiave API dell'utente:** segreto con valore economico.
- **Preferenze e offerte salvate:** rivelano intenzioni di cambio lavoro.

## Modello di protezione (design)

1. **Locale prima di tutto.** Estrazione testo CV nel browser/self-host; profilo e documenti in storage locale; export/import sotto controllo dell'utente.
2. **Redazione prima del cloud.** Email, telefono, indirizzo e altri identificativi diretti vengono rimossi dal testo prima dell'invio a un modello cloud, salvo necessità esplicita e consenso.
3. **Chiave solo sul dispositivo.** Mai su server del progetto, mai nei log, mai in analytics, mai committata. Cancellazione e revoca sempre disponibili.
4. **Modalità completamente locale** con Ollama/LM Studio per chi non vuole inviare nulla fuori dal computer.
5. **Nessun account obbligatorio** e nessun database centrale di CV nella configurazione standard.
6. **Trasparenza sul provider:** prima dell'invio, l'interfaccia dice a quale motore/provider andrà il testo e rimanda alle sue policy di conservazione dei dati.
7. **Cancellazione totale** con un pulsante: profilo, CV, chiavi, salvate, documenti.

## Avvertenze oneste

- Se usi un modello cloud, il testo redatto del CV viene elaborato dal provider scelto da te, secondo le sue condizioni. Leggile.
- Una copia ospitata da terzi potrebbe comportarsi diversamente: il codice è aperto proprio perché tu possa verificarlo o installarlo da te.
- Non caricare CV di altre persone senza il loro consenso.
- Imposta un tetto di spesa sulla chiave API: se la perdi, il danno resta limitato.

## Per chi contribuisce

Vedi [../SECURITY.md](../SECURITY.md): niente segreti nel repo, niente dati personali in issue/test/esempi, connettori solo nel rispetto dei termini delle fonti.
