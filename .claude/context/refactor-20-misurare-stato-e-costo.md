---
generated-from-branch: main
generated-date: 2026-12-18
covers-paths:
  - .claude/templates/agenti-terminale/tools/Consumo-Agenti.ps1
  - .claude/templates/agenti-terminale/tools/Installa-Plugin.ps1
  - .claude/templates/agenti-terminale/tools/codex-plugin-stato.py
  - .claude/templates/agenti-terminale/tests/test_token_economy.py
last-verified-commit: ff2786ac575f38d5490d38bc76df56b3a720b957
---

# Misurare il costo e lo stato senza inventare uno zero

Il proprietario chiede di scegliere i pacchetti pertinenti e controllare che le ottimizzazioni nate per Claude siano utilizzabili anche in Codex. La domanda richiede di distinguere una procedura disponibile, una installazione registrata e un comportamento osservato nel client.

## Una misura mancante diventava un numero

Il lettore dei consumi inizializzava il totale a zero prima di interrogare ccusage. Se il programma rispondeva con testo inatteso oppure un JSON senza daily, il totale rimaneva zero. Il codice non aveva misurato un consumo nullo: aveva perso la distinzione fra osservazione e errore. Anche il modo JSON conteneva il titolo scritto sull’output prima del documento.

Il frontend ora valida il risultato prima di assegnare il numero. Una lista valida e vuota vale zero; una risposta non valida produce valore nullo, motivo e uscita non nulla. La versione fissata e i sottocomandi per agente rendono ripetibile la scelta del programma. Il dettaglio riusa la misura già acquisita. Sui dati validi della baseline Codex la somma precedente coincideva già con totalTokens: non si attribuisce un difetto al calcolo che funzionava.

## Una cartella cache diventava una installazione

L’installatore Codex trattava come presente qualunque cartella nel percorso cache atteso. Una cache orfana poteva quindi impedire la riparazione; una installazione nota al client ma conservata altrove poteva essere trattata come assente. Una seconda esecuzione senza duplicati non distingue da sola questi casi.

Il nuovo lettore interroga l’inventario della CLI, con il profilo e la directory di lavoro della radice richiesta. Valida pluginId, installed ed enabled. Una scelta disabilitata è dichiarata e conservata; un errore o uno schema sconosciuto non autorizzano l’installazione. Il timeout deve terminare anche il figlio del comando, altrimenti il contenitore può restare in attesa della pipe dopo la morte del solo processo iniziale.

## La prova attraversa il vero frontend

La suite esegue i due script PowerShell su profili finti e comandi di backend controllati. I due controlli di doppia installazione passavano già; otto casi iniziali rilevavano invece errori reali del riscontro. Le quindici prove finali includono la riparazione della cache senza forzatura e verificano che impostazioni e credenziali finte restino identiche. Il processo lento della prova viene avviato davvero e deve risultare terminato dopo il timeout.

Le prove misurano il contratto dei frontend e dei processi sotto il loro controllo. Non dimostrano che un hook sia approvato nell’account acceso, né che un router abbia spostato traffico in una sessione reale. La lezione L-028 trasferisce questa distinzione al template e la matrice conserva le prove per entrambi i client.
