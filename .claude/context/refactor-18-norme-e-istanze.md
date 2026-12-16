---
generated-from-branch: main
generated-date: 2026-12-16
covers-paths:
  - .claude/templates/tools/verifica-pacchetti.py
  - .claude/templates/tools/allinea-dal-template.py
  - .claude/templates/tools/tests/test_adopzioni_normative.py
  - .claude/templates/tools/tests/test_package_instances.py
  - .claude/pacchetti.json
last-verified-commit: 776bbb86e9ff057115d8e1b14af8dfaccaaf928b
---

# Una norma documentata e un programma installato

Il gate dei pacchetti deve rispondere a una domanda concreta: quali capacità sono state adottate e quale riscontro le rende disponibili al progetto? Per un controllo Python serve il file eseguito dal progetto. Per `micro-passi`, che regola il modo in cui si accompagna una persona durante una procedura, serve una decisione scritta. Il README lo prevedeva già, ma lo strumento trattava entrambi come installazioni di file.

## Il falso allarme aveva una causa strutturale

La forma precedente di `.claude/templates/tools/verifica-pacchetti.py` classificava l’istanza in base al solo elenco richiesto:

```python
material = "completo" if required and len(present) == len(required) else "parziale" if present else "non-istanziato" if required else "non-verificabile"
```

Quando `required` era vuoto, l’esito diventava sempre `non-verificabile`. Per `micro-passi` nessun file era previsto: l’adozione esplicita e ADR-067 esistevano, eppure il comando generale usciva con errore. Ignorare tutti gli elenchi vuoti avrebbe nascosto anche pacchetti materiali censiti male. Inventare uno script privo di funzione avrebbe soltanto soddisfatto il sensore.

## La ricetta sceglie il contratto

La correzione mantiene il controllo materiale e aggiunge un caso delimitato dalla ricetta comune:

```python
if (
    state == "adottato"
    and not required
    and recipe.get("tipo") == "normativo"
    and not recipe.get("file")
):
    material = "normativa-documentata" if riscontro_normativo(project, entry) else "normativa-da-documentare"
```

Il registro locale non può cambiare da solo il tipo di un pacchetto. La ricetta deve dichiarare la natura normativa e non deve richiedere file. Questa seconda condizione conta: durante le controprove una ricetta materiale con un elenco locale svuotato passava erroneamente; la prova rossa ha richiesto la verifica anche della ricetta, oltre all’elenco effettivo.

`riscontro_normativo` legge `percorso` e `titolo` dal registro. Il percorso deve rimanere dentro il progetto; il file deve esistere e contenere un’intestazione Markdown con il riferimento dichiarato. Una menzione in prosa non basta. I due stati distinguono la decisione trovata da quella da documentare. Il controllo non osserva come l’agente si comporterà nella prossima conversazione: quella resta una verifica sulla procedura reale.

## Anche il consumatore del rapporto deve conoscere lo stato

Il verificatore corretto non bastava. L’allineatore chiamava lo stesso audit, ma contava come incomplete tutte le adozioni diverse da `completo`. Una prova eseguita sulla sua vera CLI ha ottenuto «1 istanze adottate incomplete» per un’adozione normativa documentata. Il conteggio ora accetta entrambi gli stati validi:

```python
incompleti = sum(p["decisione"] == "adottato" and p["istanza"] not in ("completo", "normativa-documentata") for p in stato_pacchetti)
```

Il test costruisce template e progetto isolati, registra una norma con un titolo reale, esegue l’allineatore e controlla la nota `PACCHETTI` del rapporto prodotto. Così verifica il risultato letto dall’utente oltre alla funzione interna. La prova L-118 già pubblicata, sulle origini non più distribuite, è conservata: allineare una correzione comprende anche le verifiche introdotte a monte nel frattempo.

## Che cosa dimostrano le prove

Le nuove controprove coprono norma valida, riferimento assente, documento rimosso, titolo modificato, titolo citato soltanto in prosa, percorso esterno, dichiarazione normativa locale senza ricetta e ricette che richiedono ancora file. La copia precedente del verificatore torna rossa sulle sei differenze pertinenti; il riepilogo precedente fallisce la prova del rapporto. I file corretti restano invariati durante la prova sulla copia precedente.

Il progetto usa la CLI reale anche per l’audit conclusivo delle adozioni. Il passaggio a zero difetti non viene dal nascondere un pacchetto: `micro-passi` è riconosciuto tramite ADR-067, gli strumenti didattici sono presenti in `tools`, le skill di ricerca restano quelle già adottate e il vault è censito dopo il consenso del proprietario. La lezione L-025, il codice, le prove e la riga di parità dei client sono trasferiti alla fonte canonica del template.

Per un nuovo pacchetto la prima domanda resta quale risultato si vuole rendere osservabile. Un insieme di file, una configurazione, una decisione e una prova fisica hanno riscontri diversi. Dichiararli permette al controllo di misurare il proprio contratto senza attribuirgli conclusioni che non può sostenere.
