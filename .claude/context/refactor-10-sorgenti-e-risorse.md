# 10. Il verde della postazione e la ricostruzione del progetto

## Il difetto che il primo banco non vedeva

In MS-319 i modelli e i formati CAD avevano prove reali: file ricomputati, riaperti e alterazioni rilevate. Anche le figure venivano rigenerate. Ma tutto avveniva nella stessa cartella che conteneva il kit precedente. La prova chiamata «un clone possiede già gli SVG» cambiava la destinazione dei PDF, lasciando disponibili le risorse in build.

L'archivio Git estratto in una cartella nuova ha esercitato un confine diverso. Il codice era presente, i font esistevano sulla macchina, ma i generatori cercavano soltanto la copia nel vecchio kit ignorato. I test del manifesto incontravano inoltre CAD e PDF generati assenti. I verdi precedenti rimangono prove del comportamento locale; non provavano la ricostruzione dai sorgenti.

## La risorsa diventa un input dichiarato

[font_Org-A.py](../../tools/font_Org-A.py) risolve la risorsa con una precedenza esplicita: argomento, variabile di ambiente, account attivo e font installati. Un argomento errato produce un errore, anche se sulla macchina esiste una copia alternativa. Sostituirlo in silenzio renderebbe riuscita la procedura usando un input diverso da quello richiesto.

I grafici dichiarano l'impronta dei font, senza pubblicare il percorso di account. Le tavole mantengono il controllo TrueType emesso da CADCraft e dichiarano anche l'hash della dipendenza che seleziona la risorsa. La presenza di un file e la risoluzione del font nel motore CAD sono controlli distinti: la prova CLI ha mostrato che il nome del file viene risolto, mentre un percorso assoluto conservato nello stile non viene riconosciuto come TrueType da CADCraft 0.20.1.

## La fixture deve corrispondere alla domanda del test

[test_consegna_completamento.py](../../tools/test_consegna_completamento.py) costruisce ora byte opachi, impronte e rapporti temporanei. Verifica che il kit conservi i payload attesi, rifiuti uno STEP alterato prima della firma, rifiuti un file modificato dopo l'estrazione e respinga una sorgente PDF superata. Una quinta prova modifica la dipendenza CAD prima della firma. Non vengono simulate le equazioni o le operazioni booleane: il confine di questi test è l'integrità dei file.

Questo permette di eseguire quei contratti senza i prodotti del collaudo precedente. Non permette di chiamare valido un modello CAD costruito nella fixture. La verifica dei volumi, la riapertura del nativo, il reimport dello STEP e la lettura del DXF restano nei collaudi reali. Il comando di consegna continua a consumare soltanto quegli artefatti verificati.

## La prova che chiude il difetto

[test_ricostruzione_sorgenti.py](../../tools/test_ricostruzione_sorgenti.py) copia i sorgenti in una cartella priva del vecchio build, passa la risorsa di account come input ed esegue processi Python e CADCraft reali. Ricostruisce quattro PDF scientifici, confronta gli SVG con le figure correnti e ricrea la figura del basso. Legge dodici profili per ciascuna delle tre varianti e lancia i contratti del kit senza CAD o PDF preesistenti. Il caso negativo imposta una directory font assente e verifica che il generatore fallisca prima di creare la destinazione.

La prima esecuzione ha trovato la figura del basso da rigenerare per la nuova provenienza. La modifica del suo percorso di scrittura ha poi esposto un import sys dimenticato, corretto prima del verde; la prova ora esegue anche la scrittura e non soltanto il check. Le diciassette prove mirate sono passate insieme. La ricostruibilità misurata riguarda il progetto su un ambiente con i programmi e il design system dichiarati, senza installazioni o verifiche fisiche implicite.

## Un manifesto coerente può descrivere una consegna incompleta

Il fascicolo A24 confrontava l’elenco dello ZIP con l’elenco scritto nel manifesto. Se una copia perdeva lo STEP destro e la sua voce, quel confronto continuava a passare. Il verificatore ora parte dall’inventario della revisione e segnala i percorsi obbligatori assenti prima di calcolare le impronte.

```python
missing = REQUIRED_FILES.difference(record['file'])
```

Il generatore del kit di ascolto raccoglieva ogni file accanto agli esempi. Ora costruisce lo ZIP a partire da `PROJECT_FILES` e usa lo stesso insieme, più i font, per verificare il kit v2 estratto. La qualifica compilata dopo l’installazione appartiene al backup dell’host. Le prove rimuovono un membro e la sua voce dal manifesto. Una prova aggiunge anche un file di sessione alla sorgente e verifica che lo ZIP distribuito lo ometta.

Si possono ripetere i casi con [test_consegna_a24.py](../../tools/test_consegna_a24.py) e [test_consegna_controllo.py](../../tools/test_consegna_controllo.py).

## Figure di compilazione e rimandi del PDF

Una figura si risolve dalla cartella dei file TeX durante la compilazione. Un link del lettore si risolve dalla cartella dove finisce il PDF. Quando le relazioni e i PDF sono confluiti sotto `docs/latex`, [converti.py](../../docs/latex/converti.py) ha separato le due basi. Per le immagini mantiene i PDF vettoriali degli intermedi. Nei link tra capitoli usa il nome del PDF compagno.

La verifica di migrazione confronta le destinazioni dei link Markdown con quelle del commit precedente. La verifica del pubblicato apre invece i PDF e risolve i rimandi locali a partire dalla cartella di consegna. L’ispezione visiva copre formule, tabelle e figure a campione.

## Ripristinare anche le modifiche locali di un repository

Il passaggio a un unico progetto ha verificato la storia e l’albero di lavoro del precedente repository. Copiare l’ultimo commit avrebbe lasciato fuori i documenti locali e le note di progetto. Lo ZIP privato conserva entrambi. La prova rilegge le impronte dell’originale, estrae lo ZIP in una cartella di prova e controlla oggetti Git, ref e stato del lavoro. Il comando ordinario di verifica legge i documenti dalla radice unificata.

## Consegna del Full e avvio del software recuperato

Il controllo del 30 novembre trovava quattro Full. Il più recente precedeva l'installazione del pannello. Un nuovo Full del pannello in esercizio richiede una prova che colleghi catalogo, trasferimento e contenuto. Senza questa catena, una copia locale può risultare identica alla copia esterna e risalire comunque allo stato sbagliato.

[consegna_full_studio.py](../../tools/consegna_full_studio.py) ricevuta la sessione verifica il suo esito, associa il Full alla data, rilegge la coppia dalla sorgente e la confronta sulla destinazione. La pubblicazione è l'ultima operazione.

```python
    verify(staged / RECEIPT, impronte=True)
    staged.rename(target)
```

[manutenzione_studio.py](../../tools/manutenzione_studio.py) usa la data dell'ultima copia esterna verificata e apre una scadenza quando il catalogo locale vede un nuovo Full. MS-378 porta questo controllo sulla stessa macchina di esercizio, anche quando il disco USB è scollegato. La prova di recupero richiede una base separata, un campione di file identificato prima dell'estrazione e una prova del comportamento all'avvio senza le risorse della macchina originale. I limiti dei riscontri stanno nel [blocco ambiente](../../docs/10-ambiente/backup-finale-setup-2026-11.md).

## La data del Release nella revisione APT

Il Release base di Ubuntu conservava la data di aprile anche dopo un aggiornamento degli indici a dicembre. Per decidere se la simulazione è abbastanza recente per chiudere la scadenza, [interventi_studio.py](../../tools/interventi_studio.py) legge il marcatore scritto dall'hook post-aggiornamento di APT e riscontra la presenza degli indici. La prova automatica conserva un Release vecchio e varia il marcatore. Su Studio, la CLI corretta ha prodotto due risposte con lo stesso riscontro e una sola riga nel [rapporto](../../docs/10-ambiente/rapporto-interventi-studio.md).

## Ricostruzione delle consegne dopo la riscrittura

MS-383 ha ritrovato sette import invalidi nel sorgente pubblicato. Il risolutore [font_personali.py](../../tools/font_personali.py) usa identificatori Python validi e risorse installate. Il nuovo kit dichiara la versione 4. La prova estrae anche una struttura equivalente a quella dei kit precedenti e ne verifica la compatibilità. La compilazione LaTeX usa il suo [preambolo tecnico](../../docs/latex/tecnico-header.tex). La rilettura di quote e ricevute riparte dai sorgenti correnti. Una mutazione della diagonale verifica che la prova CAD possa respingere un errore reale nelle quote.
