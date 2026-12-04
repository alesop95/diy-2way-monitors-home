# Fascicolo nominale dei monitor A24

La revisione corrente usa due cabinet A24 chiusi e speculari, con i driver SB16/SB26, i due finali Fosi V3 stereo e le prese a quattro poli sui fianchi esterni. Il fascicolo raccoglie gli artefatti per il preventivo e la prova a secco. Il manifesto mantiene disabilitate le autorizzazioni di spesa e fabbricazione e la qualifica hardware.

## Composizione

| Voce | Contenuto e uso |
|---|---|
| CAD | Due assiemi FreeCAD e due STEP, identificati L e R. Il PDF e il DXF definiscono il foro Ø50, gli ancoraggi e la piastra. I riscontri collegano i risultati alle impronte dei modelli. |
| Distinta | La tabella CSV conta quattordici pannelli MDF e due piastre. Le dimensioni X, Y e Z seguono gli assi del mobile, con Y a partire dal frontale. Il foro A24 è riferito al fianco sinistro della cassa L e al fianco destro della R. |
| Catena | La mappa CSV collega L05-L08 e P05-P08 ai poli. La [distinta componenti](67-catena-di-riferimento-e-dipendenze-esecutive.md) conserva quantità, candidati e prezzi datati. Il [capitolo 68](68-cablaggio-quattro-vie.md) descrive C-01 e le protezioni. |
| Rapporti | Il [recap in PDF](../latex/pdf/recap-progetto.pdf) collega prova, metodo e limiti. Il fascicolo comprende anche le tre relazioni tecniche correnti. |
| Collaudo | La [procedura](70-realizzazione-e-verifica.md) fissa sequenza e criteri. La [scheda](70a-scheda-collaudo-a24.md) è il modello da compilare nel livello privato per ogni esemplare. |

## Riproduzione e controllo

Eseguire dalla radice del repository. Il programma raccoglie artefatti e dati versionabili, controlla le impronte pubblicate per i CAD e i PDF e genera `build/fascicolo-a24.zip` in modo ripetibile. La verifica di un archivio estratto da un'altra copia richiede il suo percorso al posto di quello di esempio.

```powershell
cd "E:/diy-2way-monitors-home"
python tools/consegna_a24.py
python tools/consegna_a24.py --check
python tools/consegna_a24.py --verify build/fascicolo-a24.zip
```

`--check` ricostruisce lo ZIP dai sorgenti correnti e lo confronta byte per byte con quello locale. Per controllare una copia ricevuta, `--verify` richiede i 31 file previsti dallo schema della copia, confronta l’elenco con il manifesto interno e ricalcola ogni SHA-256. Il fascicolo corrente usa la struttura documentale v2 e il verificatore accetta anche gli ZIP v1. Se mancano la distinta o uno STEP, il messaggio indica il percorso da recuperare anche quando il manifesto omette la stessa voce. Il generatore stampa anche l’impronta dell’intero ZIP, da confrontare con quella registrata alla consegna. Per ricostruirlo bastano i sorgenti versionati, che comprendono i quattro PDF già compilati.

## Passaggio agli esemplari

Per ogni profilo provato, conservare lo [ZIP di collaudo acustico](70-realizzazione-e-verifica.md#rapporto-acustico-e-archivio-di-un-profilo) accanto al fascicolo nominale. L'archivio delle misure si verifica e si ricalcola con gli input che contiene.

Le casse vanno posizionate simmetricamente rispetto ai bordi laterali del ripiano ST-120. Lo schermo si centra dopo la sostituzione. Alla riapertura delle prove, verificare su entrambi i lati appoggio e spazio per innestare, sganciare e curvare il cavo reale. Usare la scheda per annotare l'esito prima di autorizzare i tagli. Seguono il banco elettrico e la misura acustica con i riferimenti richiesti nella procedura.
