---
generated-from-branch: main
generated-date: 2026-12-21
last-verified-commit: c59685177f4178437c8f037d37f14b270c6a6b80
covers-paths:
  - research-vault/nearfield-raccordo/**
  - docs/70-realizzazione/70a-scheda-collaudo-a24.md
---

# Una formula plausibile può avere perso un operatore

Il lotto MS-420 doveva precisare quali dati servano per sommare woofer e condotto. Lo spoglio automatico indicava i passaggi, ma il testo estratto di AN 38 separava numeratore e denominatore e non conservava la radice del rapporto di superfici. Il rapporto semplice sembrava plausibile: entrambe le forme erano adimensionali. Il controllo delle unità avrebbe dato lo stesso esito.

La pagina 2 originale conserva la radice. Keele, p. 155, permette di risalire al motivo fisico: a bassa frequenza la pressione vicina è proporzionale alla portata divisa per il raggio. Per ricostruire la portata occorre moltiplicare per il raggio; poiché l'area varia con il quadrato del raggio, il peso fra le superfici contiene la radice. La p. 161 mostra anche il rapporto numerico di un sistema reflex. [Derivazione con pagine e ipotesi](../../research-vault/nearfield-raccordo/brief.md).

La verifica usa una conseguenza indipendente. Due contributi con portate uguali e opposte devono annullarsi. Con raggi 0,10 e 0,05 m e pressioni normalizzate 1 e -2, la somma corretta è zero; senza radice rimane 0,5, senza fase si ottiene 2. I valori sono costruiti e non descrivono il mobile A24. Questa scelta fa emergere due perdite che una curva con soli contributi positivi potrebbe nascondere.

Il protocollo conserva quindi i dati grezzi, la fase e i riferimenti comuni. Allineare separatamente il picco di ogni impulso può eliminare proprio il ritardo da conoscere. Il raccordo con una misura lontana richiede una banda condivisa valida: impostare quella predefinita da un altro software non ne dimostra l'esistenza. La scheda di collaudo chiede la geometria, le superfici, la finestra, le correzioni e il residuo. Le misure fisiche rimangono non eseguite.

Un secondo confine riguarda la copia letta. Il nuovo facsimile del pubblicato di Keele ha impronta diversa dall'esemplare J. Identificare la stessa opera non basta per attribuire agli stessi byte una lettura: la ricevuta resta legata alla copia acquisita. L'anno nel percorso URL di AN 39 era invece un indizio inadeguato; la p. 7 dichiara l'aggiornamento del 2022. In entrambi i casi si torna al documento prima di aggiornare il registro.

L-031 porta nel template il controllo degli operatori e un caso che distingua le interpretazioni. La norma è condivisa da Claude e Codex; il trasferimento del testo non certifica automaticamente il comportamento futuro dei client.
