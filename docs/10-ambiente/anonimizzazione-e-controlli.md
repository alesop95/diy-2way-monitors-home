# Anonimizzazione e controlli prima della pubblicazione

Dal 14 dicembre 2026 il progetto adotta `anonymization`, su conferma del proprietario, insieme alla modalità `micro-passi` per le procedure manuali. Le decisioni sono ADR-066 e ADR-067. La scansione riguarda i testi tracciati e i nuovi testi non ignorati: anche memoria, schede tecniche e strumenti possono conservare dati identificanti.

Il primo audit ha trovato indirizzi locali, un MAC, account e nomi di host nei materiali storici e nei valori predefiniti dei trasferimenti. Il contenuto corrente usa segnaposto; gli strumenti di trasferimento usano l'alias SSH `studio`. L'alias continua a risolversi nella configurazione privata della postazione: nessun accesso remoto è stato modificato. La correzione del testo corrente lascia aperta PA-042 per le revisioni precedenti.

I sedici comandi-ragionamento costituiscono la terza adozione della passata. Le skill canoniche stanno in `.claude/skills/` e i wrapper di discovery Codex sono generati, con parità verificata. Si richiamano manualmente, per esempio `$premortem` in Codex e `/premortem` in Claude Code. La scelta non modifica le regole sulla memoria e sui comandi Git manuali.

## Che cosa controlla la chiusura

`tools/Test-Anonymization.py` riconosce indirizzi, MAC, caselle personali, importi e dati bancari. I blocchi locali da proteggere e i nomi da cercare stanno nel file privato dei pattern. I termini riservati già noti restano anche nel controllo `check-privato.py`; i controlli di identità e segreti continuano a operare nel commit. La copertura dei nominativi dipende dagli elenchi compilati e non equivale al riconoscimento di ogni persona possibile.

Gli autori citati, i nomi pubblici dei prodotti, i listini e le stime della distinta sono parte del contenuto tecnico. L'audit ha distinto questi riferimenti dai dati privati. Ha inoltre identificato falsi positivi numerici: coordinate SVG e decimali di simulazione possono soddisfare la cifra di controllo di una carta di pagamento. Non sono stati modificati i risultati acustici per eliminare questi riscontri.

Le eccezioni locali in `riscontri_ammessi` conservano categoria, percorso esatto, motivo e SHA-256 della riga completa. Il messaggio da improntare è `categoria + NUL + percorso + NUL + riga`, senza il terminatore di riga. Il numero di riga può spostarsi; una modifica del contenuto o del percorso invalida l'eccezione. I dettagli restano privati e lo scanner ne stampa il conteggio. Le esclusioni generali per categoria del template restano quelle originarie: non sono state aggiunte cartelle del progetto da saltare.

Il modello ricevuto riconosceva i percorsi personali senza includerli nel riepilogo. Il riconoscitore installato e quello del bundle locale ora li enumerano e condividono le eccezioni puntuali. Il confronto delle copie distingue la sola regola da adattare al progetto, per percorso esatto; il codice eseguibile resta identico al modello locale. L-018 raccoglie queste correzioni per la futura propagazione alla fonte canonica del template, che non è stata modificata.

## Ripetere le verifiche

Dalla radice del progetto, controllare che il livello privato resti ignorato prima di compilarlo con valori reali:

```powershell
git check-ignore _notes/.anonymization-patterns.json _notes/.anonymization-map.md _notes/.anonymization-replacements.txt _notes/studio-macchina.json
```

I pattern devono contenere le sei chiavi obbligatorie del modello, compilate per questo progetto. Il file d'esempio nel template dichiara lo schema; copiarlo senza sostituire i valori di esempio non costituisce un controllo. Mappa e sostituzioni accumulano soltanto le correzioni verificate e non autorizzano una riscrittura della storia. `studio-macchina.json` conserva il campo privato `backup_home_nome`, usato dal controllo delle vecchie copie di `/home`. Se manca, il controllo non cerca un nome inventato.

Eseguire gli autotest del riconoscitore, poi le prove locali delle eccezioni e la scansione del contenuto effettivo:

```powershell
python -B -X utf8 tools/Test-Anonymization.py --autotest
python -B -X utf8 tools/test_anonymization_progetto.py
python -B -X utf8 tools/Test-Anonymization.py --quiet
```

I primi due comandi devono terminare con zero errori. La scansione restituisce 0 in assenza di riscontri bloccanti, 1 se ne trova e 2 se manca la configurazione necessaria. `--quiet` conserva i conteggi; per leggere i dettagli ometterlo. I rapporti con contesti reali si conservano soltanto nel livello privato. I due richiami del riconoscitore erano già previsti nelle chiusure Windows e Unix: l'installazione li rende attivi. La nuova suite locale è dichiarata in `tools/controlli-progetto.txt`.

PDF, immagini e archivi esclusi dal riconoscitore richiedono un controllo distinto prima della consegna. Neppure uno zero sulle categorie bloccanti certifica la storia Git, i binari o dati mai aggiunti agli elenchi. Il piano della ricerca non comprende i quattro file privati citati. Dal 18 dicembre 2026 il piano distinto dei privati li conserva insieme ad altre tre configurazioni e agli archivi delle conversazioni: [copia e recupero locale MS-419](backup-privati-e-recupero.md). PA-042 mantiene il trasferimento su deposito distinto e la valutazione della storia Git. Nessun backup esterno creato in queste passate.

## Troubleshooting osservato

Il 14 dicembre 2026, sulla postazione Windows, le prove nel sandbox hanno creato cartelle temporanee alle quali il processo non riusciva poi ad accedere, con `WinError 5`. Questo errore precedeva il comportamento da collaudare. La riprova autorizzata fuori sandbox, con `TEMP` e `TMP` nello scratchpad assegnato alla sessione, ha eseguito le prove. I residui del tentativo negato vanno rimossi con `pulisci-scratchpad.py`; non trasformati in casi superati.

Il primo lancio delle nuove prove decodificava l'uscita del processo figlio come UTF-8 mentre Python usava la codifica locale di Windows. Il processo figlio ora riceve `-X utf8`. Dopo questa correzione il rosso atteso riguarda le eccezioni non ancora implementate, distinto dall'errore di codifica.

Un nuovo riscontro su un prezzo già ammesso può significare che la riga è cambiata. Leggere il contenuto intero e la fonte prima di aggiornare l'impronta. Un prezzo contrattuale o una nuova identità privata si corregge e si registra nella mappa privata; non si aggiunge alla lista delle eccezioni per far passare il controllo.

Il primo controllo completo di chiusura del 14 dicembre ha fermato la copia eseguibile diversa dal modello e due schede modificate dopo il commit dichiarato. Il codice è stato riconciliato anche nel bundle locale; la regola configurabile resta adattata, come richiede il README del pacchetto. Una prova distingue questa destinazione da un file omonimo sotto `tools/`, che deve continuare a risultare divergente. Deployment e roadmap sono stati riletti integralmente: corretti i riepiloghi storici superati e aggiornate le sole due firme dopo la rilettura. Il controllo ha poi richiesto il nome esatto della nuova suite in STACK; è stato aggiunto. Questi fallimenti restano nel rapporto privato iniziale.

Il censimento di operations-log e del tutor ha esercitato anche `--risolto` su destinazioni dichiarate dai pacchetti. Il propagatore le cercava prima di aggiungerle al perimetro e restituiva 2. La copia locale calcola ora prima le istanze e poi registra le risoluzioni. Una risoluzione vale per quella testa e per il contenuto locale normalizzato a LF: cambiare il documento la invalida. Le firme nuove devono coincidere anche con il contenuto nello stage, verificato dall'hook esistente. L-020 conserva la prova del difetto e le regressioni.
