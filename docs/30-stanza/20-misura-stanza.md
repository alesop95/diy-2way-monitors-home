# Fase 1: misura reale della stanza

> Prima fase operativa del workflow. Produce la risposta all'impulso dell'ambiente nel punto di ascolto, che è il dato su cui si validerà tutto il modello geometrico costruito nelle fasi successive.

## Che cosa si sta misurando, e che cosa no

Il fraintendimento da evitare all'inizio è credere che questa fase misuri la qualità di un diffusore. Non lo fa. Ciò che si misura è la risposta della stanza: i tempi di riverberazione, i modi stazionari, le riflessioni precoci e i decadimenti. Il diffusore usato per eccitare l'ambiente è uno strumento di misura provvisorio, non l'oggetto della misura, e per questo la fase si può eseguire prima di avere i monitor progettati, usando qualunque altoparlante con risposta sufficientemente estesa.

Il modello modale fornisce frequenze attese da confrontare con più risposte rilevate a posizioni dichiarate. Un picco coincidente è un riscontro locale. La verifica della geometria usa anche le quote e la coerenza dei modi osservati al variare delle posizioni di sorgente e microfono. In caso di scarti, controllare quote e riferimento della misura prima di modificare il modello. [Simulazione della stanza](30-modellazione-e-simulazione.md) · [Müller e Massarani, JAES 49(6), p. 444](https://aes.org/publications/elibrary/elibrary-page/?id=10189).

## Lo strumento

REW misura la risposta all'impulso con uno sweep logaritmico. Calcola i parametri di decadimento T20, T30 e Topt, l'early decay time (EDT) e i parametri di chiarezza C50 e C80. Mostra il decadimento in waterfall e spettrogramma. [Manuale REW, Making Measurements](https://www.roomeqwizard.com/help/help_en-GB/html/makingmeasurements.html).

La deconvoluzione di uno sweep consente, con durata e finestra adeguate, di separare i contributi armonici dalla risposta lineare. Per confrontare le vie conviene mantenere costanti geometria, durata dello sweep e riferimento temporale, conservando l'impulso originale e la finestra applicata. [Müller e Massarani, p. 452](https://aes.org/publications/elibrary/elibrary-page/?id=10189) · [Manuale REW, Timing Reference](https://www.roomeqwizard.com/help/help_en-GB/html/makingmeasurements.html).

Il waterfall è la vista che conta di più in questo contesto, perché mostra quanto a lungo una banda stretta continua a suonare dopo che il segnale è cessato, ed è il modo diretto per vedere un modo stazionario invece di dedurlo da un picco nella risposta in frequenza.

## La catena di misura

Servono una interfaccia audio a bassa latenza, un cavo bilanciato, un supporto microfonico e un microfono di misura calibrato. Dei quattro elementi, nessuno è oggi disponibile sulla macchina: l'unica scheda presente è quella integrata `ALC887-VD`, priva di ingresso microfonico con alimentazione phantom.

Le versioni precedenti di questa pagina dichiaravano l'interfaccia già disponibile, una Focusrite Scarlett 2i2 di seconda generazione con alimentazione phantom, e su quella premessa costruivano la scelta del microfono. La premessa è ritirata in MS-079: l'utente possiede quella interfaccia ma non la impiega in questo progetto, e l'affermazione derivava da un segnalibro promosso a inventario. Al suo posto vale un vincolo dichiarato dall'utente il 2026-09-09, cioè che l'interfaccia da acquisire per l'home recording debba reggere anche le misure di questo progetto, e debba essere un dispositivo di classe audio riconosciuto dal kernel senza driver proprietari.

La scelta del microfono dipende quindi dalla scelta dell'interfaccia, e l'ordine delle due decisioni non è invertibile. Vale seguire il ragionamento perché è un caso in cui la risposta ovvia non è quella corretta, e perché il ritiro della premessa lo cambia.

La scelta di default nella comunità è l'UMIK-1, un microfono USB calibrato. Il suo vantaggio è la semplicità: non serve interfaccia, non serve alimentazione phantom, non servono driver ASIO, e riduce il numero di variabili in gioco, cioè cavi, guadagno del preamplificatore e rumore di fondo. Su una macchina senza interfaccia audio sarebbe la scelta giusta senza discussione.

Il ragionamento che segue tiene, ma su una premessa condizionale invece che su un fatto, e la differenza va tenuta presente perché ribalta la conclusione se la condizione cade. Se l'interfaccia viene acquisita, come il vincolo dell'utente prevede dato che deve servire anche l'home recording, allora l'USB diventa un vincolo invece di una comodità: obbliga a una catena separata e non riutilizzabile, mentre un microfono XLR calibrato individualmente costa quanto l'UMIK-1, sfrutta l'interfaccia che ci sarà, e resta usabile con altri sistemi in futuro. Se invece quell'acquisto non avvenisse, la conclusione di questa pagina si rovescia e l'UMIK-1 torna a essere la scelta giusta senza discussione, per le ragioni scritte nel paragrafo precedente. La decisione sul microfono non va quindi presa prima di quella sull'interfaccia.

| Modello | Prezzo indicativo | Calibrazione | Pro | Contro |
|---|---|---|---|---|
| Behringer ECM8000 | 40-60 euro | generica, custom opzionale | economico, facile da trovare | alta variabilità fra le unità, alte frequenze meno precise |
| Dayton Audio EMM-6 | 70-90 euro | file individuale incluso | più consistente dell'ECM8000, file personalizzato | disponibilità in Europa variabile |
| Sonarworks SoundID Reference Mic | 70-90 euro | file individuale | affidabile, compatibile con REW | leggermente più rumoroso dell'EMM-6 |
| iSEMcon EMX-7150 | circa 200 euro | individuale | standard professionale, ottima linearità e stabilità | costo più alto |

La scelta per questo progetto è il Dayton Audio EMM-6, con la Sonarworks come alternativa equivalente. Il file di calibrazione è incluso nel prezzo e si scarica dal sito del costruttore inserendo il numero di serie stampato sulla base del microfono; il file si carica in REW e da quel momento le misure tengono conto delle correzioni individuali di quella unità.

## Il ruolo della calibrazione, ridimensionato con onestà

Vale precisare quanto conta davvero la calibrazione in questo scenario, perché è facile sovrastimarla.

Entrambi i microfoni economici misurano correttamente da 20 Hz a 20 kHz, e in una stanza non trattata le variazioni introdotte dall'ambiente superano di molto la differenza fra un ECM8000 non calibrato e un microfono calibrato individualmente. L'errore di calibrazione diventa rilevante nell'analisi fine delle alte frequenze, cioè sulle riflessioni e sui decadimenti rapidi.

L'argomento più forte a favore della calibrazione individuale, cioè la ripetibilità fra misure prima e dopo un trattamento acustico, in questo progetto non si applica: la stanza non verrà trattata, quindi non ci saranno misure comparative pre e post.

Resta però un argomento valido, ed è quello che fa pendere la scelta. La precisione sopra i 10 kHz è poco critica per la messa a punto di bassi e medi, ma influisce sul disegno del tweeter e sulla frequenza di incrocio del crossover, che sono esattamente due degli output della fase 4a. Un microfono calibrato individualmente riduce l'incertezza in quella zona, e quindi migliora la coerenza del progetto del diffusore, non la caratterizzazione della stanza.

## La procedura

Si collega il microfono all'interfaccia, si configura la scheda audio in REW e si carica il file di calibrazione del microfono. Si esegue uno sweep logaritmico da 20 Hz a 20 kHz con il microfono nel punto di ascolto, all'altezza dell'orecchio. Si salvano tre artefatti, e ciascuno serve a una cosa diversa: la risposta all'impulso in formato `.wav`, che è il dato grezzo da passare a Octave nella fase 3; la risposta in frequenza in formato `.txt`, che è il dato da importare in VituixCAD nella fase 4a; la sessione in formato `.mdat`, che conserva tutto il contesto della misura e permette di rifare l'analisi senza rimisurare.

I parametri da leggere e conservare sono RT60, C50 e C80, ed EDT.

## Il vincolo della stanza, che è già noto

Dalla discussione con un collega esperto di acustica degli ambienti, riportata negli appunti del progetto, emergono tre elementi che questa misura dovrà quantificare e che sono già identificati qualitativamente.

La forma irregolare della stanza è un vantaggio, perché distribuisce i modi invece di concentrarli come farebbe una stanza rettangolare.

Il soffitto spiovente è il problema maggiore, e la mitigazione pratica è posizionare il punto di ascolto sul lato dove il soffitto è più basso, così da ridurre al minimo la riflessione problematica.

La parete vicina alle spalle del punto di ascolto è il secondo problema, e riguarda le riflessioni alle basse frequenze. La posizione della scrivania non è negoziabile per ragioni di arredamento, quindi il vincolo va accettato e compensato nel progetto del diffusore invece di essere eliminato: è precisamente la ragione per cui questo progetto parte dalla stanza.
