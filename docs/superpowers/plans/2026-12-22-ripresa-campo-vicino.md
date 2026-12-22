# Verifica e ricalcolo autonomi del bundle in campo vicino

Esecuzione locale dell'agente, nel flusso di chiusura manuale del progetto sul ramo corrente. Il proprietario ha autorizzato la prosecuzione; dettagli e perimetro seguenti sono scelte tecniche dell'agente sul formato già consegnato.

Obiettivo. Verificare un bundle del campo vicino e ripeterne il calcolo senza leggere la cartella di acquisizione originale, distinguendo l'integrità dei file dalla correttezza della derivazione.

Architettura. Estendere `tools/campo_vicino.py` e `tools/test_campo_vicino.py`, riusando parser JSON senza duplicati, limiti dei percorsi, impronte e `build_bundle`. I comandi `--manifest`, `--out` e `--check` mantengono il proprio uso. Nessun pacchetto aggiunto, tutor, accesso alla rete o intervento sul template assegnato all'altra sessione.

## Contratti

Il rapporto aggiunge `source_manifest`, percorso relativo sotto `inputs/`, incluso fra gli ingressi con impronta. È un campo additivo dello schema già esistente. `verify_bundle(path)` restituisce il rapporto solo dopo il controllo di schema, nomi, assenze/extra, collegamenti, impronte e coerenza dei metadati decisivi. Non ricostruisce le curve e non modifica il bundle.

`replay_bundle(path)` verifica prima il pacchetto, ripristina in una cartella temporanea soltanto gli ingressi archiviati, chiama `build_bundle` sul manifesto identificato e confronta tutti i file rigenerati, esclusa la formattazione del manifesto delle impronte. Non legge gli originali e non scrive nella consegna. Per un confronto identico sono richieste la stessa versione del codice e di NumPy, come per i ricalcoli già presenti nel progetto.

Un bundle precedente privo di `source_manifest` conserva la verifica di integrità; il ricalcolo viene rifiutato prima di creare temporanei. Non si deduce un manifesto dal nome o dalla prima voce dell'archivio. I riferimenti fisici e l'origine degli ingressi rimangono dichiarazioni, con `hardware_qualified` falso.

La CLI aggiunge due modi esclusivi: `--verify <cartella>` e `--replay <cartella>`. Non accettano `--manifest`, `--out` o `--check` insieme. Il riepilogo distingue integrità, disponibilità e avvenuta esecuzione del ricalcolo; lo stato dei dati letto dal rapporto non è da solo una derivazione verificata.

## Prove e passi

- [x] Estrarre la fixture condivisa delle prove senza duplicare i test esistenti. Aggiungere i casi del nuovo lettore e registrare il fallimento prima dell'implementazione.
- [x] Implementare lettura sicura e `verify_bundle`: corruzione, file mancanti o extra, collegamenti segnalati dal filesystem, nomi fuori cartella, duplicati JSON e rapporto incoerente. Il rifiuto dei percorsi deve precedere la lettura esterna e la creazione di temporanei.
- [x] Implementare identità sorgente e `replay_bundle`; provarli con originali fittizi assenti e bundle invariato. Un ingresso modificato con impronte aggiornate e risultato vecchio deve superare la sola integrità e fallire al ricalcolo.
- [x] Collegare i nuovi modi alla CLI, mantenere i casi di cancellazione e compatibilità precedente. Verificare le combinazioni di opzioni e un banco CLI autonomo.
- [x] Aggiornare guida, STACK, memoria, didattica, timeline, pendenze e indici; conservare le ricevute e qualificare il perimetro con i controlli finali.
- [ ] Chiusura manuale del proprietario, poi riscontro del commit.
