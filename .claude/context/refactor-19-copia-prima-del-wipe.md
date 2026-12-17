---
generated-from-branch: main
generated-date: 2026-12-17
covers-paths:
  - docs/10-ambiente/chiusura-e-ripresa-sessione.md
  - .claude/templates/agenti-terminale/README.md
last-verified-commit: 4f99da9e4e2429428a251a39b05c952215837f35
---

# Salvare la conversazione prima dell'evento che la cancella

Il proprietario chiede una nuova sessione pulita conservando ogni dettaglio di quella corrente. Questo impone due contratti: la memoria deve consentire di riprendere il lavoro e l'archivio deve conservare i byte della conversazione disponibile. Una sintesi accurata soddisfa il primo senza dimostrare il secondo.

## Il vincolo temporale

Il launcher esegue la pulizia degli store all'uscita. Una sequenza che chiuda prima il processo e cerchi poi la trascrizione può arrivare quando il file è già scomparso. La verifica deve precedere quell'evento. Il comando privato consegnato al proprietario legge quindi il log mentre la sessione è ancora aperta e inattiva, dopo il messaggio finale, e solo dopo attende l'uscita dal launcher.

Il file può crescere mentre viene letto. Il programma fissa la lunghezza iniziale, legge quel prefisso e richiede record JSONL completi. Poi ne verifica l'identità di progetto e sessione, comprime i byte, rilegge l'archivio e confronta i byte decompressi. Rilegge infine il prefisso sorgente: una crescita successiva non cambia ciò che è stato copiato, mentre una modifica nel prefisso invalida la qualifica. La ricevuta dichiara precisamente questo limite.

## Una prova verde deve distinguere le due fotografie

Una fotografia preliminare è utile per proteggere il lavoro, ma non comprende la risposta finale ancora da scrivere. Il comando finale richiede un marcatore nell'ultimo messaggio dell'assistente classificato come risposta finale. Lo stesso testo in un commento intermedio non basta. La verifica non misura la qualità semantica della memoria: quella richiede la rilettura di documenti, stato e istruzioni di ripresa.

Undici prove con file reali in un repository temporaneo comprendono sessione e progetto errati, ultimo record troncato, assenza del messaggio finale, marcatore nel solo commento, crescita e modifica del prefisso, archivio alterato e verifica quando la sorgente non esiste più. Sul log della sessione reale il tentativo prematuro viene rifiutato. Nessuna prova cancella lo store vero o esegue il wipe di una sessione attiva.

## La lezione trasferibile

La norma L-027 entra nel pacchetto canonico degli agenti di terminale. Si applica a entrambi i client e conserva il consenso esplicito: il template continua a pulire i propri store; un archivio richiesto vive nel progetto privato, con una ricevuta. La copia locale sullo stesso disco non risolve il backup esterno, che rimane una pendenza separata. Il registro operativo MS-416 e la procedura di chiusura mantengono questa distinzione anche dopo che la conversazione è stata cancellata dallo store del client.

## Il preflight deve seguire il produttore del prompt

MS-417 mostra un secondo confine temporale. Il preflight era passato prima della scrittura dei due Markdown privati di ripresa. Il comando PowerShell senza blocco di codice veniva trattato come continuazione della frase precedente: alla chiusura reale md-unwrap rilevava due righe da unire. Le guardie del perimetro passavano perché non misuravano il testo prodotto. La regressione legge ora il letterale effettivo del generatore e i due artefatti; il vecchio contenuto dà tre fallimenti, quello con il blocco di codice passa. L’ultima verifica deve quindi seguire l’ultima scrittura anche quando il file è ignorato da Git. Il commit di allineamento già riuscito rimane e la riparazione riparte dal residuo.
