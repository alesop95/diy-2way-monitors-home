---
generated-from-branch: main
generated-date: 2026-12-21
last-verified-commit: 3db57975776103f6f5e76d79a18951d452bb6bbe
covers-paths:
  - .claude/templates/tools/pulisci-scratchpad.py
  - .claude/templates/tools/test-parita.py
  - tools/controlli-progetto.txt
---

# Rimuovere una copia senza cambiare un oggetto condiviso

La pulizia di MS-420 si era fermata su un file Git temporaneo con attributo ReadOnly. Il percorso era corretto e i contenuti erano già conservati: la chiamata a shutil.rmtree non gestiva quell'attributo di Windows. Le dodici prove precedenti usavano file ordinari e non riproducevano il difetto. Due nuovi casi, file singolo e albero con oggetto ReadOnly, falliscono sul codice precedente.

Il ramo precedente chiamava direttamente la libreria:

```python
shutil.rmtree(reale)
```

## Il recupero deve conservare il confine

La nuova funzione riprova_sola_lettura interviene soltanto dopo un PermissionError su Windows. Controlla che l'operazione sia una rimozione, che il file sia regolare e ReadOnly, abbia un unico collegamento e si risolva dentro il target già validato. Solo allora toglie l'attributo e ripete l'operazione. Un altro errore continua a emergere. Il percorso a vuoto e il rifiuto di un elenco misto precedono qualunque cambiamento.

Il numero dei collegamenti conta perché un nome dentro lo scratchpad può riferirsi allo stesso oggetto di un nome esterno. La prima correzione passava le prove sul file ordinario, ma il nuovo caso con hard link cambiava anche l'attributo della copia esterna. Il controllo sul collegamento unico impedisce quel cambiamento. La prova conserva entrambi i nomi e gli attributi quando la rimozione viene rifiutata. Un hard link ReadOnly resta quindi un errore da esaminare, senza applicare una correzione generale ai permessi.

Il frammento operativo della nuova funzione mantiene il controllo prima della modifica:

```python
if (funzione not in (os.remove, os.unlink)
        or not stat.S_ISREG(info.st_mode)
        or info.st_nlink != 1  # non cambiare gli attributi di oggetti condivisi
        or not (info.st_file_attributes & stat.FILE_ATTRIBUTE_READONLY)
        or not voce.resolve().is_relative_to(limite)):
    raise errore
os.chmod(voce, info.st_mode | stat.S_IWRITE)
funzione(percorso)
```

Il callback moderno onexc e quello precedente onerror consegnano l'errore in forme diverse. La funzione accetta entrambe; la selezione del parametro dipende dalla versione Python. Il collaudo corrente usa Windows e Python 3.13.14. Non attribuisce un'esecuzione a sistemi o versioni che qui non sono stati avviati.

## Il verde deve appartenere allo stesso effetto

La riga scratchpad del controllo di parità verificava il pulitore per Claude e soltanto il ponte per Codex. Con il ponte disponibile e un guasto del pulitore iniettato, Codex rimaneva verde. La funzione scratchpad ora esegue prima lo stesso autotest del pulitore per entrambi i client, poi le verifiche di assegnazione e permessi specifiche. La prova alterata deve cadere in tutti e due i casi.

Il riscontro finale comprende diciannove casi e una CLI su repository Git reale. Git crea tre oggetti ReadOnly: il modo a vuoto li conserva, la rimozione effettiva riesce e il file sentinella fuori target rimane uguale. Il [controllo ordinario](../../tools/controlli-progetto.txt) richiama anche l'autotest. L-032 porta codice, norma e prova alla fonte canonica; gli altri progetti ricevono la correzione con la distribuzione manuale del template.
