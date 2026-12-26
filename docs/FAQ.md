# FAQ

## È davvero gratuito?
Sì. Il software è open source con licenza MIT: puoi scaricarlo, usarlo, modificarlo e redistribuirlo. Se usi un modello AI a pagamento, paghi il tuo provider per i tuoi token; con modelli gratuiti OpenRouter (`:free`) o modelli locali paghi zero.

## Perché devo collegare il mio motore AI?
Perché chi ospita il portale non deve pagare i token di tutti. Con BYOK ognuno usa la propria chiave o il proprio modello locale, e la chiave resta sul suo dispositivo.

## Non ho una chiave API. Posso provarlo?
Sì: la modalità demo del mockup funziona senza chiave, con dati inventati. Per l'uso reale puoi creare un account OpenRouter gratuito o installare Ollama in locale.

## La mia chiave API è al sicuro?
Nel design del progetto la chiave resta nel tuo browser o nella tua installazione self-host e le chiamate vanno dirette al provider. Imposta comunque un tetto di spesa e revoca la chiave se hai dubbi. Non incollarla mai in issue, chat pubbliche o commit.

## Il portale cerca davvero le offerte?
Oggi no: il mockup usa offerte demo inventate ed etichettate. La MVP reale userà connettori a fonti verificabili e link incollati dall'utente. L'AI ordina e spiega le offerte, non le inventa.

## Mi candida automaticamente?
No, per scelta: niente candidature automatiche. Il portale ti aiuta a capire dove candidarti e cosa studiare; la candidatura la fai tu, verificando l'offerta alla fonte.

## Posso installarlo sul mio server / computer?
Sì, è uno degli obiettivi: copia statica o Docker self-host, anche con modello completamente locale. Vedi [ARCHITECTURE.md](ARCHITECTURE.md).

## Posso usarlo per la mia scuola/azienda/associazione?
Sì, anche commercialmente, mantenendo copyright e licenza MIT nelle copie. Se lo modifichi, contribuire le migliorie è benvenuto ma non obbligatorio.

## I miei dati del CV dove vanno?
Parsing e storage locali nel design standard; al modello cloud scelto da te va solo il testo necessario e redatto. Con un modello locale non esce nulla dal computer. Dettagli: [PRIVACY_AND_SECURITY.md](PRIVACY_AND_SECURITY.md).

## Come contribuisco?
Vedi [../CONTRIBUTING.md](../CONTRIBUTING.md): codice, connettori, prompt, traduzioni, documentazione, test.
