# Somma delle sorgenti in campo vicino: piano di implementazione

Esecuzione locale dell'agente con `superpowers:executing-plans`, senza subagent. Il proprietario ha autorizzato la prosecuzione dello sviluppo; i dettagli seguenti sono scelte tecniche dell'agente sul metodo già verificato in MS-420.

Obiettivo. Costruire la risposta vicina equivalente da due o più sorgenti coerenti, conservando geometria, riferimenti, dati originali e maschera delle cancellazioni.

Architettura. Un modulo specifico del progetto, `tools/campo_vicino.py`, riusa `Curve`, parser e confinamento dei percorsi da `caratterizzazione.py` e il manifesto di `raccordo_acustico.py`. Il raccordo esistente riceve il file esportato; la sua logica resta separata dalla ricostruzione delle sorgenti. Dipendenze: Python e NumPy già presenti.

Specifica di riferimento: [dossier MS-420](../../../research-vault/nearfield-raccordo/brief.md) e [scheda di acquisizione A24](../../70-realizzazione/70a-scheda-collaudo-a24.md#campo-vicino-e-raccordo-nel-basso).

## Vincoli

Si mantiene il flusso del progetto sul ramo corrente con commit, push e deploy manuali del proprietario. La pubblicazione del template è assegnata alla sessione claude-account3 di my-cv. Nessun nuovo pacchetto, tutor o collaudo fisico. La somma riguarda il modello di sorgenti compatte a basso ka e riferimenti comuni dichiarati, senza attestare la validità fisica. Il risultato è una ricostruzione numerica, con origine dei dati conservata; non è una misura lontana o una correzione della diffrazione.

## Contratti e revisione

`combine_nearfield(curves, surfaces_m2, reference)` riceve due dizionari con gli stessi identificatori e una sorgente di riferimento esplicita. Le griglie devono coincidere e la fase deve esserci. Restituisce frequenze, contributi pesati, somma complessa e maschera della fase definita. Il peso è il rapporto dei raggi equivalenti. Una cancellazione inferiore a 1e-12 della somma dei moduli rende la fase indefinita.

Il manifesto `speaker-nearfield-sum-1` dichiara origine, unità, riferimenti comuni, velocità del suono, banda richiesta, massimo intervallo in ottave e sorgenti distinte. Ogni sorgente ha id, file, formato, superficie efficace e motivazione, distanza del microfono e motivazione, banda valida. Si controllano valori finiti, positività, identificatori unici e percorsi confinati prima di costruire mappe o scrivere output. La banda deve rispettare ka e distanza relativa entro 0,11; sono condizioni del modello ideale già verificato, senza validazione del cono reale. L'esportazione usa solo i campioni nella banda valida e ne dichiara l'intervallo effettivo.

Scelta durante l'esecuzione: il manifesto dichiara anche `minimum_coherence`, fra zero e uno. La coerenza disponibile nei formati OSM viene confrontata con quella soglia prima dell'esportazione; l'assenza del dato nei file FRD resta esplicita e non è una coerenza misurata. La soglia di esempio 0,9 segue i banchi esistenti ed è una scelta dichiarata, non una proprietà dedotta dalla somma.

Le classi da rivedere comprendono unità/riferimenti incompatibili, superfici o fasi mancanti, cancellazioni anche parziali, griglie diverse e riferimenti duplicati o fuori cartella. I casi corrispondenti appartengono alle prove sotto. Un output già esistente va conservato. `--check` ricostruisce e confronta tutti i file, distinguendo l'integrità dall'esportabilità per il raccordo.

## Attività

- [x] Scrivere `tools/test_campo_vicino.py`: cancellazione per portate uguali e opposte con raggi 0,10 e 0,05 m, contributi in fase, riferimento diverso, griglie, fase e superfici non valide. Eseguire le prove e registrare il fallimento prima di implementare la funzione.
- [x] Implementare `combine_nearfield` in `tools/campo_vicino.py`; ripetere le prove. Il caso con rapporto delle superfici al posto dei raggi e quello con moduli al posto dei fasori devono distinguersi dall'esito fisico atteso.
- [x] Estendere le prove al manifesto e alla CLI: identificatori/file duplicati, percorso esterno, geometria e banda non valide, esportazione FRD ammessa soltanto con fase definita, originali e impronte, verifica e destinazione esistente preservata. Implementare `analyse_manifest`, `build_bundle`, `write_bundle` e `check_bundle`.
- [x] Eseguire un banco CLI sintetico con curva equivalente e misura lontana coerente, usando il raccordo esistente. Provare anche il rifiuto della cancellazione senza fase esportabile. Conservare ricevute e nessuna qualifica hardware.
- [x] Aggiornare protocollo, documentazione tecnico-didattica, timeline, memoria, controllo ordinario e indici. Le eventuali lezioni generiche si consegnano al responsabile del template senza duplicarne la pubblicazione.
- [ ] Chiusura manuale del proprietario, dopo perimetro e messaggio preparati e preflight finale verificato nella ricevuta privata del lotto.
