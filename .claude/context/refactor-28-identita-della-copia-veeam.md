---
generated-from-branch: main
generated-date: 2026-12-23
last-verified-commit: 3f0ff954ad3dd743074f9e408578b0eb0f2121c5
covers-paths:
  - tools/consegna_full_studio.py
  - tools/test_backup_ubuntu.py
---

# L'identità della copia Full Veeam

Veeam restituisce il punto del Full con data e orario. La consegna locale Ubuntu usava entrambi nel nome della cartella, mentre quella dalla postazione usava la sola data. Due Full della stessa giornata potevano così contendersi la stessa cartella. Anche un tentativo da Ubuntu poteva abbandonare il parziale avviato dalla postazione, se il parziale portava il vecchio nome.

## Stesso punto sorgente, stesso nome

In `publish`, il nome con l'orario nasce da `record["stamp"]`, che il catalogo associa alla sessione. `local` indica il trasporto da usare per la copia dei file. Il codice confronta la provenienza delle vecchie cartelle con data, sessione, nomi, dimensioni e impronte del punto richiesto. Una cartella del vecchio formato resta utilizzabile dopo il confronto:

```python
timed = deposit / stamp.strftime("%Y-%m-%dT%H%M%S")
target = publish_target(target, timed, proof)
```

Si cercano prima cartelle finali con la provenienza richiesta. La copia pubblicata passa per il confronto delle impronte e, se il controllo fallisce, il tentativo si ferma. Un errore di accesso alla provenienza si propaga prima del trasferimento. Se entrambi i parziali identificano il Full e le loro destinazioni sono libere, il codice sceglie quello con più byte verificati. Si usa il nome con orario in caso di parità. I file già presenti con contenuto inatteso e i temporanei che sono collegamenti simbolici rendono il parziale inadatto al riuso.

## Osservare una ripetizione

Le prime due prove partono da una vecchia cartella datata e da un parziale datato. Il codice precedente respinge il nuovo Full dalla postazione e sceglie un nuovo percorso per il parziale. Dopo la correzione, due Full della giornata ricevono cartelle distinte. Entrambi i canali rileggono quella già pubblicata.

La revisione aggiunge controprove per i diversi stati delle cartelle. Il trasferimento viene bloccato quando c'è già una consegna completa accanto a un vecchio parziale o quando la provenienza è inaccessibile. Il codice rilegge una coppia valida anche se la vecchia provenienza contiene JSON malformato o il percorso è una directory. Il parziale datato riprende se una nuova cartella è ancora vuota oppure il nome con orario appartiene a un altro Full. I casi falliscono prima delle correzioni del diff e passano dopo. Il banco verifica anche la coppia con il lettore effettivo delle ricevute e rifiuta la discordanza tra data e orario.

Con entrambi i parziali presenti, ciascuno ha un file valido ma di dimensione diversa. La prova inverte i due file tra le cartelle e verifica che la selezione segua quella con più byte verificati. Una copia finale con un descrittore incongruente provoca l'arresto anche davanti a un parziale riutilizzabile.

Su Windows passano ventidue prove, tre sono specifiche di Linux. Nel container Linux isolato passano diciannove prove del percorso Veeam, una è specifica di Windows. Le fixture contengono file fittizi, mentre il deposito di casa e il recupero dal supporto reale restano attività da misurare sul posto.
