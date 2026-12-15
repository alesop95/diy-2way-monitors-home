# Verificare anche la configurazione del controllo

## Il problema del perimetro

Il progetto aveva già una mappa delle fonti e un patrimonio di schede bibliografiche. Il nuovo controllo dei collegamenti doveva confrontare ciò che viene citato anche nel codice e nelle istruzioni. La prima configurazione conosceva soltanto tre registri e produceva 137 riscontri su 482 file. Questo numero univa riferimenti già censiti altrove e indirizzi effettivamente da classificare.

La bozza escludeva tutte le skill per togliere le copie di terzi. Una controprova con un file autoriale nuovo sotto quella radice restituiva nessun riscontro. Il controllo funzionava sul perimetro dichiarato, che però nascondeva un caso del progetto. Il suo algoritmo da solo non poteva qualificare la configurazione.

## La correzione e la sua prova

Gli otto registri esistenti vengono collegati senza attribuire nuove letture alle fonti. Le esclusioni distinguono modelli e wrapper generati dalle skill autoriali. Il perimetro cresce a 545 file e i riscontri scendono a 34. Quattordici riferimenti storici rimangono da riconciliare; gli indirizzi tecnici hanno motivo e file d'uso esatti nel registro privato. Il confronto ordinario termina con 516 indirizzi noti e nessun residuo.

```mermaid
flowchart LR
    G["File tracciati da Git"] --> P["Perimetro configurato"]
    P --> U["Indirizzi normalizzati"]
    R["Registri con stati distinti"] --> C["Confronto"]
    N["Non fonti per indirizzo e file"] --> C
    U --> C
    C --> E["Residui e perimetro misurato"]
```

Una prima fixture attraversava indiscriminatamente il filesystem e scansionava il registro privato delle eccezioni come documento. Questo produceva riscontri estranei al cammino ordinario. La fixture corrente mantiene un repository Git isolato, ignora `_notes/` e fa tracciare soltanto i file da confrontare. Le chiamate di rete sono impedite durante le prove.

Il consumatore e la configurazione rimangono gli stessi del controllo installato. Le sette prove verificano documento nuovo, skill autoriale nuova, modelli esclusi, fonte già registrata e ambito delle non fonti. Un namespace ammesso nel produttore DOCX riemerge in un documento diverso. Un indirizzo sconosciuto nello stesso produttore rimane rilevabile.

## Che cosa impedisce una falsa chiusura

Su una copia della configurazione vengono reinserite esclusioni per tutti i documenti e tutte le skill. Tre prove tornano rosse; tutte e sette passano sulla configurazione intatta. Le impronte verificano che consumatore e configurazione effettivi non siano stati modificati dalla mutazione. Le 37 prove interne del pacchetto qualificano separatamente il suo algoritmo.

Il risultato verde classifica gli indirizzi nel perimetro Git osservato. Non certifica lettura, metadati, raggiungibilità o file privati. Il registro delle non fonti resta nel livello privato da conservare insieme alla configurazione operativa; le prove ne richiedono presenza e motivi.

Le regole generali e le correzioni precedenti sono riportate alla fonte canonica del template, con ricevute di parità. La pubblicazione e la passata agli altri progetti restano operazioni manuali. [Procedura e comandi](../../docs/10-ambiente/verifica-dei-collegamenti.md). Riscontri MS-410/411; base del lavoro `4c8c772`, modifiche successive ancora da committare al momento della verifica.
