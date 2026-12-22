---
generated-from-branch: main
generated-date: 2026-12-21
last-verified-commit: 5fe07a22f936d6d5ad4a5f38d545afd54f725688
covers-paths:
  - tools/campo_vicino.py
  - tools/test_campo_vicino.py
  - data/campo-vicino-demo/**
  - docs/70-realizzazione/70c-somma-campo-vicino.md
---

# Dai contributi vicini alla fase esportabile

Il raccordo già sviluppato riceveva una curva vicina e una lontana. Il lotto MS-420 aveva verificato il metodo per costruire la prima a partire da woofer e condotto, ma i pesi e la conservazione dei riferimenti dipendevano ancora dall'operatore. MS-422 porta quel passaggio in un modulo del progetto, mantenendo separata la ricostruzione delle sorgenti dalla giunzione fra le due bande.

## Il riferimento e il peso appartengono al dato

Nel modello ideale a basso ka la portata è proporzionale al prodotto fra raggio e pressione vicina. L'area cresce con il quadrato del raggio: il rapporto dei raggi è quindi la radice del rapporto delle superfici. Il riferimento della normalizzazione è un identificatore nominato. Riordinare l'elenco non deve eleggere un altro riferimento. Nel codice di combine_nearfield il passaggio è esplicito:

```python
weights = {key: float(np.sqrt(areas[key])/np.sqrt(areas[reference])) for key in sorted(curves)}
components = {key: curves[key].complex_response()*weights[key] for key in sorted(curves)}
total = np.sum(list(components.values()), axis=0)
```

La controprova usa raggi 0,10 e 0,05 m e pressioni 1 e -2. Le portate si annullano; il rapporto delle aree lascerebbe un residuo, mentre togliere la fase trasformerebbe l'opposizione in una somma positiva. Le due mutazioni su copie fanno fallire cinque e due prove del nucleo. Il confronto non si limita a ricalcolare la stessa espressione con altri nomi.

## Una cancellazione non ha una fase da riempire

La fase viene considerata definita soltanto quando il modulo della somma supera una piccola frazione della somma dei moduli dei contributi:

```python
phase_defined = np.abs(total) > CANCELLATION_RATIO*amplitude_reference
```

La soglia 1e-12 protegge la rappresentazione numerica; non stima l'incertezza della misura. Il CSV conserva i contributi e lascia vuota la fase dei campioni cancellati. Il limite di visualizzazione -300 dB non diventa una pressione misurata. Se un campione usato ha fase indefinita, la curva per il raccordo non viene esportata. Così un file sintatticamente valido non introduce una fase inventata nel passaggio successivo.

## Confini e condizioni restano leggibili

Il manifesto dichiara superfici in metri quadrati, posizioni, bande, riferimenti e motivazioni. Il programma rifiuta i duplicati prima delle mappe e i percorsi esterni prima della lettura. Usa la stessa griglia per tutte le sorgenti; la banda effettiva esportata è quella dei campioni selezionati. Le condizioni su distanza e ka appartengono al pistone ideale, senza compensare automaticamente la distanza finita o validare il cono reale. Coerenza mancante e riferimenti dichiarati restano tali nel rapporto.

Il bundle archivia gli ingressi e le impronte del codice. La verifica ricostruisce i file; una destinazione esistente viene conservata. Il controllo respinge anche output segnalati come link simbolici, provati con metadati del filesystem simulati. Le ventisette prove comprendono il demo versionato e la CLI. Il banco concatenato al raccordo usa soltanto dati sintetici: il risultato su due campioni comuni prova quel caso, senza qualificare l'hardware.

La [guida operativa](../../docs/70-realizzazione/70c-somma-campo-vicino.md) collega il programma alla scheda di acquisizione. Il passo successivo sui dati reali mantiene gli originali e verifica prima le condizioni dichiarate, invece di cambiare l'etichetta del demo.
