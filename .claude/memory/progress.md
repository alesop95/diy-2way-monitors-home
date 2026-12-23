## 2026-12-16 - Gate concluso e consegna fino alla rete di casa, MS-413/415

**Didattica:** voci 17 e 18 del master; i capitoli spiegano data della chiusura, istanza nativa e distinzione tra norma documentata e installazione. Formule e limiti del banco in docs/home-recording/lotto-pa033-consegna.md, senza tutor personale.

**Template:** L-023/L-024/L-025/L-026 trasferite alla fonte con ricevute: data del riscontro, guardia didattica effettiva, adozioni normative. Codice e prove includono il rapporto reale e conservano la controprova sulle origini assenti pubblicata a monte; modifiche estranee e stage del template preservati. La pubblicazione e la passata restano manuali.

Gate in pari, 107 decisioni: 24 adozioni, 80 rinvii e tre rifiuti. Audit valido e verifica del vault a zero problemi; nessun plugin aggiornato. Sei elementi del lotto PA-033-01 e archivi Windows/Ubuntu riletti: fase documentale del banco conclusa, nuove letture differite. R41 e R45 escono dall’agenda attiva; i corpi storici e PA-033 ampia rimangono. Procedura MS-415 consegnata con prerequisiti, comandi futuri, esiti e arresti fino alla LAN di casa; TrueNAS e qualifica fisica distinti e sospesi. Nessun rilascio, commit o push eseguito.

File toccati: registri pubblici e memoria, stato e pendenze, roadmap, due consegne Markdown, ricevuta delle letture, capitoli didattici e strumenti/ricette del gate. Prove grezze e ripresa sotto _notes/chiusura-sviluppo-20261216. Riscontri conclusivi in MS-415: 21 prove dei pacchetti, 18 schede didattiche, verifica delle sorgenti di cinque PDF e cinque test del fascicolo. PDF di stato rigenerato, viste le sole pagine 1, 2, 3 e 10. Chiusura completa ripetuta sull’ultimo perimetro. Il generatore dell’indice è corretto anche alla fonte, senza cambiare la logica.

# Work-log

## 2026-12-23 - Aggiornamento dal template e chiusura della sessione Codex, MS-431

La sessione Codex di MS-430 si è fermata per esaurimento dei crediti prima della pulizia. La coda della trascrizione è stata archiviata, 18.879 record in tutto, poi il proprietario è uscito dal launcher e la pulizia ordinaria ha tolto le 21 sessioni di quell'account. L'archivio è stato riletto dopo la pulizia.

Il proprietario ha poi chiesto l'aggiornamento del progetto dal template, da f344d5e a 11ebe94. La passata è stata eseguita da un clone pulito, perché la fonte ha modifiche non committate, e senza il marcatore di consegna separata, così che entri in un solo commit. Il lint della memoria unisce il modello, le correzioni di L-039 e gli adattamenti locali; la prova mirata era rossa prima dell'arrivo di manutenzione.py ed è verde dopo. Il registro operativo si riapre come conflitto a ogni voce nuova anche con il modello invariato, quindi si firma dopo l'ultima scrittura.

L'indice della memoria ha preso la forma chiesta dal nuovo controllo delle schede: stato in testa, cronologia sotto, date dei titoli portate nel testo. Nessun contenuto tolto.

Schede coperte dai file di questo giro, rilette contro le modifiche:

- refactor-17-lavoro-chiusura-e-residuo.md: verificata, nessun cambio
- refactor-18-norme-e-istanze.md: verificata, nessun cambio
- refactor-19-copia-prima-del-wipe.md: verificata, nessun cambio
- refactor-23-pulizia-attributi-e-parita.md: verificata, nessun cambio
- roadmap.md: verificata, nessun cambio

**Didattica:** nessuna scheda nuova; il comportamento della firma è descritto qui e in MS-431.

**Template:** L-041

File toccati: strumenti, norme, skill e modelli arrivati dal template, tools/lint-memoria.py, firme di risoluzione, registro operativo, memoria, registro delle lezioni e derivati.

## 2026-12-23 - Allineamento e preparazione della nuova sessione, MS-430

MS-429 chiusa in fc724c5 e verifica della ripresa coerente. La passata candidata 4964ff7 ha selezionato insieme lint-memoria.py e la sua firma, esercitando L-037. Il preflight ha trovato due opzioni di chiusura prive dei rispettivi strumenti pubblicati, verifica-schede.py --stage e vault-progetto.py --avviso. I 65 file della passata candidata sono conservati nel livello privato con impronte. L'anteprima a 3fb9e4d si arresta su una firma incompatibile del gate. Il successivo 8039b76 pubblica la firma del gate e le opzioni di chiusura. La sua anteprima richiede ancora di risolvere lint-memoria.py e il registro operativo. La chiusura usa gli strumenti già consegnati in MS-429. Le prove e le anteprime restano sotto _notes/chiusura-dopo-ms429.

Il carico iniziale ha raggiunto 100.735 caratteri con l'allineamento. Tre sezioni di CLAUDE.md sono spostate intere nella scheda istruzioni-operative.md. I byte dei tre blocchi coincidono e i rimandi restano nell'indice. Il carico risultante è 88.806 caratteri.

**Didattica:** la scheda delle istruzioni conserva il percorso storico e i comandi verificati, con rimandi da CLAUDE.md per i momenti in cui servono.

**Template:** L-038 sulla verifica separata del budget e dell'identità dei blocchi spostati è recepita nella guida canonica. L-039 conserva i tre rilievi confermati sul lint della memoria con la relativa correzione alla fonte. L-040 registra la qualifica del contratto tra chiamanti e strumenti nello stesso commit pubblicato.

File toccati: istruzioni di progetto e relativa scheda, memoria, registro operativo, Timeline, derivati e consegna del template. La ripresa mantiene il banco offline del recupero Ubuntu e il piano ArtCraft/Blender.

## 2026-12-23 - Preparazione di PC-06 e consegna fra progetti, MS-429

MS-428 chiusa in 14981ce e riscontrata sul remoto. Il proprietario chiede di completare le attività preliminari al trasloco di Ubuntu Studio come PC-06. Il riferimento locale del progetto di rete è e116eef. Vi è depositata la consegna e6748d9f90dc4d8aae65952f620bc6d2, con esito di riconciliazione atteso. Chi riprende legge di nuovo lo stato di rete prima delle attività dipendenti. Il piano dei monitor parte dal recupero Ubuntu e dalla registrazione della coppia, poi consolida copie di cautela, prerequisiti e rilascio. TrueNAS e prima LAN distinguono dipendenze operative.

Il proprietario chiede di integrare ArtCraft e Blender nel lavoro 3D. Su Windows SolidCraft 0.67.1 rilegge due STEP A24, otto corpi per lato, con il primo fianco di 220 × 18 × 430 mm entro 0,001 mm. Il suo MCP su stdio risponde a inizializzazione e lista con dieci strumenti, 26.662 byte nella riga JSON del catalogo. L'uso di Blender e di una applicazione ArtCraft su Ubuntu verrà verificato in un banco nominale. Ricevute in _notes/chiusura-sessione-20261223.

**Didattica:** la sezione sulla catena 3D della guida all'arrivo spiega il confine fra solidi quotati, mesh per la scena e prova del collegamento agente.

**Template:** il raccordo fra progetti attua la regola di riprendi/CONSEGNE.md in lavorazione alla fonte. La risoluzione del registro operativo conserva i byte della cronologia e tiene l'esempio numerato nel modello. L-035 è recepita nel README canonico di operations-log e L-036 in craft-apps. La prova in indice isolato applica la regola già presente in verifica-link sulla classificazione di tutti i nuovi file, incluse le origini tecniche dei marketplace Codex. Pubblicazione affidata alla sessione proprietaria.

File toccati: guida all'arrivo, registri operativi, contesto, memoria, Timeline e consegna verso il progetto di rete. La prova dalla LAN e le verifiche fisiche restano da svolgere sul posto.

Ripresa della chiusura MS-429: l'archivio finale contiene 103.399.415 byte e 17.390 record JSONL. La chiusura dei modelli si è fermata senza commit perché il rapporto classificava il registro operativo come ADATTATO e aveva selezionato la sola firma. La prova iniziale usava un indice comune per tutti i file. Il banco separato riproduce il rifiuto e verifica 47 file di allineamento e 9 di progetto dopo aver reintegrato la risoluzione già firmata. L-037 porta il rimedio alla fonte: la passata mantiene insieme il file e la firma fino al commit. L'operatore riprende dalla copia finale già verificata.

## 2026-12-23 - Consegna del Full Veeam, MS-428

MS-427 riscontrata in 3f0ff95. Il lotto PA-044 rivede la consegna della coppia Veeam. Data e orario del punto governano il nome per i due trasporti. Le vecchie cartelle si riprendono con la stessa provenienza e la coppia già pubblicata viene riletta per dimensioni e SHA-256. Le controprove della revisione coprono copia completa accanto a un parziale, provenienza inaccessibile o invalida e percorso con orario vuoto o occupato da un altro Full. Ventidue prove passate su Windows e diciannove del percorso Veeam in Linux isolato, su file fittizi. Ricevute in _notes/revisione-veeam-20261223.

**Didattica:** approfondimento 28, identità della copia e precedenza delle consegne. Guida operativa e Timeline aggiornate.

**Template:** L-034 riguarda l'identità che il punto sorgente conserva cambiando canale di consegna, con prove dei parziali e della rilettura. Ricevuta nel riferimento prove-che-misurano/FONTI-E-ARTEFATTI.md con parità istruzioni. Pubblicazione assegnata alla sessione proprietaria.

File toccati: consegna Full e prove, didattica 28, guide, contesto e memoria, registri operativi, PA-044, Timeline e roadmap. Il prossimo lotto riguarda la prova di recupero e la registrazione. Il collaudo sul deposito reale segue dopo la preparazione del server e della LAN.

## 2026-12-22 - Seconda revisione retroattiva, backup della postazione, MS-427

MS-426 chiusa e riscontrata in b2dde8f. Secondo lotto PA-044 su backup_ricerca.py, prove e due piani versionati. Il parametro piano era accettato e ignorato in verifica e ripristino. Le due operazioni ora lo confrontano con il piano dello ZIP prima del recupero. Il recupero autonomo senza parametro conserva il comportamento precedente. La guardia sulle destinazioni copre anche la scrittura dell'inventario.

Tre fallimenti prima delle correzioni. La revisione Codex ha fatto emergere le estensioni escluse, gli errori di risoluzione, il confronto di due forme dello stesso percorso Windows e l'import come modulo. Ventidue prove finali, compresi piani equivalenti, destinazioni Windows e file ausiliari SQLite. Mutazioni isolate con due fallimenti quando il piano torna ignorato e uno quando si ripristina la scrittura dell'inventario che entrerebbe nel backup. Banco sui piani versionati con sorgenti fittizie: otto file per i privati e dodici per la ricerca, due SQLite riaperti, tutte le impronte coincidenti. I piani incrociati si fermano prima di creare la destinazione. Ricevute e produttori in _notes/revisione-backup-20261222.

**Didattica:** nota MS-427 nella voce 21, refactor-21-perimetro-backup-e-recupero.md. Guide dei privati e della ricerca aggiornate.

**Template:** L-033 completa il caso di L-029 con la prova di due archivi validi e un piano atteso diverso. Ricevuta nella fonte canonica di prove-che-misurano/FONTI-E-ARTEFATTI.md. Stage, HEAD e lavoro circostante preservati. La pubblicazione resta assegnata all'altra sessione. La guardia delle destinazioni è già prevista dal riferimento sulle prove.

File toccati: motore e prove di backup, guide, registri di progetto, didattica 21, PA-044, timeline, roadmap e registro consegne. Il deposito distinto resta PA-042.

## 2026-12-22 - Prima revisione retroattiva, controllo LAN Studio, MS-426

MS-425 chiusa in 7bb7034 con ventuno file e impronte riscontrate, remoto coincidente. Presa in carico la consegna di revisione retroattiva. PA-044 ordina le aree residue per rischio. Primo lotto sui due moduli della prima LAN. Il comando indirizzi con filtro IPv4 ometteva address e link_type nel JSON reale; la fixture precedente includeva i campi e il test restava verde.

Su iproute2 6.1.0, stessa interfaccia del container per entrambe le versioni: codice 1 per MAC non utilizzabile prima, codice 0 con valori coincidenti col kernel dopo. La correzione legge la lista senza filtro di famiglia e sceglie IPv4 nel parser. Il comando di lettura delle route conserva il filtro IPv4. Cinque prove rosse con il contratto corretto prima dell'intervento. Otto prove verdi dopo, incluso il caso solo IPv6. Ricevute in _notes/revisione-lan-20261222.

Revisione nativa Codex circoscritta a CLI e test, conclusa con esito zero e senza regressioni concrete segnalate. Il revisore ha verificato anche le due controprove sul codice di HEAD. I quattro identificativi di plugin dichiarati dal template risultano assenti sulla CLI dell'account. Superpowers è disponibile in sessione dal catalogo OpenAI.

**Didattica:** nota MS-426 nella voce 27, refactor-27-scheda-lan-dalla-console.md. Concretezza del contratto con il comando esterno.

**Template:** già attuato in prove-che-misurano, sezione «Uno stub sul confine che si vuole provare rende le prove cieche proprio lì». Il banco attraversa il confine reale per la lettura normale. Pubblicazione del template assegnata alla sessione che la gestisce; nessuna modifica al modello in questo lotto.

File toccati: CLI e test LAN, runbook e didattica, registri di progetto, pendenze e roadmap, timeline e registro consegne.

## 2026-12-22 - Controllo dell'interfaccia dalla console Studio, MS-425

Chiusura MS-424 riscontrata in 484dd2e. Preparato tools/osserva_lan_studio.py per la console di PA-022. I comandi ip di sola lettura restituiscono indirizzo, MAC e gateway per l'interfaccia dichiarata. Il risultato distingue dati coerenti, incompleti e non leggibili. La prenotazione DHCP, l'impronta SSH e la connessione dal client di casa restano passaggi distinti. Ricerca nel catalogo e nei filoni senza un pacchetto applicabile a questo controllo.

Sette prove rosse prima del modulo e verdi dopo. Due controprove su copie causano due fallimenti quando il filtro dell'interfaccia viene tolto e un fallimento quando si ignora il collegamento. Il banco Linux isolato con dati sintetici riscontra i codici 0, 1 e 2. Il mock iniziale delle mutazioni dava un KeyError quando mancava il campo del rifiuto. Usare get per confrontare l'esito ha reso esplicito il comportamento che manca. Produttore e ricevute in _notes/lan-studio-20261222.

**Didattica:** voce 27 del master e refactor-27-scheda-lan-dalla-console.md sulla corrispondenza tra dichiarazioni della stessa interfaccia.

**Template:** applicati il riscontro dal detentore del dato e il confine delle prove di integrazione già in prove-che-misurano. Il caso resta un'applicazione specifica di PA-022. Al runbook si aggiunge il recupero privato MS-419 già verificato, con deposito esterno ancora in PA-042.

File toccati: CLI e test della prima LAN, elenco dei controlli, runbook, memoria, didattica, deployment, roadmap, pendenze, registro e timeline.

## 2026-12-22 - Recupero delle due campagne A24, MS-424

Chiusura MS-423 riscontrata in e1e31b8. Esteso il banco A24 a due campagne con cinque direzioni ciascuna. Le CLI eseguono somma vicina, raccordo e collaudo; dopo lo spostamento della cartella originale, il banco ripete il collaudo e ricostruisce le curve dirette dagli allegati ripristinati dallo ZIP. Entrambi i dataset e le dieci curve coincidono byte per byte, con risposte distinte per esemplare. La suite A24 passa 15 prove.

Su copie della fixture, la sostituzione del dataset destro con quello sinistro è rilevata dal confronto delle curve. L'omissione della curva originale del condotto destro fa fallire la ripresa del relativo bundle. Il ricalcolo finale A24 passa in entrambi i casi. La guida 70c indica il perimetro degli allegati. L'approfondimento 26 spiega perché ripetere le derivazioni a monte. La qualifica del prototipo resta in PA-014.

**Didattica:** voce 26 del master e approfondimento refactor-26-recupero-delle-campagne-a24.md. La guida 70c riporta gli allegati e la procedura di recupero.

**Template:** applicati L-029 e il controllo della consegna fra componenti già previsto da prove-che-misurano. La fixture usa TEMP/TMP espliciti nello scratchpad durante la qualifica, come già documentato nella norma sul runner Windows. Ricevute e produttore in _notes/banco-coppia-20261222.

File toccati: test A24, guida 70c, approfondimento e indice didattico, memoria e schede, roadmap, pendenze, registro e timeline.

## 2026-12-22 - Verifica e ricalcolo autonomi del bundle vicino, MS-423

Il proprietario chiede di proseguire dopo la chiusura MS-422 riscontrata in 0e6b126. Estesi tools/campo_vicino.py e test esistenti: lettore autonomo, identità esplicita del manifesto archiviato, ricalcolo senza originali e compatibilità di sola verifica per i bundle precedenti. Il verificatore non calcola e non crea temporanei; il ricalcolo riproduce esattamente i file, con codice e NumPy corrispondenti. Nessuna modifica alla consegna controllata.

Undici prove nuove inizialmente rosse, poi tre casi ulteriori: 41 prove finali, mantenute le 27 precedenti una sola volta. Il caso con ingresso e impronte aggiornati conserva una somma vecchia: integrità riuscita, derivazione respinta. Il banco CLI rimuove soltanto gli originali fittizi; inventario e impronte del bundle restano identici. Le mutazioni isolate ricalcolo omesso e impronta ignorata causano rispettivamente due e un fallimento attesi. Prima e dopo viene confrontata l'impronta del codice reale.

**Didattica:** approfondimento 25, master e guida 70c spiegano contratto, controprova indipendente, versioni e limiti. **Template:** applicate L-002 e L-012 e la verifica di non vacuità già prescritta da prove-che-misurano; nessuna nuova capacità generica o modifica alla fonte assegnata all'altra sessione. L'allineamento nel frattempo consegnato resta fuori dal perimetro del lotto. Ricevute e produttori in _notes/ripresa-campo-20261222. File toccati: due moduli, piano e guida, memoria e contesto, didattica, pendenze e roadmap, registro operazioni e indici derivati. Nessun tutor, misura fisica, subagent, commit, push o deploy.

## 2026-12-22 - Riscontro della qualifica MS-422

Il lavoro è iniziato il 21 dicembre; il 22 dicembre alle 08:07 UTC sono riscontrati HEAD 5fe07a2, i soli file della milestone e nessun messaggio nella cassetta. Il primo preflight aveva rilevato i due script non censiti in STACK; l'invariante è ora superato. Ventisette prove e banco sintetico rimangono riferiti ai propri log; la qualifica completa prosegue oggi. Il perimetro è di ventisei file. Pubblicazione del template ancora assegnata alla sessione claude-account3 di my-cv, senza interventi di questa sessione sulla fonte.

**Didattica:** approfondimento 24 già scritto. **Template:** applicazione di L-002 e L-031 già trasferite; nessuna nuova pubblicazione richiesta qui. L'ultima ricevuta privata deve confermare esito e data effettivi dei controlli, senza sostituire le osservazioni del giorno precedente.

## 2026-12-21 - Curva vicina equivalente e raccordo, MS-422

Il primo preflight completo si ferma sul solo invariante dell'inventario: campo_vicino.py e test_campo_vicino.py non erano ancora citati in STACK.md. Aggiunta la sezione dei due moduli, senza modificare il controllo o rinfrescare in blocco gli ancoraggi storici. Il log iniziale è conservato; perimetro e qualifica finale seguono questo aggiornamento.

Base 5fe07a2, chiusura MS-421 riscontrata e template affidato alla sessione claude-account3 di my-cv. Individuato il passaggio manuale fra curve di woofer/condotto e ingresso vicino del raccordo. Implementato un modulo del progetto riusando Curve, parser, confini dei percorsi e manifesto del bundle esistenti. Formula e ipotesi sono quelle lette in MS-420; nessuna nuova lettura attribuita alle fonti.

Prove: nove casi del nucleo e quattordici del manifesto inizialmente rossi; ventisette casi finali verdi, inclusi coerenza, demo e metadati dei link simbolici. Due mutazioni su copie causano cinque e due fallimenti, mantenendo integro l'originale. CLI concatenata al raccordo esistente su dati sintetici, con verifica dei due bundle e scarti di 0 dB e 0 gradi sui due campioni comuni. Le ricevute sono in _notes/campo-vicino-20261221.

**Didattica:** approfondimento 24, dai fasori al dato esportabile. **Template:** applicate L-002 e L-031 già trasferite; nessuna nuova norma generica introdotta. La fonte canonica assegnata all'altra sessione non è stata modificata. File scritti: modulo e prove, demo sintetico, guida e scheda A24, piano, dossier e pendenze, roadmap, memoria, didattica e indici derivati. Nessun tutor, hardware o runtime audio in esercizio modificato; zero subagent e nessun commit, push o deploy dell'agente.

## 2026-12-21 - Pulizia ReadOnly e prova per entrambi i client, MS-421

Base 3db5797, chiusura precedente verificata con albero pulito e lettura diretta del remoto. Riprodotti due fallimenti su file e albero ReadOnly; diciannove prove verdi dopo la correzione. Un hard link reale smentisce il primo tentativo: aggiunta la condizione di collegamento unico. La CLI elimina tre oggetti Git realmente ReadOnly e conserva il file sentinella fuori target. La prova Codex precedente ignorava il guasto del pulitore; la nuova verifica condivisa lo rileva per entrambi i client. Misure su Windows con Python 3.13.14; nessuna attestazione di esecuzione su altri sistemi.

**Template:** L-032 trasferita con codice, prove, norma e ricevuta scratchpad. Preservati stage, HEAD e 55 altri file locali; handoff proprio in _notes/lezioni-diy-20261221-pulizia. Pubblicazione manuale separata.

**Didattica:** approfondimento 23, file, attributi e oggetti condivisi nella pulizia. File scritti: strumenti condivisi e norma, controllo ordinario, memoria, capitolo didattico, roadmap e indici derivati, registro operativo e timeline. Nessun tutor, hardware o runtime audio modificato; zero subagent e nessun commit, push o deploy dell'agente.

## 2026-12-21 - Lotto fonti del campo vicino, MS-420

Il primo preflight completo si ferma sul solo fix-dashes: diciassette trattini en in cinque Markdown. La prima correzione dei quattro documenti sulle fonti lascia un intervallo nella scheda A24; il controllo globale lo rileva. Normalizzati tutti con lo strumento canonico, senza alterare formule o riferimenti; il produttore privato conserva la stessa normalizzazione. Log precedenti preservati. La qualifica finale segue questa correzione e tutti i file privati di consegna, come richiesto da L-027.

Base c596851, chiusura MS-419 verificata. Tre PDF registrati, letture mirate con impronte e pagine; nuovo facsimile Keele distinto da J e preprint. Derivazione del peso per raggio, cancellazione e due forme alterate nel dossier; scheda A24 precisata. AN 39 datata dall'aggiornamento interno 2022-12-19. PA-027 mantiene altre letture e vault su J assente; tutor e prove fisiche sospesi.

**Didattica:** approfondimento 22, operatori e fase nelle formule estratte.

**Template:** L-031 recepita alla fonte; stage, HEAD e 46 altri file locali preservati. Pubblicazione manuale separata. Il controllo della ricevuta ha fermato la prima esecuzione per un nome di progetto passato come percorso: rimosso soltanto quel record creato dal lotto e riusato il nome canonico. Corretto prima della consegna anche il rapporto dei raggi nell'esempio, ora 2:1. Nessuna risoluzione o modifica estranea sovrascritta.

File scritti: dossier, proposte e registri delle fonti, tre schede, scheda di acquisizione, biblioteca e pendenze, roadmap, memoria e didattica, timeline e indici derivati. Calcoli ripetibili e ricevute in _notes/pa027-nearfield-20261218. Zero subagent; Git mutante e rilascio manuali.

## 2026-12-16 - Sviluppo fino alla consegna sulla rete di casa, MS-413, avvio del piano

**Didattica:** voce 17 e refactor-17-lavoro-chiusura-e-residuo.md; risultato, chiusura e residuo hanno riscontri distinti.

**Template:** le eventuali lezioni nuove seguono ADR-069; la storia del lavoro concluso resta nel registro operativo, nella timeline e nel livello tecnico-didattico. Il proprietario approva il riordino, poi il gate pertinente e le fonti di mixing. Sospende espressamente il tutor e chiede una consegna che renda verificabile che cosa fare fino alla prima connessione di Studio sulla rete di casa. Nessuna prova fisica riaperta.

Riprodotto il rilievo di lint-memoria: ultima intestazione del 14 dicembre, commit 776bbb8 del 15, mentre i riscontri conclusivi erano scritti nel corpo. Il nuovo riscontro datato registra la chiusura osservata e conserva integralmente MS-410/411. Il controllo non viene indebolito. Piano approvato in docs/superpowers/plans/2026-12-16-consegna-prima-della-rete-di-casa.md.

File toccati: .claude/memory/progress.md, .claude/memory/decisions.md, docs/OPERATIONS-LOG.md, piano di consegna; gli ulteriori aggiornamenti vengono registrati nel medesimo giro.

## 2026-12-15 - Chiusure del proprietario verificate, MS-412

**Didattica:** voce 17 e refactor-17-lavoro-chiusura-e-residuo.md; risultato, chiusura e residuo hanno riscontri distinti.

**Template:** le ventidue lezioni L-001 a L-022 sono ricevute e versionate dal commit 294e844. Il proprietario chiude il progetto a 776bbb8, con esattamente i trentasei file preparati e albero pulito. La successiva correzione del template è chiusa in adce611 con tre file collaudati; distanza dal riferimento locale origin/main zero/zero. Le impronte dei contenuti coincidono con quelle verificate. La variazione preesistente estranea alla correzione resta fuori dal perimetro.

La chiusura del template risolve E731 in un autotest e il censimento di un repository fittizio come fonte. Il generatore passa trentotto prove, la deriva otto e il preflight completo restituisce Controlli verdi. Sono conservati anche il primo riscontro di permessi delle fixture e il preflight fermato dall’accento nel commento, corretto prima della ripetizione. Non è stata effettuata alcuna distribuzione agli altri progetti dall’agente.

File toccati: .claude/templates/analisi-codice/README.md, .claude/templates/analisi-codice/tools/documento-genera.py e .claude/templates/analisi-codice/tools/ricerca.py nel template; ricevute e riprese private nei rispettivi repository. Questo riscontro pubblico del 16 dicembre indicizza le chiusure osservate il 15, senza riscrivere le voci originarie.

## 2026-11-25 - Commit del proprietario e sviluppo dei modelli, in corso

**Template:** nessuna; applicazione dei modelli di progetto, non capacità generiche da estrarre.

Il proprietario ha eseguito add dei tre file previsti, commit 7c7c864 e push su main. Il suo output conserva tre avvisi anti-slop non bloccanti e nessuna corrispondenza del controllo identità; git locale conferma il commit e soltanto i due GRC preesistenti prima dello sviluppo. Il completamento prosegue inline nel medesimo albero su sua richiesta, senza nuove domande di avvio, commit o installazioni.

Piano docs/piani/2026-11-25-reflex-direttivita-cad.md scritto. Riutilizzati dati e librerie locali; SciPy assente, nessuna installazione. CADCraft 0.20.1 e PdfCraft 0.22.0 rilevati. Tre datasheet ufficiali SB scaricati nel livello privato, impronte registrate nei dati geometrici e disegni ispezionati; diametri del cestello distinti dai cerchi di fissaggio. Fonti teoriche aperte: abstract/metadati Small presso AES e pagina didattica del pistone di Russell; non si dichiara letto l'intero articolo Small, il cui PDF reperito non esponeva testo. Un recupero del PDF Thiele è scaduto, quindi non è promosso a lettura compiuta.

Dodici prove acustiche e sette geometriche verdi dopo rossi osservati. L'allineamento B4 è confrontato con valori analitici indipendenti; minimo del cono, segno della somma e nullo del pistone sono esercitati. Mutazione del segno del condotto rilevata dalla prova di fase, poi sorgente ripristinato con hash verificato. La geometria include gioco nominale, incassi e rinforzo; rifiuta uscite dal frontale e collisioni. Aggiunto il conto della sola porzione del condotto che occupa la cavità, escludendo il tratto nel pannello. Nessuna qualifica fisica dedotta.

Restano da produrre rapporto dei confronti, tavole CAD, assieme nativo e consegna documentale. File toccati: piano, data/driver-geometria.json, config/cabinet/progetto-candidato.json, tools/acustica_cabinet.py e test, tools/progetto_cabinet.py e test, questo work-log, snapshot/current-work e ripresa privata. Zero subagent, nessun add/commit/push/deploy automatico.

## 2026-11-25 - Versionamento manuale richiesto prima del completamento

**Template:** nessuna; applicazione della consegna manuale per un commit limitato ai file propri.

Il proprietario chiede i comandi completi di cd per versionare la ripresa, poi di completare tutto lo sviluppo necessario. Perimetro del commit: i tre file memory/index, memory/progress e context/current-work; le due modifiche GRC preesistenti restano escluse. Identità Git locale, remoto e unico URL di push verificati; valori personali soltanto nella configurazione locale, nessuna impostazione cambiata. Stage vuoto al controllo. Tredici verifiche prescritte eseguite con codice 0; restano l'avviso idiomatico sui comandi shell, le firme delle quattro schede e la domanda NAS storica. Il rapporto di sicurezza resta assente e non è qualificato dal codice 0 dei controlli documentali.

Ricognizione dei residui dai piani e dalla roadmap: il piano del controllo del 23 novembre ha tutte le caselle concluse. Il lavoro successivo riguarda confronto reflex e direttività, CAD parametrico con distinta e analisi di livelli/protezioni, nel perimetro teorico già autorizzato. Non si dichiara riaperto il controllo sviluppato e non si riattivano acquisti, tagli o qualifiche fisiche sospese. Il gate dei pacchetti rimane senza risposta, senza installazioni o adozioni dedotte; il suo censimento non sostituisce la richiesta di sviluppo.

Si consegnano comandi PowerShell con cd, tre add espliciti, commit e push su main. Nessuna operazione Git di scrittura eseguita dall'agente. Nessun nuovo codice di prodotto scritto prima del passaggio manuale richiesto; non cambiare i file dopo la consegna dei comandi. File toccati: memory/index.md, memory/progress.md e context/current-work.md; ripresa, messaggio e rapporto di verifica nel livello privato. Zero subagent.

## 2026-11-25 - Ripresa verificata e avvio del gate dovuto

**Template:** nessuna; applicazione delle procedure riprendi, sync-context, roadmap e gate-pacchetti, senza nuove regole.

Verifica-ripresa uscita 1: dopo l'impronta del 24 novembre su 3edf3de sono comparsi gli allineamenti 622ac8e e 1e6e44b, non ancora descritti nel work-log. Git show --stat e confronto dei percorsi tools/config/docs confermano sole modifiche al sistema di progetto e alle istruzioni; nessun nuovo sviluppo DSP. Un solo albero, main a 1e6e44b. Le due modifiche GRC preesistenti correggono separatori di tabella e sono già consegnate a chiudi-allineamento; non vengono scartate o incluse nel lavoro corrente. La ripresa privata continuava a descrivere commit non eseguiti, benché MS-318 ne registrasse l'esito: aggiornata la testa, conservati corpo precedente, ricevuta privata e impronta originale.

Wrapper Codex allineati; fonti a monte 0 da guardare su 0 sorvegliate. Verifica-schede: quattro schede con ancore arretrate, zero difetti; nessun bump collettivo o rilettura integrale del codice dichiarata. Test-Allineamento esce 0 ma segnala le quattro firme e la domanda storica sul NAS; non viene presentato come controllo senza avvisi. Stato-vulnerabilita esce 1 per rapporto assente, quindi sicurezza non verificata; nessun accesso SSH, scansione host o aggiornamento avviato. Cassetta propria vuota, nessun altro partecipante vivo al controllo. Nessun messaggio inviato.

Roadmap rigenerata il 25 novembre: 26 voci aperte, zero chiuse dalla misura; le verifiche locali dichiarate escono 0, i link restano non verificati. Il vecchio check-pending-actions stampa ancora istruzioni storiche: per il residuo prevalgono il riepilogo corrente e la sospensione fisica di PENDING-ACTIONS. Controllo DSP e pannello risultano completati dalle prove del 23 novembre, senza nuova verifica in esercizio; rimane l'abilitazione manuale dell'avvio al login.

Riepilogo pacchetti: riferimento template 99b13ff del 24 novembre; nessuna adozione nel registro, undici presenze non registrate e 107 voci mai viste dal gate. Gate avviato soltanto per il riconoscimento dei settori e la registrazione delle presenze; nessuna installazione o scelta dedotta. ADR-031 mantiene il rifiuto degli strumenti di ricerca a consumo e non viene superata dall'assenza del registro. Il passo successivo dipende dalla conferma dei settori del proprietario. Nessun lavoro operativo nuovo avviato dopo la ripresa; zero subagent.

File toccati: memory/index.md, memory/progress.md, context/current-work.md; rapporto, ripresa con copia precedente e COMMIT-MSG nel livello privato. Chiusura ancora da verificare dopo le ultime scritture; nessuna proposta immediata di chiudi con la consegna GRC riservata a monte. Nessun add, commit, push o deploy eseguito.

## 2026-11-24 - Conflitto su docs/latex/README.md risolto, commit preparato, MS-318

**Template:** nessuna; la collisione fra `docs/latex/` del progetto e la guida del pacchetto `latex` è il comportamento previsto dalla regola 5 dello strumento.

Controlli di chiusura verdi; primo commit del lavoro in corso preparato in stage con 167 file e messaggio in `_notes/COMMIT-MSG.txt`, esclusi i due SKILL.md GRC riservati a `chiudi-allineamento`. Il `git commit` è stato negato all'agente e resta all'utente. README di `docs/latex/` ricostruito dalla testa del template più le righe del progetto, risoluzione registrata con `--risolto`, prova a vuoto `CONFLITTO=0` con uscita 0. MS-317 risulta senza voce nel registro.

Poi il proprietario ha eseguito i due commit (`3ce3c93`, `a4dafd5`), il push e la registrazione dell'impronta; verificati albero, remoto allineato e prova a vuoto `CONFLITTO=0`.

File toccati: docs/latex/README.md, .claude/allineamento-risolti.json, docs/OPERATIONS-LOG.md, .claude/memory/progress.md, .claude/memory/index.md, _notes/COMMIT-SCOPE.json, _notes/COMMIT-MSG.txt.

## 2026-11-23 - Pannello installato dal proprietario e verificato, MS-317

**Template:** nessuna; applicazione del contratto di deploy manuale e verifica in esercizio.

Il proprietario ha trasferito il kit, verificato 24 file e websockets 15.0.1 e installato/avviato l'unità utente. Verifica SSH successiva solo in lettura alle 13:24:39 UTC: 24 hash corretti e manifesto coincidente con il kit trasferito, unità identica, active/running da 103,4 s, zero riavvii e codice processo 0. Pagina, API e due font HTTP 200. Motore principale Inactive, mute true, -60 dB, nessun profilo preparato. Schermata volontaria letta e coerente, non copiata nel progetto. Avvio automatico al login ancora disabled: solo enable/is-enabled manuali rimangono per questa installazione, senza rifare estrazione, copia, backup o reboot.

Warning della verifica unità identificato in StandardError sotto [Install] di spice-vdagent distribuito, non nel servizio del pannello: nessun intervento di sistema eseguito. Rapporto pubblico anonimizzato nel vault con manifesto effettivo, senza nomi/IP o log personali. Manuale61 e README ora descrivono l'installazione reale; l'aggiornamento di soli due documenti nel kit locale non richiede nuovo deploy. Runtime remoto già verificato resta invariato; PDF recap, catalogo, fonti e kit riallineati come derivati documentali.

File toccati: risultati-installazione-controllo.json, STATO, manuale61, README kit, PENDING/roadmap, deployment e snapshot/current-work, OPS, catalogo/fonti e relativi derivati, ripresa/COMMIT-MSG. Le verifiche fisiche restano sospese, nessun subagent avviato, nessun commit/push/deploy automatico.

## 2026-11-23 - Guardare anche le destinazioni dei driver, MS-316

**Template:** L-003 già presente, estensione concreta del contratto di guardia.

Una prova aggiunta in revisione ha riprodotto il bypass da un altro player alle porte fisiche riservate, fuori dai nodi DSP. Prima rossa, poi verde con la guardia estesa alle destinazioni; cuffie separate ammesse e nessun unlink. Nove test PipeWire, 46 metodi complessivi del controllo. Prova reale aggiornata ore 11:44 UTC, passo 6 dB entro 0,0451 dB e mute/SIGTERM verificati, principale invariato. Rapporto/source hash e kit aggiornati, pagina 6 della relazione re-ispezionata e PNG eliminato. I verdi MS-315 restano riferiti al codice di allora: controllo completo ripetuto per questo nuovo caso.

File toccati: ascolto_pipewire.py e test, manuale61, didattica8, piano, conteggi correnti di PENDING/roadmap/snapshot, rapporto motore, kit, PDF/manifesto, OPS e ripresa. Nessun dato hardware nuovo o dipendenza installata, zero subagent. Attivazione e versionamento manuali, fisica ancora sospesa.

Esito conclusivo MS-316: gate completo codice 0, 28 controlli locali verdi; hash delle sorgenti audio riletti coerenti, temporanei assenti e stato/ripresa allineati. Nessuna modifica successiva al runtime.

## 2026-11-23 - Consegna del controllo e verifica completa, MS-313/315

**Template:** L-003/004/005/006 riapplicate, nessuna nuova lezione o ricezione a monte.

Sviluppo richiesto concluso nel perimetro software: 45 metodi di test, banco reale Ubuntu 44,1/48 kHz con quattro PCM e browser desktop/mobile. Una corsa ha rilevato 6,1137 dB sul passo richiesto di 6: finestre spostate dal produttore FIFO ai frame effettivamente scritti, senza cambiare la tolleranza. Prova conclusiva con errore massimo 0,0381 dB, mute e SIGTERM verificati; nessun hardware qualificato implicitamente. API, ALSA/clock, grafo PC, pannello e sorveglianza completati; kit per avvio manuale. Nessuna dipendenza aggiunta, modifica del servizio principale o nuova prova fisica richiesta.

Report tematici e simulazioni collegati da STATO-PROGETTO, manuale61 e relazione63 aggiornati, ADR-057 e deep dive8. Pedigree 203 fonti/36 curate, ID storico pw-dump preservato dopo intervento della guardia; catalogo168. PDF7/6/9 pagine con input, copia e QA verificati; cinque PNG di pagine e due UI rimossi. Kit estratto: 24 file verificati, mutazione rifiutata, temporaneo eliminato. Completo chiudi in sola verifica: codice 0 e 28 controlli locali verdi. Ultimo allineamento della guida avvio aggiunge stop su errore/versione e spiega il percorso qualificato PC/Pi; kit rigenerato e controllo conclusivo dopo le scritture di memoria.

File toccati: codice e suite del controllo, config/controllo-ascolto e unità, consegna_controllo.py e consegna_documenti.py, catalogo_documentazione.py, figura basso, piano, STATO, manuale61/relazione63/LaTeX/PDF, artefatti/tracciabilità/fonti, PENDING/roadmap, CLAUDE/STACK/deployment, ADR/master/deep dive8, OPS e snapshot/ripresa. Memoria precedente archiviata, ricevuta privata MS-307 preservata. Nessun subagent avviato, nessun add/commit/push/deploy; chiusura e attivazione manuali, hardware sospeso.

## 2026-11-23 - Controllo DSP operativo su banco, MS-308/312

**Template:** L-003/004/005/006 pertinenti, nessuna ricezione a monte dichiarata.

Completati software WebSocket, normalizzazione e caricamento asincrono, policy/observer ALSA, percorso PC PipeWire con grafo e card verificati, pannello HTTP e sorveglianza. Prove negative scritte prima delle correzioni; dodici core, undici ALSA, otto PipeWire e tredici sessione/HTTP verdi. Motore Ubuntu reale verificato a 44,1/48 kHz, quattro canali, volume/mute/profilo/guasto e SIGTERM; servizio principale invariato. Browser desktop/mobile ispezionato e PNG rimossi. Nuova CLI candidato PC successiva al rapporto richiede una corsa finale. Figura basso vettoriale generata e controllata contro il report canonico, QA temporaneo eliminato.

File toccati: tools/controllo_ascolto.py, ascolto_alsa.py, ascolto_pipewire.py, pannello_ascolto.py e suite/collaudi; config/controllo-ascolto e unita' utente, tools/consegna_controllo.py, tools/visualizza_simulazioni.py, figura basso, piano, rapporto DSP, OPS, snapshot/current-work e ripresa. Kit e documentazione ancora da consolidare; gate completo non ancora ripetuto. Hardware e deploy persistente non eseguiti, nessun subagent avviato.

## 2026-11-23 - Consegna di contesto al progetto corretto, MS-307

**Template:** nessuna; ordinario coordinamento autorizzato dal proprietario.

Segnalazione ricevuta per errore nel progetto audio e destinata esplicitamente al progetto personale di home lab. Nessuna voce aggiunta all'inventario audio. Non essendoci un partecipante destinatario registrato, inserita la consegna nel suo file privato di ripresa, dopo lettura delle istruzioni e del punto corrente; precedente corpo preservato integralmente e verifica SHA-256. Nessun file versionato o commit del destinatario modificato. Le immagini non sono state ispezionate, nessuna caratteristica o compatibilità dedotta. Ricevuta e riferimento del destinatario restano nel livello privato.

File toccati: docs/OPERATIONS-LOG.md, .claude/memory/index.md, .claude/context/current-work.md, questo registro e _notes/RESUME-PROMPT.md; nel destinatario soltanto la ripresa privata richiesta. Progetto tecnico audio e PDF invariati, manifesti documenti e basso riletti coerenti. Recap del setup, sviluppo, pulizia e residui preparato dal medesimo stato; verifiche fisiche sospese. Controlli mirati documentali dopo la scrittura, nessuna nuova corsa del motore o prova hardware necessaria. Messaggio di commit del blocco tecnico già pronto, commit/push restano manuali.

## 2026-11-23 - Consolidamento finale e controllo delle prove, MS-304/305

**Template:** L-004 e L-006 già registrate, nessuna nuova lezione o ricezione a monte dichiarata.

Riletti branch/HEAD invariati e cassetta propria vuota. Consegna di tre PDF coerente con sorgenti e grafici effettivi; nessun nuovo dato hardware o prezzo aggiornato. Pulizia finale: 335 derivati rimossi, 1011 prove nel medesimo ZIP interamente verificato, cinque ricollocazioni private e circa 433 MiB recuperati. Sette file rimangono nella radice degli appunti. Rimossi anche sei vecchi rapporti QA e relative cartelle di build; originali, biblioteca, cache di studio e kit CAD preservati. Due invocazioni della pulizia senza lavoro lasciano invariato l'hash della ricevuta.

Primo chiudi generale: diciannove controlli locali verdi e uscita 1 sul solo fix-dashes, un trattino en nella roadmap introdotto nel consolidamento. Corretto con strumento esistente senza modificare esclusioni. Rapporto fallito conservato nel ZIP; il rapporto attivo viene riscritto dalla ripetizione completa dopo queste ultime scritture. Esito effettivo da leggere, nessun commit/push o impronta di ripresa anticipati. Verifiche fisiche ancora sospese, nessuna nuova richiesta all'utente.

File toccati: docs/OPERATIONS-LOG.md, docs/90-riferimenti/artefatti-e-prove.md e metodo-fonti-lezioni-riordino.md, docs/latex/pdf/manifest.json, docs/55 e 58 marcati storici, tools/Pulisci-Artefatti.ps1, snapshot/index/current-work/roadmap, questo registro, mappa fonti e ripresa privata. Controlli, archivio e ricevuta aggiornati; messaggio proposto già in COMMIT-MSG.txt. Template avanti di dieci commit alla lettura iniziale, due consegne da chiudere e rapporto vulnerabilità assente restano distinti dalla qualità di questo blocco.

Chiusura osservata MS-306: ripetizione completa conclusa con RETURN_CODE 0 e diciannove controlli locali verdi. Roadmap JSON riletta il 23 novembre: dodici controlli dichiarati verdi, 26 voci aperte, otto fisiche sospese, nessuna chiusura inventata. Ultima scrittura di stato e ripresa prima della verifica conclusiva; chiudi manuale pronto dopo revisione, impronta non anticipata. Nessuna nuova opera fisica, acquisto o installazione.

## 2026-11-20 - Sviluppo del basso, controllo comune e pulizia, MS-300/305

**Template:** L-004 estesa con QA effimero e verifica della sorgente anche a PDF integro; sette lezioni locali, nessuna ricezione a monte dichiarata.

Proseguito senza nuove richieste fisiche. HP35/LT, 486 scenari e dodici casi sul motore con negativo rilevato; cinque test indipendenti delle equazioni. Nucleo volume/mute/qualificazione con dieci regressioni; API reale, adapter e interfaccia restano aperti, modulo WebSocket non installato nel Python Windows. Due regressioni documenti rilevano sorgente cambiata e PDF alterato. Tutti e cinque i nuovi comandi sono in chiudi, diciannove in totale.

Tre PDF consegnati in docs/pdf, con manifesto di sorgenti e impronte; recap sei pagine, crossover sei, sistema otto. Ispezionate pagine correnti delle formule/tabella e del recap, PNG eliminate subito. 81 derivati iniziali rimossi per 239238929 byte, temporanei vuoti controllati e rimossi; sessioni storiche e vecchi script compressi con verifica completa prima della rimozione. Conteggi finali in MS-304/ricevuta, senza riscrivere vecchi microstep. Snapshot di 56/45 KB consolidati dopo copia integrale; vecchio indice ridotto a rimando, PENDING unico registro corrente. Nessun originale dei manuali, biblioteca o file esterno rimosso.

File toccati: tools/fattibilita_basso.py, controllo_ascolto.py, verifica_documenti.py, relative suite e Pulisci-Artefatti.ps1; aggiornati 61/63, stato, pendenze, metodi/artefatti, ADR-056, approfondimento 07, memoria/contesto, roadmap e pedigree/catalogo. Copia della ripresa precedente preservata prima della nuova. Nessun agente nuovo, installazione, SSH/J o operazione Git di scrittura. Due consegne template e rapporto sicurezza assente distinti dalla qualità. Controlli finali da leggere nel rapporto chiudi-autonomia-20261120.txt, eseguiti dopo l'ultimo consolidamento. Impronta non registrata prima dei commit manuali.

## 2026-11-20 - Verifiche fisiche sospese e recap completo richiesto

L'utente chiede di mettere in sospeso tutte le verifiche da svolgere fisicamente e di continuare, perché stato e disponibilità documentale non erano chiari dal precedente recap. Otto voci interamente fisiche passano al gruppo 4 già supportato dal motore roadmap, senza cambiare codice condiviso; sette passi misti sono riscritti per il lavoro autonomo. Regola di riapertura esplicita e nessuna richiesta ripetuta di foto, quote, targhette, ascolto o tecnico. Nessuna pendenza chiusa per effetto della sospensione. **Template:** nessuna.

Creato docs/STATO-PROGETTO.md come vista per il proprietario, collegata alle autorità canoniche: workstation, backup, monitor e CAD, due modalità PC/Pi, budget datato, combo posseduti, documenti e posizione dei file, limiti e roadmap autonoma. Esportazione WordCraft locale prevista con lo stile di account già adottato. Ripresa coerente, stesso HEAD e lavoro precedente conservato; consegna del template con due file da chiudere a monte distinta da questo contenuto. Rapporto sicurezza assente dichiarato, nessuna nuova attestazione o intervento remoto.

File toccati: docs/PENDING-ACTIONS.md, tools/roadmap-items.yml, nuovo recap, snapshot, current-work, roadmap e questo registro; script locale di sospensione. Nessun subagente avviato, nessun accesso SSH o intervento su dischi esterni, nessun add/commit/push. Indici, PDF e controlli finali ancora da completare nel giro.

Consolidamento MS-299: recap PDF WordCraft di cinque pagine, dieci titoli e dati chiave verificati nel testo, anteprime attuali ispezionate con rapporto SHA-256. La prima esportazione è stata bloccata sui temporanei dalla sandbox e la ripetizione autorizzata è riuscita. Unità ohm scritta per esteso dopo riscontro del rendering del simbolo. I form feed dell'estrattore sono conservati in JSON escaped, copia TXT leggibile senza controlli; check-eol tornato verde senza esclusioni. README corretto perché dichiarava ancora nessun cabinet disegnato: sono presenti tre esplorativi, manca l'esecutivo. Catalogo ora 163 file, indice 78/78 pagine docs, verifica di 733 collegamenti locali su 24 documenti senza assenti. La vista nativa della roadmap contiene otto voci nel gruppo sospeso e prosegue autonomamente su DSP, simulazioni, CAD e distinta. Controllo completo finale dopo il tracciamento e la ripresa privata; nessuna verifica fisica richiesta.

## 2026-11-20 - Riferimenti storici anonimizzati, storia Git distinta

MS-297: tre vecchi riferimenti a un percorso esterno individuati dal controllo mirato, anonimizzati nei documenti correnti e verificati ancora presenti nei tre contenuti HEAD. Nessun contenuto aziendale letto/importato e nessuna nuova copia delle vecchie revisioni salvata. PA-042 apre la valutazione manuale dell'eventuale bonifica di storia/remoto. Un patch rifiutato aveva già corretto il primo file: ritirata l'inferenza di atomicità; conteggi e copie controllati prima di continuare. Scrittura diretta bloccata dalla sandbox, ripetizione autorizzata riuscita senza cambiare permessi. **Template:** nessuna.

File toccati: ADR-035, vecchio riferimento nel registro e timeline, nuova voce MS-297, pending PA-042, roadmap, snapshot, current-work, questo work-log e ripresa privata. Motivazione tecnica e risultati storici preservati, anonimizzazione limitata agli identificatori. Rigenerazione e verifiche finali dopo questo tracciamento.

## 2026-11-20 - Fonti, archivio verificato e manuale EKO da 30 W

MS-292/294: registro degli usi con identità stabili e copertura esplicita, catalogo dei percorsi e CSV, mappa dei PDF/CAD/manuali/prove private. Conservati 340 file di quattordici cartelle in ZIP verificato membro per membro; poi rimossi gli espansi, risparmio lordo 199643239 byte. Le due relazioni correnti mantengono gli hash. Sette lezioni create con il tool esistente e settimo approfondimento didattico. Censimento meccanico delegato, decisioni e controlli in prima persona; nessun dato aziendale trasferito e nessuna scrittura fra repository.

L'utente aggiunge il manuale EKO e precisa il basso da 30 W. Copia originale verificata per SHA-256, undici pagine, OCR e immagini 1/10/11 lette. Il manuale associa il 30 W a XB30 e specifica 10″ 8 Ω; tabella ruotata letta dall'immagine perché l'OCR è inaffidabile. Riscontro fisico e diagnosi del suono distorto da fare; nessun ricambio scelto. Il tentativo OCR con lingua it è stato rifiutato dal programma, che supporta en; manuale inglese elaborato con en. Sorgente esterna preservata. **Template:** L-001, L-002, L-005, L-006, L-007.

File toccati: mappa e metadati fonti, due generatori e suite, controlli-progetto, catalogo/CSV, metodo e artefatti, sette lezioni e approfondimento, indici e tracciabilità, ADR-054, scheda/inventario EKO, pending/roadmap/STACK, memoria e prove private. Controlli mirati privacy e allineamento già riusciti; rigenerazione e chiudi completi finali ancora da eseguire dopo l'ultima scrittura.

Consolidamento finale: 196 riferimenti identificati, 28 schede curate e 338 usi; i 168 riferimenti storici automatici restano da riconciliare. Catalogo di 162 file, 77 pagine docs coperte, sette approfondimenti e sette lezioni. Dieci regressioni fonti verdi; 703 collegamenti locali su 23 documenti presenti. Corretti tre link di contesto che mantenevano erroneamente la base del documento di origine, dopo regressione rossa. Chiudi completo riuscito con quattordici verifiche locali, uscita 0 e Controlli verdi; dodici segnalazioni euristiche di stile rilette, distinte da difetti. Il controllo viene ripetuto dopo questo tracciamento e la ripresa privata, senza commit o impronta anticipata.

## 2026-11-20 - Fonti, metodo delle lezioni e pulizia conservativa avviati

**Template:** nessuna. Campo aggiunto retrospettivamente il 2026-11-20 all'adozione del registro; le eventuali lezioni del giro sono riconciliate nella voce di consolidamento corrente.

L'utente richiede pedigree univoco di tutte le fonti, spiegazione degli usi, confronto del metodo lezioni fra progetti autorizzati, elenco dei documenti con path e riordino senza perdere storia tecnica. Confine aziendale esplicito: nessun dato, esempio o contenuto operativo importato nel progetto, neppure ignorato. Letti soltanto nomi e istruzioni di metodo per tale ambiente, nessuna cache o copia. Per i progetti personali letti regola di integrazione e struttura della mappa fonti/registro lezioni; nessun manoscritto o contenuto personale acquisito. Nuovo censimento meccanico delegato su questo solo repository, nessuna cancellazione.

File toccati: piano fonti/lezioni/riordino, snapshot, current-work e questo registro. Controllo audio precedente concluso verde con le undici verifiche locali registrate; l'aggiunta non annulla sviluppo autonomo e LaTeX già completati. Registri/fonti del template individuati prima di costruire strumenti; non eseguito il rigeneratore storico che legge materiale esterno o privato.

## 2026-11-20 - Guardia del collaudo e controlli propri in chiudi, MS-291

**Template:** nessuna. Campo aggiunto retrospettivamente il 2026-11-20 all'adozione del registro; le eventuali lezioni del giro sono riconciliate nella voce di consolidamento corrente.

Revisione finale del runner: aggiunto rifiuto esplicito di backend/percorso/formati/canali/rate e filtri fuori perimetro prima del processo. Prova rossa con profilo hardware alterato e binario inesistente, poi verde per backend e percorso estraneo; regressione versionata nei quattro test studio, tutti riusciti dopo ripetizione autorizzata per i temporanei. Dodici elaborazioni ancora riuscite, rapporto finale-v5 con hash del runner. PDF63 rigenerato, preview attuali con hash, modello invariato v5. Registrati controlli locali e cinque suite in controlli-progetto.txt per rendere effettiva la chiusura completa del progetto.

File toccati: runner, test studio, controlli-progetto.txt, doc63 e TeX, rapporto profili nel vault, STACK, memoria e ripresa; prove e PDF privati. Nessun nuovo hardware, installazione o scrittura Git. Restano PA-041 e foto; controlli finali dopo l'ultima scrittura.

## 2026-11-20 - Consegna delle due modalità e controlli riparati, MS-283/290

**Template:** nessuna. Campo aggiunto retrospettivamente il 2026-11-20 all'adozione del registro; le eventuali lezioni del giro sono riconciliate nella voce di consolidamento corrente.

Due relazioni LaTeX compilate e verificate: 62 sei pagine, 63 sette. Nuove tredici anteprime correnti con hash e limiti del testo, prova principale su formule e tabella driver. Base di sviluppo ADR-053 documentata, costo sommato e limiti acustici espliciti; autonomia obbligatoria ADR-051. Modello e dodici profili verificati a due rate e tre selezioni, negativo di sorgente errata rilevato. Ultima versione v5/finale-v4 corregge titolo/descrizione ereditati senza cambiare i filtri; risultati copiati nel vault e confrontati byte per byte. Indice 72/72 pagine, sei approfondimenti; 191 collegamenti locali su 17 documenti presenti.

Controlli generali riparati: docstring corretta, quattro hook riconciliati dopo diff, due tabelle sane. Chiudi completo riuscito fuori sandbox con ultima riga Controlli verdi e uscita 0; test isolati e rapporti privati conservati, ripetizione finale dopo il tracciamento. Il precedente KO non dipendeva dagli avvisi delle stringhe Python, diagnosi ritirata nei microstep. Un solo subagente per conversione, nessun commit/push/installazione; i controlli d'apertura leggono anche presenza di percorsi esterni, senza nuovi trasferimenti, cancellazioni o backup. Hardware/clock/controller/taratura restano PA-041, foto ancora da ricevere.

File toccati: documenti 54/55/61/62/63 e indice/README, LaTeX/generatore/header/README, piano e fonti/tracciabilità, nuovo vault e rapporti, dati driver, tre strumenti di modello/collaudo/prova, installatore (solo docstring), config/pi, quattro hook, due righe GRC del template locale, master e approfondimento 6, ADR/pending/roadmap/STACK e memoria; ripresa/messaggio, output e rapporti privati. Le due correzioni GRC sono da recepire a monte deliberatamente, senza scritture nel template esterno.

## 2026-11-20 - Due modalità obbligatorie, componenti e LaTeX

**Template:** nessuna. Campo aggiunto retrospettivamente il 2026-11-20 all'adozione del registro; le eventuali lezioni del giro sono riconciliate nella voce di consolidamento corrente.

L'utente chiarisce che deve ascoltare CD/sorgenti esterne con PC spento, chiede sviluppo di componenti e profili, stime da foto, riparazione chiudi e relazioni LaTeX. ADR-051/052 registrano requisiti e formato leggibile. Docs/63 sviluppa interfaccia condivisa fra host, clock e ingressi, base SB16/SB26+A24 chiuso, alternativa SB15/B27, finali e budget ricalcolato, dodici profili elettrici e protocollo DAW. Tre prove fisiche e motore su file riusciti; nessuna prestazione hardware dichiarata. Un subagente per la sola conversione: due PDF LaTeX compilati, controlli e preview correnti in consolidamento.

Diagnosi chiudi corretta: il KO era un accento mancante nella docstring, le stringhe erano avvisi. Correzione minima e due prove dell'installatore riuscite dopo ripetizione autorizzata per la cartella temporanea. Quattro hook aggiornati dai modelli già presenti dopo lettura dei diff; due righe tabellari corrette. Test sintetico dello scan senza stage/commit e sintassi Bash riusciti. File toccati: piano, docs/61/62/63/54/55/README/indice, config/pi, dati driver, tre strumenti di modello/collaudo/prova, strumenti dell'installatore (solo docstring), quattro hook, due skill GRC vendorizzate, TeX/generatore/header/README, vault del nuovo topic, decisioni, pending, roadmap, STACK e memoria. Nessun accesso SSH/J o nuova installazione; Git manuale.

## 2026-11-20 - Ricerca crossover, manuale e mappa documentale, MS-279/281

**Template:** nessuna. Campo aggiunto retrospettivamente il 2026-11-20 all'adozione del registro; le eventuali lezioni del giro sono riconciliate nella voce di consolidamento corrente.

Su richiesta dell'utente completati manuale CamillaDSP specifico del setup, confronto ingegneristico PC/Pi/analogico e mappa di tutte le 69 pagine Markdown di docs/, più memoria, cinque approfondimenti e fonti. Linkwitz Lab fonte prioritaria, ADR-050; letture parziali per sezione, versioni e query nel vault dedicato. Nuovo modello numerico riproducibile su 8194 frequenze con verifiche LR4 analogico/digitale e controlli negativi reali di polarità e ritardo. Sono risultati del modello, non risposta acustica, consumi o latenza hardware. PC corrente confermato per proseguire, Pi aperto all'autonomia futura, profili effettivi ancora da costruire sui driver.

Un subagente economico per il solo censimento meccanico; ricerca, calcoli e revisione in prima persona. App Craft verificate in locale, figure con design Org-A e mappa PDF esportata da WordCraft 0.18.1 dopo ripetizione autorizzata per accesso alla cartella temporanea. Nessuna installazione, SSH, operazione su J o scrittura Git. File toccati: docs/61, docs/62, docs/INDICE-RAGIONATO.md, README documentale, tracciabilità, fonti, vault del topic e scheda Linkwitz, quinto approfondimento e master, nuovo strumento numerico e STACK, configurazione di stampa, decisioni, snapshot, current-work, roadmap e questo registro; output grafici/CSV/PDF e rapporti nel build privato.

Consegna verificata MS-282: nove documenti controllati, 164 collegamenti locali esistenti e copertura 69/69 pagine docs; figure e rapporto identici alla corsa v2. Otto verifiche mirate riuscite, ambiente 26/26 allineato. PDF cinque pagine, ispezione a campione e metadati senza identificativi, link consultabili dal sorgente Markdown. Roadmap rigenerata e letta; chiudi -SoloControlli si arresta con uscita 1 sugli accenti mancanti in stringhe di codice già note. Nessun commit, nessuna impronta di chiusura e nessuna proposta di chiudi verde. Rapporti _notes/studio-crossover-20261120-*.txt e JSON, vecchia ripresa preservata prima dell'aggiornamento di RESUME-PROMPT e COMMIT-MSG. Tre avvisi euristici di stile riletti; nessun cambiamento funzionale della macchina.

## 2026-11-19 - Amplificatori posseduti e collaudo CAD su Ubuntu

Prossimo passo operativo, 2026-11-19: installazione persistente DSP e successiva prova dopo riavvio. FreeCAD 1.1.4 preparato e collaudato su Ubuntu: pannello parametrico, FCStd riaperto, STEP e DXF reimportati, controllo negativo di scala e GUI con vista del modello e uscita 0. Inventario aggiunto per Marshall MG15, Fender Frontman 65R ed EKO per basso, ADR-048 e PA-038/039. Studio Fender assorbito con correzioni, copia integrale privata verificata e originale indicato rimosso. Backup esterno ruotato e CPU corretta restano verificati; persistenza dopo riavvio ancora da provare. Schermo differito, progetto dei monitor non congelato.

Acquisizione iniziata il 18 e proseguita dopo l'interruzione accidentale. Il percorso Marshall ricevuto ometteva il simbolo della casa: identificata soltanto la cartella corrispondente e acquisito il PDF nominato. Prima estrazione priva di testo; PdfCraft 0.21.1 ha eseguito OCR su dieci pagine. Copertina e specifiche controllate visivamente, senza adottare dati di altre generazioni MG15. Fonte originale conservata sul disco.

Esportazione Fender copiata integralmente e verificata per impronta, poi assorbita nella scheda con ritiro dei dettagli circuitali non provati, correzioni su LTI, fase minima, riverbero, accoppiamento elettromeccanico e DI. Letto il manuale ufficiale. Dopo il controllo della copia e dei temi, rimosso soltanto il file originale nominato dall'utente, come autorizzato. EKO registrato per sostituzione speaker; modello e dati non inventati.

FreeCAD AppImage ufficiale scaricata in una nuova cartella utente e verificata due volte. Console collaudata su geometria e file effettivamente riaperti; il controllo STEP a scala doppia fallisce sul volume. Avvio iniziale senza display fallito, poi percorso console scoperto dal launcher. La prima macro GUI terminava male dopo una cattura positiva; chiusura separata del documento e della finestra e verifica del codice 0 correggono il controllo. Prima schermata mostrava Start: selezionata la sottofinestra e ispezionata la nuova schermata del pannello. Comando e menu creati solo su percorsi nuovi da modelli versionati, campione persistente nella cartella dei collaudi. Nessuna dipendenza Wine aggiornata.

File scritti: inventario JSON, quattro schede strumenti, ADR-048, roadmap, PA-038/039, procedure e indici ambiente, due collaudi CAD e modelli di avvio, fonti, registro operativo, snapshot, contesto, work-log, prove e ripresa privati. Nessun subagent avviato. **Template:** nessuna.

File toccati: `docs/80-strumenti-posseduti/`, `data/strumenti-posseduti.json`, `docs/70-realizzazione/70-realizzazione-e-verifica.md`, `docs/PENDING-ACTIONS.md`, `docs/OPERATIONS-LOG.md`, `docs/90-riferimenti/fonti.md`, `docs/10-ambiente/freecad-collaudo-native.md`, indici docs, `config/freecad/`, `tools/collauda-freecad.py`, `tools/collauda-freecad-gui.FCMacro`, `tools/roadmap-items.yml`, snapshot, decisioni e schede di contesto; fonti, prove, ripresa e messaggio di commit privati.

## 2026-11-18 - Backup esterno ruotato e servizio CPU corretto

Prossimo passo operativo, 2026-11-18: strumenti CAD e successiva prova dopo riavvio. Backup del 18 novembre copiato fuori macchina e verificato per entrambe le SHA-256; rimossi soltanto i tre vecchi file autorizzati su J:, con 76.47 GiB liberi finali. I tre punti Full restano su Ubuntu. Aggiornato dall'utente il solo cpupower-gui alla 1.0.0-6ubuntu0.26.04.3: unità config -a, servizio abilitato, Result=success ed uscita 0. La persistenza dopo riavvio resta da provare. Sviluppo dalla postazione e collaudi Linux via SSH, con motivazione e prove per ogni intervento.

L'utente ha autorizzato i tre file esterni nominati uno per uno. Copiati archivio e descrittore nella cartella datata del supporto, confrontate entrambe le impronte con Ubuntu, poi rimossi esclusivamente i tre file confermati. Recuperati circa 33,38 GiB lordi; spazio libero finale circa 76,47 GiB. L'errore iniziale nel conteggio dell'array JSON ha interrotto prima di qualunque rimozione: rapporto reale riletto, conteggio corretto e nuove impronte calcolate prima della ripresa. Prova dell'interruzione preservata. Nessun punto del deposito Ubuntu eliminato.

L'utente ha aggiornato il solo pacchetto CPU da PowerShell via SSH. La verifica remota rileva il servizio oneshot abilitato e terminato con successo; il journal mostra l'applicazione agli otto processori logici. La nuova policy non costituisce una misura delle prestazioni audio o del consumo. Resta la prova dopo riavvio. Comandi semplificati e spiegati; lo stato non chiede più all'utente di ripetere l'installazione. **Template:** nessuna.

Verifiche finali: il deposito esterno contiene soltanto la cartella nuova con archivio, descrittore e rapporto; i tre vecchi file sono assenti. `check-pending-actions.py` riconosce la coppia corrente con dimensioni attese, distinguendo disponibilità e precedente verifica delle impronte. Aggiornate anche PA-011 e PA-017 per descrivere la sostituzione delle copie storiche. Roadmap rigenerata, blocco ambiente 20 su 20 allineato, allineamento documentale senza scadenze, `chiudi-sessione.ps1 -SoloControlli` verde. I rilievi generali del template già noti restano separatamente aperti. Nessun commit eseguito.

File scritti: procedure del backup, del trasferimento e del lavoro remoto, `tools/check-pending-actions.py`, roadmap, PA-011/017/036, snapshot, current-work, schede roadmap e deployment, questo work-log, registro operativo, rapporti e ripresa privati.

File toccati: `docs/10-ambiente/backup-ottimizzazione-2026-11.md`, `docs/10-ambiente/lavoro-remoto-e-tracciabilita.md`, `docs/OPERATIONS-LOG.md`, `docs/PENDING-ACTIONS.md`, `tools/check-pending-actions.py`, `tools/roadmap-items.yml`, snapshot e contesto; autorizzazione, rapporti, script di copia, ripresa e messaggio di commit privati.

## 2026-11-18 - Percorso effettivo del backup e lavoro remoto tracciato

L'utente chiede dove sia il nuovo backup, comandi eseguibili via SSH dalla postazione e che sviluppo e ottimizzazioni avvengano da qui con spiegazione del perché. Chiarito e verificato dal vivo il deposito locale `/home/veeam-repo`: archivio nuovo da 19909320704 byte, circa 18,54 GiB, più descrittore; nessuna copia esterna ancora eseguita. La prima interrogazione find con printf è fallita per virgolette spezzate nel passaggio Windows/SSH; l'elenco successivo con `find -ls` è riuscito. Il fallimento non prova l'assenza dell'archivio. Confermati servizio CPU fallito e pacchetto 1.0.0-6; comandi APT preparati, non eseguiti.

Formalizzata la modalità di lavoro in `docs/10-ambiente/lavoro-remoto-e-tracciabilita.md`: sorgenti sul repository della postazione, collaudo Linux via SSH e per ogni intervento motivo, stato precedente, modifica, prova e ripristino. Nessun nuovo strumento generico o pacchetto installato: ricerca nel catalogo e uso del registro operativo già presente. Verificata la presenza locale delle app Craft; si mantengono i documenti Markdown e i formati canonici del repository. Nessuna cancellazione, copia del backup o modifica privilegiata remota eseguita in questo giro. **Template:** nessuna.

Verifiche di fine giro: impronte sorgenti dell'archivio e del descrittore acquisite; sintassi del comando PowerShell di copia valida, trasferimento non eseguito; Markdown, comandi e tabella della procedura senza difetti; diff senza errori; blocco ambiente 20 su 20 allineato; `chiudi-sessione.ps1 -SoloControlli` verde. Cassetta letta, nessun messaggio. I rilievi generali del template già registrati restano aperti.

File scritti: nuova procedura, indice ambiente, pagina backup, PA-036, current-work, snapshot, work-log, registro operativo e ripresa privata; comandi compilati e prove nel livello privato.

File toccati: `docs/10-ambiente/lavoro-remoto-e-tracciabilita.md`, `docs/10-ambiente/backup-ottimizzazione-2026-11.md`, indici del blocco ambiente, `docs/OPERATIONS-LOG.md`, snapshot e contesto; rapporti e comandi compilati privati.

## 2026-11-18 - Roadmap aggiornata, backup riletto e riferimenti storici riparati

Prossimo passo operativo, 2026-11-18: correzione del servizio CPU e collaudo CAD. Il nuovo backup pieno è terminato Success alle 12:21:26 ed è stato riletto: cinque impronte SHA-256 coincidenti, due conteggi coincidenti, deposito escluso, due punti precedenti ancora presenti e sessione di montaggio chiusa. La copia del nuovo punto fuori macchina resta da fare. Veeam funziona senza sudo nella sessione attuale; la conservazione è tre e va rivalutata prima di un quarto punto. L'aggiornamento APT resta manuale con sudo. Le firme storiche delle schede sono state ricollegate con commit-map (MS-239), senza dichiarare una nuova verifica integrale.

Verifiche finali: roadmap rigenerata in `_notes/ROADMAP-OPERATIVA.md`; `chiudi-sessione.ps1 -SoloControlli` verde, `Test-Allineamento.py` allineato, `verifica-schede.py` senza difetti (quattro schede storiche superate), diff senza errori di spaziatura e blocco ambiente 19 su 19 allineato con il gemello. Il controllo completo della roadmap conserva separatamente quattro copie di hook divergenti, due tabelle errate nei modelli GRC e due corrispondenze generiche del filtro privacy nella skill Craft: non sono dichiarati risolti dai controlli generici di chiudi. La cassetta della sessione è stata letta, nessun messaggio. L'utente deve eseguire con sudo l'aggiornamento degli indici e la nuova simulazione del solo pacchetto CPU; acquisto dello schermo differito.

File toccati: `tools/roadmap-items.yml`, nuova pagina del blocco ambiente sul backup, `docs/OPERATIONS-LOG.md` con MS-238 e MS-239, `docs/PENDING-ACTIONS.md`, le quattro schede di contesto per i riferimenti storici, `.claude/memory/index.md`, questo registro e ripresa privata. Per i riferimenti e stata usata la mappa della riscrittura presente in git, con verifica meccanica della discendenza; nessun contenuto copiato da un'altra branch. Backup concluso e riletto con conservazione tre, nessuna pianificazione nuova e vecchi punti preservati. Nessun subagent avviato. **Template:** nessuna.


## 2026-11-18 - DSP offline collaudato anche sulla macchina Ubuntu

Verifiche di fine giro: collaudi del segnale riusciti su Windows e Ubuntu; guardia dei due backend hardware verificata prima dell'avvio del motore; nessun recapito del contatto nei file pubblici modificati; blocco ambiente condiviso 18 su 18 allineato. `chiudi -SoloControlli` eseguito senza sandbox termina con il solo KO delle quattro firme storiche non risolvibili; gli altri controlli della sequenza sono verdi. Nel sandbox l'autotest documentale era fallito sui permessi della propria cartella temporanea prima della prova: fuori sandbox è riuscito. Le firme non sono state spostate senza rilettura integrale. Nessun commit eseguito.

Stato al 2026-11-18, MS-237: schermo differito, preparazione Ubuntu e collaudo DSP in corso. CamillaDSP 4.1.3 ha superato su file le prove di quattro vie, filtri LR4, volume, mute e due mutazioni sia su Windows sia sulla macchina Ubuntu, in una cartella temporanea nuova. Nessuna periferica audio aperta, servizio installato o configurazione esistente modificata. Dettaglio in `docs/60-dsp/56-collaudo-dsp-offline.md`; non è una verifica acustica o di latenza. Il prossimo passo sulla macchina è un backup attuale riletto, poi il singolo aggiornamento CPU manuale e il collaudo del CAD. Il supporto a progetto e falegname è già disponibile per dichiarazione dell'utente, PA-037; recapiti soltanto privati.

Versione verificata dal binario Linux: 4.1.3, commit 05e9cfc. Archivi Windows e Linux scaricati dai rilasci ufficiali e verificati per SHA-256. Provata prima l'assenza della configurazione, che produce errore; scritta poi la configurazione su file e verificato il segnale effettivamente elaborato. La prima corsa attenuata ha rifiutato il parametro CLI negativo separato; corretto il passaggio come singolo argomento --gain=-6 e ripetuta la prova. Su entrambi i sistemi sono riusciti normale, volume e mute; le due mutazioni falliscono per misura del segnale. I tre punti di somma sono 100, 2000 e 8000 Hz; coincidenza fra rapporti a cinque decimali, non confronto binario dei PCM. Non dedurre da questo latenza o affidabilità dell'interfaccia.

Ricognizione SSH confermata oggi: servizio CPU ancora fallito, candidato correttivo disponibile, backup visibili del 17 e 21 settembre; nessun privilegio non interattivo disponibile. FreeCAD non trovato nei percorsi controllati o come candidato APT locale; rilascio ufficiale 1.1.4 individuato, senza installazione. L'operazione successiva privilegiata resta manuale e preceduta da un nuovo backup riletto.

File toccati: `tools/collauda-camilladsp.py`, `config/camilladsp/offline-lr4.json`, `docs/60-dsp/56-collaudo-dsp-offline.md`, nuova pagina del blocco ambiente, `docs/10-ambiente/README.md`, `docs/10-ambiente/verifica-prima-del-trasferimento.md`, `docs/home-recording/55-proposta-sistema-home-recording.md`, `docs/README.md`, `docs/90-riferimenti/fonti.md`, `docs/OPERATIONS-LOG.md`, `docs/PENDING-ACTIONS.md`, `tools/roadmap-items.yml`, snapshot, STACK, current-work, roadmap e questo work-log; archivi, rapporti, ripresa e messaggio di commit privati. Nessun subagent avviato. **Template:** nessuna.


## 2026-11-18 - Supporto artigiano disponibile, schermo differito

Supporto alla realizzazione disponibile, dichiarato dall'utente il 2026-11-18: un contatto lo aiuterà con il progetto dei monitor due vie e con un falegname dopo il completamento teorico. Recapiti e prova visiva soltanto nel livello privato. Lo schermo non è urgente: il lavoro attivo torna alla preparazione di Ubuntu Studio.

Letta la sola fotografia nominata dall'utente e conservata nel livello privato con una nota locale. L'immagine contiene due recapiti differenti, registrati distintamente nel privato senza sceglierne uno per supposizione. Nessun dato identificante copiato nei file pubblici e nessuna comunicazione inviata. La disponibilità di aiuto sul progetto e sul falegname viene dalla dichiarazione dell'utente, non è dedotta dall'insegna.

File toccati: `docs/70-realizzazione/70-realizzazione-e-verifica.md`, `docs/PENDING-ACTIONS.md`, `.claude/context/current-work.md`, `.claude/memory/index.md`, questo registro, `docs/OPERATIONS-LOG.md`, ripresa e messaggio di commit privati; nota e prova del contatto sotto `_notes/`. Nessun subagent avviato. **Template:** nessuna.


## 2026-11-17 - Schermo essenziale da acquistare, QHD opzionale

Schermo da acquistare, MS-235: l'utente richiede il minimo sufficiente, con costo, energia e comodità prioritari e nessun gaming. Full HD proposto come minimo; confrontare 23,8-24 Full HD e 27 Full HD. QHD rimane opzionale, non un vincolo. Preparata richiesta di preventivo per il fornitore; prezzi e disponibilità Esprinet non verificati.

File toccati: `docs/home-recording/55-proposta-sistema-home-recording.md`, `data/postazione-st120.json`, `docs/OPERATIONS-LOG.md`, `docs/PENDING-ACTIONS.md`, `docs/90-riferimenti/fonti.md`, `tools/roadmap-items.yml`, `.claude/context/current-work.md`, `.claude/memory/index.md`, questo registro, ripresa e messaggio di commit privati. Calcolate densità di pixel e limiti di ingombro; fonti ufficiali e EPREL per gli esempi, nessun ordine o contatto esterno. Nessun subagent avviato. **Template:** nessuna.

## 2026-11-17 - Quote pubbliche del tavolo prima delle richieste all'utente

Commit di riferimento `0fc4e99`. L'utente corregge la richiesta delle quote ST-120: manuale pubblico e immagine ufficiale consentono di identificare pezzo 2, 118 × 30 cm e quota superiore 93 cm. Recuperati PDF e prova visiva nel livello privato; creata la base dati `data/postazione-st120.json`. La base esplorativa 23 × 30 cm non entra completamente in profondità se ruotata di 30°: calcolati ingombri 34,92 × 37,48 cm. Nessun CAD o diffusore validato; restano da acquisire schermo, seduta e stanza. MS-234 conserva errore e correzione senza riscrivere MS-233.

File toccati: `docs/home-recording/55-proposta-sistema-home-recording.md`, `data/postazione-st120.json`, `docs/OPERATIONS-LOG.md`, `docs/PENDING-ACTIONS.md`, `docs/90-riferimenti/fonti.md`, `tools/roadmap-items.yml`, `.claude/context/current-work.md`, `.claude/context/roadmap.md`, `.claude/memory/index.md`, questo registro, ripresa e messaggio di commit privati. Nessun file nel blocco ambiente condiviso modificato in questo giro. Nessun subagent avviato. **Template:** nessuna.


## 2026-11-17 - Ripresa, sistema condiviso e ricognizione Ubuntu

Aggiornamento dello stesso giro: l'utente chiede di rivedere tutto prima dell'approvazione e precisa che le casse saranno sul ripiano superiore dello ST-120. Prima si misurano larghezza, profondità e altezza del ripiano, ingombro dello schermo e altezza delle orecchie; poi si colloca la postazione nella stanza. Cabinet, driver e spesa restano esplorativi. Nessun progetto costruttivo da congelare prima di questi dati.

File toccati: `docs/home-recording/55-proposta-sistema-home-recording.md`, blocco `docs/10-ambiente/`, `docs/OPERATIONS-LOG.md`, `docs/PENDING-ACTIONS.md`, `docs/README.md`, `docs/90-riferimenti/fonti.md`, `tools/roadmap-items.yml`, `.claude/memory/index.md`, questo registro e le tre schede `STACK.md`, `current-work.md`, `roadmap.md`; ripresa e messaggio di commit privati.

Commit di apertura: `0fc4e99`, ramo `main`, unico worktree e albero pulito. Verifica ripresa divergente per storia precedente e quattro firme non risolvibili; wrapper Codex allineati, fonti a monte nessuna da guardare, sicurezza non verificata per rapporto assente. Allineamento segnala firme e otto strumenti non citati in STACK; non risolti mediante firme fittizie. Nessun subagent avviato. **Template:** nessuna.

Preparata `docs/home-recording/55-proposta-sistema-home-recording.md` con proposta di requisiti, opzioni per un'unica coppia mix/ascolto o due sistemi, inviluppo MDF e distinta preliminare, candidati driver, prezzi osservati e accantonamenti. ST-120 acquistato e montato, dichiarato dall'utente. Risposta dell'utente: delegare la proposta per home recording e valutare se gli stessi monitor possano svolgere entrambi i ruoli. Il requisito degli otto ingressi nel gemello rende incoerente la sola UMC404HD per la catena completa: proposta UMC1820 a 175 €, non decisione già approvata. Prezzi e disponibilità fotografati al giorno della ricerca; tweeter ed EMM-6 esauriti. Nessun acquisto né modello CAD esecutivo.

Verificata la relazione fra i repository su richiesta dell'utente: `tools/sync-ambiente.py` propaga unidirezionalmente il blocco `docs/10-ambiente/` da qui al gemello, che conserva storia Git autonoma. Aggiunta al blocco la ricognizione prescrittiva `verifica-prima-del-trasferimento.md`. SSH funziona con destinazione nuova; valori reali solo privati. Osservati i7-6700, 16 GB, Blender 5.0.1, PipeWire a 48 kHz/1024 e servizio CPU fallito. Causa osservata nel comando del servizio e nel journal; correzione ufficiale disponibile, simulazione APT del solo pacchetto riuscita senza altri cambiamenti. FreeCAD non installato nel database APT e senza candidato negli indici locali; la ricerca nel PATH non esclude copie portabili. Nessuna installazione o modifica remota, prove finali ancora da fare. La cattura privata dello script completo è parziale e dichiarata tale.

Aggiornati snapshot, current-work, roadmap, STACK, pendenze, fonti e roadmap operativa. Il prossimo passo è rivedere la proposta prima di congelare driver e tagli; software pronto al trasloco e prototipi validati sono due traguardi distinti.


> Append-only, in ordine cronologico inverso: la voce più recente in alto. Ogni passo significativo lascia una voce con data, file toccati, motivo e commit di riferimento. Il dettaglio tecnico degli interventi, con l'esito verificato di ciascuno, sta in `docs/OPERATIONS-LOG.md`; qui sta il meta-stato.

## 2026-10-26 - SoundCraft per Ubuntu Studio, voce aperta da un'altra sessione

Commit di partenza: 4ce481e. Commit prodotto: nessuno ancora.

File toccati: `docs/PENDING-ACTIONS.md` con PA-034 e PA-035, `.claude/allineamento-template.json` normalizzato, `tools/doc-ingest.py` sostituito, `tools/cache-storage.py` e `tools/esclusi-personali.esempio.txt` nuovi, `docs/90-riferimenti/fonti.md` con la sezione sulla DAW pilotabile dall'agente, questo file e `_notes/RESUME-PROMPT.md`.

Scritto da una sessione aperta in `home-lab-cybersec-networking`, su richiesta dell'utente di registrare la voce in tutti e tre i progetti, così che `/riprendi` la mostri dovunque. Nessun intervento sulla macchina, quindi nessun microstep. Il contenuto sta in PA-034, che tiene la valutazione di SoundCraft, cioè il fork non necessario per l'uso, le lacune JACK e LV2 di upstream e il valore basso per questo progetto. Le fonti, tutte lette il 2026-10-26, sono nella pagina delle fonti. Nella stessa pagina c'è l'articolo sull'analizzatore di spettro con Raspberry Pi Pico, valutato come sottoprogetto in PA-004 del gemello.

Nello stesso giro `chiudi -SoloControlli` ha dato due KO preesistenti. Il primo è `check-eol` su `.claude/allineamento-template.json`, che ha sei CRLF e un LF finale per lo stesso difetto di `allinea-tutti.ps1` registrato come L-006 nel progetto della rete: il file è stato normalizzato a CRLF. Il secondo è `doc-ingest.py`, la cui copia in `tools/` non ha `--autotest` né `--esclusi`: aperta PA-035. Su richiesta dell'utente PA-035 è stata chiusa nello stesso giorno: copia intatta sostituita con quella del pacchetto, insieme a `cache-storage.py` e al file di esempio degli schemi, con autotest verde e `chiudi -SoloControlli` verde. La causa è nel template ed è la lezione L-007 del progetto della rete.

## 2026-10-07 - Allineamenti di fine sessione

Commit di partenza: c81758f. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt` e copre da MS-230 a MS-232.

File toccati: `docs/OPERATIONS-LOG.md` con MS-232; `.claude/context/STACK.md`, `roadmap.md` e `deployment.md`; `.claude/memory/index.md`; questo file; `_notes/RESUME-PROMPT.md`, consolidato.

Dopo il commit, la firma delle quattro schede va portata all'hash di quel commit.

## 2026-10-07 - OCR finito, vault rigenerato, fine sessione

Commit di partenza: c81758f, dell'utente, con MS-228 e MS-229. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt` e copre MS-230 e MS-231.

File toccati: `docs/OPERATIONS-LOG.md` con MS-230 e MS-231; `docs/PENDING-ACTIONS.md` con PA-033; `tools/roadmap-items.yml`, voce 19; `.claude/memory/index.md`; questo file; `_notes/RESUME-PROMPT.md`, fuori da git. Su `J:`: biblioteca e vault rigenerati.

La sessione si chiude qui. Si riparte da PA-032 quando la stanza è sistemata, e da PA-033 in una sessione nel gemello.

## 2026-10-07 - Filtri personali rafforzati, fonti per il gemello

Commit di partenza: 65da0bc, dell'utente, con MS-226 e MS-227. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt`.

File toccati: `docs/OPERATIONS-LOG.md` con MS-228 e MS-229; `docs/PENDING-ACTIONS.md` con PA-033; `tools/check-pending-actions.py`; `.claude/memory/index.md`; questo file. Fuori da git: gli schemi locali, due copie personali tolte dalla cache. Nel template, da committare: `doc-ingest.py`, il suo README e il file d'esempio, la regola `documenti-personali.md`, `lavoro-a-lotti/tools/estratti-lotto.py`.

OCR ripreso la mattina; a fine corsa ripetere la pulizia delle copie personali e rigenerare il vault.

## 2026-10-06 - Fine della giornata, OCR interrotto

Commit di partenza: 80ae38e. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt` e copre MS-226 e MS-227.

File toccati: `docs/OPERATIONS-LOG.md` con MS-227; `.claude/memory/index.md`; questo file; `_notes/RESUME-PROMPT.md`, fuori da git.

L'utente stacca `J:`. Domani: riprendere l'OCR, poi la biblioteca; la fase 4a riparte da PA-032 quando la stanza è sistemata.

## 2026-10-06 - Punto di ripartenza: la stanza sistemata

Commit di partenza: 80ae38e, dell'utente, con MS-225. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt`.

File toccati: `docs/PENDING-ACTIONS.md` con PA-032; `tools/check-pending-actions.py`; `docs/OPERATIONS-LOG.md` con MS-226; `.claude/context/current-work.md`; `.claude/memory/index.md`; questo file.

La sessione si chiude con la fine dell'OCR e il file di ripresa.

## 2026-10-06 - Si torna al nucleo: il piano della fase 4a

Commit di partenza: 7ffe5fd, dell'utente, con MS-224. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt`.

File toccati: `docs/50-progettazione/50-progettazione-monitor.md`; `docs/OPERATIONS-LOG.md` con MS-225; `.claude/memory/decisions.md` con ADR-047; `.claude/memory/index.md`; questo file.

Il fronte attivo diventa la fase 4a. Il primo passo sono i requisiti.

## 2026-10-06 - Interfaccia candidata scelta

Commit di partenza: 7d15afe, dell'utente, con MS-223. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt`.

File toccati: `docs/OPERATIONS-LOG.md` con MS-224; `.claude/memory/decisions.md` con ADR-046; `docs/PENDING-ACTIONS.md` con PA-012; `tools/roadmap-items.yml`; `.claude/memory/index.md`; questo file.

Il prossimo passo sul nucleo è la fase 4a, la scelta degli altoparlanti.

## 2026-10-06 - L'interfaccia USB per monitor e misura

Commit di partenza: f1cc9fc, dell'utente, con MS-222. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt`.

File toccati: `docs/60-dsp/54-amplificazione-e-dsp.md`, la sezione nuova sull'interfaccia; `docs/OPERATIONS-LOG.md` con MS-223; `docs/PENDING-ACTIONS.md` con PA-012; `tools/roadmap-items.yml`; `.claude/memory/index.md`; questo file.

Il consiglio della ricerca è il UMC404HD, da misurare prima di confermare.

## 2026-10-06 - PA-024, la ricerca sull'elettronica dei cabinet

Commit di partenza: 3d6fcd5, dell'utente, con MS-221. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt`.

File toccati: `docs/60-dsp/54-amplificazione-e-dsp.md`, nuova; `docs/README.md`; `docs/PENDING-ACTIONS.md` con PA-024; `docs/OPERATIONS-LOG.md` con MS-222; `tools/roadmap-items.yml`; `.claude/memory/index.md`; questo file.

Il criterio dell'utente è costo minimo e soluzione open source. La domanda da cui parte la scelta è la via d'ingresso del segnale.

## 2026-10-06 - MAIN come archivio principale

Commit di partenza: d0ae978, dell'utente, con MS-220. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt`.

File toccati: `docs/OPERATIONS-LOG.md` con MS-221; `.claude/memory/decisions.md` con ADR-044; `.claude/memory/index.md`; questo file. Su `J:`, con il permesso dell'utente: cancellata la copia vecchia degli esercizi EEASE.

## 2026-10-06 - Lotti 8 e 9, ritorno allo scopo del progetto

Commit di partenza: fd70a72, dell'utente, con MS-219. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt`.

File toccati: `docs/OPERATIONS-LOG.md` con MS-220; `.claude/memory/decisions.md` con ADR-043; `tools/roadmap-items.yml`; `.claude/memory/index.md`; questo file. Fuori da git: 100 schede, la wiki di Musical Acoustics, l'appunto originale annotato su `J:`.

L'utente ha richiamato lo scopo: i monitor e la tesi. Il prossimo passo proposto è sul nucleo.

## 2026-10-06 - Lotti 6 e 7, Musical Acoustics nella wiki

Commit di partenza: 7ce6cbe, dell'utente, con MS-218. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt`.

File toccati: `docs/OPERATIONS-LOG.md` con MS-219; `tools/roadmap-items.yml`; `knowledge/log.md` e `knowledge/.ingest-state.json`; `.claude/memory/index.md`; questo file. Fuori da git: 100 schede, 9 pagine nuove e 9 aggiornate della wiki, 10 formule corrette.

Restano all'utente i quattro non decidibili di Musical Acoustics.

## 2026-10-06 - Quinto lotto, lotti senza sovrapposizioni

Commit di partenza: a71b20b. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt`.

File toccati: `docs/OPERATIONS-LOG.md` con MS-218; `docs/PENDING-ACTIONS.md` con PA-003; `tools/estratti-lotto.py`; `tools/roadmap-items.yml`; `.claude/memory/index.md`; questo file. Fuori da git: 50 schede nuove e 10 corrette, 250 in tutto.

I lotti si preparano con `--nuovi`, perché l'OCR fa crescere la cache e le posizioni si spostano.

## 2026-10-06 - Copie parallele degli appunti EEASE, rilettura dei giudizi

Commit di partenza: 81f1552, dell'utente, con MS-216. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt`.

File toccati: `docs/OPERATIONS-LOG.md` con MS-217; `tools/roadmap-items.yml`; `.claude/memory/index.md`; questo file. Su `J:`, con il permesso dell'utente: cancellata la vecchia `EEASE II.docx` sotto LOUDSPEAKERS e copiati lì i tre appunti annotati.

I pacchetti da 25 estratti diventano la forma stabile del livello 2.

## 2026-10-06 - Quarto lotto con due agenti, versione di EEASE II

Commit di partenza: ef50eae, dell'utente, con MS-215. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt`.

File toccati: `docs/OPERATIONS-LOG.md` con MS-216; `tools/roadmap-items.yml`; `.claude/memory/index.md`; questo file. Nel template, in aggiunta: `lavoro-a-lotti/README.md`. Fuori da git: 50 schede nuove, 200 in tutto.

La copia vecchia di `EEASE II.docx` va cancellata quando l'utente chiude Word.

## 2026-10-06 - Correzioni riportate negli appunti originali

Commit di partenza: quello dell'utente con MS-213 e MS-214. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt`.

File toccati: `docs/OPERATIONS-LOG.md` con MS-215; `.claude/memory/index.md`; questo file. Fuori da git: quattro `.docx` su `J:` con 143 commenti, le introduzioni delle due errata nella wiki, gli script in `_notes/privacy/`.

Il testo degli appunti è identico prima e dopo. La seconda versione di `EEASE II.docx` non è annotata e attende l'utente.

## 2026-10-06 - Quincke e banda chiariti, terzo lotto a pochi turni

Commit di partenza: `8c79383`, dell'utente. Commit prodotto: nessuno ancora, il messaggio in `_notes/COMMIT-MSG.txt` copre MS-213 e MS-214.

File toccati: `docs/OPERATIONS-LOG.md` con MS-214; `tools/estratti-lotto.py`; `tools/scrivi-schede.py`, nuovo; `tools/roadmap-items.yml`; `.claude/memory/index.md`; questo file. Nel template: `lavoro-a-lotti/README.md`, la sezione sulle misure. Fuori da git: la wiki e le 150 schede.

Il numero di token delle notifiche non conta la cache letta, e la riduzione dei turni l'ha tagliata di quasi cinque volte. Il prossimo lotto proverebbe meno agenti con pacchetti più grandi.

## 2026-10-06 - Risposte sugli appunti, secondo lotto, passata di stile, modello adattivo

Commit di partenza: `8c79383`, dell'utente, con MS-212. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt`.

File toccati: `docs/OPERATIONS-LOG.md` con MS-213 e la passata di stile; `.claude/memory/decisions.md`, solo stile; `docs/PENDING-ACTIONS.md` con PA-003; `tools/converti-fonti.py` con `--cartelle`; `tools/roadmap-items.yml`; `knowledge/WIKI-SCHEMA.md`; `.claude/memory/index.md`; questo file. Nel template, da committare: `token-economy.md`, `lavoro-a-lotti/README.md`, `lavoro-a-lotti/tools/estratti-lotto.py`, `operations-log/README.md`. Fuori da git: la wiki, le 100 schede, l'OCR in corso.

Le domande aperte all'utente sono due, sul tubo di Quincke e sulla banda in marcia. Il terzo lotto serve a provare la riduzione dei turni.

## 2026-10-06 - Lotto di prova misurato, copie personali cancellate

Commit di partenza: `ad690b6`, dell'utente, con MS-211. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt`.

File toccati: `docs/OPERATIONS-LOG.md` con MS-212; `docs/PENDING-ACTIONS.md` con PA-031 compiuta e le frasi riscritte; `tools/check-pending-actions.py`; `tools/estratti-lotto.py`, nuovo; `tools/converti-fonti.py`, solo le fini riga; `knowledge/WIKI-SCHEMA.md`, `knowledge/log.md` e `knowledge/.ingest-state.json`; `.claude/memory/index.md`; questo file. Fuori da git: la wiki con la fonte ese-foa e le 50 schede, la cache senza le copie personali.

Il lotto di prova costa più delle stime. Il livello 1 viene circa 11 token per parola, il livello 2 circa 9 800 token per scheda. La decisione sul lotto successivo spetta all'utente.

## 2026-10-06 - Piano per MAIN deciso, documenti personali esclusi

Commit di partenza: `87170e0`, dell'utente, con MS-209 e MS-210. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt`.

File toccati: `docs/OPERATIONS-LOG.md` con MS-211; `.claude/memory/decisions.md` con ADR-041 e ADR-042; `.claude/rules/documenti-personali.md`, nuova; `CLAUDE.md`; `tools/privato_esclusi.py`, nuovo; `tools/converti-fonti.py`; `tools/biblioteca.py`; `docs/PENDING-ACTIONS.md` con PA-031 e PA-003; `tools/check-pending-actions.py`; `tools/roadmap-items.yml`; `research-vault/10-Piano-digestione-MAIN.md`; `.claude/memory/index.md`; questo file. Nel template, da committare: `.claude/rules/documenti-personali.md` e `README.md`.

L'utente ha risposto alle sette domande. L'OCR è stato fermato perché lavorava anche sulle cartelle dei documenti personali, e gli strumenti ora li escludono dal percorso.

## 2026-10-06 - Ripresa dopo lo spegnimento del PC, errori degli appunti completati

Commit di partenza: `15cf840`. Commit prodotto: nessuno ancora, il messaggio è in `_notes/COMMIT-MSG.txt` e copre MS-209 e MS-210.

File toccati: `docs/OPERATIONS-LOG.md` con MS-210; `docs/PENDING-ACTIONS.md` con la voce su `chiudi` in PA-003; `research-vault/10-Piano-digestione-MAIN.md`, nuovo, con le sette domande; `tools/roadmap-items.yml`, voce 25; `.claude/memory/index.md`; questo file. Fuori da git: `knowledge/wiki/errata-eease.md` e le pagine corrette, il registro dell'OCR in `_notes/ocr-log/`.

La verifica di ripresa ha trovato MS-209 non committato, che l'utente ha confermato, e due lavori a metà. Gli errori degli appunti sono completati, con 101 voci. L'OCR è stato rilanciato a disco collegato ed è in corso. Il primo `chiudi` si è fermato su `fix-accents.py` a causa delle citazioni fra apici singoli nella wiki ignorata, ora corrette. Due `sed -i` dell'agente hanno convertito file `CRLF` in `LF`, e sono stati ripristinati.

## 2026-10-06 - Criterio stadio per stadio, pedaliera, piano per ingerire MAIN

Commit di partenza: `15cf840`, dell'utente, con i microstep da MS-205 a MS-208. Commit prodotto: nessuno ancora.

File toccati: `docs/OPERATIONS-LOG.md` con MS-209; `docs/PENDING-ACTIONS.md` con PA-029 e PA-030; `tools/check-pending-actions.py`; `tools/roadmap-items.yml` con le voci 24 e 25; `research-vault/08-Piano-ricerca-online.md`; `.claude/memory/index.md`; questo file. Fuori da git: l'elenco locale dei termini e la wiki, dove un agente corregge gli errori degli appunti.

L'utente vuole che i paper si scelgano con l'approccio dell'analisi stadio per stadio del TS808, che gli errori degli appunti si correggano, che si crei più avanti un progetto per una pedaliera analogica completa e che tutto ciò che è utile in `MAIN` entri nella wiki. La misura mostra 3958 documenti in testo e 91,2 milioni di parole, quindi la digestione completa richiede il piano a tre livelli proposto in MS-209.

## 2026-10-06 - Prima wiki dagli appunti EEASE, ramo dei pedali, chiusura di ogni risposta

Commit di partenza: `d6546e7`. Commit prodotto: nessuno ancora.

File toccati: `docs/OPERATIONS-LOG.md` con MS-208; `CLAUDE.md` con la chiusura di ogni risposta; `research-vault/biblioteca-regole.yml` e `09-Biblioteca-tassonomia.md`; `tools/roadmap-items.yml`; `knowledge/log.md` e `knowledge/.ingest-state.json`; `docs/PENDING-ACTIONS.md`; `.claude/memory/index.md`; questo file. Fuori da git: la wiki in `knowledge/wiki/` e le fonti in `knowledge/sources/notes/`, le regole locali.

La wiki ha le sue prime 39 pagine, compilate da tre agenti in parallelo dagli appunti EEASE e verificate: nessun collegamento rotto, tre errori degli appunti riscontrati sulla fonte. Il materiale sui pedali per chitarra ha un ramo proprio di nove sottogruppi. Ogni risposta finisce ora con roadmap, pendenze e momento di `chiudi`, per istruzione dell'utente scritta in `CLAUDE.md`. L'OCR dell'utente ha letto Izadian.

## 2026-10-06 - La lezione sulle etichette chiuse al template, OCR in corso

Commit di partenza: `d6546e7`. Commit prodotto: nessuno ancora.

File toccati: `docs/OPERATIONS-LOG.md` con MS-207; `docs/PENDING-ACTIONS.md` con PA-003; `.claude/memory/index.md`; questo file. Nel template, non committati: `lavoro-a-lotti/tools/valida-etichette.py`, il README e la regola del pacchetto, `.claude/rules/token-economy.md`, `_notes/RESUME-PROMPT.md` e `_notes/COMMIT-MSG.txt`.

L'utente ha chiesto di portare al template la lezione della classificazione a lotti con un agente economico. Le misure dei cinque lotti hanno mostrato che tre lotti accettati in MS-201 andavano bocciati: due per un tasso di vuote del 27% e del 23%, uno per voci mancanti ed etichette inventate. Il validatore nuovo li boccia. Nel template ora ci sono il validatore, il caso misurato con il mandato da copiare, e i principi sul lavoro locale a costo zero e sulle uscite da tenere nel progetto. L'OCR avviato dall'utente sta leggendo Izadian dalla copia a percorso corto.

## 2026-10-05 - Livello 1: biblioteca senza residui, OCR in attesa del disco

Commit di partenza: `d6546e7`. Commit prodotto: nessuno ancora.

File toccati: `docs/OPERATIONS-LOG.md` con MS-206; `docs/PENDING-ACTIONS.md` con PA-026 e PA-027; `tools/converti-fonti.py`; `tools/roadmap-items.yml`; `.claude/memory/index.md`; questo file. Fuori da git: `_notes/biblioteca/` con la classificazione delle 173 voci residue, e `_notes/ocr/`.

L'utente ha chiesto se l'OCR consuma token: no, gira in locale. La corsa su tutte le scansioni non ha letto nulla, perché `J:` era scollegato, e si rifà a disco collegato. Lo strumento ora legge i percorsi oltre i 240 caratteri da una copia a percorso corto, per Izadian. Le 173 voci residue sono classificate da un agente con un estratto del testo, e il risultato è stato controllato prima dell'uso: la biblioteca non ha più voci da classificare.

## 2026-10-05 - GitHub ripulito e di nuovo pubblico

Commit di partenza: `57ae7f8`, dopo la riscrittura. Commit prodotti dall'utente: `69e002d` con MS-203 e MS-204 e `d6546e7` con gli hash riallineati, poi il push sul repository ricreato.

File toccati: `docs/OPERATIONS-LOG.md` con MS-205; `docs/PENDING-ACTIONS.md` con PA-028 spostata fra le compiute; `tools/roadmap-items.yml` senza la voce 21; `tools/check-pending-actions.py`; `.claude/memory/index.md`; questo file.

L'utente ha riscritto la storia con `filter-repo`, ha cancellato e ricreato il repository su GitHub e lo ha reso di nuovo pubblico. La verifica a posteriori lo conferma: i commit vecchi rispondono 422, la storia nuova ha zero occorrenze dei segni di privacy e gli hash citati nei documenti esistono tutti. Le 14 citazioni che non corrispondono a commit di qui appartengono al template, al gemello e a `sync-dev`. In locale restano il bundle con la storia vecchia e la copia di prova, da cancellare quando l'utente lo decide.

## 2026-10-05 - GitHub da ripulire: storia riscritta su una copia, roadmap aggiornata

Commit di partenza: `57ae7f8`. Commit prodotto: nessuno ancora.

File toccati: `docs/OPERATIONS-LOG.md` con MS-203 e MS-204; `docs/PENDING-ACTIONS.md` con PA-026 e PA-028; `tools/check-privato.py`; `tools/check-pending-actions.py`; `tools/roadmap-items.yml`; `docs/TIMELINE.html`; `.claude/memory/index.md`; questo file. Fuori da git: `_notes/privacy/`, con eccezioni, scansione, sostituzioni e la copia di prova riscritta.

L'utente ha reso privato il repository e ha sostituito il commit della mattina con `57ae7f8`. GitHub però serve ancora il commit sostituito per hash, quindi l'utente ha scelto di ricreare il repository. La scansione di tutta la storia ha trovato tre frasi sulla provenienza dei libri e due nomi di archivi di backup. `filter-repo` le toglie su una copia, con zero occorrenze in 84 commit. La sequenza per il repository vero è consegnata all'utente. Roadmap e pendenze sono aggiornate, con la pulizia di GitHub al livello 0.

## 2026-10-05 - Anonimizzazione, contenuto letto davvero, presidio su GitHub

Commit di partenza: il commit della mattina, poi sostituito. Commit prodotto: `57ae7f8`, dell'utente, che porta da MS-184 a MS-202.

File toccati: `docs/OPERATIONS-LOG.md` con MS-202; `.claude/memory/decisions.md` con ADR-039 e ADR-040; `docs/PENDING-ACTIONS.md` con PA-028 e PA-029; `CLAUDE.md` con il controllo nuovo nella sequenza; `tools/check-privato.py`, nuovo; `tools/biblioteca.py`, `tools/registro-fonti.py` e `tools/check-pending-actions.py`; `research-vault/biblioteca-regole.yml`, `fonti.json`, `06-Registro-fonti.md` e `07-Analisi-corpus.md`; `.claude/context/STACK.md`; `.claude/memory/index.md`; questo file. Fuori da git: 19 rinomine su `J:`, l'indice, la cache, il vault rigenerato, `_notes/biblioteca/` e `_notes/privacy/`.

L'utente ha chiesto tre cose. La prima: che il vault su `J:` sia la fonte di tutti i progetti di acustica, ed è ADR-039. La seconda: che le cartelle dell'elettronica, del segnale e dell'università siano lette davvero. Non lo erano, perché la classificazione guardava solo cartella e titolo; ora conta anche le parole chiave nel testo convertito. La terza: che le persone da cui veniva il materiale spariscano. Sono state fatte 19 rinomine su `J:`, autorizzate elenco alla mano, e il vault ha zero occorrenze di quei nomi. Poi l'utente ha avvertito di stare molto attenti a che cosa va su GitHub. Il registro pubblico non contiene più le copie locali, le regole che descrivono il disco sono locali, e `check-privato.py` è nella sequenza prima di ogni commit: è ADR-040. L'utente ha poi reso privato il repository e ha sostituito il commit della mattina con `57ae7f8`, con un push forzato.

## 2026-10-05 - Tassonomia della biblioteca confermata, lotto 10 convertito, un nome tolto

Commit di partenza: il commit della mattina, poi sostituito da `57ae7f8`, il commit dell'utente con i microstep da MS-184 a MS-199. Commit prodotto: nessuno ancora.

File toccati: `docs/OPERATIONS-LOG.md` con MS-200; `research-vault/09-Biblioteca-tassonomia.md`, nuovo; le frasi con un nome di persona in `decisions.md`, `progress.md`, `OPERATIONS-LOG.md`, `PENDING-ACTIONS.md` e `05-Basi-esistenti.md`; `docs/TIMELINE.html`; `.claude/memory/index.md`; questo file. Rimosse due schede orfane in `research-vault/paper/`. Con MS-201: `tools/biblioteca.py`, `tools/censisci-cartelle.py`, `research-vault/biblioteca-regole.yml`, `docs/90-riferimenti/biblioteca-e-vault-fonti.md` e il suo indice, `STACK.md`, `PENDING-ACTIONS.md` con PA-027 e PA-028.

L'utente ha confermato la tassonomia in quattro alberi, la cartella `_VAULT FONTI` su `J:` e una nota per ogni voce. Ha chiesto di togliere ogni riferimento alla persona che aveva costruito l'albero JabRef: tolto dai file tracciati, salvo due titoli di documento in `fonti.json` e la storia di git, su cui decide lui. Il lotto 10 è convertito per intero, e la conversione del lotto 11 è avviata. Con MS-201 `tools/biblioteca.py` ha generato su `J:` la biblioteca JabRef e il vault con 8194 note di fonte e 148 di gruppo; quattro agenti economici hanno classificato i residui, controllati prima dell'uso, e ne restano 208. È emerso che `fonti.json`, tracciato e pubblico, contiene titoli di documenti personali: PA-028, decisione dell'utente.

## 2026-10-05 - Ripresa dopo lo spegnimento, sette paper registrati, formato AES ritirato di nuovo

Commit di partenza: fe303ef, con i microstep da MS-184 a MS-193 non ancora committati. Commit prodotto: nessuno ancora, il messaggio in `_notes/COMMIT-MSG.txt` copre ora da MS-184 a MS-199.

File toccati: `docs/OPERATIONS-LOG.md` da MS-194 a MS-197; `tools/check-pending-actions.py` con PA-027; `docs/90-riferimenti/pulizia-ssd-esterno.md` per un accento; `research-vault/fonti-proposte.json` e `tracked-sources.md` con i collegamenti AES; `docs/PENDING-ACTIONS.md` per PA-025; `.claude/memory/index.md`; `.claude/memory/decisions.md` con ADR-038; questo file. Fuori da git: i sette PDF rinominati in `research-vault/papers/`, il registro rigenerato, `_notes/RESUME-PROMPT.md`.

La sessione è ripartita con la skill `riprendi`. L'utente ha confermato che l'albero non committato è tutto da tenere e senza decisioni perse. Sette PDF sono stati riconosciuti e registrati, e quello del cookbook W3C è stato generato dall'agente perché il file salvato era una pagina di DuckDuckGo. Il formato `www.aes.org/e-lib/browse.cfm` di MS-193 dà 404 nel browser dell'utente ed è ritirato. Il candidato `aes.org/publications/elibrary-page/?id=N` attende la sua prova. L'OCR in background si è interrotto con lo spegnimento e va rilanciato. Poi, con MS-195, il formato AES è stato provato dall'utente e i 21 collegamenti riscritti, e Leach e le due parti di Thiele sono stati scaricati. Con MS-196 la cartella `LOUDSPEAKERS & ELECTROACOUSTIC` è entrata per intero come lotto 10, per istruzione dell'utente, con 499 documenti nuovi. Con MS-197 `chiudi` si è fermato su `fix-accents.py`, per tre forme corrette subito. Sono stati estratti 18 archivi su `J:` con il permesso dell'utente ed è stato cancellato il file DuckDuckGo. Le tre richieste nuove dell'utente sono aperte in PA-027, con il censimento per cartella di `J:\MAIN`: biblioteca alla maniera di JabRef, analisi di tutte le cartelle pertinenti, vault su `J:`. Con MS-198 l'utente ha scelto le cartelle, il vault su `J:` per le fonti, la biblioteca più completa possibile e la pulizia degli estratti: è ADR-038. Il lotto 11 conta 2812 documenti, di cui 2650 indicizzati e 162 doppioni. Con MS-199 il secondo `chiudi` si è fermato su `check-eol.py`, caduto su un residuo di estrazione e ora reso robusto, ed è emerso che `sed -i` aveva portato cinque file da `CRLF` a `LF`, riportati a `CRLF`.

## 2026-10-05 - Filoni della ricerca confermati, collegamenti univoci e DOI dei paper

Commit di partenza: fe303ef, con i microstep da MS-184 a MS-192 non ancora committati. Commit prodotto: nessuno ancora.

File toccati: `docs/OPERATIONS-LOG.md` con MS-193; `research-vault/fonti-proposte.json`, `tracked-sources.md`, `04-Paper-da-scaricare.md`, `fonti.json`; `.claude/memory/index.md`; questo file. Fuori da git: i resoconti di verifica in `research-vault/basi/verifiche-paper/`.

L'utente ha confermato i dodici filoni della ricerca online e ha chiesto un collegamento univoco e i DOI dei 28 paper. I DOI esistono solo per sei; i 21 lavori AES non ne hanno, e il loro identificativo è il numero della E-Library. Il formato `aes2.org` consegnato in MS-186 risponde 404 ed è ritirato.

## 2026-10-05 - Formule degli appunti recuperate, OCR in italiano, taglio della tesi

Commit di partenza: fe303ef, con i microstep da MS-184 a MS-190 non ancora committati. Commit prodotto: nessuno ancora.

File toccati: `docs/OPERATIONS-LOG.md` con MS-191 sotto un'intestazione di sessione nuova; `.claude/memory/decisions.md` con ADR-037; `tools/converti-fonti.py`; `.claude/context/STACK.md`; `docs/PENDING-ACTIONS.md` con la voce nuova di PA-003; `.claude/memory/index.md`; questo file. Fuori da git: pandoc 3.12 installato nel profilo utente, `python-pptx` nel Python di sistema, `_notes/tessdata/` con il modello italiano, la cache convertita in `_notes/.tmp-doc-cache/fonti/`.

L'utente ha chiesto l'analisi di ciò che ha e il suo completamento prima della ricerca online, e ha dichiarato il taglio della tesi: i suoi appunti delle lezioni del Politecnico con le formule (ADR-037). markitdown perdeva quelle formule; pandoc ne ha recuperate 24 414 dai 146 `.docx`. L'OCR in italiano delle scansioni e l'analisi di copertura girano in background.

## 2026-10-02 - Il materiale di studio torna su J:, il progetto lo indicizza

Commit di partenza: fe303ef, con i microstep da MS-184 a MS-189 non ancora committati. Commit prodotto: nessuno ancora.

File toccati: `docs/OPERATIONS-LOG.md` con MS-190; `.claude/memory/decisions.md` con ADR-036; `docs/PENDING-ACTIONS.md` con PA-026 riformulata; `tools/indicizza-lotti.py` e `tools/converti-fonti.py`, nuovi; `tools/estrai-archivi.py` riscritto; `tools/copia-lotti.py` tolto; `tools/registro-fonti.py` e `tools/check-pending-actions.py`; `tools/roadmap-items.yml`; `.claude/context/STACK.md`; `.gitignore`; `research-vault/00-START.md`, `03-Protocollo-bibliografico.md`, `05-Basi-esistenti.md`, `fonti.json` e le note generate; `.claude/memory/index.md`; questo file. Su `J:`: la cartella nuova `J:\MAIN\_ESTRATTI ARCHIVI TESI` con 3112 file, con il permesso dell'utente. Fuori da git: i registri d'origine migrati, le copie tolte, la cache `_notes/.tmp-doc-cache/fonti/`.

L'utente ha chiesto di togliere il materiale dal progetto, che ha due copie di sicurezza al giorno, e di indicizzarlo da qui. Scelta la via senza doppioni: su `J:` sono andati solo i file estratti dagli archivi, gli originali sono stati riverificati tutti per impronta prima di togliere le copie, e gli strumenti ora indicizzano e convertono leggendo da `J:`.

## 2026-10-02 - Lotti dal 02 al 09 e archivi copiati nel vault, conversione avviata

Commit di partenza: fe303ef, con i microstep da MS-184 a MS-188 non ancora committati. Commit prodotto: nessuno ancora.

File toccati: `docs/OPERATIONS-LOG.md` con MS-189; `tools/estrai-archivi.py`, nuovo; `tools/registro-fonti.py` con il filtro sui documenti e le chiavi alternative; `tools/check-pending-actions.py`; `.claude/context/STACK.md`; `research-vault/00-START.md`, `fonti.json`, `04-Paper-da-scaricare.md`, `06-Registro-fonti.md`; `.claude/memory/index.md`; questo file. Fuori da git: 4039 file copiati in `research-vault/fonti-locali/` con i loro registri d'origine, i due manifesti, e la cache `_notes/.tmp-doc-cache/lotto-NN/` in costruzione.

I nove lotti e i dieci archivi sono nel vault, letti da `J:` senza scriverci. Dentro l'archivio della tesi del 2020 c'erano i PDF del suo studio bibliografico, nominati con le chiavi della libreria. Il registro conta 6145 voci, 1135 con un documento locale. La conversione dei lotti gira in background.

## 2026-10-02 - Vault Obsidian di ricerca, registro unico delle fonti, lezioni al template

Commit di partenza: fe303ef, con i microstep da MS-184 a MS-187 non ancora committati. Commit prodotto: nessuno ancora.

File toccati: `docs/OPERATIONS-LOG.md` con MS-188; `.claude/memory/decisions.md` con ADR-035; `research-vault/` con `00-START.md`, `03-Protocollo-bibliografico.md`, `05-Basi-esistenti.md`, le note generate `04-Paper-da-scaricare.md` e `06-Registro-fonti.md`, 29 schede in `paper/`, `fonti.json`, `fonti-proposte.json`, `papers/manifest.json` e la configurazione `.obsidian/`; `tools/registro-fonti.py` e `tools/copia-lotti.py`, nuovi; `tools/check-pending-actions.py` e `docs/PENDING-ACTIONS.md` con PA-025 e PA-026; `tools/roadmap-items.yml`; `.claude/context/STACK.md`; `.gitignore`; `.claude/skills/senior-researcher/SKILL.md`, `.claude/skills/literature-search/SKILL.md` e le loro copie in `.claude/templates/academic-researcher/`; nel template `E:/template-claude-developing` le stesse due skill del pacchetto, non committate; `docs/TIMELINE.html`; `.claude/memory/index.md`; questo file. Fuori da git: le copie spostate da `_notes/fonti-studio/` a `research-vault/fonti-locali/` e `research-vault/basi/`.

L'utente ha chiesto il vault come in strumento-interno, una copia di tutto il materiale dentro di esso, le lezioni al template, e di essere aggiornato sempre su roadmap e pendenze. I PDF della libreria JabRef non esistono: si scaricano quelli che servono. Il registro unico conta 5100 voci; le correzioni a MS-187 sono 119 voci nella tesi e 17 proposte già in libreria. I manifesti dei lotti dal 02 al 09 sono in preparazione da due agenti.

## 2026-10-02 - Correzione sulla provenienza dei candidati, libreria JabRef e tesi del 2020

Commit di partenza: fe303ef, con i microstep da MS-184 a MS-186 non ancora committati. Commit prodotto: nessuno ancora.

File toccati: `docs/OPERATIONS-LOG.md` con MS-187; `.claude/memory/index.md`; questo file; fuori da git `_notes/fonti-studio/basi-bibliografiche/` con la libreria JabRef copiata e la bibliografia della tesi estratta.

L'utente ha chiesto se i 24 candidati venissero da un controllo completo di `J:`: no, erano proposti a memoria, ed è scritto in MS-187. Su disco non ci sono. Sono emerse due basi già esistenti, cioè la libreria JabRef `ELE_Technical_Library.bib`, con 5676 voci e dieci dei 24, ma solo 137 PDF trovati, e la tesi magistrale con 115 voci. L'utente vuole un registro completo e tracciato di ciò che c'è, di ciò che scarica e di ciò che l'agente propone.

## 2026-10-02 - Piano dei lotti confermato, 24 paper riscontrati con i collegamenti

Commit di partenza: fe303ef, con MS-184 e MS-185 non ancora committati. Commit prodotto: nessuno ancora.

File toccati: `docs/OPERATIONS-LOG.md` con MS-186 e la conferma del piano in MS-185; `research-vault/tracked-sources.md` riscritto con 29 righe riscontrate; `tools/roadmap-items.yml`; `docs/TIMELINE.html`; questo file; fuori da git `_notes/fonti-studio/verifiche-paper/` e `_notes/RESUME-PROMPT.md`.

L'utente ha confermato il piano dei nove lotti e ha chiesto i collegamenti dei paper. Sono stati cercati prima di essere consegnati: 29 file, perché alcuni lavori sono in più parti, con due collegamenti incompleti. Nessuna fonte è verificata finché i PDF non sono scaricati e riletti.

## 2026-10-02 - Il progetto diventa una tesi: censimento completo, scope di ricerca, candidati

Commit di partenza: fe303ef, con MS-184 non ancora committato. Commit prodotto: nessuno ancora.

File toccati: `docs/OPERATIONS-LOG.md` con MS-185; `.claude/memory/decisions.md` con ADR-034; `research-vault/scope.md` e `research-vault/tracked-sources.md`, nuovi; `.gitignore` con `/research-vault/papers/`; `tools/roadmap-items.yml` con la voce 19 estesa e la voce 20 nuova; `.claude/memory/index.md`; `docs/TIMELINE.html`; questo file; fuori da git `_notes/fonti-studio/piano-lotti.md` con i lotti dal 06 al 09 e i tre file `censimento-A.md`, `censimento-B.md`, `censimento-C.md`.

L'utente vuole fare del progetto una tesi con la matematica dimostrata da zero e le appendici, con i resoconti Markdown sempre aggiornati anche sui passi operativi: è ADR-034. Il censimento di `J:\MAIN` è completo, i lotti sono nove, e la ricerca bibliografica ha lo scope e un primo lotto di 24 candidati da verificare. Tutto attende la sua conferma, perché ha scelto la forma propongo e conferma.

## 2026-10-02 - Ripresa, lotti del materiale di studio fissati, schede rilette

Commit di partenza: fe303ef, cioè il commit dell'utente fatto con `chiudi` che porta MS-183. Commit prodotto: nessuno ancora.

File toccati: `docs/OPERATIONS-LOG.md` con MS-184 sotto una intestazione di sessione nuova; `tools/roadmap-items.yml` con la voce 19 riscritta; `.claude/context/STACK.md`, `roadmap.md`, `current-work.md` e `deployment.md` rilette, con le firme portate a `fe303ef`; `.claude/memory/index.md` con il commit di riferimento portato da `b90d821` a `fe303ef`, come il file di ripresa prevedeva, e le righe delle quattro schede; `docs/TIMELINE.html`; questo file; fuori da git `_notes/fonti-studio/piano-lotti.md`.

Alla ripresa la verifica ha trovato soltanto lo snapshot fermo al commit precedente a quello di `chiudi`, divergenza attesa e corretta. L'utente ha chiesto di cercare altro materiale pertinente su `J:\MAIN`, soprattutto fra i propri appunti, e di fissare tutti i lotti prima di assorbirli: la cartella `LOUDSPEAKERS & ELECTROACOUSTIC`, mai aperta, contiene il nucleo di progettazione dei diffusori che MS-179 dichiarava mancante. I lotti dal 02 al 05 sono in MS-184 e nel piano locale; la copia attende la conferma. Le quattro schede sono state rilette su richiesta dell'utente.

## 2026-10-02 - Monitor attivi, e la chiusura di sessione con wipe

Commit di partenza: b90d821, cioè il commit dell'utente del 2026-10-02 che porta da MS-180 a MS-182. Commit prodotto: quello di `chiudi` con il messaggio di `_notes/COMMIT-MSG.txt`.

File toccati: `docs/OPERATIONS-LOG.md` con MS-183 sotto una intestazione di sessione nuova; `docs/PENDING-ACTIONS.md` con PA-024; `docs/50-progettazione/52-crossover-passivo-o-attivo.md` con la decisione in testa; `.claude/memory/decisions.md` con ADR-033; `tools/roadmap-items.yml`; `tools/check-pending-actions.py` con PA-024; `docs/TIMELINE.html`; `.claude/memory/index.md`, `.claude/context/current-work.md` e questo file; fuori da git `report/capitoli/04-crossover.tex`, `_notes/RESUME-PROMPT.md` e `_notes/COMMIT-MSG.txt`.

L'utente ha scelto l'attivo con processore digitale, ADR-033, e ha chiesto quali altre fonti fra quelle indicate vadano ingerite: il lotto 02 è identificato in MS-183 e messo come voce 19 della roadmap. Ha chiesto poi di chiudere la sessione e riaprirne una nuova con il wipe dell'account, come prescrive il template, senza perdere nulla: tutto lo stato vive nel repository, nel livello privato `_notes/` e nel report locale `report/`, che il wipe non tocca perché agisce soltanto sulle trascrizioni dell'account Claude; il file di ripresa è riscritto per intero per la sessione nuova.

## 2026-10-01 - Ramsete accertato ed escluso, la voce sulle triadi chiusa senza riscritture

Commit di partenza: d5d7ea4, cioè il commit dell'utente del 2026-10-01 alle 11:11 che porta MS-171 e MS-172; nel progetto gemello il commit dell'utente `98e6e04` porta la valutazione della catena di ingresso e il blocco ambiente riallineato. Commit prodotto: da fare con `chiudi` e il messaggio di `_notes/COMMIT-MSG.txt`.

File toccati: `docs/OPERATIONS-LOG.md` con i microstep da MS-173 a MS-178 sotto una intestazione di sessione nuova, più il riepilogo finale; `CLAUDE.md` con il vincolo sui dati personali; `docs/10-ambiente/installazione-pulita-26-04.md` e `docs/10-ambiente/wine-corredo-progetto-stanza.md`, propagati al gemello; PA-022 nuova; `tools/check-pending-actions.py` e `tools/analisi-ssd-esterno.py`; `docs/PENDING-ACTIONS.md` con PA-002 compiuta e una voce nuova in PA-003; `docs/10-ambiente/wine-corredo-progetto-stanza.md` con l'accertamento e il percorso corretto, propagato al gemello; `docs/90-riferimenti/fonti.md` con la sezione sull'acustica della stanza; `.claude/memory/decisions.md` con ADR-026; `tools/roadmap-items.yml` senza le voci 10 e 12; `docs/TIMELINE.html`; `.claude/memory/index.md` e questo file; fuori dal repository `_notes/RESUME-PROMPT.md` e `_notes/COMMIT-MSG.txt`.

L'utente ha chiesto di chiudere le voci 10 e 12 della roadmap e di spiegare bene che cosa manca. La voce 10, cioè PA-002, si è chiusa con una prova più forte di quella cercata: lo zip `Ramsete27b.zip` pubblicato dagli autori nel repository che il sito ufficiale indica per il download contiene esattamente i tre file del corredo, e le impronte coincidono sulle due copie della macchina. Il diritto d'uso completo passa da una chiave acquistabile tramite Spectra, e senza chiave il programma lavora a precisione ridotta, quindi Ramsete resta escluso con ADR-026. La procedura di installazione della pagina del corredo puntava a una cartella inesistente, ed è corretta.

La voce 12 si è chiusa senza riscrivere nulla: delle 110 terne che `lint-prosa.py` contava negli undici documenti vivi, 61 sono confini di frase presi per elenchi e 49 sono elenchi veri di tre cose reali. Il difetto dell'espressione dello strumento è una voce di PA-003.

Poi, con `J:` collegato dall'utente, MS-176: PA-008 compiuta, ma su un disco diverso da quello registrato, perché `chkdsk` lo aveva riparato altre due volte, il 2026-09-14 e il 2026-09-29; `check-pending-actions.py` riportava pesi scritti nel codice e quattro stati superati, `analisi-ssd-esterno.py` si fermava su un nome con un'emoji, e sono corretti entrambi con una prova costruita; la fase 10 è preparata con lo stato letto sulla macchina e i comandi consegnati all'utente; e l'utente ha deciso di fare tutti gli acquisti alla fine, ADR-027.

Fase 10, primo tentativo dell'utente dalla postazione con ssh -t studio: fallito su sed con «unterminated s command», perché PowerShell 5.1 toglie le virgolette doppie interne passando la stringa a ssh; per via dei && non è partito altro. Letto dopo sulla macchina: sshd_config identico al backup creato alle 14:59, riga 78 ancora commentata. Seconda forma consegnata senza virgolette interne, con un file in sshd_config.d. Il secondo tentativo, con `tee` su un file di `sshd_config.d`, è riuscito, verificato dalla postazione nei due versi: è MS-178. La prenotazione DHCP della sottofase 10.4 non si fa: l'utente ha precisato che la rete attuale è quella dell'azienda e che la macchina andrà a casa, quindi è rinviata con PA-022, che ricorda anche l'alias studio da rifare.

Dopo il commit b959a3c, alla proposta di confrontare monitor attivi e passivi, l'utente ha dichiarato di aver dato per scontato il passivo e ha chiesto come si progetti un attivo; ha poi chiesto di usare le skill del template per costruire una base di conoscenza sui propri appunti e libri, e di scrivere un report LaTeX dettagliato anche matematicamente, da ingegnere elettroacustico, di ciò che il progetto fa. Le scelte che ne discendono, cioè passivo come decisione, pacchetti di conoscenza, posizione dei materiali e superamento dell'innesco di ADR-022 sul report, sono state poste all'utente nello stesso giro. Risposte: prima il confronto scritto fra attivo e passivo, poi la decisione; materiali in `J:\_____da sistemare ancora\analog_ele utili` e in `J:\MAIN\ANALOG (AUDIO) ELECTRONICS`; pacchetti doc-ingest, knowledge-wiki e book-to-skill, con tutto ciò che deriva dai libri fuori dal versionamento perché il repository è pubblico; report LaTeX che cresce da adesso, superando l'innesco di ADR-022. Inventario in sola lettura delle due cartelle, solo nomi, estensioni e pesi: la prima ha 11 file, di cui 8 PDF per 155,6 MiB; la seconda 563 file, di cui 264 PDF per 2.934,7 MiB, 52 video per 7.896,3 MiB e 14 DOCX, con molta elettronica per chitarra e progettazione di PCB estranee ai diffusori. Pertinenti ai monitor: teoria dei filtri e delle funzioni di trasferimento, elettronica audio e gli appunti del corso EEASE; nessun testo specifico sui diffusori. Per una parte dei PDF la provenienza non è documentata, e la questione è stata posta all'utente per coerenza con ADR-010.

Poi MS-180, MS-181 e MS-182: tolti i tre strumenti a consumo per ADR-031, con Feynman disinstallato su permesso esplicito; report escluso da git fino al completamento per ADR-032; confronto fra crossover passivo e attivo scritto in `docs/50-progettazione/52-crossover-passivo-o-attivo.md`; scheletro del report con il capitolo sul crossover verificato e compilato, 16 pagine. La decisione fra passivo e attivo attende l'utente.

MS-179: base di conoscenza e ricerca istanziate, sedici documenti del primo lotto convertiti, PaperQA2 e Feynman installati, OpenAlex dichiarato in `.mcp.json` con ADR-030, materiale di studio solo locale con ADR-028, report aperto con ADR-029; credenziali dell'utente in PA-023.

Un mio errore grave, registrato in MS-177: ho cancellato da `J:` i due frammenti di `chkdsk` prendendo «ho collegato J:» come un permesso, che non era. L'utente ha ricordato che su `J:` c'è tutta la sua vita e che l'agente deve restare attinente al proprio scopo. Il vincolo è ora in `CLAUDE.md`: nessun file fuori dal repository si cancella, si sposta o si sovrascrive senza il suo permesso esplicito per quei file. PA-010 resta dormiente per sua dichiarazione.

Un mio errore di lettura, registrato in MS-175: in MS-170 e MS-172 ho legato la catena di ingresso alla "fase 6" mescolando le otto fasi del workflow con le fasi da 0 a 11 della procedura di installazione; la catena serve le fasi 1 e 8 del workflow, e il rilievo la fase 2.

Un limite del presidio sulla memoria, osservato oggi: `lint-memoria.py` confronta per data, quindi un commit fatto dopo la mezzanotte su lavoro raccontato nella voce del giorno prima risulta senza traccia. Qui la voce del 2026-10-01 serviva comunque; il caso va tenuto presente prima di leggere un suo difetto come lavoro perduto.

## 2026-09-30 - Il runbook di inizializzazione ripercorso in modalità allineamento

Commit di partenza: 266cd3c. Commit prodotti dall'utente con `chiudi`: `032c10d` (MS-165..167), `72e10aa` (MS-168) e `c6dbeb5` (MS-169..170), tutti su origin; nel repository `sync-dev` il commit `172270b` per PA-013, anch'esso su origin. L'impronta di ripresa è registrata da `chiudi` alle 17:58.

File toccati: `docs/OPERATIONS-LOG.md` con MS-165, MS-166, MS-167 e la sezione della convenzione sul campo `Data:`; `docs/PENDING-ACTIONS.md` con sette voci nuove in PA-003, la riga di stato di PA-016 riallineata e un riferimento vivo corretto; `CLAUDE.md`; `README.md` con la sezione Stato; `.gitignore`; `.claude/settings.json` con l'hook di `alignment`; `.claude/rules/git-identity-and-repo.md` e la regola nuova `.claude/rules/affermazioni-verificabili.md`; `.claude/memory/decisions.md` con ADR-023 e ADR-024; le schede `STACK.md`, `roadmap.md`, `current-work.md` e la nuova `deployment.md`; `.claude/allineamento-template.json` rinormalizzato; `.claude/skills/roadmap/`; `.claude/templates/tools/check-copie-modelli.py` e la sua copia in `tools/`; `tools/dashes-exclude.txt`; i nuovi `AGENTS.md`, `.agents/skills/`, `.githooks/`, `data/scadenze.json`, `docs/TIMELINE.html`, `docs/anti-slop/`, `docs/separazione-ambienti/`, `tools/roadmap-items.yml` e dieci strumenti sotto `tools/`; tolti `.claude/PROMPT-nuovo-progetto.md` e `.claude/PROMPT-allinea-progetto-esistente.md`; `.claude/memory/index.md` e questo file. Fuori dal repository, ignorati: `CLAUDE.local.md` e `_notes/DIARIO.md`, `RESOCONTO.md`, `TEST-CHECKLIST.md`, `RESUME-PROMPT.md`, `COMMIT-MSG.txt`.

L'apertura ha trovato lo snapshot fermo a `efcd05a` mentre `HEAD` era `266cd3c`, e nessuna impronta registrata. Fra i due stanno i due commit di memoria del 2026-09-22 e tre tornate di allineamento al template prodotte da `allinea-tutti.ps1` il 2026-09-29 e il 2026-09-30, che nessun documento raccontava. Alla domanda se ci fossero decisioni prese a voce l'utente ha risposto di no: i tre commit sono il solo prodotto dello strumento. Il racconto misurato è MS-165.

L'utente ha chiesto di percorrere tutte le fasi iniziali di setup del sistema su questo progetto, e alla domanda sul perimetro ha scelto il runbook intero di `init-project-system`, cioè i Passi da 0 a 8 della sezione 10 di `PROJECT-SYSTEM.md` in modalità allineamento, con il gate dei pacchetti, quello della separazione fra test e produzione, il gate MCP, quello del README, `AGENTS.md`, lo strumento `chiudi` e la misura del budget delle istruzioni. La piattaforma di sviluppo dichiarata al Passo 0 è Windows, cioè la postazione: si usano le varianti `.ps1` degli strumenti e `core.sshCommand` resta forzato, mentre la macchina Ubuntu resta il bersaglio operativo raggiunto con `ssh studio`. Il piano approvato procede per fasi, dalla A alla H, con una conferma a ogni gate.

La Fase A, cioè la riconciliazione della memoria con `HEAD`, ha prodotto due correzioni. `CLAUDE.md` elencava ancora otto regole, fra cui due che il `d364d3f` aveva trasformato in norme caricate su richiesta, mentre lo stesso commit gli aveva aggiunto in coda l'indice degli inneschi di quelle norme: il file si contraddiceva, ed è corretto. Il marcatore di allineamento aveva le fini riga miste per un difetto dello strumento del template, rinormalizzato qui e registrato in PA-003 perché si ripresenterà.

I Passi da 0 a 6 sono MS-166. Account e identità risultano coerenti, con il legame di `.claude-account2` letto per la prima volta, segreti assenti dai file tracciati e dalla storia, `.gitignore` completato del blocco dei segreti, budget delle istruzioni misurato. Sono arrivati `AGENTS.md`, i wrapper per Codex, `chiudi-sessione.ps1` e l'hook dei messaggi di commit. Il primo `chiudi -SoloControlli` si è creduto nel bundle del template per due copie vecchie dei PROMPT importate con l'impianto, e l'utente le ha fatte togliere. Il promemoria di chiusura del `CLAUDE.md` utente dice che il wipe preserva i progetti `D--*` ed `E--*`, mentre lo script installato non preserva nulla per scelta dichiarata: è un difetto del testo del promemoria, fuori dal repository, segnalato all'utente.

I gate sono MS-167. Il gate dei pacchetti ha attraversato Fondamenta, Scrittura e Fonti, con Contesto e orchestrazione escluso dall'utente: sì a `memoria-di-progetto`, `alignment`, `roadmap`, `timeline-progetto` e `anti-slop`, non ora ad `academic-researcher`, OpenAlex, PaperQA2 e Feynman, no all'MCP di progetto con ADR-023, e il README aggiornato nella sola sezione Stato. Il gate della separazione ha registrato R0, P1 senza richiesta di modifica, D non applicabile, L1 con ADR-024, e l'utente ha dichiarato sufficiente il punto di ripristino preso a mano prima di ogni cambio rischioso. Ogni strumento istanziato è stato provato in modo che potesse fallire, e due prove hanno trovato difetti veri: la linea temporale leggeva 11 passi su 166 perché le voci del registro non portavano il campo `Data:`, e `alignment` ha trovato alla prima corsa lo stesso drift delle schede che `sync-context` aveva misurato a mano.

La Fase H ha riletto le tre schede in ritardo e le ha portate a `HEAD`, secondo `sync-context`: `STACK.md` con quattordici strumenti aggiunti e due affermazioni superate corrette, `roadmap.md` con due priorità compiute e i parametri di PA-012, `current-work.md` con il prossimo passo riscritto su PA-020. Dopo la rilettura `Test-Allineamento.py` non ha più voci rotte e resta giallo per la domanda aperta sul supporto di Ubuntu Studio.

Due errori miei, entrambi in MS-167: ho messo in stage i tre hook con `git update-index --add` per dar loro il bit di esecuzione, e l'ho annullato subito; e ho scritto in `deployment.md` che la pagina di Veeam contiene il ritorno a un punto, che non contiene, corretto dichiarando la lacuna. Un attrito della postazione, nuovo: il Bash dell'agente dimezza le barre rovesciate anche dentro un heredoc quotato, quindi gli script con barre rovesciate si scrivono su file.

Dopo il runbook, su richiesta dell'utente di proseguire, MS-168: il supporto di Ubuntu Studio 26.04 LTS finisce ad aprile 2029 e non nel 2031, letto nell'annuncio di rilascio; ADR-006 porta una nota additiva e il registro delle scadenze la voce `UBUNTU-STUDIO-EOL`. PA-013 resta aperta perché l'esclusione va scritta in `C:\Scripts\sync-dev`, che è un altro repository: la modifica pronta è aggiungere `'*.vbk','*.vib','*.vbm'` a `$ExcludeFiles` in `Config-sync-dev.ps1`.

Su istruzione dell'utente, poi, MS-169 e MS-170. PA-013 è compiuta nel repository `sync-dev`, con l'esclusione per estensione dei file Veeam verificata da una corsa a vuoto con controllo negativo; nel farlo l'hook `md-unwrap-auto` ha riavvolto per intero il README di quell'altro repository perché non verificava il perimetro che dichiarava, e l'hook è corretto nelle due copie, con la voce in PA-003. Tutte le fonti della sessione sono registrate in `docs/90-riferimenti/fonti.md`, con la distinzione fra lette e soltanto elencate. Le decisioni prese: PA-012 avviata con una ricerca in corso, pulizia dello stile nei soli documenti vivi con ADR-025, PA-005 chiusa, roadmap sfoltita. Per PA-020 l'utente ha chiesto che, quando sarà il momento, gli si spieghi esattamente che cosa fare: l'impegno è scritto nel file di ripresa e nella scheda del lavoro corrente.

Dopo i tre commit dell'utente, MS-171: la pulizia dello stile di ADR-025. Il grassetto nei documenti vivi era già a zero da MS-078; dei ventidue parallelismi negativi nei documenti vivi diciassette sono riscritti e cinque restano con la ragione, otto file del blocco ambiente sono propagati al gemello, e le triadi restano come voce 12 della roadmap. La sezione sulla deriva di stile di `current-work.md` descriveva lo stato di prima di MS-078 ed è riscritta.

MS-172: la valutazione di PA-012 è scritta nel gemello, `docs/20-catena-di-ingresso.md`, con settantasei fonti, quarantasette lette, marcate come lette o soltanto elencate; raccomandazione Scarlett 18i20 4th Gen, alternative UCX II e Model 12. La scelta è dell'utente.

Il commit proposto è in `_notes/COMMIT-MSG.txt`. Prima di `chiudi` vanno registrate nell'indice la cancellazione dei due PROMPT e il bit di esecuzione dei tre hook, con i comandi consegnati all'utente, perché `md-unwrap --only-tracked` conta come saltati i file tracciati e assenti e ferma la chiusura.

## 2026-09-22 - La via della scansione cade, PA-016 si chiude, e il progetto prende i suoi hook

Commit di partenza: 3d4c435. Commit prodotto: efcd05a, che porta da MS-159 a MS-164.

File toccati: `docs/OPERATIONS-LOG.md` con sei microstep nuovi; `docs/PENDING-ACTIONS.md` con PA-016 chiusa, PA-020 cambiata di natura e due voci nuove in PA-003; `docs/30-stanza/35-rilievo-geometrico.md` con la sezione di troubleshooting e la prescrizione sulla modalità di elaborazione; `docs/90-riferimenti/fonti.md` e `docs/90-riferimenti/licenze-e-registrazioni.md`; `.claude/rules/git-identity-and-repo.md` con il quarto asse re-istanziato; `.claude/settings.json`, `.claude/hooks/` e `.claude/templates/hooks-starter/` per l'istanziazione degli hook; `CLAUDE.md`; `tools/obj-bbox.py` nuovo e `tools/check-pending-actions.py` aggiornato.

La giornata si è aperta sul telefono e si è chiusa sul sistema di progetto, e le due metà non c'entrano nulla fra loro se non per il fatto che la prima è caduta.

La verifica di Scaniverse ha prodotto tre fatti prima di fermarsi. L'applicazione offre due esperienze e a noi serviva `Classic`, che è una modalità di cattura dentro la stessa interfaccia e non una seconda interfaccia: una mia inferenza dalla forma della schermata iniziale era sbagliata ed è stata ritirata. A elaborazione offre due modalità, cioè `Area` per fusione di profondità e `Detail` per fotogrammetria, quindi su quel dispositivo la via per profondità esiste e la domanda con cui la verifica era nata, cioè se ci fosse una modalità basata su sensore, era mal posta. E il tentativo su un foglio bianco con una scatolina chiara è fallito al passo di ricerca dei punti corrispondenti, che è il difetto strutturale della fotogrammetria descritto nella pagina della fase 2, con il rimedio identificato nel foglio stampato.

Il rimedio non è stato provato, perché l'utente ha deciso di lasciar perdere. La registrazione dice quindi che l'applicazione non ha funzionato nei tentativi fatti e non che non funzioni, perché la seconda affermazione scoraggerebbe un riesame futuro sulla base di una prova mai eseguita. PA-020 non resta bloccata: la scansione era un accorciamento e non un requisito, il rilievo torna alla quarta via e il protocollo scritto il giorno prima la copre senza modifiche. La voce cambia però natura e attende un acquisto, cioè il metro laser, come PA-012.

Resta acquisito lo strumento nato per quella verifica, `tools/obj-bbox.py`, che misura il parallelepipedo contenente di una mesh e lo confronta con una dimensione nota per norma. Serve ancora, perché è l'attuazione delle quattro diagonali di controllo della tabella F, che finora era una prescrizione senza strumento. Scrivendolo è emerso un limite che ha cambiato la forma della prova invece dello strumento: il parallelepipedo è allineato agli assi del file, quindi i lati orizzontali sovrastimano su un oggetto ruotato, mentre il verticale è affidabile perché la mesh esce allineata alla gravità. La conseguenza è che la dimensione nota va messa in verticale, non che lo strumento vada sofisticato.

La seconda metà ha chiuso PA-016 sui suoi due punti residui. Il quarto asse di identità è stato re-istanziato sui valori letti sulla postazione, e la distinzione fra copiare e re-istanziare era il contenuto stesso della voce: il template ha de-istanziato quel file nello stesso commit in cui gli aggiungeva la sezione, quindi copiarla avrebbe messo una prescrizione di rilevare dentro un documento che esiste per contenere il rilevamento. Dalla misura sono usciti due fatti non cercati, cioè che l'avvertenza del template sull'alias SSH qui non si verifica, e che il repository è pubblico, il che rende il vincolo sui valori segreti una condizione di riservatezza e non una formalità.

Il pacchetto `hooks-starter` è istanziato con quattro hook su sette per decisione dell'utente. Prima di poterlo fare è emerso che il modello qui presente era fermo a tre hook su sette, con README e frammenti divergenti: ancora il verso discendente, e stavolta invisibile a qualunque presidio, perché `check-copie-modelli` confronta modello e copia istanziata dentro questo repository e la copia non esisteva. Quel limite è ora una voce di PA-003.

I tre hook spenti hanno il motivo registrato, e uno dei tre merita di essere ricordato perché è un conflitto fra il pacchetto e una prescrizione di questo progetto: `chiusura-sessione` registrerebbe l'impronta a fine sessione senza sapere se i commit siano stati fatti, cioè produrrebbe esattamente il falso positivo che il `CLAUDE.md` prescrive di evitare. La registrazione resta quindi manuale per scelta e non per omissione.

La prova degli hook vale come metodo oltre il caso. Il README del pacchetto avverte che un hook che non trova il proprio strumento esce zero senza fare nulla, e che un hook silenzioso è indistinguibile da uno che ha lavorato. `md-unwrap-auto` alla prima prova è uscito zero senza stampare niente, ed è stato distinto da uno rotto soltanto costruendo un file con un paragrafo davvero spezzato: cinque righe diventate tre. Senza quel caso costruito la prova sarebbe stata vacua.

Un mio errore da ripetizione, registrato in MS-160: ho letto un codice di uscita attraverso una pipeline e ho ottenuto zero da un comando che restituiva uno, che è la trappola già scritta nella voce B del troubleshooting di Veeam. La regola esisteva e non l'ho applicata.

Il fronte resta PA-020 e attende il metro laser. Il lavoro eseguibile senza acquisti è PA-013, cioè l'esclusione dei backup dalla sincronizzazione di `sync-dev`, e PA-008 se il disco esterno è collegato.

## 2026-09-21, terza sessione - Il riavvio chiude PA-019, la catena audio prende la sua pagina, e un controllo di completezza trova due omissioni

Commit di partenza: 0a24b3a. Commit prodotto: 9de99c1, più il lavoro di MS-157 in attesa di commit.

File toccati: `docs/OPERATIONS-LOG.md` con MS-156 e MS-157 e due righe nell'indice delle voci superate; `docs/PENDING-ACTIONS.md` con la chiusura del quarto criterio di PA-019 e una voce nuova in PA-003; `docs/10-ambiente/catena-audio-pipewire.md`, nuova; `docs/10-ambiente/README.md` con la voce di indice; `tools/check-pending-actions.py` con i criteri di PA-019 aggiornati; i due file del blocco dell'ambiente propagati al gemello; questo work-log e `.claude/memory/index.md`.

Apertura. La ripresa è uscita pulita, senza divergenze, con l'unico file modificato dichiarato come deliberato dalla sessione precedente. L'utente ha riavviato la macchina di propria iniziativa prima di aprire la sessione, che è la condizione che PA-019 attendeva per il suo quarto criterio.

Che cosa la lettura dopo il riavvio ha prodotto, e sono tre cose invece di una. Il criterio sui gruppi è soddisfatto come MS-154 aveva previsto, e la previsione era un argomento che ora è una misura. Il limite di osservabilità dichiarato in MS-146 è caduto, e la sua portata va corretta: la non informatività di una misura raccolta da SSH era contingente su chi tenesse il posto, non una proprietà del canale, quindi era un limite dello stato e non dello strumento. E il ritorno dell'uscita predefinita al digitale, che sembrava una impostazione perduta, è spiegato dalla lettura dello stato su disco: nessuna preferenza di profilo è mai stata registrata, quindi il passaggio all'analogico di MS-154 era selezione automatica per priorità e non c'era nulla da persistere.

La lacuna che la giornata ha scoperto su se stessa. La verifica della catena audio è un fronte operativo e non aveva la pagina prescrittiva che la regola del 2026-09-17 impone: la conoscenza viveva soltanto nella forma cronologica dei microstep, che non è la forma utile a chi deve rifare la stessa verifica fra sei mesi. La pagina è stata scritta nello stesso giro, in otto fasi e con otto voci di troubleshooting tutte da casi reali, e la sua parte riusabile fuori da questa macchina sono i tre assi che decidono se una misura audio valga qualcosa, cioè quale sessione tenga il posto, quanto sia vecchio il processo di gestione audio rispetto alle modifiche ai gruppi, e se i jack siano occupati. Tutti e tre hanno già prodotto qui una misura vacua.

Il controllo di completezza, e perché vale come voce di questo log. Dopo il commit l'utente ha chiesto se tutto fosse tracciato, e la risposta onesta era no: due interventi del giro precedente, cioè l'aggiornamento dei criteri di PA-019 nello strumento e la propagazione al gemello, erano entrati nel commit senza comparire in alcun microstep. Sono stati registrati in MS-157 in forma additiva, perché la convenzione vieta di riscrivere una voce committata. Ne è nata la voce di PA-003 sul presidio che manca: nessuno dei sette controlli prima di un commit chiede se un fronte operativo abbia prodotto la propria pagina, quindi la completezza dipende da chi se ne ricorda, ed è la stessa forma del buco che `check-copie-modelli.py` ha chiuso il 2026-09-17.

Il fronte non cambia e resta PA-020, cioè il rilievo geometrico della stanza, unico lavoro di progetto eseguibile mentre PA-012 è aperta. Resta da aggiornare `.claude/context/current-work.md`, il cui fronte attivo è ancora la ricostruzione dell'ambiente, che è chiusa: è una scheda di contesto e la modifica è stata proposta all'utente invece di essere applicata.

## 2026-09-21, coda - Tre direzioni nuove dall'utente, e una lacuna della fase 2 colmata

Commit di partenza: f3ce521.

File toccati: `docs/30-stanza/30-modellazione-e-simulazione.md` con la sezione nuova su come si ottiene la geometria; `docs/PENDING-ACTIONS.md` con PA-020 e PA-021 aperte e PA-012 rifondata sui requisiti nuovi; `tools/check-pending-actions.py` esteso alle due voci nuove; `.claude/context/roadmap.md` con il rilievo geometrico accanto alla quarta priorità e la distinzione fra i due report LaTeX.

Motivo. Conversazione di indirizzo, non lavoro operativo: nessun comando è stato eseguito sulla macchina e non c'è alcun microstep. L'utente ha aperto tre fronti insieme, cioè il rilievo tridimensionale della stanza da fotografie o scansione, una interfaccia audio per registrare batteria elettronica e chitarra elettrica con missaggio dal vivo in Ardour e un mixer, e un report in LaTeX sul gain staging allineato al template.

La lacuna che la prima domanda ha scoperto. La pagina della fase 2 prescriveva che cosa il modello geometrico debba contenere e con quale strumento si costruisca, e taceva su da dove escano le dimensioni. La sezione nuova descrive le quattro vie, cioè metro laser, fotogrammetria, scansione LiDAR e il suo equivalente Android, e fissa i due punti che decidono se il rilievo faccia risparmiare tempo o lo faccia perdere: una scansione è un riferimento su cui ricalcare un modello a poche facce e non il modello, perché a valle servono piani a cui assegnare un assorbimento e non una nuvola di triangoli; e l'errore da temere non è quello casuale su una quota ma la deriva di scala, che sposta tutte le frequenze modali nella stessa direzione e si presenterebbe come un disaccordo sistematico fra Octave e REW, cioè come un errore di modellazione invece che di rilievo.

Il ridimensionamento della precisione, che è la parte utile. Il primo modo assiale su quattro metri cade attorno a 42,9 Hz, e cinque centimetri di errore lo spostano di circa mezzo hertz: il centimetro basta e il millimetro non serve. La verifica di scala con tre o quattro distanze prese col metro laser costa dieci minuti e va scritta con i numeri.

Il cambio di natura di PA-012. Non è più la scelta di una interfaccia da misura che serva anche a registrare, ma la scelta di una catena di ingresso multicanale di cui la misura è il caso più semplice. Tre punti tecnici che le comparative comuni saltano sono stati scritti nella voce: l'impedenza di ingresso, perché un pickup passivo va in un ingresso strumento attorno al megaohm e non in un ingresso di linea; il numero di ingressi, che la lista dichiarata porta ad almeno cinque e nella pratica a otto, salvo che il modulo della batteria esponga una uscita USB multitraccia conforme alla classe audio; e la topologia, che sono tre strade distinte fra interfaccia multicanale, mixer analogico sommante e mixer digitale che è anche interfaccia, dove il vincolo di conformità alla classe audio pesa soprattutto sulla terza.

La separazione fra i due progetti, dichiarata perché altrimenti questo repository assorbe lavoro non suo. Interfaccia, mixer e gain staging appartengono a `home-recording-training-mixing-setup`; questo progetto ne consuma il solo requisito dell'ingresso microfonico con phantom. La proposta sul pacchetto `latex` è di istanziarlo là e non qui, lasciando intatto l'innesco dichiarato nella roadmap per il report dei monitor alle fasi 4 e 5.

Le risposte, arrivate nella stessa sessione. Otto ingressi simultanei, scelti con margine e non al minimo. Nessun tetto di spesa dichiarato, quindi la ricerca dovrà presentare i candidati per fascia dichiarando che cosa si guadagni salendo, con il rischio accettato di una raccomandazione meno netta. Dispositivo Android per la scansione, di modello ancora da dichiarare, che è il dato che decide se la via della scansione sia praticabile o se degradi a fotogrammetria. Pacchetto LaTeX istanziato in entrambi i progetti.

L'istanziazione è stata eseguita ed è MS-153, con ADR-022 che registra la decisione e la mia obiezione superata. Sette file per progetto, copiati byte per byte dal modello; la distribuzione TeX non è installata perché è user-local e condivisa, quindi è un atto separato. Nel farlo ho introdotto due difetti nel `.gitignore` e ne ho corretti entrambi prima del commit: un `*.pdf` globale, che contraddice la ragione per cui in questo progetto i pattern per tipo di documento sono ancorati alla radice, e la copia istanziata di `tex-packages.txt`, che cadeva sotto `/*.txt` con una ironia particolare, dato che il commento in testa a quel file cita proprio la copia modello dello stesso file come esempio del problema opposto. Il metodo che li ha colti vale più dei due casi: dopo una copia di file, l'elenco di ciò che si è copiato va confrontato con ciò che git vede, perché la differenza fra i due è l'insieme dei file che il `.gitignore` nasconde in silenzio.

Una misura non cercata nel gemello. Il suo `.gitignore` porta ancora i pattern per tipo in forma globale, e `git status --ignored` dice che là sono nascosti quattro elementi che dovrebbero essere versionati, fra cui la cartella dei modelli `_notes` e due file di testo dei pacchetti. Non l'ho corretto, perché ancorare quei pattern cambierebbe la convenzione di un altro repository e farebbe entrare quattro elementi nel suo indice: è una decisione dell'utente, e nel gemello ho aggiunto la sola negazione minima per la copia istanziata.

I due dati mancanti sono arrivati nella stessa sessione e hanno chiuso le rispettive voci. Il dispositivo è un Samsung Galaxy S25 Ultra: niente sensore di profondità dedicato, per quanto risulta e con la verifica dichiarata come da fare sul dispositivo, ma ARCore dà comunque scala metrica perché combina le immagini con i sensori inerziali, quindi la scansione non degrada a fotogrammetria pura. Il limite vero è un altro e riguarda questa stanza in particolare: le applicazioni che producono planimetrie assumono un soffitto piano, e qui il soffitto è spiovente, cioè proprio la caratteristica da cui dipende il comportamento modale. La via scelta è ibrida, con il telefono per la disposizione degli arredi e il metro laser per il guscio e la pendenza, e il modello si ricalca in Blender usando la prima come sagoma e le seconde come vincoli.

La batteria elettronica non è ancora stata acquistata, e questo cambia la natura del problema invece di lasciarlo aperto: il modulo non è un vincolo da subire ma una variabile da progettare insieme all'interfaccia, perché un modulo con uscita USB multitraccia conforme alla classe audio non occupa ingressi e permette di registrare la batteria per pezzi invece che in stereo già sommato. Le due scelte si condizionano e vanno fatte insieme.

Un chiarimento pratico dato all'utente e registrato perché ha valore diagnostico: le cuffie si possono collegare al jack frontale del case, che sulla scheda è un connettore distinto da quello posteriore e compare come porta separata. Se il profilo analogico diventa disponibile, la prova dimostra insieme che la catena audio funziona e che il cavetto interno del pannello frontale è innestato; se resta non disponibile non prova che la scheda sia muta, perché quel cavetto può semplicemente non essere collegato dentro il case, e in quel caso si riprova sul jack posteriore.

La catena audio è verificata e PA-019 è compiuta per la parte di uscita, ed è MS-154 con MS-155. Collegate le cuffie al jack analogico posteriore, i profili analogici sono passati da non disponibili a disponibili e PipeWire è passato da solo all'uscita analogica: l'assenza di schede misurata in MS-146 descriveva fedelmente una presa vuota e non un guasto. Il tono è stato udito, l'ordine dei canali è corretto e la simmetria fra i canali non presenta alcuno scarto, né nel sink né su alcun controllo del mixer.

Due errori miei nella conduzione delle prove, entrambi registrati. La prima riproduzione è stata mandata mentre l'utente era alla postazione Windows e le cuffie erano sulla macchina Ubuntu, quindi ha suonato in una stanza vuota. La prima verifica dell'ordine dei canali è stata lanciata mentre la prova precedente era ancora in esecuzione, e le due hanno suonato insieme producendo un risultato che sembrava incoerente ed era la loro somma: da qui la regola che lo stato di una riproduzione si legge e non si deduce dal tempo che si crede passato. La forma che risolve il problema dell'ordine dei canali è dichiarata in MS-155: o un segnale che dichiari il proprio nome, o una sequenza con una pausa iniziale dichiarata.

Il criterio sui gruppi del processo audio è stato riformulato invece che spuntato, perché era scritto male: quel processo appartiene al gestore di servizi dell'utente, che sopravvive al logout grafico finché esiste una sessione qualsiasi, comprese le connessioni SSH, quindi solo un riavvio lo rinnova. Non è un requisito di funzionamento, e la prova è che la catena funziona senza.

## 2026-09-21 - La fase 11 chiude la procedura, e il confronto trova tre cose che nessuno stava cercando

Commit di partenza: 7f71c20.

File toccati: `docs/OPERATIONS-LOG.md` con i microstep da MS-144 a MS-147 e due righe nuove nell'indice delle voci superate; `docs/10-ambiente/fotografia-macchina-post-reinstall.md`, nuovo, prescrittivo con la propria sezione di troubleshooting; `docs/10-ambiente/installazione-pulita-26-04.md` con la fase 11 dichiarata eseguita, il comando di censimento dei prefix corretto e una previsione ritirata; `docs/PENDING-ACTIONS.md` con PA-018 e PA-019; `tools/check-pending-actions.py` esteso a sei voci che taceva; i due indici `docs/README.md` e `docs/10-ambiente/README.md`; `.claude/memory/decisions.md` con ADR-021; le schede di stato. Fuori dal versionamento, `_notes/fotografia-post-reinstall-2026-09-21/` con i ventinove file della raccolta.

Motivo. L'utente ha chiesto di riprendere dal file di ripresa e di procedere lungo la roadmap documentando tutto. Il fronte indicato era la fase 11, cioè la fotografia finale della macchina e il confronto con quella della fase 0, sbloccata dalla chiusura della fase 8 del 2026-09-17.

Che cosa è andato come previsto. La raccolta ha prodotto ventinove voci, nessuna vuota, ed è stata portata sulla postazione con le impronte confrontate alle due estremità. Il confronto conferma le voci attese: sistema dalla 25.04 alla 26.04.1 LTS, direttiva di aggiornamento su `lts` e verificata in vigore dalla risposta del comando invece che dalla lettura del file, dispositivi audio identici, e soprattutto `/home` con l'identificativo univoco invariato, che è la prova della conservazione dei dati e l'unica affermazione dell'intera procedura che non si poteva verificare mentre la si faceva.

Che cosa non era previsto, ed è la parte che ha occupato la giornata. Tre scarti. Il repository di WineHQ è rimasto configurato sulla macchina dopo l'annullamento di MS-142, e nel suo contenuto c'era la causa prima che MS-141 dichiarava di non avere isolato: WineHQ non pubblica alcuna metà a 32 bit per Ubuntu 26.04, verificato sul file `Release` di quattro suite, quindi l'esclusione ottava della sottofase 8.6 diventa una proprietà di un repository invece di un comportamento di una macchina. Ne è nata ADR-021 e la decisione sul residuo è PA-018. La catena audio letta da SSH riporta l'assenza di schede, e le due cause sono state isolate, cioè il posto tenuto dallo schermo di accesso e i gruppi mancanti in un processo nato prima di MS-077: la misura non è informativa e la verifica vera è PA-019. Un mio comando di censimento, riprodotto alla lettera dalla raccolta di quattordici giorni prima per poterla confrontare, riportava due prefix su sette, perché il suo limite di profondità era una assunzione sul terreno e il terreno era cambiato.

Un difetto trovato mentre si scriveva, e corretto. Lo strumento delle azioni differite elencava tredici voci su diciannove e taceva su tutte quelle aperte dopo il 15 settembre, violando la regola che il suo stesso docstring enuncia. È MS-147, e la parte generalizzabile è che un controllo che elenca non può segnalare la propria incompletezza, perché una voce assente non lascia traccia nella sua uscita.

Un attrito di sessione che vale registrare perché si ripeterà su questa postazione. I documenti lunghi in italiano non si possono scrivere con un heredoc passato alla shell, perché ogni apostrofo interrompe la citazione del wrapper e il comando termina con `unexpected EOF`. Costa due tentativi prima di capirlo. La forma che funziona è scrivere il contenuto con lo strumento di scrittura dei file, oppure passarlo a uno script Python scritto a parte, che è la via usata per tutte le modifiche a file con fini riga CRLF di questa giornata.

Seconda parte della giornata, dopo il commit `43747fc`. PA-017 è stata eseguita e chiusa, ed è MS-148 per il prerequisito, MS-149 per la corsa e MS-150 per la correzione della pagina che ne è uscita. I due residui sotto `/home` sono stati cancellati dopo avere verificato per conteggio che i prefix fossero integri e che la loro ridondanza vivesse anche nel punto di ripristino del 17 settembre, liberando trentacinque gigabyte. L'utente ha scelto la copia piena indipendente invece dell'incrementale, con il criterio che il punto precedente fotografa uno stato intermedio che nessuno vorrebbe ripristinare. Il secondo punto pesa 18 214 821 888 byte, dichiara `Success`, è stato riletto montandolo con tredici impronte e quattro conteggi coincidenti, e sta su `J:` con le impronte verificate alle due estremità.

La correzione che ne è nata vale più della corsa. L'intera procedura Veeam è stata eseguita da una sessione SSH ordinaria senza `sudo`, compresi l'avvio del lavoro e il montaggio del punto, perché l'utente appartiene al gruppo `veeam`. La pagina prescrittiva affermava il contrario, cioè che rimedio non ce ne fosse e che ogni passo fosse privilegiato, e quella affermazione è stata ritirata: era vera nella sessione in cui fu scritta, che era nata prima dell'installazione del pacchetto e quindi non portava il gruppo appena creato. È la terza occorrenza in dodici giorni della stessa forma, dopo la quarta causa della regola sul contesto di shell e la prima causa di MS-146, e la regola generale è stata scritta là dove la si rileggerà: dopo una installazione che tocca utenti, gruppi o variabili d'ambiente, la prima verifica si fa da una sessione aperta dopo.

Terza parte della giornata, dopo il commit `f2405fc`. PA-018 è compiuta: il file di sorgenti di WineHQ e la sua chiave sono stati rimossi dalla macchina dall'utente, dopo avere accertato che la chiave fosse referenziata dal solo file che spariva con essa e che nessun pacchetto di quella provenienza fosse installato. Lo stato dopo è verificato: tre sorgenti, cartella delle chiavi vuota, nessun riferimento a `winehq` sotto `/etc/apt/`, `winehq-stable` non più conosciuto da apt, e i sette pacchetti Wine della distribuzione intatti alla `10.0~repack-12ubuntu1` con il prefix a 32 bit che esegue a stato zero. È MS-151.

La consegna di quei comandi ha però prodotto un errore mio che vale più della voce che chiudeva, ed è MS-152. Il blocco era per la postazione Windows e si apriva con `ssh -t studio`, con una riga di prosa che lo dichiarava; l'utente lo ha incollato in un terminale già aperto sulla macchina di destinazione, dove quell'alias non esiste, e `ssh` ha risposto tre volte che non risolveva il nome. Nessun danno, perché nulla è stato eseguito. Il punto è che la prescrizione della regola era stata rispettata: la quinta causa della sezione sul contesto di shell chiede che un blocco con `ssh` dichiari di essere per la macchina di partenza, e lo dichiarava. Il pezzo mancante è che una dichiarazione scritta accanto al blocco non viaggia con il blocco, perché chi copia copia il riquadro e non il paragrafo, che è la stessa ragione per cui la terza causa vuole il `cd` dentro il blocco. La correzione va al template ed è una voce nuova di PA-003: la forma predefinita per il lavoro su una macchina remota è quella che si esegue su quella macchina, senza `ssh`, e la forma con `ssh` si consegna solo a chi ha dichiarato di trovarsi sulla macchina di partenza, con la dichiarazione dentro il blocco come commento.

Stato dei fronti a fine giornata. La procedura di installazione pulita è chiusa in tutte e dodici le sue fasi, PA-017 e PA-018 sono compiute. Il fronte successivo è PA-019, cioè la verifica della catena audio da una sessione grafica attiva sulla console, che richiede la presenza fisica dell'utente e non è automatizzabile per costruzione. Restano PA-016 sui due punti residui del riallineamento al template, PA-003 con una voce in più da oggi, e la fase 6 bloccata da PA-012, che è un acquisto e non lavoro.

## 2026-09-17, sera - La fase 8 si chiude: WineHQ provato, fallito, annullato e documentato

Commit di partenza: 0824a4c.

File toccati: `docs/OPERATIONS-LOG.md` con i microstep da MS-136 a MS-143; `docs/10-ambiente/architettura-ambiente-wine.md`, nuovo, con i diagrammi; `docs/10-ambiente/README.md`; `docs/PENDING-ACTIONS.md` con PA-017; le schede di stato; le copie di entrambe le pagine nel progetto gemello.

Motivo. L'utente ha chiesto di andare fino in fondo sulla sottofase 8.6 e di avere una documentazione che permetta di ripercorrere ogni passo e di capire perché il sistema funziona, con un diagramma dell'architettura. Entrambe le cose sono state fatte, e la prima ha avuto esito negativo.

L'ottava e ultima causa del rifiuto dei GLL da parte di EASE Focus era la provenienza dei pacchetti di Wine. È stata provata davvero: repository WineHQ aggiunto, pila della distribuzione rimossa, `winehq-stable` alla 11.0 installato, poi il ramo staging alla 11.16. Nessuno dei due popola il lato a 32 bit dei prefix su questa macchina, e tutti i programmi del progetto sono a 32 bit. Sette prove, con e senza display, su prefix migrati e creati da zero, sempre lo stesso esito. Il tentativo è stato annullato e la macchina è tornata ai pacchetti della distribuzione; i tre prefix a 64 bit sono stati ripristinati dall'archivio preso prima della sostituzione, con conteggi di file identici a quelli misurati dentro il backup Veeam; i quattro programmi sono stati riaperti tutti insieme sullo stesso display.

La lezione di metodo che resta, e che vale oltre questo caso. L'archivio dei prefix preso prima di toccare qualcosa è servito per davvero, e il suo costo era stato di quattro minuti: è la seconda volta nella stessa giornata che una precauzione presa prima ha reso reversibile un passo, dopo il backup di macchina. E la sequenza che ha reso la prova onesta è stata ispezionare il pacchetto prima di installarlo, il che ha anticipato di un'ora la scoperta del nuovo WoW64 e ha permesso di sapere che cosa si stava rischiando invece di scoprirlo dopo.

Tre ritiri sono registrati, tutti miei. L'attribuzione del messaggio sulla modalità wow64 sperimentale al contatto con Wine 11, smentita dai prefix ripristinati che non l'hanno mai incontrato. L'uso di `pkill -f` con un motivo presente nella riga di comando della sessione remota, che ha ucciso la sessione stessa, ripetuto due volte. E la rilettura dello stato di uscita alla fine di una pipeline invece che del comando, anch'essa ripetuta.

Che cosa resta. La fase 11, cioè la fotografia finale della macchina, ora sbloccata. PA-017 per il secondo backup, con il prerequisito di cancellare prima i trentacinque gigabyte di residui del tentativo. PA-016 per la re-istanziazione di `git-identity-and-repo.md`. PA-014 per il GLL dei monitor.

## 2026-09-17, chiusura - Backup di macchina chiuso, procedura resa portabile, riallineamento al template

Commit di partenza: aaf74ea.

File toccati in questa seconda metà della giornata: `docs/OPERATIONS-LOG.md` con i microstep da MS-128 a MS-135; `docs/10-ambiente/veeam-agent-linux.md`, riscritto in forma parametrica e portato da 152 a oltre 430 righe, più la sua copia nel progetto gemello; `docs/PENDING-ACTIONS.md` con PA-011 chiusa, PA-015 chiusa, PA-003 riscritta e PA-016 aperta e in gran parte compiuta; `tools/check-pending-actions.py`; `CLAUDE.md`; e nel template `.gitignore` e `.claude/rules/git-commands-format.md`.

PA-011 è chiusa dopo sette giorni. L'ordine dei passi è stato quello che la voce prescriveva, cioè prima si finisce di installare e poi si fa il backup, e il criterio di completamento non è stato interpretato al ribasso: l'archivio è stato riletto montandolo e confrontandolo, non soltanto prodotto. Tre limiti restano dichiarati invece di essere taciuti, cioè la destinazione provvisoria, la cifratura rinviata con motivazione e l'assenza di una immagine avviabile.

Due direttive dell'utente hanno cambiato il modo di lavorare, e sono la parte di questa giornata che sopravvive al fronte. La prima è che ogni fronte operativo produca, oltre ai microstep, una procedura replicabile con i soli comandi e il troubleshooting: era stata soddisfatta il 2026-09-16 e non più oggi, ed è ora scritta come obbligo in `CLAUDE.md` invece di dipendere dalla mia attenzione. La seconda è che quella procedura serva su qualunque macchina Linux e non solo su questa, e ha prodotto la riscrittura parametrica della pagina, con i valori da sostituire raccolti in un blocco unico e le tre decisioni che cambiano da macchina a macchina dichiarate accanto.

Il presidio che ne discende è però debole e lo dichiaro: è una riga in un file che va letto, non un controllo che fallisce. Il presidio forte sarebbe uno strumento che si accorge che un fronte operativo ha prodotto microstep senza toccare alcuna pagina prescrittiva, e non esiste. È lo stesso schema di PA-015, che oggi si è chiusa proprio perché una convenzione era stata trasformata in una guardia meccanica.

Tre errori miei sono registrati nei microstep e non nascosti. Un comando consegnato senza dichiarare da quale macchina andasse eseguito, che è MS-126 ed è diventato la quinta causa nella regola sul contesto di shell, portata anche al template. Una affermazione sul deposito dedotta da un `ls` invece che misurata con il comando del programma, ritirata in MS-128. E una affermazione su che cosa riceva chi clona il template, ereditata da PA-003 e da me ripetuta, smentita da `git ls-files` in MS-130. A queste si aggiunge un percorso Windows corrotto in caratteri di controllo mentre scrivevo la chiusura di PA-011, trovato e riparato dentro MS-135.

Il fronte torna alla sottofase 8.6, cioè all'import GLL di EASE Focus, che è l'unico criterio di uscita della fase 8 ancora non soddisfatto e ha un solo candidato residuo, cioè il passaggio ai pacchetti ufficiali di WineHQ. La decisione è dell'utente e oggi è meno rischiosa di due giorni fa, perché lo stato della macchina è recuperabile.

## 2026-09-17 - Ricognizione prima del backup, un comando senza punto di esecuzione, e lo scarto dal template riaperto

Commit di partenza: aaf74ea.

File toccati: `docs/OPERATIONS-LOG.md` con MS-126, MS-127, MS-128 e MS-129; `docs/PENDING-ACTIONS.md` con PA-016 aperta e in gran parte chiusa lo stesso giorno, PA-015 chiusa e PA-003 riscritta; `CLAUDE.md`; `.claude/PROJECT-SYSTEM.md`; quattro regole sotto `.claude/rules/`, di cui una nuova; la skill `studio-didattico`; l'agente `security-auditor`; i quattro strumenti tipografici sotto `tools/` e i loro modelli; i due controlli nuovi `check-copie-modelli.py` e `check-catalogo.py`; sei pacchetti di modelli sotto `.claude/templates/`; questo file.

Il riallineamento al template è stato eseguito oggi e non rimandato. Avevo proposto di rimandarlo a dopo la chiusura di PA-011 per non mescolare due giri di lavoro, l'utente ha ripetuto l'istruzione, e la sua decisione supera la mia proposta: la separazione fra i due giri resta comunque netta, perché il backup non era ancora partito quando il riallineamento è cominciato. Il racconto è in MS-129 e la misura che lo ha preceduto in MS-127.

Motivo. La sessione si è aperta con la skill `riprendi`, e la verifica è uscita pulita: l'impronta del 2026-09-16 descriveva il presente e i due file modificati nell'albero erano quelli attesi. Il fronte è PA-011, cioè il backup di macchina, e prima di creare il lavoro ho misurato lo stato dell'agente invece di fidarmi del comando scritto nel file di ripresa.

Due cose meritano il meta-stato e non solo il registro. La prima è che il primo comando consegnato è fallito per una causa che non sta nel comando: era scritto per la postazione e si apriva con `ssh -t studio`, e l'utente lo ha incollato in un terminale già aperto sulla macchina di destinazione, dove quell'alias non esiste. È una quinta causa rispetto alle quattro che il template sta censendo in queste ore nella regola sul formato dei comandi, e riguarda la macchina invece dello stato di una shell sulla stessa macchina. Vale la pena portarla al template quando si chiude PA-016.

La seconda è che l'utente ha chiesto se stessi tracciando, e la risposta onesta era no: fino a quel momento questa sessione aveva prodotto misure e nessun file, cioè esattamente lo stato che `chat-non-e-memoria.md` esiste per impedire. Il presidio previsto dalla regola, cioè la riga che dichiara quali file sono stati scritti, era assente dalle prime due risposte, ed è così che la sua assenza si nota. Il debito è stato pagato nello stesso giro.

Lo scarto dal template è stato misurato su domanda dell'utente e non chiuso: sei commit dal 2026-09-15, fra cui una regola che qui non esiste e un paragrafo nuovo in una regola che qui si carica sempre. È PA-016, ed è deliberatamente rimandata a dopo la chiusura di PA-011 per non mescolare due giri di lavoro.

## 2026-09-16, chiusura - Allineamento al template per la ripresa di sessione

Commit di partenza: 9f716f8.

File toccati: `tools/verifica-ripresa.py` e `.claude/skills/riprendi/`, nuovi e istanziati dal template; `.claude/PROJECT-SYSTEM.md`, riportato identico a quello del template; `CLAUDE.md`, con la procedura di ripresa nella forma nuova; `_notes/RESUME-PROMPT.md`, rinominato dal minuscolo e riscritto; schede di stato riallineate ad `9f716f8`.

Motivo. Il template ha introdotto un presidio che questo progetto non aveva: una impronta dello stato di git registrata come ultimo atto della sessione e verificata come primo atto della successiva. Serve a distinguere un file di ripresa aggiornato da uno che non lo è, che dall'esterno hanno lo stesso aspetto, e a dire che cosa una sessione caduta a metà non ha scritto. La prima corsa dello strumento, ancora senza impronta, ha comunque trovato subito uno scarto reale, cioè lo snapshot fermo a `ab8e506` mentre HEAD era già ad `9f716f8`.

Che cosa resta divergente dal template e non è stato portato qui: la skill `gate-pacchetti`, che riguarda l'adozione dei pacchetti opzionali e non il tracciamento, e che verrà istanziata se e quando servirà.

Come si chiude senza produrre un falso positivo, scoperto usando il presidio la prima volta e scritto qui perché altrimenti si ripete l'errore a ogni chiusura. Lo strumento pretende che lo snapshot di memoria dichiari esattamente `HEAD`, senza tolleranza per il commit padre. Aggiornare lo snapshot e poi committarlo lo rimette indietro di uno, perché il commit che lo porta è successivo a quello che dichiara, e la cosa si ripete all'infinito. La sequenza che funziona è quindi: l'utente committa tutto il lavoro, poi si aggiorna lo snapshot perché dichiari il commit appena fatto, e lo si lascia non committato; l'impronta registra insieme il commit e la forma dell'albero, quindi quel singolo file modificato è parte della fotografia e non una anomalia. La sessione successiva lo trova come atteso e lo committa insieme al proprio lavoro. Verificato: con lo snapshot committato il controllo esce con codice 1 e segnala la divergenza, con lo snapshot aggiornato e lasciato sul posto esce con codice 0 e dichiara nessuna divergenza.

## 2026-09-16 - Veeam allestito, il livello di volume escluso per misura, conoscenza estratta in una pagina

File toccati: `docs/OPERATIONS-LOG.md` con MS-117, MS-118, MS-119, MS-120, MS-121 e MS-122; `docs/10-ambiente/veeam-agent-linux.md`, nuovo; `docs/10-ambiente/README.md`; `docs/PENDING-ACTIONS.md`; `tools/check-pending-actions.py`; schede di stato.

Esito. La discrepanza di PA-011 è chiusa leggendo l'altro progetto: l'esperienza esisteva, con ripristino reale collaudato, e viveva in un censimento hardware invece che nella cartella della strategia di backup. L'agente è installato. Il backup a livello di volume è però escluso per misura su questa macchina, e sono cadute due strade in sequenza: la variante senza modulo non lo sa fare su partizioni semplici perché si appoggia agli istantanei di LVM, che qui non c'è, e i due moduli del kernel esistenti non compilano contro il 7.0 perché usano funzioni e strutture rimosse.

Due errori di forma miei, registrati. Un comando con redirezione dato come primo contatto con un programma sconosciuto ha nascosto la richiesta di accettazione della licenza, facendo sembrare bloccato un comando che aspettava una risposta. E un comando che concatenava tre operazioni di `apt` ha fatto ripetere tre volte la stessa compilazione fallita, allungando l'uscita senza aggiungere informazione.

Su richiesta esplicita dell'utente la conoscenza è stata estratta in una pagina prescrittiva, `docs/10-ambiente/veeam-agent-linux.md`, scritta per essere riusabile anche in `home-lab-cybersec-networking`, dove la stessa conoscenza manca.

Resta da creare il lavoro a livello di file, eseguirlo, trasferirlo su J: e provarne il ripristino.

## 2026-09-15, quinta parte - ARTA installato, fase 8 verificata, backup fissato e rimandato a domani

File toccati: `docs/OPERATIONS-LOG.md` con MS-116; `docs/PENDING-ACTIONS.md` con PA-013 e PA-014 e con l'aggiunta a PA-011; `tools/check-pending-actions.py`; `docs/10-ambiente/installazione-pulita-26-04.md` e `docs/10-ambiente/wine-corredo-progetto-stanza.md`; schede di stato.

Esito. La sottofase 8.7 è chiusa: ARTA 1.7.1 installato nel prefix `arta64`, che si apre, con il limite della modalità dimostrativa misurato invece che rimandato. Il controllo di uscita della fase 8 è stato eseguito aprendo i cinque programmi tutti insieme, il che prova che i quattro prefix convivono, e passa in quattro criteri su cinque.

Tre decisioni dell'utente registrate. La destinazione del backup è la radice dell'SSD esterno T7, dichiaratamente provvisoria in attesa del NAS domestico tracciato in un altro progetto. L'ordine è prima finire di installare e poi il backup. E i comandi git si consegnano d'ora in poi con il proprio `cd` e nel solo blocco PowerShell, cosa scritta nella regola invece che ricordata.

Il disco J: è stato staccato dall'utente in corso di sessione e tornerà domattina, quindi il backup slitta a domani; la condizione è ora verificata dallo strumento e non dalla memoria.

## 2026-09-15, seconda parte - L'interfaccia guidata da remoto, e il blocco nuovo sull'importazione dei GLL

Commit di partenza: l'ultimo fatto a mano dopo la prima parte.

File toccati: `docs/OPERATIONS-LOG.md` con MS-111 e MS-112; `docs/10-ambiente/wine-troubleshooting.md` con una scheda nuova sull'automazione dell'interfaccia sotto Wayland; `docs/10-ambiente/wine-corredo-progetto-stanza.md` e `docs/10-ambiente/installazione-pulita-26-04.md`, corretti sul ruolo della cartella dei GLL e sul blocco corrente; schede di stato e `_notes/resume-prompt.md`.

Esito della prima metà. Le due verifiche in interfaccia che restavano sulla sottofase 8.6 sono state rese eseguibili da remoto, cosa che prima si dava per impossibile senza la presenza dell'utente davanti allo schermo. `xdotool` da solo non basta, perché la sessione è Wayland e le finestre di Wine vivono dentro XWayland: le interrogazioni rispondono tutte come previsto e l'iniezione di clic e tasti non arriva, che è un fallimento che riporta successo. La via che funziona è un server X privato con `Xvfb`, dove non esiste compositore a possedere l'input, e lì la prima azione ha funzionato al primo colpo. È MS-111, con due trappole registrate, cioè il comando che uccide la propria shell e gli acceleratori da tastiera incostanti.

Esito della seconda metà, che è un blocco e va detto come tale. L'ipotesi di MS-110 sul database è confermata: il catalogo dei modelli si alimenta per importazione e non copiando file, e la cartella su `Z:` è la sorgente e non la posizione di lettura. L'importazione però rifiuta ogni file provato, compreso un modello che l'installatore stesso del programma ha depositato nel prefix, il che esclude l'età del database e la versione del formato. Quattro cause sono state escluse per misura, cioè un modulo mancante, il servizio di database, i file e la libreria dei certificati. La traccia del caricamento delle librerie isola un solo evento pertinente, il provider di firma digitale `dssenh.dll` che rifiuta i flag richiesti, ed è una ipotesi forte ma non una prova. È MS-112.

Esito della terza parte, che è un ritiro. Il provider è stato sostituito con la libreria originale di Windows presa dalla postazione, in entrambe le architetture e con un override dato sulla riga di comando per poter annullare l'esperimento: il rifiuto di flag scompare, quindi la sostituzione ha funzionato come sostituzione, ma l'importazione fallisce identica. La crittografia è quindi esclusa per misura e l'ipotesi di MS-112 è ritirata, con il prefix riportato allo stato precedente. È MS-113, dove sono registrate anche due osservazioni non cercate, cioè che la preferenza sul riquadro della newsletter non è stabile fra un avvio e l'altro e che il programma non offre alcun registro diagnostico.

Esito della quarta parte, che è un doppio restringimento. Un modello GLL pubblicato nel gennaio 2026, scaricato dal sito di un costruttore, è rifiutato come quelli del 2016 e del 2022, quindi l'età del modello non discrimina; e le tre sole librerie native del programma non importano alcun redistributabile di Visual C++, quindi quel candidato cade a sua volta. Il lettore dei modelli risulta essere codice gestito, il che spiega perché il registro di Wine non riporti errori di caricamento. È MS-114.

Resta un solo candidato, cioè la versione di Wine, che sulla macchina è quella dei repository della distribuzione invece dei pacchetti ufficiali di WineHQ. È una decisione sull'ambiente e non una prova rapida, perché le due provenienze non si mescolano, quindi va posta all'utente prima di essere eseguita.

Una modifica di convenzione, chiesta dall'utente il 2026-09-15 e resa vincolante invece che ricordata: i comandi git per un repository diverso da quello aperto nella sessione si danno sempre con il proprio `cd` in testa al blocco. La regola `.claude/rules/git-commands-format.md` lo prescrive ora esplicitamente.

## 2026-09-15, prima parte - EASE Focus si apre: GDI+ era la causa, e i 451 MB non vanno copiati

Commit di partenza: ab8e506.

File toccati: `docs/OPERATIONS-LOG.md` con MS-110; `docs/10-ambiente/wine-corredo-progetto-stanza.md`, `docs/10-ambiente/installazione-pulita-26-04.md` e `docs/10-ambiente/wine-troubleshooting.md`, che porta una scheda nuova sul fallimento dentro `System.Drawing`; `.claude/memory/index.md`, `.claude/context/current-work.md` e `.claude/context/roadmap.md`, riallineate al commit corrente; `_notes/resume-prompt.md`.

Esito. L'ipotesi lasciata aperta da MS-109 era giusta: installato `gdiplus` nel prefix, EASE Focus 3.1.260 si apre. La catena delle dipendenze di questo programma sotto Wine è quindi misurata invece che ereditata, ed è `dotnet48` più `gdiplus`, mentre le altre tre prescritte dalla documentazione restano non installate e non assunte.

Tre accertamenti sono arrivati insieme all'avvio e nessuno era previsto in questa forma. Il primo risolve la domanda aperta in MS-107: l'installatore separato del servizio di database è superfluo, perché il programma avvia il servizio da sé otto secondi dopo la partenza. Il secondo è che quel servizio è una istanza di MongoDB, creata vuota al primo avvio e legata al solo indirizzo locale, il che rende plausibile che il catalogo dei GLL voglia una importazione invece di una cartella, e questa resta una ipotesi da decidere in interfaccia. Il terzo è che i 451 MB del database dei GLL non vanno copiati affatto, perché il prefix mappa `Z:` sulla radice del filesystem e la cartella è già visibile dov'è, con tutti e 221 i suoi file contati da dentro il prefix.

Un residuo va saputo riconoscere: l'elenco delle finestre riporta anche `Wine Debugger` e `Program Error`, che appartengono all'istanza fallita ieri e viva da oltre ventitré ore, non all'avvio di oggi.

La sottofase 8.6 non si chiude qui. Restano due verifiche che richiedono la presenza dell'utente davanti allo schermo, cioè il caricamento di un modello GLL dal percorso su `Z:` e l'osservazione di come il programma tratti il proprio database.

## 2026-09-14, ottava parte - EASE Focus installato e bloccato su GDI+, sessione chiusa

Commit di partenza: 62d5e43.

File toccati: `docs/OPERATIONS-LOG.md` con MS-108 e MS-109; `_notes/resume-prompt.md`, nuovo; schede di stato.

Esito. EASE Focus 3.1.260 è installato ma non si apre, e il blocco è stato circoscritto in due passaggi invece che in uno. Con il solo Mono falliva con `ArgumentException` dentro il costruttore di `System.Drawing.Icon`; installato `dotnet48` il messaggio cambia in `ExternalException: A generic error occurred in GDI+` mentre la catena delle chiamate resta identica. Il framework era quindi necessario ma non sufficiente, e la causa non è l'implementazione .NET della grafica ma GDI+ come Wine lo fornisce.

Va registrato che questo rovescia la diagnosi che avevo scritto in MS-108, dove avevo attribuito il fallimento all'incompletezza della libreria grafica di Mono: era plausibile e l'esperimento l'ha smentita. Il valore dell'aver installato una dipendenza alla volta si vede qui: installando in blocco tutte e quattro quelle prescritte dalla documentazione si sarebbe ottenuto lo stesso fallimento senza sapere quale componente avesse cambiato qualcosa.

Il candidato successivo è dichiarato come ipotesi e non come piano: sostituire GDI+ di Wine con la libreria originale di Windows tramite `winetricks -q gdiplus`. Se il programma si apre la causa era quella, se fallisce ancora la diagnosi riprende dalla catena delle chiamate.

La sessione si chiude qui e la ripresa è preparata in `_notes/resume-prompt.md`, con lo stato raggiunto, il blocco in tre righe, i comandi pronti e il prompt da incollare alla riapertura.

## 2026-09-14, settima parte - Sottofase 8.5 chiusa: VituixCAD funziona

Commit di partenza: 594e55c.

File toccati: `docs/OPERATIONS-LOG.md` con MS-106; `docs/10-ambiente/installazione-pulita-26-04.md` alla sottofase 8.5, propagato al gemello; schede di stato.

Esito. Il primo avvio riuscito ha prodotto centinaia di righe che nominano `mscorsvw.exe`, cioè il servizio con cui .NET precompila le proprie librerie dopo una installazione nuova. Non è un guasto e si esaurisce da sé: la verifica non è stata guardare il terminale, che non distingue un lavoro finito da uno bloccato, ma contare i processi. Nessun `mscorsvw` attivo, carico tornato a riposo, e il processo di VituixCAD vivo da oltre quindici minuti.

La sottofase 8.5 è quindi chiusa in tutti i suoi pezzi: prefix a 64 bit creato, programma installato, architettura reale accertata come AnyCPU con uno strumento scritto per l'occasione, runtime risolto con `dotnet48` dopo avere misurato che Mono non bastava, e primo avvio verificato. Il prossimo passo è la sottofase 8.6, cioè EASE Focus 3.1.260 con il servizio di database AFMG, seguita dalla copia dei 451 MB del database dei GLL, che è lavoro da riga di comando.

## 2026-09-14, sesta parte - Il prefix di VituixCAD, e la voce 2 del racconto didattico

Commit di partenza: c0262d1.

File toccati: `docs/OPERATIONS-LOG.md` con MS-100; `.claude/context/studio-didattico-master.md` con la voce 2; `.claude/context/refactor-02-il-prefix-non-e-una-cartella.md`, nuovo. Sulla macchina: creato il prefix `~/wineprefixes/vituixcad64`.

Motivo: l'utente ha chiesto che ogni dettaglio di ciò che sta accadendo venga spiegato, e questo è precisamente il bisogno che il livello didattico copre, distinto dal registro che dice che cosa è stato fatto e come è stato verificato.

Esito tecnico. Il prefix esiste, dichiara `#arch=win64` come deve, e non ha alcun runtime .NET: Mono assente, `Microsoft.NET` assente, e la cartella `gecko` che sembra un'installazione contiene soltanto un segnaposto. Né Mono né Gecko sono nel sistema, e `wine-mono` non è nei repository di Ubuntu, quindi Wine dovrà scaricarli; il sito risponde. La decisione fra Mono e `dotnet48` si prende al primo avvio del programma, che è il momento in cui Wine chiede da sé. È MS-100.

La voce 2 del racconto didattico generalizza i tre inciampi di questa sottofase in una sola diagnosi: la documentazione trattava il prefix come un percorso mentre è uno stato, ed è la stessa forma della voce 1, dove quattro architetture erano trattate come una. Il deep-dive entra nell'anatomia del prefix con gli output reali, spiega i cinque assi che lo caratterizzano compreso il wow64 sperimentale emerso ora, spiega che cosa siano Mono e Gecko e perché non stiano dentro Wine, e chiude con le quattro letture da fare prima di installare qualunque programma in un prefix nuovo.

Un guadagno di metodo registrato nella stessa voce: una inferenza marcata come tale in MS-085 è stata confermata cinque giorni dopo da una osservazione indipendente, e non lo sarebbe stata se fosse stata scritta come certezza.

## 2026-09-14, quinta parte - Il primo comando della 8.5 fallisce, e la fase 7 aveva lo stesso difetto

Commit di partenza: bcb5e86.

File toccati: `docs/OPERATIONS-LOG.md` con MS-099; `docs/10-ambiente/installazione-pulita-26-04.md` alla fase 7, propagato al gemello; `docs/PENDING-ACTIONS.md` con PA-003 precisata. Sulla macchina: creata `~/wineprefixes`.

Esito. Wine crea la cartella del prefix ma non quelle che la contengono, e `~/wineprefixes` non esisteva perché l'unico prefix della macchina, `~/.wine`, sta direttamente nella cartella dell'utente. Il difetto non era del mio comando soltanto: la fase 7 della procedura crea quattro prefix e non crea mai la cartella che li contiene, quindi sarebbe fallita al primo comando con un messaggio che parla di accesso e non di creazione. La fase 7 porta ora quel passo con la ragione accanto.

Corretta anche una affermazione di MS-098, scritta ieri su una lettura parziale: il template non è su `main` ma sul ramo `pacchetto-allineamento`, allineato con il remoto. Ne segue che la propagazione di PA-003 non si chiude con un commit ma con una unione, perché anche una volta committati quei file resterebbero su un ramo di lavoro.

## 2026-09-14, quarta parte - Il registro non diceva a che cosa servisse, e il pattern entra nel template

Commit di partenza: 5cc1dd9, con MS-095 e MS-096 non ancora committati.

File toccati: `docs/OPERATIONS-LOG.md` con MS-097 e MS-098 e con la sezione `Convenzione` estesa; nuova pagina `docs/90-riferimenti/tracciabilita-microstep.md`; `docs/README.md` e `docs/90-riferimenti/README.md` per i rimandi; `docs/PENDING-ACTIONS.md` con PA-003 aggiornata due volte; `CLAUDE.md`. Nel template, cioè in un altro repository: il pacchetto nuovo `.claude/templates/operations-log/` con tre file e la riga nel catalogo `PACKAGES.md`.

Motivo: l'utente ha rilevato che il registro racconta il come e la verifica ma non dice a che cosa serva ciascun intervento rispetto all'obiettivo, cioè due monitor da costruire, e ha chiesto che la lacuna fosse sanata anche per il passato. Ha poi chiesto che il registro esista nel template, perché ogni microstep di ogni progetto sia tracciato.

*La correzione retroattiva non poteva essere retroattiva nella forma ovvia.* Aggiungere un paragrafo a novantasei voci è vietato dalla convenzione del registro e sarebbe stato sbagliato comunque, perché produrrebbe un documento che sembra essere sempre stato completo. La forma adottata è additiva in due pezzi: il legame per il passato in una pagina che mappa sette blocchi di microstep sulla fase che servono, e per il futuro un obbligo scritto nella convenzione. Il settimo blocco dichiara di non servire alcuna fase, ed è la voce che rende onesta tutta la mappa.

*Una domanda dell'utente, con risposta verificata.* La convenzione di non riscrivere non fa perdere pezzi: lascia l'affermazione sbagliata leggibile accanto a quella che la corregge, ed è in uso, con sette ritiri espliciti nel registro. Non deriva dal template, verificato e non ricordato: `PROJECT-SYSTEM.md` non contiene alcuna occorrenza di `OPERATIONS-LOG` né di `microstep`, mentre prescrive `append-only` per il work log e per il registro delle decisioni. Il difetto reale della convenzione era un altro, cioè che una voce superata non sa di esserlo, e la correzione compatibile con la regola è un indice a parte, ora presente con sette relazioni ricavate dalle dichiarazioni delle voci stesse.

*Il pacchetto nel template, e la scoperta che lo accompagna.* Il registro è ora un pacchetto opzionale con README, modello e gate esplicito, compreso il gate negativo che ne evita l'abuso. Verificando `git status` in quel repository sono però emersi ventuno file modificati e quattro non tracciati, tutti non committati, e fra essi esattamente i file da cui MS-091 ha preso le versioni nuove. Ne discende una correzione di lettura: il template è avanti sul disco e non nella storia di git, quindi chi lo clonasse oggi non riceverebbe nulla di quel lavoro. È MS-098, e la propagazione resta non compiuta finché quel commit non esiste.

## 2026-09-14, terza parte - La sottofase 8.4 non si esegue, e la cartella di lavoro prende posto

Commit di partenza: 5cc1dd9.

File toccati: `docs/OPERATIONS-LOG.md` con MS-095 e MS-096; `docs/10-ambiente/installazione-pulita-26-04.md` alla sottofase 8.4, riscritta e propagata al gemello; `docs/50-progettazione/60-simulazione-finale-akabak.md` per la radice di lavoro; schede di stato. Sulla macchina: creata `~/Documents/AkabakProjects` e corretta la chiave `InitialDir` nel prefix.

*Sulla 8.4, il punto non è che estrarre fosse inutile ma che fosse dannoso.* Gli esempi erano già nel prefix, nella cartella che la chiave `ExamplePath` dichiara, cioè quella che il menu `File/Open Example` apre. Estrarne una seconda copia in `~/AkabakProjects/esempi` avrebbe prodotto 159 MB in un percorso che il programma non conosce, con la documentazione che nomina l'una e il programma che apre l'altra: due copie della stessa cosa che divergono senza che nessuno se ne accorga. La sottofase è stata riscritta perché chi la rilegge verifichi prima e non esegua per abitudine.

La verifica è passata per tre gradini, e i primi due non bastavano. Il conteggio grezzo dava 632 contro 681 e sembrava uno scarto, mentre era solo `unzip -l` che conta anche le cartelle. Il confronto dei nomi dava zero differenze, ma nomi uguali non dicono nulla sui contenuti, perché una estrazione interrotta lascia proprio nomi giusti e file troncati. Il gradino che decide è il confronto per impronta, e i CRC-32 stanno già dentro l'archivio: 632 contro 632, zero divergenze.

*Sulla cartella di lavoro, il tempismo era la ragione.* La finestra di apertura di AKABAK partiva da dentro `Program Files`, e con ADR-020 che manda i dati spettrali nella cartella del progetto, quella radice decide anche dove si accumulano tutti i risultati delle molte iterazioni della fase 5. Correggerla prima che esista un progetto costa una riga; dopo costerebbe spostare file. La radice scelta è `~/Documents/AkabakProjects` e non `~/AkabakProjects` come la procedura diceva, per tre ragioni: dentro il prefix è un percorso su `C:` invece che su `Z:`, il che è ciò che un programma Windows si aspetta; VACS puntava già alla cartella dei documenti e i due programmi lavorano in sequenza; e sta comunque in `/home`, quindi sotto il presidio della separazione delle partizioni.

*Un mio errore di metodo, con esito innocuo per fortuna.* Avevo messo una guardia per non scrivere il file di configurazione con il programma aperto, e ha fallito due volte nello stesso comando: ha dato un falso positivo, perché `pgrep -f` riconosce anche la propria riga di comando, e soprattutto non ha impedito nulla, perché l'avevo concatenata con `&&` a un `echo` che riesce sempre. Il programma davvero non era in esecuzione, accertato dopo, quindi il danno non c'è stato. La regola che ne discende è che una guardia che stampa un avviso senza interrompere non è una guardia ma un commento, e che un controllo capace di riconoscere se stesso non è un controllo: entrambi danno l'impressione di un presidio dove non c'è, ed è la terza volta che questo progetto paga quella conseguenza in forme diverse.

## 2026-09-14, seconda parte - La sottofase 8.3 è chiusa, e il confronto ha dato la chiave

Commit di partenza: 6988cc0, con MS-093 non ancora committato.

File toccati: `docs/OPERATIONS-LOG.md` con MS-094; `.claude/memory/decisions.md`, dove ADR-020 passa ad accettata; `docs/10-ambiente/installazione-pulita-26-04.md` alla sottofase 8.3, propagato al gemello; `docs/90-riferimenti/timeline-akabak-vacs.md`; schede di stato.

Esito. L'impostazione esiste ed è fatta. Il controllo si chiama `Spectrum way of output` e sta nella scheda `VACS` della finestra delle preferenze, quindi ha ragione il capitolo dell'appendice della guida e non la pagina che la descriveva come puramente informativa.

Il guadagno vero non è l'impostazione ma il metodo con cui è stata verificata. Avendo registrato prima le impronte dei tre file di configurazione del prefix, il confronto dopo l'azione ha detto che è cambiato il solo `AppData\Local\RDTeam\Akabak.ini` e che vi sono comparse tre chiavi, cioè `SpectrumOutputType=3`, `SpectrumOutputAsText=0` e `SpectrumOutputFolder=` vuota. Da adesso quella preferenza si può scrivere su un prefix nuovo invece di ripetere un giro di menu, e il file della licenza resta dimostrabilmente intatto.

Due scoperte collaterali. La conferma delle preferenze materializza su disco l'intero insieme delle impostazioni e non la sola voce toccata, da cinque a ventotto chiavi, quindi la configurazione del programma è diventata un file di testo confrontabile e alcuni valori utili alla fase 5 sono già leggibili, fra cui il numero di thread del solutore, il metodo predefinito di compensazione della non unicità e l'intervallo di frequenza predefinito. E il testo informativo dentro la pagina delle preferenze sottostima le vie di trasferimento esattamente come facevano l'email dell'autore e una pagina della guida, nominando solo COM e appunti mentre il controllo sotto di esso offre i file: la ragione si legge nel testo stesso, che nomina `ABEC` e non AKABAK, cioè la finestra è condivisa con il programma gemello ed è rimasta indietro rispetto ai propri controlli.

Confermata anche la forma remota di MS-093 sul programma vero e non solo sulla prova con `notepad`: l'avvio da SSH con `DISPLAY` e `XAUTHORITY` non produce alcuna riga di errore sul driver e la chiusura è regolare.

## 2026-09-14 - AKABAK non parte da SSH, e una mia spiegazione cade alla prima prova

Commit di partenza: 6988cc0.

File toccati: `docs/OPERATIONS-LOG.md` con MS-093; `docs/10-ambiente/wine-troubleshooting.md` con la scheda sull'errore `no driver could be loaded`; `docs/10-ambiente/installazione-pulita-26-04.md` con il rimando nella sottofase 8.3, entrambi propagati al gemello; schede di stato riallineate.

Motivo: il lavoro doveva essere la verifica in interfaccia della sottofase 8.3, cioè impostare il modo di trasferimento verso VACS. Il programma non si è aperto, quindi il microstep si è spostato sulla causa.

Esito. Non era il prefix e non era la licenza: in una sessione SSH `DISPLAY` e `WAYLAND_DISPLAY` sono vuote, quindi Wine non ha un indirizzo a cui mandare la finestra. Prima di arrivarci ho escluso tre cause con altrettante misure, cioè driver assenti per i 32 bit, sessione grafica non attiva e driver sbagliato dichiarato nel registro del prefix: nessuna delle tre. La forma che funziona vuole `DISPLAY=:0` insieme a `XAUTHORITY` ricavato dal file della sessione, e le prove sono state fatte con `notepad` sotto `timeout` invece che con AKABAK, contando le occorrenze dell'errore: due con la sola variabile Wayland, due con la sola `DISPLAY`, zero con le due insieme.

*Un mio errore, di una forma nuova per questo progetto.* Il 2026-09-09 avevo scritto che una sessione SSH dispone comunque di un display perché la libreria di Wayland ricade sul socket dentro `XDG_RUNTIME_DIR`. La prova di oggi la smentisce: la variabile è impostata, il socket esiste, e l'avvio fallisce lo stesso; anche forzando `WAYLAND_DISPLAY` il fallimento resta. Il dato osservato allora, cioè che la finestra comparve, resta vero, ed è quasi certo che fosse stata lanciata dalla sessione grafica della macchina. Ciò che era sbagliato è il meccanismo che le avevo attribuito. Non avevo misurato nulla di falso: avevo costruito una spiegazione plausibile e l'avevo scritta come accertata. La regola che ne discende, ed è diversa dalle precedenti di questo registro, è che una spiegazione che si adatta a una osservazione non è verificata finché non ne predice una seconda, e che il momento di metterla alla prova è quello in cui la si scrive.

La sottofase 8.3 resta da eseguire ed è ora sbloccata.

## 2026-09-12 - La pipeline COM letta dalla fonte, il riallineamento al template e l'inventario di `_notes`

Commit di partenza: 75239ac.

File toccati: `docs/OPERATIONS-LOG.md` con MS-090, MS-091 e MS-092; `.claude/memory/decisions.md` con ADR-020; `docs/90-riferimenti/timeline-akabak-vacs.md` nella sezione concettuale su COM; `docs/10-ambiente/installazione-pulita-26-04.md` alla sottofase 8.3, poi propagato al gemello; `.claude/context/roadmap.md` con la direzione del report LaTeX; `.claude/PROJECT-SYSTEM.md`, `CLAUDE.md`, `docs/PENDING-ACTIONS.md` con PA-003 riscritta; ventinove file allineati dal template fra `.claude/` e `tools/`; `_notes` ripulita di due voci.

Motivo: la sessione è ripartita dal microstep successivo, cioè la sottofase 8.3 sul limite delle pipeline COM, e durante il lavoro l'utente ha aggiunto due richieste, cioè verificare l'allineamento al template e ripulire `_notes` trasformando in documentazione ciò che merita di restare.

*Sulla pipeline COM, il guadagno è venuto dall'avere letto la fonte invece dei menu.* Il file di aiuto compilato di AKABAK vive dentro il prefix e un file di aiuto di Windows è un archivio, quindi `7z x` lo apre su Linux senza aprire il programma: 1092 file estratti, due letti. Il capitolo autorevole dice più dell'email dell'autore su cui il progetto poggiava dal 2025, e la differenza non è di dettaglio: le alternative a COM sono due e non una, cioè gli appunti e i file su disco. Il progetto sceglie i file, ed è ADR-020, per riproducibilità, ispezionabilità dello stato intermedio, difesa dall'errore silenzioso di portare in VACS un risultato vecchio, e traccia della convergenza attraverso le molte iterazioni della fase 5. Ne è uscito anche il nome esatto dei menu, quindi la verifica in interfaccia è ora mirata invece che una ricerca a vista, ed è MS-090.

*Sul template, il risultato rovescia quanto il progetto affermava.* `CLAUDE.md` dichiarava che qui vivessero le versioni più recenti degli strumenti tipografici: era vero al 2026-09-04 e falso dal 2026-09-09, perché il template ha lavorato nel frattempo. Il progetto era indietro su quattro strumenti su cinque e portava ventidue apostrofi orfani nei docstring, prodotti dal difetto che il template ha poi corretto con una funzione dedicata. Adottate le versioni del template le ventidue occorrenze sono zero. Dodici file nuovi e diciassette aggiornati, `PROJECT-SYSTEM.md` tornato identico, e soprattutto la regola `chat-non-e-memoria.md` finalmente istanziata qui: era nata da una direttiva data in questo progetto il 2026-09-09, era stata scritta nel template, e il progetto che l'aveva generata era l'unico a non averla. È MS-091.

La lezione di metodo vale oltre il caso, e l'ho scritta nel microstep. Una divergenza dichiarata in un documento descrive un rapporto fra due cose, quindi resta vera soltanto finché entrambe stanno ferme, e invecchia peggio di qualunque altra affermazione perché nessuno la rilegge. La forma difendibile è dichiarare accanto ad essa la data del confronto.

*Su `_notes`, ho rimosso soltanto ciò la cui perdita è dimostrabilmente nulla.* La cartella non è versionata, quindi una cancellazione non è recuperabile da git e il criterio non può essere che una cosa sembri obsoleta. Rimossi il `.docx` della scheda, che è l'uscita predefinita di uno strumento versionato e la cui rigenerazione ho provato prima di cancellare, e la cartella `tmp`, vuota. Restano in decisione dell'utente il documento sorgente, i due elenchi di backup da trentanove megabyte e la scheda composta a mano prima dello strumento: nessuno dei tre è riproducibile. Sui due elenchi ho accertato tre fatti che li riguardano, cioè che non contengono impronte ma solo dimensioni, che descrivono il backup generale della postazione e non questo progetto, e che nessun documento tracciato li cita. È MS-092.

## 2026-09-10 - Ripresa dopo il riavvio, licenza verificata, e il censimento del comando sbagliato

Commit di partenza: ad826a3, con il lavoro non committato del 2026-09-09 ancora sul disco; quel lavoro è stato committato durante la sessione come `bd9102a`, che è quindi il commit di riferimento di questa voce.

File toccati: `docs/OPERATIONS-LOG.md` con MS-085, MS-086, MS-087 e MS-088; `docs/10-ambiente/` in sette pagine per il censimento dei comandi di Wine, più `setup-macchina-2026-09.md` con il delta del 10 settembre e l'inventario dei dispositivi; `docs/PENDING-ACTIONS.md` con la discrepanza su Veeam in PA-011; `.claude/context/roadmap.md` con le priorità riscritte, due ipotesi risolte e la sezione delle direzioni future; `.claude/context/current-work.md` e `.claude/memory/index.md` riallineati a `ad826a3`; `_notes/licenze-akabak-riservato.md` con lo stato verificato e il comando corretto.

Motivo: la postazione si è riavviata da sé la notte fra il 9 e il 10 settembre per un aggiornamento pianificato di Windows, quindi la sessione precedente si è chiusa senza commit e senza riallineare le schede di stato. La richiesta era recuperare il contesto e riprendere un microstep alla volta.

*Che cosa ha insegnato la ripresa, e riguarda il sistema di memoria e non il progetto.* Lo snapshot `index.md` dichiarava `ecbe51e` mentre HEAD era `ad826a3`, quindi non copriva quattro commit, e la scheda del lavoro corrente indicava come passo successivo il collegamento della Focusrite Scarlett 2i2, che è una prescrizione ritirata in MS-079 il giorno prima. Una sessione che avesse creduto alle schede invece che a `git log` avrebbe rifatto lavoro fatto e cercato un'interfaccia che non appartiene al progetto. La regola operativa aggiunta allo snapshot è che a inizio sessione lo si confronta con `git log --oneline -8` prima di crederlo, e la ragione strutturale è che lo snapshot si aggiorna a mano mentre `git log` si aggiorna da sé.

Esito tecnico in sintesi. La licenza di AKABAK è viva nel prefix sopravvissuto e la sottofase 8.2 si chiude senza reinserire nulla, verificata per due vie indipendenti in MS-085: il file di configurazione a livello di macchina, dove l'attivazione stava e non nel registro come avevo assunto, e la finestra `Release code` del menu di aiuto, che dichiara `Release Code valid` con il Machine Identifier invariato. La fase 8 comincia quindi dalla sottofase 8.3, ed è lavoro eseguibile subito senza acquisti.

Il risultato più utile della giornata non era però cercato. Applicando la lezione di MS-085, cioè che una prescrizione sbagliata non vive dove la si è incontrata, il censimento con `grep` di tutte le invocazioni di Wine su prefix a 32 bit ha trovato ventitré comandi sbagliati in sette pagine, ed è MS-087. Nove di essi erano `winecfg`, che è peggio di `wine` perché sta nel passo che crea il prefix: `/usr/bin/winecfg` è uno script di cinque righe che esegue incondizionatamente il wrapper a 64 bit, quindi il primo comando della fase 7 non poteva riuscire. Quattro erano `winetricks`, che non si corregge nello stesso modo perché non è un wrapper ma un programma autonomo il cui binario di Wine si sceglie con la variabile `WINE`. ADR-019 aveva enunciato il principio in forma generale il giorno prima; ciò che non era stato fatto è scendere dal principio ai comandi che lo contraddicono.

*Un errore mio, corretto prima del commit e documentato in MS-088.* Inserendo le voci nuove con script ho reso misti nelle fini riga quattro file che erano `CRLF` puri, cinquantasei righe nel registro e altre quarantacinque fra roadmap, lavoro corrente e azioni differite. Le cause sono due e vanno separate: la normalizzazione del testo inserito senza riconversione alla fine riga del file di destinazione, e un controllo iniziale improvvisato con `grep -q $'\r'` che ha risposto `LF` per tutti i file, compresi quelli che non lo erano, perché la sequenza non è stata interpretata come carattere e l'assenza di corrispondenza è stata letta come assenza del carattere. La regola che ne discende generalizza due voci precedenti: un esito negativo non è una prova finché non si è verificato che quel controllo sappia dare un esito positivo. La fine riga originale è stata poi letta da `git show HEAD:<file>` e non dedotta dalla prevalenza interna, e i quattro file sono normalizzati.

Tre elementi nuovi dichiarati dall'utente sono registrati in MS-086, con la separazione fra la parte verificata e quella riferita. Il Nektar Impact GX49 esiste ma non è collegato adesso, e il collaudo che l'utente ricorda appartiene al sistema precedente; lo strato MIDI del sistema è invece presente e attivo. L'esperienza precedente con Veeam su Linux non coincide con l'accertamento del giorno prima, e la discrepanza è dichiarata in PA-011 invece di essere risolta a favore di una delle due versioni. La replica del setup sul secondo portatile è collocata in roadmap come richiesto, con i due punti che decidono se valga la pena, cioè i 4 GB di RAM e il fatto che la licenza di Akabak sia legata a una macchina sola.

L'ultimo accertamento aperto è stato chiuso nel corso della stessa sessione ed è MS-089. L'edizione è `Standard Edition`, quindi la documentazione aveva ragione e la conferma è la prima post-reinstallazione; la discrepanza che avevo dichiarato il giorno prima non esisteva, perché il `32 Professional` della barra del titolo non dichiara l'edizione. L'errore di lettura è isolato come regola: una discrepanza esiste quando due fonti affermano cose diverse dello stesso attributo, non quando una fonte usa una parola che in un altro contesto ne nomina uno. La finestra ha portato anche la misura del tetto di memoria del processo a 32 bit, `2047 MBytes`, che è il numero su cui poggia la valutazione della replica del setup sul portatile in roadmap: da oggi è misurato e non desunto.

## 2026-09-09, sera - AKABAK riparte nel prefix sopravvissuto, e nasce il livello didattico

Commit di partenza: cdb37ce.

File toccati: `.claude/context/studio-didattico-master.md` e `.claude/context/refactor-01-wine-32-bit-su-ubuntu.md` nuovi, `.claude/memory/decisions.md` con ADR-019, `docs/OPERATIONS-LOG.md` con MS-084, `docs/10-ambiente/installazione-pulita-26-04.md` alla fase 7, `docs/10-ambiente/scheda-reinstallazione.md`, `docs/10-ambiente/setup-macchina-2026-09.md` con il ritiro dichiarato, `CLAUDE.md` con l'adozione del livello didattico. Sulla macchina: `wine32:i386` installato, scrivania separata dal magazzino, due lanciatori corretti.

Motivo: l'avvio di AKABAK nel prefix sopravvissuto alla reinstallazione è fallito malgrado ogni passo della procedura risultasse eseguito, e l'utente ha chiesto una documentazione tecnico-didattica dedicata su che cosa fosse successo. La richiesta esplicita è l'adozione del livello previsto dalla skill `studio-didattico`, che questo progetto non aveva.

Esito in sintesi. Il programma parte: `3.2.4 b126 - 32 Professional` nel prefix `~/.wine` migrato da Wine 9 a Wine 10, con copia di sicurezza da 831 MB fatta prima. La fase 8 si riduce quindi a una verifica invece di una reinstallazione con riattivazione, ed è la prima volta che la separazione fra radice e `/home` produce un risparmio misurabile e non solo un presidio.

La causa del fallimento era la quarta di quattro architetture che la documentazione trattava come una: il comando. Su Ubuntu `wine` è un collegamento a uno script che sceglie il caricatore a 64 bit ogni volta che `wine64` esiste, senza guardare il prefix, e ADR-016 impone di averlo. Su un prefix `win32` fallisce sempre. La forma corretta è `wine32` con `WINEPREFIX` dichiarato, ed è ADR-019.

Il difetto peggiore non era però nei comandi ma nel presidio: il controllo di uscita della fase 7 era `wine --version`, che risponde bene senza caricare alcun prefix, quindi passava su un ambiente incapace di eseguire il programma. È il terzo caso della stessa forma in questo progetto, dopo il nome del kernel nella fase 6 e la lettura dei file dei limiti realtime invece di `ulimit`. Sostituito con lo stato di installazione di `wine32:i386`.

Due miei errori ritirati, entrambi con la causa isolata come regola. Avevo dichiarato che una sessione SSH non ha display, mentre la finestra è comparsa lanciando da remoto: l'assenza di una variabile non dimostra l'assenza della risorsa, perché la libreria di Wayland ricade sul socket predefinito dentro `XDG_RUNTIME_DIR`, che la sessione remota eredita. E avevo dichiarato rotti due lanciatori perché invocavano `wine-stable`, nome che credevo inesistente: quel file esiste ed è lo stesso script di `wine`, quindi la correzione era una non-operazione che lasciava intatto il difetto vero. La causa è aver trasferito al binario una conclusione verificata sul pacchetto.

Il perché di tutto questo, con gli script letti riga per riga, gli output reali e la classificazione delle righe `err` e `fixme`, sta nel deep-dive `refactor-01-wine-32-bit-su-ubuntu.md`; questa voce lo indicizza e non lo duplica.

Resta una discrepanza aperta e dichiarata: la finestra riporta l'edizione `32 Professional` mentre la documentazione afferma che l'edizione ottenuta sia Standard. Va accertata leggendo lo stato del release code dal menu di aiuto, non assunta.

## 2026-09-09 - Installazione eseguita, verificata da remoto e documentata

Commit di partenza: ecbe51e.

File toccati: `docs/10-ambiente/setup-macchina-2026-09.md` nuovo, `docs/OPERATIONS-LOG.md` con MS-076 e MS-077, `docs/PENDING-ACTIONS.md` con PA-010 e PA-011, `tools/check-pending-actions.py` esteso alle due voci nuove, `docs/10-ambiente/installazione-pulita-26-04.md` alla fase 6, `docs/10-ambiente/scheda-reinstallazione.md` su quattro punti, `tools/make-scheda-docx.py` allineato, `docs/10-ambiente/README.md` con l'indice e una affermazione obsoleta corretta, `.claude/memory/index.md` e `.claude/context/current-work.md`.

Motivo: l'utente ha eseguito l'installazione l'8 settembre sera, l'ha trovata apparentemente bloccata per sedici ore e ha riavviato a forza. La sessione del 9 è servita a stabilire se il riavvio avesse rotto qualcosa, a ripristinare l'accesso remoto e a documentare per intero la cronologia e il razionale del setup, che l'utente ha chiesto esplicitamente di non lasciare in conversazione.

Esito in sintesi, sei cose.

L'installazione è riuscita e `/home` è intatto, provato dal contenuto reale del disco invece che dal riepilogo dell'installatore. Il sistema è `Ubuntu 26.04.1 LTS` con kernel `7.0.0-31-generic`, l'utente ha ereditato l'identificativo numerico `1000`, e `~/electroacoustics` conta esattamente i 281 file per 728 MB registrati al trasferimento.

Il blocco di sedici ore non era un blocco dell'installazione: i log dicono stato `DONE` alle 17:50:40, con `curtin: Installation finished.` e il boot loader installato. Ciò che restava appeso era la fase di chiusura. La regola che ne discende è che la schermata di avanzamento non è l'autorità sullo stato dell'installazione, e il registro consultabile dall'icona a forma di terminale lo è. La causa prossima resta non nominata per assenza di evidenza, e l'assenza è dichiarata: la copia del log nel sistema installato termina nell'istante in cui copia se stessa.

L'accesso remoto è ripristinato e ora si usa come `ssh studio`. Ha funzionato perché `authorized_keys` vive in `/home`, che è la stessa separazione su cui poggia tutta la strategia di reinstallazione.

Tre difetti reali dell'installazione sono stati corretti, con i comandi preparati e la ragione di ciascun presidio a verbale: gruppi `audio` e `pipewire` mancanti con i limiti realtime scritti ma non in vigore, swap su un file da 4 GB invece della partizione da 14,9 GiB, e sospensione automatica di nuovo attiva.

Due prescrizioni della documentazione sono state ritirate perché smentite dall'uso reale. La voce `Check disc for defects` non esiste su questa immagine e il controllo del supporto è automatico, quindi MS-069 aveva sostituito una prescrizione sbagliata con un'altra. E i parametri di avvio a bassa latenza arrivano da un drop-in di Ubuntu Studio e non da `/etc/default/grub`, quindi aggiungerli a mano li duplicherebbe.

La cronologia e il razionale del setup vivono ora in una pagina propria, `docs/10-ambiente/setup-macchina-2026-09.md`, scritta nello stile della sezione 8 del template, cioè senza grassetto nella prosa e con gli acronimi in note a piè di pagina. Serve a una domanda a cui nessuno degli altri documenti rispondeva: perché la configurazione è quella che è.

Due errori miei, entrambi visti subito e nessuno arrivato su disco. Un pattern di sostituzione scritto con fini riga `LF` su un file `CRLF`, che non ha combaciato e che, se avesse combaciato sui primi due casi, avrebbe inserito righe miste, cioè esattamente il difetto per cui esiste `check-eol.py`. E un grassetto in prosa introdotto nel README del blocco pochi minuti dopo aver dichiarato che il template lo vieta.

## 2026-09-08, ripresa da crash - La carta della reinstallazione, e uno strumento che la rende riproducibile

Commit di partenza: ea4ec3c.

File toccati: `tools/make-scheda-docx.py` nuovo, `docs/10-ambiente/scheda-reinstallazione.md` corretto nella nota di apertura e nella tipografia, `docs/10-ambiente/README.md` con l'indicizzazione della scheda, `.claude/context/STACK.md` con lo strumento nuovo e la correzione dello scopo di `verify-usb-dd.ps1`, `docs/OPERATIONS-LOG.md` con MS-070 e MS-071, `.claude/memory/decisions.md` con ADR-017, `.claude/context/current-work.md` con il fronte nuovo, e `CLAUDE.md` per tre accenti. Fuori dal versionamento: il `.docx` rigenerato in `Downloads` e la copia precedente conservata sotto `_notes/`.

Motivo: la sessione precedente è stata interrotta da un crash di Claude Code mentre si modificava il `.docx` da stampare, e l'utente ha chiesto di riprendere da dove si era rimasti. La macchina va formattata con la chiavetta già pronta, quindi il lavoro residuo era una sola cosa, cioè aggiungere alla scheda una avvertenza precisa prima di stamparla.

Come si è ricostruito lo stato, e vale perché la conversazione non c'era più. Nessuna nota di handoff era stata scritta, quindi la ripresa è poggiata su tre fonti sul disco: lo snapshot in `.claude/memory/index.md`, la coda non committata di `git diff`, e i timestamp dei file, che sono stati la fonte decisiva. Il `.docx` portava l'ora 15:10, la sottofase 4.2 della procedura le 15:12 e la scheda sorgente le 15:14, quindi la carta era indietro di due minuti rispetto alla documentazione. L'estrazione del testo dal `.docx` lo ha confermato: non conteneva né la parola filesystem né la parola riepilogo, cioè mancava esattamente di ciò che la fase 4.2 aveva guadagnato alle 15:12. L'ipotesi su quale fosse l'avvertenza è stata comunque sottoposta all'utente prima di agire, invece di essere data per certa, perché il foglio va in mano a chi azzera il disco.

Esito in sintesi, quattro cose.

La scheda `.docx` è rigenerata e contiene l'avvertenza sul modo concreto in cui il passo irreversibile si sbaglia, cioè che la casella di formattazione si attiva da sé quando si seleziona un filesystem nel menu della riga. L'avvertenza compare in tre punti, e la sequenza operativa passa da dodici a tredici passi perché la lettura della schermata di riepilogo, che nella procedura era una raccomandazione in prosa, è diventata un passo con la sua casella da spuntare: era il controllo più importante della fase e l'unico senza casella. È MS-070.

Il documento di stampa è ora riproducibile, e prima non lo era. Il codice che aveva costruito il `.docx` viveva soltanto nella sessione e il crash lo ha portato via, mentre la scheda tracciata dichiarava uno strumento `tools/make-scheda-docx.py` che non esisteva, cioè un'affermazione falsa in un file versionato. Lo strumento adesso esiste, in sola libreria standard come gli altri, ed è verificato su tre livelli: buona formazione delle cinque parti XML, apertura con un lettore indipendente, e rilettura del testo di tutte le celle.

I dati di licenza di Akabak non entrano nel documento se non lo si chiede, ed è ADR-017. La ragione non è solo di riservatezza ma operativa: alla reinstallazione non servono, perché il codice si reinserisce dal file riservato quando si riapre AKABAK, che è un passo successivo, mentre stamparli metterebbe un codice di attivazione permanente su un foglio che si porta in giro.

Due difetti trovati per strada e chiusi. Lo scopo di `verify-usb-dd.ps1` era ancora dichiarato in `STACK.md` come la sottofase 2.4 della procedura, che MS-069 gli aveva tolto il giorno stesso. E la grafia degli accenti con l'apostrofo, ventotto occorrenze nella scheda più cinque in prosa fra registro e `CLAUDE.md`, è sanata; il perimetro si è ristretto guardando le occorrenze invece dei totali, perché quasi tutte quelle del registro sono esempi citati dentro code span nei microstep che raccontano i difetti degli strumenti tipografici, e correggerle li avrebbe distrutti. È MS-071.

Due errori miei, entrambi a verbale in MS-071. Una sequenza di sostituzioni con `sed` in cui la terza regola ha colpito il risultato della prima, producendo *scegliee*, vista subito perché avevo riletto le righe invece di fidarmi del codice di uscita. E un caso minimo scritto su `C:` invece che sul disco del progetto, che è terminato con l'eccezione cross-disco di PA-003 mentre io ne avevo silenziato lo standard error: stavo per concludere dal file non modificato che lo strumento protegge la prosa, cioè il contrario del vero.

## 2026-09-08 - Sequenza operativa avviata: PA-009 chiusa, immagine 26.04.1 verificata

Commit di partenza: d954dbd.

Avviata l'esecuzione della sequenza operativa passo per passo, su richiesta dell'utente di farli insieme. Passo 1 risultava già fatto, entrambi i repository committati e in pari con origin.

Passo 3 chiuso, ed è PA-009. SMART dell'SSD esterno letto con CrystalDiskInfo elevato e l'opzione `/CopyExit`, che scrive un rapporto su file invece di richiedere uno screenshot. Il Samsung T7 è *sano*: usura zero, riserva al 100 per cento, zero errori di integrità, zero voci nel registro errori. Delle due cause possibili cade il difetto del supporto e resta la rimozione senza espulsione, con 122 spegnimenti non protetti su 742 cicli, su cui va applicato il correttivo che su USB quel contatore si incrementa anche quando l'espulsione è regolare. Le cinque cartelle `FOUND` restano la prova che conta. Il disco non va sostituito. È MS-058.

Registrato l'ostacolo, valido oltre il caso: la lettura SMART richiede privilegi anche su Windows, dove `Get-StorageReliabilityCounter` risponde `PermissionDenied` senza sessione elevata, per la stessa ragione per cui su Linux serve `sudo` su `/dev/nvme0`.

Passo 4 per due terzi. La fonte ufficiale ha corretto la procedura: nella cartella del rilascio convivono la 26.04 e la *26.04.1*, e la seconda è quella da prendere. La procedura nominava la prima in due punti, uno dei quali dentro il comando `dd`. Immagine scaricata, 7.127.195.648 byte, e verificata due volte: firma del file delle somme buona con la chiave `Ubuntu CD Image Automatic Signing Key (2012)`, impronta dell'immagine `OK`. L'ordine delle due verifiche non è indifferente e la fase 2.2 ora ne chiede due invece di una, perché una somma confrontata con un file preso dallo stesso posto dell'immagine non protegge da chi controlli quel posto. Sono MS-059 e MS-060.

Rufus 4.15 portabile scaricato e verificato per firma Authenticode, `Status: Valid`, firmatario `Akeo Consulting`: per un eseguibile Windows è la verifica più forte disponibile, e le note del rilascio non pubblicano somme di controllo. Riscritta la sottofase 2.3 con il vincolo dei 16 GB motivato numericamente, la ragione della modalità DD contro il limite dei 4 GB di FAT32, e l'avvertenza sul rifiutare la formattazione dello spazio residuo che Windows propone a scrittura finita. È MS-061.

Allineate due dichiarazioni di stato superate nella procedura, che dichiaravano non eseguite fasi compiute e chiedevano una riconferma già data.

Passo 2 compiuto: l'utente ha cancellato la copia del corredo sul Desktop, 650 file per 2,3 GB, dopo la riverifica delle impronte. PA-007 chiusa. Immagine e Rufus spostati sul Desktop per scelta dell'utente: essendo uno spostamento fra volumi, cioè una copia più cancellazione, entrambe le verifiche sono state rifatte alla nuova posizione e passano. Percorso aggiornato in quattro documenti. È MS-063.

Trovato nello stesso microstep un difetto di ambiente che aveva fatto fallire due modifiche in modo incomprensibile: un ancoraggio di testo multi-riga scritto con `LF` non trova nulla in un file `CRLF`, e l'albero contiene legittimamente entrambi i formati perché la convenzione prescrive di conservare la fine riga di ciascun file. Ipotesi sbagliata scartata per prima, cioè la codifica: il sorgente è decodificato come UTF-8 comunque, e ciò che sembrava corruzione era la stampa illeggibile su una console `cp1252`.

Da lì un difetto silenzioso più grande, che stavo per committare: i blocchi inseriti in questa sessione erano scritti con `LF` in due file `CRLF`, producendo fini riga miste che nessun controllo del progetto segnalava e che git avrebbe registrato, dato che `core.autocrlf` è `false`. Normalizzati, e aggiunto `tools/check-eol.py` alla sequenza di verifica. Al primo lancio ha trovato un file misto già nella storia del repository, `settings.json`, e sul gemello *otto* file, sette dei quali con esattamente quattro righe anomale: la misura fissa attraverso file di dimensione diversa ha indicato il generatore invece del contenuto, cioè `sync-ambiente.py`, che scriveva l'intestazione di provenienza sempre con `LF`. Corretto lo strumento e ripropagato.

## 2026-09-07, sesta parte - Licenza confermata in interfaccia, fase 0 chiusa, PA-007 detta chiara

Commit di partenza: 0df04bb.

Machine Identifier verificato sulle immagini fornite dall'utente: coincide con il valore conservato sotto `_notes/`, coincide anche il release code, e il programma dichiara `Release Code valid`. Chiude la seconda delle tre voci di PA-005 e con essa la fase 0 nella sostanza, dato che la terza voce, l'esito di `sudo apt update`, è resa irrilevante da ADR-013. È la prova sperimentale che una licenza machine-based sotto Wine resta valida a un anno di distanza, quindi che la reinstallazione pulita non la mette a rischio. È MS-052.

Tre fatti collaterali dalle stesse finestre. L'edizione è *Standard* e non professionale, malgrado l'installer si chiami `AKABAK_Pro_...`: l'edizione la determina il release code, coerentemente con la student license concessa. Il prefix dichiara `NT 10.0 (Build 19043)`, cioè Windows 10, che trasforma in fatto misurato una prescrizione data per uniformità. E la memoria riportata, 2047 MByte su una macchina con 16 GB, è una conferma indipendente di ADR-016, perché è lo spazio di indirizzamento di un processo a 32 bit.

Quella conferma era però disponibile prima dell'indagine che ha stabilito il fatto, nello stesso lotto di screenshot letti per ricostruire la corrispondenza. La lezione, in MS-053, non è leggere tutto: è che quando una premessa regge una decisione, il materiale già in mano va interrogato *su quella premessa*, non solo sul tema per cui era stato raccolto.

Corretto un difetto di verifica introdotto dallo spostamento dell'archivio di backup sul Desktop: lo strumento delle azioni differite cercava un percorso fisso e dichiarava mancante un backup esistente, riportando PA-007 a bloccata per un motivo falso. Ora l'invariante è il nome del file fra più posizioni, con controllo della dimensione. È MS-054, e la lezione è che un errore restrittivo in uno strumento di verifica è peggiore di uno permissivo, perché si crede.

Detto chiaro ciò che era rimasto implicito e che l'utente aveva chiesto due volte: *la copia del corredo sul Desktop si può cancellare adesso.* PA-007 riscritta perché lo dica in apertura.

Ripulite dalle informazioni superate quattro sezioni che dichiaravano pendente lavoro compiuto: la coda del registro dei microstep, che elencava come bloccati passi eseguiti e ripeteva la prescrizione sbagliata sui 64 bit, la sezione finale dello storico Akabak e VACS, le voci residue della fase 0 nella fotografia della macchina, e le sezioni di blocco e prossimo passo del lavoro corrente.

## 2026-09-07, quinta parte - Backup di /home fatto, e Akabak si rivela a 32 bit

Commit di partenza: 9022f68.

Esito in sintesi, tre cose di peso molto diverso.

PA-008 compiuta: l'utente ha cancellato le sei voci di servizio su `J:`, recuperando 1,2 GiB. I due frammenti maggiori erano di 247 e 206 MB, cioè metà del totale: il filesystem aveva perso qualcosa di sostanzioso, che è un elemento in più a favore di PA-009.

Backup di `/home` eseguito e verificato, quindi fase 1.3 chiusa. Alla domanda se potesse stare sulla stessa macchina la risposta è no: la macchina ha un solo disco con quattro partizioni, e una copia sullo stesso supporto della cosa che protegge non è un backup. Fatto su Windows con `tar` in streaming su `ssh`, 4,4 GB, 13.498 file nell'archivio contro 13.498 sulla macchina, permessi e proprietario numerico conservati. Registrato come ADR-015. Questo sblocca PA-007.

E la scoperta che costa più di tutte: *Akabak è a 32 bit*. Il prefix funzionante dichiara `#arch=win32`, `AKABAK.exe` è PE32 i386, VACS installato è la build a 32 bit, e nel prefix non c'è né winetricks, né .NET, né corefonts. Tre affermazioni del documento sorgente sono false, e tre decisioni consecutive le avevano propagate senza tornare alla fonte: la prescrizione operativa era sbagliata su sei documenti, e se eseguita avrebbe prodotto un ambiente in cui il programma centrale del progetto non parte. Corretto tutto, registrato come ADR-016. Il controllo che l'avrebbe evitato costava un comando, `file` sull'eseguibile.

Chiuse per conseguenza entrambe le lacune dello storico di Akabak e VACS, e confermata come corretta l'ipotesi che l'utente stesso aveva formulato nella corrispondenza del 13 agosto 2025, cioè che il fallimento di VACS dipendesse dalla variante a 64 bit.

Constatato anche che il corredo era già sulla macchina, sulla scrivania, il che corregge in meglio il ragionamento di MS-044 su PA-007, e che il release code di Akabak esiste in chiaro in due posti sulla macchina, quindi anche dentro l'archivio di backup.

## 2026-09-07, quarta parte - SSD esterno misurato, archivi confrontati, Desktop rinviato

Commit di partenza: 9022f68.

File toccati: `docs/PENDING-ACTIONS.md` con PA-007, PA-008 e PA-009 nuove, `docs/90-riferimenti/pulizia-ssd-esterno.md` riscritta nella sezione sugli archivi, `docs/OPERATIONS-LOG.md` con MS-040 a MS-045, `tools/check-pending-actions.py` con tre difetti corretti e tre voci nuove, `tools/analisi-ssd-esterno.py` nuovo, `.claude/memory/decisions.md` con ADR-014, `_notes/` con i due indici degli archivi.

Esito in sintesi, quattro cose.

Gli archivi di backup su `J:` sono stati confrontati e *nessuno dei due contiene l'altro*: 145.483 voci solo nel vecchio e 80.487 solo nel nuovo, per il rimescolamento di `backup-sviluppo`. Cancellare il vecchio costerebbe 145.478 versioni di file. Cade anche l'ipotesi sulla cartella 3DS come causa della differenza di peso.

La copia sul Desktop *non si cancella adesso*, e la ragione è il conteggio delle copie: oggi le voci utili sono in due posti, cancellare il Desktop le porta a uno, e questo proprio prima di una reinstallazione che tocca le partizioni. La condizione di sblocco è la copia di sicurezza di `/home`, cioè la fase 1.3.

Chiarito un equivoco che riguardava la fiducia: l'agente non ha cancellato nulla su `J:` e non ha eseguito alcuna cancellazione in tutta la sessione. Le nove voci di servizio sono tutte ancora presenti, e le tre che valgono 1,2 GiB sono da fare.

Tre difetti dello strumento delle azioni differite, tutti trovati leggendo l'output che l'utente ha incollato. La chiusura di PA-006 non era stata applicata perché un `assert` era fallito e non avevo controllato il codice di uscita. Su PA-001 lo strumento nascondeva le condizioni permanenti uscendo subito col disco assente. E confondeva disco assente con cartella già cancellata, cioè un ostacolo con l'obiettivo raggiunto.

## 2026-09-07, terza parte - SMART, censimento del corredo, catena di ascolto e pulizia

Commit di partenza: f85480d.

File toccati: `docs/90-riferimenti/censimento-corredo.md` e `docs/60-dsp/75-catena-di-riproduzione.md` nuovi, `docs/10-ambiente/fotografia-macchina-2026-09-07.md` con l'analisi SMART, `docs/PENDING-ACTIONS.md`, `docs/TRANSFER-MANIFEST.md`, `docs/OPERATIONS-LOG.md` con MS-033 a MS-037, `.claude/memory/decisions.md` con ADR-012, `tools/check-pending-actions.py`, i tre indici, e nel progetto gemello `docs/PENDING-ACTIONS.md` nuovo con i suoi due indici. Rimossa `docs/10-ambiente/ubuntu-lts-upgrade.md` da entrambi i progetti.

Esito in sintesi, cinque cose.

Lo SMART è stato letto e il disco è sano: `PASSED`, usura al 9 per cento, riserva di blocchi al 100, errori di integrità zero. La voce che poteva spostare la decisione da installazione a sostituzione del disco è chiusa con esito positivo. Due numeri richiedevano una lettura: le 584 voci nel registro degli errori sono tutte `Invalid Field in Command`, cioè risposte a comandi che il controller non implementa e non errori del supporto, come dimostra `smartctl` stesso che ne genera una mentre gira; i 24 spegnimenti non puliti su 135 accensioni sono invece reali e sono un fattore di rischio da tenere in conto durante la reinstallazione. Emerso anche che il disco ha una vita precedente a questa installazione, con 12.787 ore di accensione contro tredici mesi di sistema.

Il censimento del corredo software è completo. L'inventario testuale dichiara 36 cartelle e tutte e 36 esistono su `J:`, senza cartelle non dichiarate: è completo e accurato, e la sua incompletezza sui file è una proprietà del comando che l'ha generato. Le quattordici voci hanno ora un verdetto ciascuna con la ragione, e il criterio che li decide è stato isolato perché è quello che rende il censimento ripetibile: primario la posizione nel workflow, secondario la sostituibilità con qualcosa di migliore già disponibile, e solo terziario lo stato di licenza. Nessuna delle otto voci scartate è esclusa perché porta una protezione rimossa: è esclusa perché non serve, e ciascuna ha una ragione funzionale che regge da sola.

La catena di ascolto è definita, e la definizione ha una conseguenza non ovvia. Il Rod Rain audio fornisce una uscita a livello di linea su RCA a 2 Vrms, che è un segnale e non una potenza: con monitor attivi la catena è completa, con monitor passivi serve un amplificatore interposto che sarebbe un acquisto. La scelta fra attivo e passivo, che il documento sorgente lasciava aperta, va quindi anticipata alla fase 4a. Registrata come ADR-012, con la seconda conseguenza sulla validità delle misure della fase 8, dove il segnale di prova deve uscire dalla catena di ascolto reale e non da quella di misura.

La valutazione di acquisto di una interfaccia audio è registrata nel progetto gemello, che è dove l'esigenza vive: la Scarlett a due ingressi basta al progetto dei monitor e non alla registrazione multitraccia.

La pulizia ha rimosso la pagina della diagnosi smentita da entrambi i progetti, invece di tenerla con l'avvertenza in apertura, e ha corretto quattro affermazioni obsolete che sopravvivevano come dichiarazioni al presente. La conciliazione fra il far sparire ciò che è sbagliato e il tracciare tutto è questa: le affermazioni sbagliate non restano dove qualcuno le leggerebbe come vere, il record di che cosa era sbagliato resta dove il tracciamento vive.

## 2026-09-07, seconda parte - Accesso aperto, fase 0 eseguita, diagnosi smentita

Commit di partenza: 4863804.

File toccati: `docs/10-ambiente/fotografia-macchina-2026-09-07.md` nuovo, `_notes/fotografia-2026-09-07/` con ventitré file di output grezzo non versionati, correzioni sostanziali a `docs/10-ambiente/ubuntu-lts-upgrade.md` e alle fasi 0, 0.1 e 6 di `docs/10-ambiente/installazione-pulita-26-04.md`, `docs/OPERATIONS-LOG.md` con MS-028 a MS-031, `docs/PENDING-ACTIONS.md` con PA-005 e PA-006, `.claude/memory/decisions.md` con ADR-011 e la marcatura di ADR-006, e i due indici.

Motivo: l'utente ha installato la chiave SSH, sbloccando l'accesso alla macchina che era il vincolo delle due sessioni precedenti. Con l'accesso è diventato possibile eseguire la fase 0 della procedura, cioè mettere alla prova la diagnosi scritta per ipotesi.

Esito in sintesi, e non è quello che mi aspettavo. *Tre delle quattro cause che avevo attribuito al blocco di aggiornamento sono false.* Il salto diretto alla LTS è offerto, e `do-release-upgrade -c` risponde che la 26.04.1 LTS è disponibile. La direttiva è `Prompt=normal` e non `lts`, e il commento dello stesso file di configurazione dichiara che con `lts` su un rilascio non-LTS l'aggiornatore assume `normal`, quindi quella causa non poteva agire nemmeno in principio: la risposta era scritta dentro il file che stavo ipotizzando. Gli archivi della 25.04 sono ancora vivi e rispondono 200, non sono stati spostati su `old-releases`, che sulla stessa risorsa risponde 404.

Il fatto che riorganizza tutto è però un altro: `/var/log/dist-upgrade/` è vuota, quindi *l'aggiornamento non è mai stato tentato*. Non c'era un blocco da diagnosticare. La cronologia di apt lo conferma dall'altro lato, con l'ultima operazione datata 13 agosto 2025, e la simulazione elenca 134 pacchetti pendenti senza conflitti. La lezione metodologica è che avevo costruito una diagnosi elaborata su una premessa implicita nella domanda e mai verificata, cioè che un tentativo fosse stato fatto e fosse fallito.

L'unica parte confermata è la quarta, i fattori di attrito, in forma più grave del previsto: due repository WineHQ attivi contemporaneamente per due rilasci diversi di Ubuntu, più `wine-stable 3.0.1` del 2018 accanto a `wine 9.0`, l'architettura `i386`, una sorgente `file:/cdrom/` residua e un solo prefix Wine condiviso.

Altri due esiti della fotografia. La catena a bassa latenza è attiva e configurata bene, ma il controllo che la fase 6 prescriveva, cioè il nome del kernel, avrebbe dato un falso negativo: il kernel è generico e le proprietà arrivano da `preempt=full` e `threadirqs` sulla riga di comando, con `rtprio 95` per il gruppo audio. Corretto. E la partizione EFI è di 1,1 GB e non dei circa 100 MB che il documento sorgente dichiarava, mentre `/home` usa 3,7 GB su 369.

Conseguenza sulle decisioni. Il primo dei quattro motivi di ADR-006 è caduto, gli altri tre tengono, e se ne aggiunge uno nuovo reso disponibile dai dati. La revisione è ADR-011, ADR-006 è marcata come rivista senza essere riscritta, e la riconferma della scelta è tracciata come PA-006 perché è dell'utente e non mia.

Un riscontro positivo che vale registrare: la cronologia di apt conferma con data e ora la sequenza di installazioni e purghe di Wine che il documento sorgente descriveva. È la prima volta che una affermazione di quel documento viene confermata da una fonte indipendente sulla macchina stessa.

## 2026-09-07, prima parte - Verifica delle copie del corredo, e apertura dell'accesso alla macchina

Commit di partenza: 3eac5f3. Commit di arrivo: da assegnare.

File toccati: `docs/PENDING-ACTIONS.md` con PA-001 riscritta e PA-004 nuova, `docs/10-ambiente/wine-corredo-progetto-stanza.md`, `docs/10-ambiente/installazione-pulita-26-04.md` alla fase 10.3, `docs/TRANSFER-MANIFEST.md`, `docs/OPERATIONS-LOG.md` con MS-024 a MS-027 e la correzione di MS-021 e MS-023, `tools/check-pending-actions.py`, `.claude/memory/decisions.md` con la correzione di ADR-010, e `CLAUDE.md` con la regola nuova sul tracciamento integrale.

Motivo: il disco `J:` è stato collegato, il che ha permesso di verificare la corrispondenza fra le due copie del corredo software, e l'utente ha chiesto di includere anche quel contenuto nel perimetro di installazione. In parallelo è emerso un errore nella documentazione fornita per aprire l'accesso SSH.

Esito in sintesi. Quattro microstep nuovi, da MS-024 a MS-027, e due voci precedenti corrette esplicitamente invece che riscritte in silenzio.

Il risultato principale è una smentita, ed è il motivo per cui questa sessione conta più di quanto la sua lunghezza suggerisca. Le due copie del corredo sono identiche: 650 file per parte, stesse dimensioni, 2.380.021.546 byte per copia, tutte le impronte SHA-256 coincidenti. L'inferenza scritta nella sessione precedente, secondo cui la versione 3.1.10 di EASE Focus esistesse sul solo SSD e le due copie quindi divergessero, era sbagliata: il collegamento è identico su entrambe. Era marcata come probabile e non come certa, che è il minimo, ma restava una supposizione dove bastava leggere un file.

Il tranello che l'aveva alimentata va registrato perché è generale: `du -sh` mostrava differenze vistose fra le due copie, fino a 14 MB contro 5,9 MB sulla stessa cartella, e non erano reali. Quel comando misura lo spazio occupato, che dipende dalla dimensione dei cluster del filesystem e arrotonda per eccesso ogni file; su 650 file l'arrotondamento si accumula. Il criterio giusto è l'impronta del contenuto.

Dalla lettura del collegamento è venuta una scoperta: punta a un quarto disco `G:`, al percorso del workshop K-array, mai menzionato in nessun documento del progetto. Non collegato, quindi non ispezionato, e tracciato come PA-004 a priorità bassa perché la versione da installare è la 3.1.260.

Sul perimetro di installazione, la risposta alla domanda dell'utente è che `J:` non era incluso, perché nel messaggio precedente era nominato con il ruolo opposto, cioè come la copia da cancellare. La richiesta di includerlo non ha però conseguenze pratiche, proprio perché le due copie sono identiche: il piano già scritto le copre entrambe e nessuna voce va aggiunta.

Un errore mio, corretto e documentato come MS-027. Il comando `ssh-copy-id` fornito in un blocco PowerShell non esiste in quella shell: è uno script POSIX presente su Windows solo dentro Git Bash. L'utente ha generato la chiave con successo e il secondo comando è fallito. La causa è l'assunzione che due blocchi per due shell differiscano solo nella sintassi, mentre qui differiva la disponibilità del comando. La fase 10.3 riporta ora tre forme, con l'aggiunta dei permessi espliciti sul file delle chiavi autorizzate, che il servizio SSH pretende e la cui assenza farebbe fallire l'autenticazione senza spiegare perché.

Infine, l'istruzione dell'utente di scrivere in documentazione tutto ciò che passa in sessione è stata resa vincolante in `CLAUDE.md`, con la ripartizione fra i documenti e i tre casi che si è tentati di non scrivere: gli errori, comprese le inferenze smentite da ritirare esplicitamente, e i comandi eseguiti con il loro output reale quando insegna qualcosa.

## 2026-09-04 - Impianto del progetto: allineamento, conversione, ambiente

Commit di partenza: 0df04bb. Commit prodotti: 9e9517e per la prima parte e 3eac5f3 per la seconda, entrambi su origin.

File toccati: `.claude/rules/` tutte e sette le regole, `.claude/PROJECT-SYSTEM.md`, i due prompt di sistema, `.claude/skills/`, l'intero `.claude/templates/`, le tre schede nuove sotto `.claude/context/`, i tre file di `.claude/memory/`, l'albero `docs/` con ventitré file, sei script sotto `tools/`, `.gitignore`, `CLAUDE.md`, `README.md`. Spostato `full_electroacoustics.docx` dalla radice a `_notes/`.

Motivo: il progetto era indietro di sette commit rispetto al template, il documento sorgente non era stato convertito, i materiali pesanti stavano sul disco di sviluppo invece che sulla macchina di lavoro, e il `.gitignore` nascondeva per errore file che devono essere versionati.

Esito in sintesi. Ventitré microstep chiusi con verifica, tracciati come MS-001 a MS-023 in `docs/OPERATIONS-LOG.md`. Dieci microstep progettati e bloccati, elencati nello stesso registro con la fase della procedura a cui corrispondono.

Il blocco è cambiato natura tre volte nel corso della sessione, e la storia è tracciata perché è istruttiva. La macchina risultava di stato ignoto e la prima diagnosi la dava per spenta o su un altro segmento di rete. La lettura corretta l'ha data l'utente: si sospende da sola, e una macchina sospesa non risponde nemmeno alle richieste ARP, quindi scompare del tutto dalla rete invece di rispondere male. Risvegliata, ha risposto al ping con TTL 64 e ha accettato la connessione sulla porta 22, rifiutando l'autenticazione. Il blocco residuo è quindi una singola azione dell'utente, cioè l'installazione di una chiave SSH, che richiede la password una volta sola.

Nella seconda parte della sessione è entrato nel perimetro il corredo software `Progetto stanza (software)`, 2,3 GB sul Desktop della postazione, da far funzionare sotto Wine sulla macchina. L'ispezione diretta dei file, invece della lettura dell'inventario testuale, ha corretto tre affermazioni, ne ha aggiunta una che nessun documento riportava, ha rivelato un passo di installazione mancante ed emendato due decisioni architetturali.

Tre difetti trovati e corretti in questo progetto. Il `.gitignore` con pattern globali invece che ancorati alla radice, che escludeva strumenti e modelli da versionare. La regola di identità git tornata genericizzata dopo la copia dal template, con in più una attribuzione errata del profilo di questo repository. Cinque incoerenze interne al documento sorgente, corrette e segnalate nelle pagine di destinazione invece di essere ricopiate.

Quattro difetti trovati nel template di origine e non ancora propagati all'indietro. Il pacchetto `fix-typography` contiene versioni degli strumenti più vecchie delle copie in `tools/` alla radice del template, quindi istanziare dal pacchetto darebbe strumenti peggiori. I modelli `_notes` sotto `.claude/templates/` non sono versionati perché il `.gitignore` del template li esclude con un pattern globale, quindi un clone del template li perde. Le regole di prudenza di `fix-accents.py` e `fix-missing-accents.py` sono incoerenti fra loro sui file di codice, e la catena dei due lascia un apostrofo orfano su forme come `c'e'`: il danno è già presente in quindici punti dei sorgenti del template. I tre strumenti tipografici terminano con un errore su percorsi cross-disco, difetto che `md-unwrap.py` ha già corretto. Tutti e quattro sono annotati come domanda aperta in `.claude/context/current-work.md`, e gli ultimi due sono diagnosticati con casi minimi in MS-014.

Registro delle azioni differite, nuovo. Tre voci, con le condizioni di sblocco di ciascuna e uno strumento che le verifica. La prima nasce da una richiesta esplicita dell'utente, cioè ricordare di cancellare la copia ridondante del corredo su SSD esterno: un promemoria che vive in una conversazione è perduto, quindi vive in `docs/PENDING-ACTIONS.md` e in `tools/check-pending-actions.py`.

Riconciliazione del documento sorgente: `full_electroacoustics.docx`, 507 paragrafi, 4 tabelle, 1 immagine, circa 10.100 parole. Copertura integrale verificata e documentata in `docs/90-riferimenti/copertura-sorgente.md`. Non trasferiti soltanto 29 paragrafi vuoti, 22 segnaposto e una formula presente solo come immagine, tutti dichiarati uno per uno. Sei incoerenze interne o rispetto ai file sono state corrette e spiegate una per una in una pagina didattica dedicata, divise in quattro tipi con il metodo per riconoscere ciascuno. Il sorgente è stato archiviato sotto `_notes/`, non distrutto, con impronta SHA-256 verificata identica dopo lo spostamento.

## Precedente al 2026-09-04

Il progetto esisteva come impalcatura standard con `CLAUDE.md`, `README.md` e il sistema `.claude/` istanziato, senza documentazione tecnica propria. Il remoto GitHub era già collegato tramite l'alias SSH personale e il repository era in pari. Il materiale di progetto viveva alla radice come file di testo e un documento `.docx`, tutto ignorato da git.

## 2026-11-19 - DSP persistente e ripristino del bus, MS-246/250

Variante PipeWire 4.1.3 verificata e collaudata su file, unità utente abilitata in attesa, mute true e -60 dB senza configurazione. Individuato errore precedente di quoting che aveva avviato un secondo WirePlumber: processi diagnostici rimossi con guardie; i timeout persistono fino al riavvio del solo servizio WirePlumber, dopo snapshot dello stato e verifica dei nodi chiusi. Dump e pactl ora rispondono; causa interna dello stallo non dimostrata. Primo laboratorio crea nodi isolati ma client scade in Starting: corretto contratto con sette prove e controllo della configurazione letta, ancora da provare sul servizio. Individuata anche mancata propagazione dei codici attraverso tee; usare pipefail. Stato finale attuale DSP nuovamente inattivo e silenziato. Nessuna sovrascrittura di dati personali o configurazioni precedenti.

File toccati: `docs/60-dsp/57-dsp-persistente.md`, `docs/58-piano-dsp-persistente.md`, `tools/monitor_dsp.py`, `tools/test_monitor_dsp.py`, `config/camilladsp/`, `config/systemd/user/diy-monitor-dsp.service`, `docs/OPERATIONS-LOG.md`, STACK, snapshot, current-work e questo registro; script, rapporti e ripresa privati.

## 2026-11-19 - Banco DSP e installazione corrente verificati, MS-251/256

Client corretto provato, banco virtuale normale/volume/mute e mutazione reale dei lati riusciti. Rampa iniziale e zero a regime separati; uscita 1 del registratore delimitata con riscontro del sorgente e cinque casi negativi. Comando corrente diy-monitor-dsp e release 1.0.0 creati su percorsi nuovi; primo prototipo preservato. Guasto SIGKILL del solo motore porta a ripartenza automatica in attesa silenziata senza configurazione. Default, nodi hardware e quantum preservati. Installatore provato nella home isolata, reinstallazione rifiutata e sette file operativi verificati. Prove persistenti nella home e copiate in privato. Revisione finale separata in corso; prossimo fronte ingombri/CAD, riavvio sistema ancora da provare. Procedura pubblica nuova nel blocco ambiente da propagare dopo verifica.

File toccati: `tools/dsp_pipewire.py`, `tools/collauda-dsp-pipewire.py`, `tools/test_dsp_pipewire.py`, `tools/installa-dsp-utente.py`, `tools/test_installa_dsp.py`, `config/camilladsp/monitor-dsp.sh`, `docs/10-ambiente/camilladsp-servizio-utente.md`, indici docs, verifica trasferimento, fonti, `docs/58-piano-dsp-persistente.md`, `docs/OPERATIONS-LOG.md`, `tools/roadmap-items.yml`, snapshot, decisioni e contesto; prove, comandi e ripresa privati.

## 2026-11-19 - Revisione DSP e nuova prova reale, MS-257

Tre rilievi della revisione riprodotti con prove rosse e corretti: rifiuto di pipeline occupata senza Stop, durata esatta anche con codice0, mutazione accettata solo per RoutingMismatch. Undici prove banco e sette client verdi; delta riletto dal revisore senza residui. Copia nuova pipewire-bench-1.0.1 collaudata realmente su tutti i casi e mutazione; servizio riportato Inactive/mute/-60/null. Installatore verifica otto file correnti. Applicata documentazione didattica, voce4 e approfondimento sul legame fra prova e proprietà della pipeline. Il prossimo passo è il consolidamento dei controlli documentali e gli ingombri CAD.

File toccati: `tools/dsp_pipewire.py`, `tools/collauda-dsp-pipewire.py`, `tools/test_dsp_pipewire.py`, `tools/installa-dsp-utente.py`, runbook DSP, piano58, registro operativo, STACK, `studio-didattico-master.md`, `refactor-04-dsp-prove-e-proprieta.md` e questo registro; nuova prova reale e ripresa private.

## 2026-11-19 - Controlli DSP e modelli esplorativi del ripiano, MS-258/261

Controlli documentali mirati verdi dopo conservazione delle fonti originali, stato PA-038 esplicito ed elenchi dei file. Persistono rilievi generali di modello e accenti del controllo di chiusura, senza dichiarazione di via libera generale. Tre scatole parametrizzate confrontate: 8,737, 11,164 e 13,516 L lordi, schermi massimi 55,2-63,1 cm con margini ipotizzati. Sei test geometrici verdi; tre modelli FreeCAD e STEP collaudati, posizione alterata rilevata. Corretto il criterio di contatto per solidi tangenti dopo diagnostica; DXF CADCraft verificati anche con scala errata rifiutata. Corrette etichette e risoluzione del font dopo ispezione delle immagini. In corso viste 3D e pianta, pagina di confronto, revisione e consolidamento. Nessun driver, volume netto o ordine costruttivo approvato.

File toccati: `docs/50-progettazione/59-studio-ingombri-cabinet.md`, `docs/piani/2026-11-19-cabinet-parametrici.md`, `config/cabinet/studio-st120.json`, `tools/studia_ingombri.py`, `tools/test_studia_ingombri.py`, `tools/genera-cabinet-freecad.py`, `tools/cabinet-cadcraft.py`, `tools/cabinet-vista.FCMacro`, `docs/OPERATIONS-LOG.md`, STACK e questo registro; fonti, eccezioni privacy, prove e immagini private, output in build. Gli originali esterni restano preservati.

## 2026-11-19 - Kit portatile verificato e ripresa per quota, MS-262/264

Viste finali verificate, indice locale HTML ispezionato, kit ZIP da 1138018 byte con 82 impronte verificato ed estratto in una cartella nuova della home Ubuntu. Tre nativi con vista riaperti, dodici pannelli e volumi corretti. Verifica incrociata fra FreeCAD e CADCraft e mille casi dei vertici trasformati; seconda revisione CAD bloccata dalla quota e sostituita da verifica dichiarata in prima persona. Stato CPU riuscito, DSP inattivo/silenziato; riavvio richiede autenticazione e non è eseguito. Sessione usageLimited, nessun lavoro nuovo avviato oltre il salvataggio dello stato. Controlli generali con rilievi già registrati; Git e chiudi restano manuali. Progetto esecutivo e ricerca driver ancora aperti.

File toccati: pagina59, piano CAD, `tools/rendi-studio-cabinet.py`, macro vista, `docs/OPERATIONS-LOG.md`, snapshot, current-work, roadmap e questo registro; sorgenti e modelli nel kit, prove, ripresa e messaggio di commit privati. Nessuna cancellazione esterna o nuovo backup con rotazione.

## 2026-11-19 - Riavvio verificato e servizio MIDI da correggere, MS-266/269

L'utente ha eseguito il riavvio interattivo richiesto. Nuovo boot alle 14:21:33 CET, otto policy CPU corrette e servizio riuscito; 82 impronte del kit coincidenti, tre modelli FreeCAD e GUI A24 riaperti. Intero banco DSP ripetuto e riuscito, compreso lo scambio reale dei canali; nessun nodo residuo e motore riportato Inactive, mute true, -60 dB, configurazione null. La disponibilità è verificata dopo accesso utente, con Linger=no. Prove e immagini conservate in una nuova cartella Ubuntu e scaricate nel livello privato. Non richiedere un altro riavvio per ripetere la stessa verifica.

La lettura delle unità fallite rileva FluidSynth: 218/CAPABILITIES nei processi ausiliari, programma principale mai avviato. Letti unità, journal e versione senza modificare protezioni o impostazioni; la causa precisa resta da dimostrare. Aperta PA-040 con riproduzione isolata e prova funzionale MIDI come prossima attività. Nessun backup avviato: conservazione dei tre Full da rivedere prima del punto finale. Il goal esteso resta usageLimited e il progetto complessivo aperto; questo giro conclude la verifica richiesta dopo il riavvio. Nessun agente parallelo avviato e nessuna operazione Git di scrittura.

File toccati: `docs/10-ambiente/collaudo-dopo-riavvio-2026-11.md`, README ambiente, runbook CamillaDSP e FreeCAD, `verifica-prima-del-trasferimento.md`, `docs/OPERATIONS-LOG.md`, `docs/PENDING-ACTIONS.md`, `tools/roadmap-items.yml`, `.claude/memory/index.md`, `.claude/context/current-work.md`, `.claude/context/roadmap.md` e questo registro; script, log, acquisizioni, copia dell'output utente, file di ripresa e messaggio proposto nel livello privato. La voce 28 della roadmap è rimossa perché la sua verifica dopo riavvio è conclusa; l'errore MIDI ha una nuova voce distinta.

Consolidamento MS-269: cinque pagine ambiente propagate, 23 allineate al gemello; 70 impronte della copia locale delle prove coincidenti. Otto verifiche documentali mirate riuscite dopo normalizzazione di un precedente report privato. Roadmap rigenerata e riletta, con i rilievi generali ancora dichiarati. Non proporre chiudi finché il suo controllo generale non termina verde.

## 2026-11-19 - Ripresa dello sviluppo e causa MIDI isolata, MS-270/271

L'utente autorizza a continuare. Ripresa coerente, template avanti di quattro commit senza allineamento automatico, rapporto sicurezza assente dichiarato. Diagnosi con undici casi transitori: errore 218 riprodotto da ciascuna delle opzioni ProtectKernelModules e ProtectKernelLogs con PrivateUsers; gruppo originale senza entrambe riuscito. Journal kernel con rifiuto setpcap nel profilo unprivileged_userns. Nessuna modifica persistente alla macchina; restano istanza MIDI funzionale, correzione locale e nuova sessione. Nessun subagente avviato.

File toccati: `docs/10-ambiente/fluidsynth-diagnosi-e-collaudo.md`, `docs/OPERATIONS-LOG.md`, `.claude/context/current-work.md` e questo registro; script e acquisizioni diagnostiche nel livello privato. Prima sonda corretta da systemd --version a systemctl --version dopo errore PATH conservato.

## 2026-11-19 - MIDI corretto e backup finale avviato, MS-272/274

MIDI su istanza isolata produce segnale e controllo silenzioso; primo banco fallito su baseline provvisoria auto_null, corretto con attesa osservata prima del laboratorio. Nuovo drop-in esclusivo con due sole opzioni incompatibili disattivate; unità distribuita identica, policy globale a 1, avvio anche con nuovo manager alle 17:36:55. Zero unità fallite, PA-040 compiuta. Avvisi UTS e GLib dichiarati, nessun hardware o carico DAW qualificato. Prove persistenti e copia locale, 91 impronte coincidenti.

Ricognizione backup e spazio: nuovo Full avviato alle 17:41:11 dopo aumento e rilettura della conservazione da tre a quattro per non eliminare punti precedenti. Attendere Success e rilettura; poi copia in nuova cartella J, lasciando quella del 18 novembre fino alla verifica e autorizzazione dei suoi due file. Nessuna cancellazione esterna eseguita, nessun subagente o scrittura Git.

File toccati: runbook FluidSynth, README ambiente, collaudo dopo riavvio, verifica trasferimento, `config/systemd/fluidsynth.service.d/20-userns-compat.conf`, `docs/PENDING-ACTIONS.md`, `docs/OPERATIONS-LOG.md`, `tools/roadmap-items.yml`, snapshot, current-work, roadmap e questo registro; prove, script e dati compilati privati. La voce 38 MIDI è rimossa dalla roadmap dopo verifica del completamento.

## 2026-11-19 - Backup finale riletto e copia esterna in corso, MS-275

Full terminato Success alle 17:49:25, quattro punti non corrotti e tre precedenti conservati. Rilettura di otto file pertinenti e delle 82 voci del kit CAD riuscita; percorsi del mount controllati per non seguire link verso i dati vivi, deposito escluso, sessione di mount chiusa. Archivio 20995842048 byte e descrittore 35790 byte, hash a flusso. Trasferimento in nuova cartella J avviato, verifica e autorizzazione dei due file esterni precedenti ancora da concludere. Nessuna cancellazione o sovrascrittura della copia del 18.

File toccati: nuovo runbook `docs/10-ambiente/backup-finale-setup-2026-11.md`, README ambiente, registro operativo, current-work e questo registro; script di copia e controlli, rapporti delle due letture, ripresa privata. Blocco ambiente di 25 pagine sincronizzato; undici controlli documentali riusciti su tredici, residui i quattro hook e le due tabelle di template già noti. Nessun subagente avviato, nessuna operazione Git di scrittura.

## 2026-11-19 - Copia J verificata e pulizia rinviata per scollegamento, MS-276

Copia del nuovo VBK e VBM conclusa alle 17:59:32, dimensioni e SHA-256 coincidenti, ricevuta locale e sul disco. Dopo la domanda sui due file esatti del 18 novembre, l'utente risponde sì ma deve staccare J subito: nessuna cancellazione, nessun nuovo accesso al supporto e pulizia rinviata. Espulsione sicura demandata a Windows, non dichiarata eseguita dall'agente. Nessun trasferimento dell'agente rimane attivo; questo non prova l'assenza di altri programmi che tengano file aperti. Quattro punti locali preservati; continuare solo su Ubuntu e repository.

File toccati: `docs/10-ambiente/backup-finale-setup-2026-11.md`, `docs/OPERATIONS-LOG.md`, `docs/PENDING-ACTIONS.md`, `tools/roadmap-items.yml`, `.claude/memory/index.md`, `.claude/context/current-work.md`, `.claude/context/roadmap.md` e questo registro; ricevute, script preparato di sostituzione non eseguito, ripresa e messaggio proposto privati. Nessun subagente e nessuna scrittura Git. I controlli generali di chiusura restano distinti dal collaudo MIDI e backup, entrambi riusciti.

Controlli finali sul solo repository e gemello: otto verifiche mirate riuscite, 25 pagine ambiente allineate, diff pulito; roadmap ricalcolata e riletta in roadmap-midi-finale-20261119.txt privato. Non è stato riaperto J dopo la richiesta di scollegamento. Restano i rilievi generali sui quattro hook e sulle due tabelle, con la precedente segnalazione degli accenti nel controllo di chiusura: chiudi non viene dichiarato verde. Ripresa precedente copiata prima della riscrittura finale, messaggio proposto aggiornato, nessuna impronta di chiusura registrata.

## 2026-11-20 - Ricollegamento, pulizia autorizzata e uso CamillaDSP, MS-277/278

**Template:** nessuna. Campo aggiunto retrospettivamente il 2026-11-20 all'adozione del registro; le eventuali lezioni del giro sono riconciliate nella voce di consolidamento corrente.

Ripresa coerente, stesso HEAD e lavoro precedente conservato; template avanti di cinque commit, nessun allineamento generale. Dopo il ricollegamento richiesto dall'utente completata la sostituzione già autorizzata dei due file esterni del 18 novembre. Script esaminato, nuovo backup ricontrollato per dimensioni e SHA-256 prima della rimozione; vecchi nomi assenti e ricevuta precedente presente. Recuperati 19909348066 byte, spazio libero finale 84938194944 byte. Nessun altro file rimosso e nessun nuovo backup avviato.

CamillaDSP risponde via SSH con versione4.1.3, Inactive, mute true, -60dB. Spiegata la funzione nella coppia attiva a due vie, quattro canali complessivi; nuovo documento pratico distingue software, interfaccia, amplificazione, profili e latenza di registrazione. Fonti ufficiali4.1.3 rilette per motore e backend; nessuna GUI installata o profilo finale caricato. Nessun subagente avviato, nessun add/commit/push.

File toccati: `docs/10-ambiente/camilladsp-uso-quotidiano.md`, README ambiente, runbook backup finale, `docs/60-dsp/57-dsp-persistente.md`, `docs/PENDING-ACTIONS.md`, `docs/OPERATIONS-LOG.md`, `tools/roadmap-items.yml`, snapshot, current-work, roadmap e questo registro; rapporto di pulizia, lettura DSP, ripresa e messaggio proposto privati. La guida e il chiarimento terminologico descrivono lo stato attuale e il progetto, non una nuova funzione implementata.

Consolidamento: 26 pagine ambiente allineate al gemello; Markdown, comandi, EOL, memoria, affermazioni, privacy e diff verificati senza errori pertinenti. Roadmap rigenerata e riletta dal rapporto privato roadmap-stato-20261120.txt: tre geometrie esplorative, poi dati stanza/target, driver e CAD esecutivo. Restano i quattro hook e le due tabelle già segnalati; nessuna proposta di chiudi tutto verde. File di ripresa precedente conservato prima dell'aggiornamento e messaggio proposto pronto, senza registrazione dell'impronta di chiusura.
## 2026-11-25 - Modelli e CAD nominali verificati, consolidamento in corso

**Template:** nessuna nuova lezione; applicati i presidi già presenti su prove, provenienza e rigenerazione.

Dopo il commit manuale 7c7c864, completati circuito reflex con fase e volume del tubo, pistone ideale e somma LR4 con offset/RC. Geometria nominale dei tre cabinet con incassi, centri di montaggio e rinforzo: sette solidi per variante, dodici profili DXF e distinta per coppia. Rapporto con 108 casi reflex, 27 angolari e 18 elettrici; nessun guadagno reale dell'amplificatore presunto. Suite nuova osservata: 31 test e nove subtest verdi; segno del condotto e raggio alterati rilevati. FreeCAD 1.1.4 reale ricomputa, riapre i nativi e reimporta gli STEP; GUI isolata ispezionata. CADCraft 0.20.1 rilegge quote, aree, perimetri e unità. Nessuna installazione, operazione Git di scrittura o qualifica fisica.

Relazione docs/64 e quattro figure Org-A prodotte. Tutte le sei pagine viste; un ultimo ritocco alle tacche logaritmiche e alla rasterizzazione della mappa richiede rebuild e QA mirato prima della consegna. Kit locale di 52 file generato e verificato prima di quel ritocco, quindi da aggiornare. La prova di rigenerazione con SVG già esistenti e quella di stabilità della data del rapporto coprono due difetti realmente riprodotti. Restano aggiornamento degli indici operativi e controlli completi. File scritti: nuovi moduli acustica/progetto/studio, sei suite, generatori e banco CAD, figure, consegna, pagina64 e piano, input JSON, risultati, fonti e contesto; memoria e ripresa aggiornate nello stesso giro.


## 2026-11-25 - Consegna nominale e controlli completati, MS-319

**Template:** nessuna nuova lezione; usati i contratti esistenti su prove e provenienza. Sette lezioni precedenti ancora aperte.

Completati tutti i task del piano reflex/direttività/CAD. Rapporto 108/27/18 casi e tre geometrie; 31 test e nove subtest verdi. Modelli FCStd, STEP e DXF verificati, kit da 52 file e 2.435.754 byte coerente con i collaudi. Relazione di sei pagine interamente ispezionata; quattro PDF correnti con QA registrato. Dopo la correzione degli accenti la nuova renderizzazione delle sei pagine è identica alle immagini già viste. Rimossi 34 PNG QA con ricevuta e due cache temporanee create dai test; fonti originali, archivi e viste CAD conservati.

Il primo gate completo ha superato i 37 controlli locali ma rilevato accenti mancanti nei nuovi testi. Correzioni nel sorgente e nel README generato, poi rapporto/figure/PDF/kit ricostruiti: secondo gate completo con «Controlli verdi». Ultima ripetizione richiesta dopo questa persistenza, rapporto chiudi-controlli-finale.txt nel livello privato. Nessuna nuova esclusione per ottenere il verde. Le ancore di quattro schede e il rapporto sicurezza assente restano dichiarati; gate pacchetti senza risposta, nessuna installazione.

Roadmap e PENDING aggiornati: nominale sviluppato, scelte esecutive e riscontri fisici differiti. La roadmap conserva 26 voci aperte. Preparato per chiudi un perimetro esatto che esclude i due GRC preesistenti, riservati al template; il commit resta manuale. Nessuna scrittura Git, deploy o nuova impronta di ripresa. File scritti e riletti: modelli/suite/generatori CAD e kit, dati/rapporti/figure, docs/64 e sorgenti PDF, STATO/PENDING/OPS e indici delle prove/fonti/catalogo, piano/roadmap/controlli, STACK/didattica, snapshot/current-work e questo registro; ripresa e messaggio proposto privati.
## 2026-11-25 - Ripresa dopo chiusura e difetto di ricostruzione

**Template:** nessuna nuova lezione; applicata la norma sulle prove che esercitano i dati reali del confine dichiarato.

Chiusura manuale acquisita: dcb5e18, impronta coerente, due soli GRC preesistenti. Il proprietario richiede di proseguire fino al completamento. Prova su archivio Git dei soli sorgenti: figure e tavole cercano font in un kit ignorato assente; tre test della consegna richiedono CAD/PDF generati sul vecchio workspace. I verdi locali di MS-319 restano validi per quel workspace e non attestavano il clone. Il primo tentativo nel sandbox ha incluso una negazione dei file temporanei; ripetuto con i permessi appropriati, il difetto di risorse è confermato. Piano docs/piani/2026-11-25-ricostruzione-da-sorgenti.md, correzione inline in corso. Nessun nuovo requisito fisico, installazione o scrittura Git.

File scritti: piano di ricostruzione e questo registro; archivio sorgenti, rapporti e banco pulito nel livello privato/build. Template99b13ff, gate dovuto senza risposta, sicurezza ancora senza rapporto.


## 2026-11-26 - Ricostruzione verificata e consegna consolidata, MS-320

**Template:** nessuna nuova lezione; applicati i presidi già disponibili su risorse esplicite e prove pertinenti. Sette lezioni precedenti ancora aperte.

Correzione conclusa: selezione font condivisa, contratti del kit autonomi con fixture dichiarate e ricostruzione reale da sorgenti senza vecchi build. Suite completa del blocco: 42 test e nove subtest verdi. CADCraft reale rilegge dodici profili per tre varianti; i nativi FreeCAD e le equazioni di MS-319 sono invariati. Un percorso assoluto nello stile CADCraft non è riconosciuto come TrueType: mantenuto il nome file con verifica esplicita del motore, senza installazioni.

Artefatti precedenti archiviati e verificati prima dell'aggiornamento. Quattro PDF correnti con QA, relazione64 sei pagine: prime cinque identiche per hash delle immagini, sesta ispezionata; recap aggiornato e tavola A24 visti. Kit di 55 file e 2.444.936 byte verificato, fonte durevole nel vault. Fonti205/38, catalogo177 e didattica10. Rimossi14 PNG QA, cache e banco iniziale dopo verifica dell'archivio Git435 voci; temporaneo Craft fuori repository eliminato con autorizzazione specifica. Nessun originale o dato personale toccato.

Primo gate completo dopo le correzioni: «Controlli verdi», 39 comandi locali. La nuova persistenza richiede l'ultima ripetizione prima di proporre chiudi, rapporto chiudi-ms320-finale.txt nel livello privato. Nessuna esclusione nuova, nessuna modifica al template o al runtime audio. I due GRC preesistenti restano fuori dal perimetro; commit/push/deploy manuali, impronta soltanto dopo la chiusura dell'utente. Piano, indice, current-work e ripresa consolidati sulla base dcb5e18; roadmap ancora26 voci aperte, fisiche sospese e gate senza risposta.

File scritti e riletti: font_Org-A e prove, test di ricostruzione, generatori di grafici/tavole, kit e contratti, cinque figure, capitolo64/LaTeX/PDF/manifesti, STATO/PENDING/artefatti/catalogo/fonti, piano/controlli/STACK e didattica10, registro operativo, memoria/current-work e ripresa. Non è stata introdotta una nuova richiesta fisica.


## 2026-11-26 - Via aperta e caratterizzazione su file in sviluppo, MS-321

**Template:** nessuna nuova lezione; riusati ricerca tracciabile, prove che misurano e input espliciti.

Chiusura MS-320 acquisita nel commit19e56b3 e richiesta di continuazione ricevuta. PA-014 contieneva una premessa non sostenuta: salvare dati con ARTA non produce automaticamente un GLL. AFMG documenta SpeakerLab con licenza commerciale e autorizzazioni dei modelli per Focus. Ricerca mirata su manuali ufficiali e repository: OSM1.5.2 GPL3 fissato al commit1e08de2, MATAA al5fd77c0, VituixCAD2.0.135.2 e ARTA1.9.8. OSM EULA2026 non va estesa retroattivamente alla release GPL. Nei sorgenti OSM gli export hanno quattro colonne e usano la fase memorizzata; è un rilievo statico, non una prova dell'app.

Implementato il confronto locale dei file con24 test verdi. Due difetti della prima implementazione sono stati riprodotti con prove rosse: griglie ampie che attraversano i bordi della banda risultavano nascoste dal taglio agli estremi, e percorsi con prefisso punto non superavano il proprio check. Corretto il controllo sugli intervalli originali che intersecano la banda e normalizzati soltanto i percorsi relativi. Manifesti con forma errata sono rifiutati; snapshot dei byte firmato e conservato. Collegamento reale fuori dataset rifiutato. Nessuna fase inventata, estrapolazione, per-curva normalizzazione o qualifica hardware. Ancora da completare esempio sintetico, integrazione documentale e gate.

File scritti: piano, scope/sources/brief del nuovo topic, otto schede tecniche nel registro canonico, modulo e suite, index/current-work e questo registro. Prove grezze HTTPS nel livello privato; niente nuovi accessi a J, installazioni, hardware, scritture Git o altri agenti.


## 2026-11-26 - Caratterizzazione su file verificata, MS-321

**Template:** nessuna nuova lezione; applicati i presidi esistenti su ricerca, identità delle fonti e prove. Sette lezioni precedenti aperte.

Completati importatore/evaluatore,26 test ed esempio analitico di cinque curve. Quattro entro±2dB, verticale+10 fuori di3,29644dB;17 file firmati più manifesto e rapporto durevole nel vault. La mutazione del riferimento comune è rilevata; ripristino del sorgente verificato per SHA. CLI separa integrità e risultato sui dati, hardware_qualified falso anche con etichetta measured. Nessuna acquisizione o qualifica fisica.

Ricerca e correzioni ARTA/GLL consolidate in docs/65,30,70 e PA-014, ancora aperta per scelte/qualifiche future. Fonte VituixCAD aggiornata mantenendo l'ID storico dopo il rifiuto della guardia strutturale: nessuna forzatura. Mappa213 fonti/46 curate/167 storiche,132 file e375 usi; catalogo184, didattica11. Recap rigenerato, pagine1/4/5/6/7 viste e QA confermato; cinque PNG rimossi con ricevuta. Gli altri tre PDF e il kit nominale55 file sono coerenti. Il driver globale Git astextplain trattava il PDF come testo: aggiunta classificazione binaria in .gitattributes, hash PDF e controllo documenti invariati.

Primo gate completo con «Controlli verdi»,41 comandi locali. Ultima verifica dopo la persistenza in chiudi-finale.txt privato, da leggere prima di proporre chiudi. Piano completato, memoria/current-work/ripresa e messaggio preparati sul main19e56b3; due GRC preesistenti esclusi dal perimetro manuale.26 voci roadmap aperte, fisiche sospese, gate pacchetti senza risposta e sicurezza non verificata. Nessun add/commit/push/deploy, installazione o agente parallelo.

File scritti: modulo e suite, dataset/rapporto e topic di ricerca, fonti canoniche e mappa, docs/65/30/70/PENDING/STATO/README/artefatti, recap e manifesto QA, catalogo, piano/roadmap/controlli/STACK/didattica11, .gitattributes, registro operativo, memoria/current-work e ripresa privata. Originali e ricevute precedenti conservati.


## 2026-11-26 - Somma dei driver su file avviata, MS-322

**Template:** nessuna nuova lezione; applicati input espliciti e prove analitiche indipendenti.

Chiusura MS-321 verificata nel commit ea70a7b, nuova prosecuzione autorizzata. Piano scritto prima del codice. Il nucleo della somma usa coefficienti digitali espliciti, griglie identiche e fase disponibile; sette prove rosse per modulo assente, poi verdi. La cancellazione fra fasi opposte distingue la somma complessa dalla somma dei moduli; ritardo positivo verificato con fase negativa. Ancora da completare manifesto, qualità degli input, export dei nulli, esempio e gate.

File scritti: piano, somma_acustica.py e test_somma_acustica.py, index/current-work e questo registro, ripresa privata con backup. Nessuna nuova installazione o acquisizione, nessun agente parallelo e nessuna scrittura Git.


## 2026-11-26 - Somma acustica su file verificata, MS-322

**Template:** nessuna nuova lezione; applicati snapshot espliciti, ricerca nel catalogo e prove pertinenti. Sette lezioni precedenti aperte.

Completati calcolo, manifesto, qualità input ed export;22 test verdi. LR4 digitale confrontato con il modello continuo alla frequenza bilineare, tre casi su242 frequenze:1/circa0/sqrt(0,5) al taglio. Pacchetti integri da8 file, due casi fuori bersaglio. Il downstream reale mantiene simulated e hardware_qualified falso. Coerenza risultante sconosciuta, riferimenti dichiarati e griglie identiche; input inaffidabili non esportano dataset/FRD. Nei nulli fase vuota, parti complesse preservate e pavimento dichiarato.

Revisione: file riusato dai due rami poteva cambiare fra due letture; prova rossa2!=1, cache per percorso normalizzato, poi verde. Mutazioni di somma dei moduli e doppia lettura rilevate, ciascuna ripristinata alla propria base con SHA identico.25 artefatti precedenti archiviati e riletti prima delle nuove impronte, calcoli invariati. Recap/manifesto precedenti conservati; quattro PDF correnti con QA, tutte le sette pagine del recap viste e sette PNG rimossi con ricevuta. Fonti213/46 curate,139 file/375 usi; catalogo189, didattica12. Nessuna nuova lettura bibliografica, installazione o qualifica fisica.

Primo gate:45 dei46 comandi locali passati, blocco su Test-Allineamento per deployment ancorata prima del contenuto3ce3c93. Scheda riletta per intero contro ricevuta MS-317, unità locale, ADR e runbook; aggiornata soltanto la firma a ea70a7b. Non è un nuovo controllo del runtime. Controllo mirato ora senza invarianti rotti; altre tre ancore non avanzate. Ultimo gate dopo la persistenza in chiudi-finale.txt privato, da leggere prima di proporre la milestone manuale.

File scritti: somma_acustica e suite, dataset/rapporti, docs/66/65/STATO/PENDING/README/artefatti, recap e manifesto QA, catalogo/mappa, piano/roadmap/controlli/STACK/deployment/didattica12, registro operativo, memoria/current-work e ripresa privata. Due GRC preesistenti esclusi. Nessun add/commit/push/deploy, agente parallelo, accesso a J o richiesta fisica. Modelli e kit precedenti ancora coerenti.


## 2026-11-26 - Catena di riferimento in consolidamento, MS-323

**Template:** nessuna nuova lezione; applicate ricerca tracciabile e distinzione fra specifica, inferenza e qualifica.

Chiusura MS-322 verificata in ac01f66 e mandato di consolidare la catena ricevuto. Inventario dei capitoli20/55/63/64/65/66, dati e mappe esistenti; nessun nuovo accesso a dischi esterni. Riletti manuali UMC1820, V3, A800 e datasheet SB; prezzi dei venditori osservati con varianti e condizioni, non preventivo per consegna italiana. Portalino Dayton di calibrazione leggibile senza seriale; PDF ufficiale non letto perché la risposta è HTML di verifica, anche con HTTP200. Non confondere lo snippet con il documento. Proposta tecnica e distinta in preparazione, nessuna scelta d'acquisto già approvata.

File scritti: piano, scope del topic, index/current-work e questo registro; ripresa con backup e risposta Dayton conservati privatamente. Nessun agente parallelo, scrittura Git, installazione o richiesta fisica.

## 2026-11-26 - Scelta V3 ricevuta e registrata, MS-323

**Template:** nessuna nuova lezione; decisione del proprietario registrata nel suo perimetro.

Il proprietario sceglie di mantenere i due V3 per priorità al costo dopo il confronto con A800. ADR-058 e dato della catena aggiornati; non autorizza acquisti o qualifica fisica. Punto C-01 sul collegamento TRS-RCA esplicito, guadagni e protezioni ancora da determinare. Nessuna modifica a profili, mappa hardware o CAD.

File scritti: decisions, questo registro e data/catena-riferimento.json; proposta67 e fonti già preparate. Ripresa privata da consolidare nello stesso giro, prima della verifica finale.

## 2026-11-26 - Catena di riferimento consolidata e verificata, MS-323

**Template:** nessuna nuova lezione; applicati i presidi esistenti di ricerca, fonti e prova. Sette lezioni precedenti aperte.

Consolidati capitolo67, distinta JSON e ADR-058 dopo la conferma esplicita V3 per costo. Quantità e mappa nominale riscontrate nei dati e nei manuali: una interfaccia a host alternativo, due coppie di driver in A24, due finali stereo esterni, quattro linee e quattro coppie di potenza indipendenti. C-01 fra uscite bilanciate e RCA resta aperto. Nessun ordine, cablaggio effettivo o rilascio costruttivo.

Somme Decimal coerenti: 587,25 euro osservati e 867,25-1087,25 con stime senza switch, esclusioni esplicite; A800 confronto non scelto. Revisione commerciale corrente distinta dalla tabella storica63. Fonti 215/51 curate/164 storiche, 143 file/395 usi; una curata da verificare/non letta per risposta HTML Dayton. Catalogo 195, didattica13. Nessun DOI nuovo o fonte fallita promossa come letta.

Quattro PDF coerenti con QA; due rigenerati, tutte le 16 pagine correnti coperte dall'ispezione, 16 PNG rimossi con ricevuta SHA. Precedenti PDF/manifesto conservati, kit nominale 55 file ancora coerente. Primo chiudi -SoloControlli con «Controlli verdi» e tutti i 46 comandi locali passati; nessun nuovo test per questa revisione documentale. Ultimo gate dopo questa persistenza nel rapporto chiudi-finale.txt privato, da leggere prima di proporre chiudi. Controllo identità personali sui file tracciati senza riscontri.

Due ancore testuali del helper privato hanno fermato l'aggiornamento documentale: riletto il testo e corrette le corrispondenze, senza forzature. La correzione degli spazi nella prosa ha richiesto rigenerazione ordinaria della mappa e dei PDF prima della QA finale. Primo richiamo del controllo identità al percorso tools inesistente; trovato con rg il file nel template e rieseguito correttamente. Non erano guasti del software audio.

File scritti e riletti: distinta e docs/67, piano e topic di ricerca, schede canoniche/mappa e catalogo, ADR-058, capitoli63/STATO/PENDING/README/artefatti, LaTeX/due PDF/manifesto QA, roadmap/STACK/didattica13, registro operativo, memoria/current-work e ripresa privata con backup. Perimetro manuale esclude due GRC preesistenti. Roadmap 26 aperte, fisiche sospese, gate pacchetti senza risposta e sicurezza non verificata. Nessun agente parallelo, scrittura Git, installazione o accesso a dischi esterni.

## 2026-11-26 - Cablaggio delle quattro vie specificato, MS-324

**Template:** nessuna nuova lezione. Riusati registro delle fonti e distinzione fra dato osservato e specifica.

Chiusura MS-323 verificata in 71a50a9. Sviluppato schema numerato L05-L08 e P05-P08 in capitolo68, con pinout diretto ring isolato e riserva differenziale a due DTI. Manuale UMC1820 conferma TRS e +16 dBu; un resoconto su un esemplare indica tip pilotato. Nessuna autorizzazione ufficiale al ring a massa recuperata. La sequenza in ADR-059 conserva prima il ramo economico e i criteri per abbandonarlo. Tutte le prove fisiche restano differite.

Confronto puntuale tabella-JSON sui quattro canali, indici, etichette e quantità delle due varianti. Riferimenti 4,889919 V RMS per +16 dBu, 48,9 e 489 mV RMS per attenuazioni ipotetiche di 40 e 20 dB. Due DTI aggiungono 154 euro prima dei cavi extra. Fonti 219/55 curate e 164 storiche, 145 file/400 usi, catalogo 198. Il controllo PDF in parallelo al primo build ha osservato una sorgente non ancora consolidata e un intermedio. Controllo ripetuto a build fermo. La QA ha corretto un rimando storico del recap. WordCraft ha poi incontrato ACL Windows sulla cartella temporanea, rieseguito con autorizzazione. Recap corrente con cinque pagine nuove viste e due identiche a quelle già viste, 14 render con impronte conservate e rimossi. Altri tre PDF correnti.

File toccati: capitoli 67-68 e piano, dati della catena, ricerca C-01, schede e mappa fonti, catalogo, documenti di stato, recap e manifesto QA, `tools/roadmap-items.yml`, ADR, memoria e ripresa. Nessun nuovo test o modifica software. Rapporto finale privato chiudi-finale.txt, da leggere prima della proposta manuale. Due GRC preesistenti esclusi e stage lasciato vuoto.

Il seguito didattico è nella scheda 13, sezione MS-324 sul percorso di corrente.

## 2026-11-27 - Pubblicazione della MS-324 registrata, MS-325

**Template:** nessuna. La differenza tra giorno di lavoro e giorno di pubblicazione è registrata nel diario.

Il commit 2992e12 ha pubblicato la MS-324 su main il 2026-11-27. Main e origin/main coincidono e l'impronta delle 09:20 è coerente. Il lavoro tecnico resta registrato nella voce del 26 novembre. Il controllo precedente al commit era verde. Al controllo successivo `lint-memoria.py` ha confrontato la data del commit con l'ultima voce del giorno precedente e ha classificato `tools/roadmap-items.yml` fra i file sotto tools. Questa voce registra la pubblicazione con la data effettiva.

File toccati: `.claude/memory/progress.md`, `.claude/memory/index.md`, `.claude/context/current-work.md`, `docs/OPERATIONS-LOG.md` e ripresa privata. Verifica mirata con `python tools/lint-memoria.py`, esito completo nel rapporto privato di riallineamento.

## 2026-11-27 - Piastra e ingombri del retro A24 verificati sul modello, MS-326

**Template:** nessuna. Prova reale di riapertura del disegno, caso contrario con fori specchiati.

Base f69041b, pubblicazione di MS-325 verificata. MS-326 sviluppa retro A24 in capitolo69 e config/cabinet/retro-a24.json. Candidato NL4MPXX su piastra rimovibile 80 × 70 × 3 mm, apertura MDF Ø50 centrata a u110/z75 e due contatti per ciascuna via. Quote e ferramenta distinte dalle condizioni di rilascio. Il dossier Neutrik distingue lato spina e lato morsetti. Le due copie locali delle foto richieste sono state lette e cancellate dopo la verifica degli originali. Nessuna copia trasferita nel progetto. Usato soltanto il riscontro qualitativo di parete e accesso parzialmente occultato.

Sul ripiano nominale ST-120 di 1180 × 300 mm, quota 930 mm, A24 a 30° proietta 274,5 mm. Con la riserva assiale di 110 mm dalla piastra proietta 317,4 mm, eccedenza di 17,4 mm rispetto al ripiano prima dei margini. La formula usa quote pubbliche già registrate e non ricava la distanza dalla parete dalle foto. L'inviluppo interno ha 39,7 mm liberi rispetto ai driver e 101 mm rispetto al rinforzo. Il corridoio HF mantiene 14 mm dal bordo della finestra. Cablaggio e ferramenta da qualificare.

CADCraft 0.20.1 riapre 13 profili in millimetri, inclusi i fori asimmetrici. La diagonale specchiata conserva diametri e aree ma viene respinta dal controllo dei centri. Tavola PDF A3 vista dopo aver accorciato la linea che intersecava le etichette. Recap aggiornato, cinque pagine cambiate viste, due identiche per SHA a pagine già viste. Quattro PDF del fascicolo correnti e tavola separata, 17 render di servizio rimossi con impronte, precedenti recap e tavola conservati. Kit nominale invariato e coerente.

Mappa delle fonti 224/60 curate/164 storiche, 149 file nel perimetro e 406 usi. Catalogo 201; guida Dayton ancora non letta. Cinque fonti Neutrik nuove, con vista delle quote e copertura registrate. La sandbox ha negato il primo download dei PDF, riuscito con autorizzazione. Zero subagenti. Nessun nuovo modulo di produzione, installazione, commit o deploy automatico. I due GRC preesistenti restano riservati. Controlli finali richiesti dopo le ultime scritture, rapporto in _notes/retro-a24-20261127/chiudi-finale.txt.

Prossima attività documentale: confrontare discesa oltre bordo e soluzione con ingombro posteriore ridotto sulla geometria ST-120. Il passaggio serve a chiudere l'ultima restrizione di layout prima della distinta esecutiva. Restano differiti qualifica C-01, tenuta, fissaggi, lavorazioni e taratura, ADR-055. Enable del pannello al login manuale. PA-042 manuale, sette lezioni aperte, gate pacchetti senza risposta e sicurezza non verificata. Nessuna nuova verifica della macchina Ubuntu.

File toccati: piano, capitoli 67-69, config retro e distinta, tavola DXF/PDF e rapporto, fonti, mappa, catalogo, stato e pendenze, recap e manifesto, `tools/roadmap-items.yml`, didattica13, contesto, registro, memoria e ripresa. Le foto cancellate non fanno parte della consegna.

## 2026-11-27 - Calcolate le soglie di discesa e sgancio sullo ST-120, MS-327

**Template:** nessuna. Distinte le riserve di progetto e le grandezze misurate sul ripiano.

MS-326 pubblicata in 175ed91. MS-327 confronta quattro discese sullo ST-120 documentato, con A24 a 30°. Fonte operativa docs/70-realizzazione/69a-discesa-cavi-st120.md e dati firmati in data/discesa-st120-a24.json. Il modello usa BITNER LP0285, guaina Ø9,1 mm, quattro conduttori da 1,5 mm² e raggio minimo di cinque diametri. Assunto all'intradosso, equivale a 50,05 mm sull'asse. Spina Neutrik W-S, somma cautelativa di flangia e lunghezza libera, tratto rettilineo di 5 mm. Asse della discesa a 144,6 mm dalla piastra. Neutrik NL4FRX risulta fuori produzione nella pagina del produttore.

Verificati corpo fermo, discesa oltre bordo e riserva di sgancio di 15 mm assiali. Distinguere l'ingombro modellato dalle misure effettive della mano, del cavo e della parete. Soglie di servizio bordo-parete: centrale 79,911 mm, centrale arretrata 53,930 mm, compatta 32,930 mm. Spostare soltanto la presa porta il cavo 16,4 mm fuori fascia laterale. La compatta usa arretramento 30 mm e posizioni speculari, spazio schermo 540,949 mm. Vano e accesso restano da progettare se necessario. Centrale preferita se la luce reale lo consente. Nessuna scelta esecutiva o acquisto autorizzati.

Verificato il quarto di cerchio contro 101 campioni, parete al bordo e contrasto a 50 mm. I riferimenti firmati comprendono geometria A24, ST-120 e dati driver, ricalcolati sul codice nominale esistente. Il valore woofer non è più una costante copiata nel calcolo. Nuove fonti Neutrik e BITNER, mappa 227/63 curate/164 storiche, 152 file/411 usi, catalogo 204. Guida Dayton ancora non letta. Recap con quattro pagine cambiate viste e tre identiche per SHA alle precedenti. Quattordici render temporanei rimossi con impronte. Tavola A24 già pubblicata preservata. Il controllo di chiusura dopo la persistenza è in _notes/discesa-st120-20261127/chiudi-finale.txt.

Prossimo passo documentale: consolidare la sequenza di montaggio e verifica dal cablaggio al DSP, con i criteri che decidono tra le piastre e la distinta di messa in opera. La luce reale, la tenuta, l'hardware C-01, i tagli e la taratura restano differiti per ADR-055. Nessun nuovo accesso alle foto o alla macchina Ubuntu. Enable pannello al login e PA-042 restano manuali. Gate pacchetti senza risposta, sette lezioni aperte, sicurezza non verificata. Due file GRC riservati e fuori perimetro. Un albero, zero subagenti e nessuna scrittura Git automatica.

File toccati: confronto docs/69a, dati discesa e catena, fonti e mappa, piano, stato, pendenze, catalogo, recap e manifesto, `tools/roadmap-items.yml`, didattica13, registro, memoria e ripresa.

## 2026-11-27 - Procedura di montaggio e scheda di collaudo consolidate, MS-328

**Template:** nessuna. Riusati i controlli della pipeline e l'evidenza registrata per fase.

MS-327 pubblicata in 124a454. MS-328 consolida la preparazione documentale dal preventivo alla taratura. Capitolo70, procedura con sei passi e criteri di avanzamento. Capitolo70a, scheda vuota per montaggio, cablaggio, banco, acquisizione e accettazione. Riscontri per esemplare e profili solo dopo riapertura delle verifiche. Il workflow storico rimane sotto, con marcatura esplicita.

Quattro vie confrontate con la distinta r4 e i contatti NL4MPXX. Prima continuità senza alimentazione, poi misura con carichi fittizi fra i poli, ingresso differenziale adeguato a tensione e commutazione. Limiti di banco e operativi distinti. Qualifica C-01, mappa PC/Pi, protezioni e arresto espliciti. La scheda di misura conserva eccitazione, origine comune, riferimenti, banda, fase e filtri presenti. Il dato di fase mancante non è zero. La misura già filtrata non può ricevere lo stesso crossover nella predizione. Nota TI e due pagine REW registrate con copertura. Il caso sintetico allineato rientra, quello a polarità invertita risulta fuori bersaglio a file integri. Riutilizzati i tre controlli su file con rapporto d'impronte, hardware_qualified sempre falso.

Fonti 230/66 curate/164 storiche, 154 file e 414 usi. Catalogo 207 e didattica13. Guida Dayton ancora non letta. Il taglio del contesto nella mappa lasciava uno spazio finale. Accorciata la frase dell'export nel sorgente, mappa rigenerata e diff pulito. Recap aggiornato con WordCraft/PdfCraft, pagine 1/7 viste e le altre cinque identiche per SHA. Quattordici render temporanei rimossi con impronte conservate. Nessun nuovo modulo, test, hardware, accesso a host o a foto. Il rapporto dopo la persistenza si legge in _notes/montaggio-collaudo-20261127/chiudi-finale.txt prima della proposta manuale.

La sequenza rende disponibili le verifiche future in ordine. Il prossimo passo pratico dipende dalla riapertura della fase A con spazio reale e revisione della tavola. Restano A24, V3, vincolo PC/Pi e soglie di discesa; scelta esecutiva, ordini, montaggio e taratura restano differiti ADR-055. Nessuna nuova richiesta fisica. Enable pannello al login e PA-042 manuali, gate pacchetti senza risposta, sette lezioni aperte, sicurezza non verificata. Due GRC riservati esclusi, zero subagenti e una sola radice di lavoro.

File toccati: capitoli 70 e 70a, piano, stato e pendenze, fonti e mappa, catalogo, recap e manifesto, didattica, contesto, diario, registro operativo e ripresa.

## 2026-11-27 - Riscontro sul bordo posteriore del ripiano ST-120

**Template:** nessuna.

Il proprietario riferisce che il ripiano superiore ST-120 tocca la parete. Al punto di contatto la luce utile è zero. Per il prossimo confronto si assume che il bordo posteriore sia privo di un varco praticabile. Le discese posteriori modellate nel capitolo 69a richiedono almeno 33 mm circa. Con gli A24 ai lati dello schermo, si può studiare la discesa dai bordi laterali esterni e verificare ingombro e accesso alla spina.

File toccati: .claude/context/current-work.md, .claude/memory/index.md, .claude/memory/progress.md e note di ripresa.

## 2026-11-27 - Posizionamento simmetrico degli A24

**Template:** nessuna.

ADR-060 fissa la simmetria degli A24 rispetto ai bordi dello ST-120 e lo schermo sulla mezzeria del ripiano. Base nominale a 30° verso l'interno, con la sagoma a 10 mm da ciascun bordo laterale esterno e a circa 13 mm dal bordo anteriore. Mezzeria a 590 mm da ogni lato. Tra gli inviluppi dei cabinet restano circa 589 mm. Con 10 mm per lato di riserva, la larghezza nominale massima dello schermo è circa 569 mm. Quote e limiti nel capitolo 69a.

Controllate le coordinate dei quattro vertici ruotati e specchiati rispetto al modello. La soglia di larghezza rientra nel rettangolo nominale con i margini previsti. Aumentandola di 0,1 mm il modello rifiuta la stessa configurazione.

File toccati: capitolo 69a, decisioni, contesto corrente, indice, diario, note di ripresa e messaggio di commit.

## 2026-11-27 - Confronto nominale della discesa laterale A24

**Template:** nessuna.

Con il ripiano a filo parete, il capitolo 69a confronta la presa centrale con una presa sul fianco esterno di ciascun A24. Il modello speculare richiede circa 95 mm per il cavo in posizione e 108 mm per lo sgancio, misurati oltre il bordo laterale. Per il riscontro sul posto basta sapere se ci sono circa 11 cm liberi su ciascun lato, nella fascia dei primi 15 cm dal davanti, con via libera in verticale per il cavo. Spazio laterale reale, presa per lo sgancio e tenuta del pannello restano da verificare.

Usate le dimensioni ST-120 e la disposizione ADR-060. Il percorso campiona 101 punti della curva e conserva la riserva di sgancio del confronto precedente. La curva termina 85,3 mm oltre il bordo e 47,2 mm dietro al bordo anteriore, a specchio fra i lati. Il corridoio ipotizzato arriva a 108 mm lateralmente e resta entro i primi 150 mm di profondità. Con la piastra centrale, solo l'asse alla fine della spina arriva già circa 12 mm oltre il piano della parete nel modello cautelativo.

File toccati: capitolo 69a, registro pendenze, contesto corrente, indice, diario, note di ripresa e messaggio di commit.

## 2026-11-30 - Corridoio laterale confermato e quote delle piastre A24

**Template:** nessuna.

Il 30 novembre il proprietario ha confermato il corridoio richiesto su entrambi i lati del ripiano ST-120, circa 11 cm e passaggio verso il basso. Il modello richiede circa 108 mm per lo sgancio. Il capitolo 69a quota la piastra sui fianchi esterni e il passaggio interno HF. La misura puntuale e la manovra con presa e spina montate rientrano nella futura prova a secco.

Dai riferimenti nominali sono stati verificati centri M3 e M4, 16 mm fra centri M4 e giunzione più vicina, 1,5 mm di ponte nel metallo e 14 mm di margine alla finestra del rinforzo intorno al corridoio HF. La procedura e la scheda di collaudo portano lo sgancio L/R nella prova a secco.

File toccati: capitoli 69a, 70 e 70a, pendenze, contesto corrente, indice, diario, note di ripresa e messaggio di commit.

## 2026-11-30 - Tavola dei fianchi e reportistica personale, MS-329

**Template:** nessuna.

MS-329, 30 novembre. Il corridoio di circa 11 cm per lato sullo ST-120 orienta il progetto verso le prese sui fianchi esterni A24. Tavola PDF e DXF con 22 profili riletti da CADCraft. La diagonale M3 invertita sul solo fianco destro viene respinta. Il modello richiede 108 mm per lo sgancio. Appoggi, fissaggi, tenuta e manovra con presa e cavo effettivi restano nella prova a secco.

ADR-061 adotta lo stile personale. Tavola e quattro PDF correnti in blu ardesia, Georgia per il corpo dei rapporti e Segoe UI per i titoli sulla postazione. La relazione complessiva locale report/main.pdf compila in 17 pagine con bibliografia. Comprende i sette capitoli completati con stato del rilievo, modello, percorso delle due vie e criteri per la verifica. Le figure tecniche integrate provengono dalle prove già registrate.

Restano prototipo, misure della stanza e qualifica fisica PC/Pi con la distinta già definita. L'attivazione al login del pannello e il versionamento sono manuali. Pendenze, prove e dipendenze si consultano nel recap e nel registro unificato. Il risultato del software e dei modelli riguarda il banco disponibile.

File toccati: sorgenti CAD e relative prove, tavola e DXF, procedura di montaggio, pendenze e recap, stile e generatori dei PDF, relazioni locali, indici, roadmap, decisioni, contesto e ripresa.

La chiusura LaTeX e CAD ha incontrato il marcatore della consegna del 27 novembre su tre file. Il perimetro MS-329 contiene 41 file e lascia fuori le due skill GRC e la modifica locale a CLAUDE.md. La procedura LuaLaTeX rimane versionabile in docs/latex/README.md.

## 2026-11-30 - Assiemi con presa laterale collaudati, MS-330

**Template:** nessuna.

MS-329 chiusa in 8b230e0.

MS-330 riusa il nativo A24 verificato del 25 novembre e integra foro MDF e piastra sul fianco esterno. Due FCStd e due STEP in docs/figure/fianchi-a24-20261130/assieme, con 8 solidi ciascuno. Vista salvata nello stile personale. Il rapporto accanto ai file contiene impronte e risultati.

FreeCAD 1.1.4 ha misurato volumi e sovrapposizioni, riaperto i nativi con gli otto solidi visibili e reimportato gli STEP. Inversione L/R respinta e quote del foro spostate di 5 mm con ricomputazione, poi ripristinate. La riserva della presa lascia 11,7 mm lungo la profondità davanti all'inviluppo dei driver. Il corridoio HF attraversa la finestra del rinforzo.

Per A24 restano la prova a secco di innesto e sgancio, appoggio, ferramenta e tenuta, poi banco PC/Pi e misure per la taratura. ADR-055 governa la riapertura delle verifiche fisiche.

File toccati: programma FreeCAD, macro e collaudo, nativi e STEP, riscontro, capitoli 69a e 70, recap, registro delle pendenze, schede, didattica, roadmap e ripresa.

## 2026-11-30 - Fascicolo nominale A24 e chiusura sviluppo, MS-331

**Template:** nessuna.

MS-330 pubblicata in 6482943. Fascicolo A24 con 31 file, generato anche da una copia isolata di 64 sorgenti senza intermedi. Quattro prove automatiche su contenuto, riproducibilità, STEP alterato e distinta modificata. Recap di sette pagine aggiornato in stile personale, ispezionate le pagine 1 e 7.

Guida EMM-6 verificata per il file di calibrazione individuale. Il file dello strumento va rilevato al collaudo. L’OCR del perimetro concluso in MS-231 risulta chiuso in roadmap. Esiti fisici ancora da acquisire quando si riaprono le attività di ADR-055.

File toccati: generatore e test del fascicolo, scheda e procedura di collaudo, PDF e manifesto, catalogo e mappa delle fonti, stato, pendenze, roadmap, registro operativo, memoria e ripresa.

## 2026-11-30 - Stato Ubuntu e verifica della copia esterna, MS-332

**Template:** nessuna.

MS-331 chiusa in 850b5cc. Ricognizione SSH in sola lettura con Ubuntu 26.04.1, CPU riuscita e servizi audio attivi. Pannello di laboratorio raggiungibile, silenziato e disabilitato al login. Veeam elenca quattro Full conclusi sullo stesso SSD. La copia esterna del 19 novembre coincide per entrambe le impronte SHA-256.

Il Full precede l’installazione del pannello del 23 novembre. Il kit versionato consente di riapplicarlo. Il report in stile personale spiega uso attuale, recupero di file e ricostruzione dopo guasto. Il controllo locale accetta la ricevuta, con prova negativa a pari dimensione.

File toccati: report, pendenze, fonti, controllo backup e suite, roadmap, registro operativo, schede di contesto, memoria e ripresa.

## 2026-11-30 - Cronologia, LaTeX e perimetro di chiusura, MS-333

**Template:** nessuna.

Dopo il commit b860d48 di solo allineamento, il vecchio perimetro era ancora ancorato a 850b5cc. Verificati i 18 file della milestone MS-332 e il marcatore dei tre file riservati. Le due cartelle prive di contenuto appartenevano al test tipografico e sono state eliminate per nome.

Timeline rigenerata con intestazioni datate e controllo di freschezza. Indice di solo rinvio rimosso dopo l’aggiornamento dei collegamenti. Il piano DSP eseguito è ora sotto docs/piani. Il censimento delle copie identiche nei 306 file censiti di docs, data, config e tools ha trovato soltanto la coppia di fixture intenzionalmente uguali del test della somma.

Corretta l’estensione dello stile personale a LaTeX, ADR-062. Tre capitoli con il preambolo precedente. Relazione complessiva locale spostata sotto docs/latex dopo confronto delle impronte, ricompilata in 17 pagine con pdfLaTeX e Biber. Harmony-book esaminato in sola lettura e preambolo editoriale coerente con e0fca8c.

File toccati: guida e indice, relazioni LaTeX e PDF, timeline e controllo, piano DSP, catalogo e fonti, stato, memoria e ripresa.

## 2026-12-01 - Ricevuta della parità client e ripresa della chiusura, MS-334

**Template:** ricevuta della passata da f443644 e riscontro del controllo di parità nei due script di chiusura.

Commit: 49b41bf. La passata dal template f443644 ha aggiornato i due script di chiusura. Entrambi eseguono ora codex-parita.py --check per il progetto, con le prove aggiuntive riservate al bundle del template. Il tentativo di chiusura ha superato la parità e si è fermato perché il commit era più recente dell’ultima voce datata di memoria.

Il confronto fra b860d48 e 49b41bf non ha percorsi in comune con i 46 file della milestone. Perimetro riallineato al nuovo HEAD dopo il confronto. Lo stage è vuoto e il marcatore conserva le due skill GRC e CLAUDE.md per la consegna precedente.

File toccati: tools/chiudi-sessione.ps1 e tools/chiudi-sessione.sh nel commit di allineamento. Ricevuta nelle schede di contesto, memoria, registro operativo, timeline e ripresa.

## 2026-12-01 - Kit ricostruibile e controllo HTML rapido, MS-335

**Template:** nessuna propagazione. Correzione del linter nella copia del pacchetto di questo progetto.

Chiusura precedente confermata su d260cc3. Riprodotto il rallentamento dell’analisi HTML sulla timeline, mentre l’analisi dei Markdown terminava. Circa 0,13 secondi dopo la correzione, con test su CSS e intero documento.

Il kit del pannello usa il risolutore dei font di account, verifica i file essenziali e sostituisce lo ZIP solo a scrittura completata. Tre prove in una copia isolata, compreso un manifesto senza unità. Rimosse le risorse grafiche inutilizzate dal banco file. CamillaDSP reale a 44,1 e 48 kHz ha superato il collaudo con servizio principale invariato e pulizia dei temporanei.

File toccati: copia locale del linter, generatore del kit, banco e rapporto, test, documentazione del ripristino, stato, pacchetti PDF, timeline, memoria, contesto e ripresa.

## 2026-12-01 - Riordino documentale, biblioteca e prove della tesi, MS-336

**Template:** la vista a giunzioni richiede il marcatore locale .md-unwrap-ignore perché i controlli leggano i soli percorsi originali.

Commit di base: 2cf14b6, chiusura confermata. Creato il vault locale con il pacchetto del template e i plugin verificati già disponibili nella vista di retrogame. Il vault collega documenti, memoria, contesto, ricerca e wiki con giunzioni. Aggiornati i conteggi della ricerca e separati inventario, acquisizione e lettura. I dieci PDF del manifesto coincidono per impronta e dimensione.

Accorpate dieci cartelle di intermedi CAD e figure in un archivio con 150 file verificati. L’indice delle prove collega modello, metodo, ingressi e criterio di validazione. La tesi è aggiornata sulla domanda di progetto e sui due assiemi A24 correnti. L’home recording è documentato come sottoprogetto separato in Git e i 26 file comuni passano il controllo di sincronizzazione.

File toccati: .gitignore, docs/README.md, docs/90-riferimenti/artefatti-e-prove.md, docs/latex/README.md, research-vault/00-START.md, research-vault/scope.md, registro operativo, timeline, schede di contesto, memoria e ripresa. Localmente: relazioni LaTeX in docs/latex/relazione, vault e archivio degli intermedi. Una modifica alla pagina docs/README.md del gemello.

## 2026-12-01 - Audit software e kit di avvio autonomo, MS-337

**Template:** nessuna propagazione. Servizi e collaudi appartengono al progetto.

Commit di base: ac7f66e, chiusura confermata. La suite passava già, ma la rilettura del percorso sui due host ha trovato il servizio del pannello Pi assente. I test su una copia pulita hanno riprodotto l'omissione. Aggiunto il modello di sistema, con ordine fra motore e pannello e file di sessione ALSA richiesto. Il motore avvia in attesa silenziata.

La prova del kit v2 elimina modello e voce del manifesto per accertare che il verificatore respinga comunque il pacchetto incompleto. Il test indipendente del kit v1 continua a passare. Il controllo Ubuntu WSL ha verificato la sintassi dei due modelli con systemd-analyze ed eseguibili sostitutivi. Nessun servizio installato e hardware ancora da qualificare. Riletto il fascicolo A24 da 31 file.

La chiusura si è fermata su una riga di _notes/RESUME-PROMPT.md aggiunta dopo la verifica. Corretto il paragrafo. I test delle due consegne hanno riprodotto quattro casi: mappa PC mancante, configurazione locale inclusa, distinta A24 mancante e STEP destro mancante. Dopo la correzione passano sei test sul kit PC/Pi e cinque sul fascicolo. Le 45 prove di controller, pannello, ALSA e PipeWire passano sulla postazione. I due ZIP sono stati ricostruiti e verificati. La roadmap delle fonti ora rimanda al censimento corrente del vault e riconosce la lettura parziale già registrata. Il criterio di completezza è illustrato in [Sorgenti e risorse](../context/refactor-10-sorgenti-e-risorse.md#un-manifesto-coerente-può-descrivere-una-consegna-incompleta).

File toccati: config/pi/README.md e unità del pannello, config/controllo-ascolto/README.md, tools/consegna_controllo.py, tools/test_consegna_controllo.py, tools/consegna_a24.py, tools/test_consegna_a24.py, tools/roadmap-items.yml, docs/70-realizzazione/70b-fascicolo-a24.md, docs/README.md, registro operativo, timeline, contesto, studio didattico, memoria e ripresa.

## 2026-12-01 - Riordino delle cartelle, delle relazioni e del vault, MS-338

**Template:** nessuna propagazione. Il layout e i contratti delle consegne sono specifici del progetto.

Commit di base: a39320c, chiusura confermata. Spostati 26 capitoli, conservati numerazione e contenuti. Le relazioni aprono i propri sorgenti e i PDF sotto docs/latex. Ricompilati i quattro report, con verifica delle impronte, otto pagine ispezionate e 29 destinazioni locali risolte. Ricontrollati 324 riferimenti Markdown. Le anteprime e le cartelle di prova del giro sono state rimosse.

Fascicolo A24 schema 2 e kit di ascolto schema 3 adottano la nuova struttura. Verificate le copie precedenti degli ZIP. Home recording è raggiungibile da Obsidian. Propagati tre file con nuovi rimandi nel blocco comune, 26 su 26 verificati. La mappa dei punti d’uso continua a leggere i capitoli di ricerca sotto docs/latex/sorgenti.

File toccati: capitoli e rimandi in docs, relazioni TeX e PDF, dati e catalogo dei percorsi, manifesti e generatori in tools, istruzioni dei kit, roadmap, inventari e punti d’uso della ricerca, registro e timeline, memoria, contesto e ripresa. Nel sottoprogetto, aggiornati esclusivamente tre documenti sincronizzati.

## 2026-12-01 - Registrazione e mixing nel progetto dei monitor, MS-339

**Template:** nessuna propagazione. L’unificazione riguarda il contenuto applicativo.

Commit di base: 0e4978d, pubblicato. Il proprietario ha unificato lo scopo del progetto. Importato lo studio dei candidati byte per byte e registrati gli esiti di consultazione delle 76 fonti. I 26 documenti ambiente coincidevano prima dell’unificazione. Tolto il collegamento esterno da Obsidian, l’indice di registrazione e mixing si apre nel percorso interno.

Verificati 2673 file del repository originario nell’archivio privato e provato il ripristino con 97 commit e 12 voci locali. Il remoto espone la sola main su 5ab3261. Le voci applicative del repository precedente sono raccordate a PA-012, PA-034 e PA-043. La PA-002 del vecchio template resta storica. PA-021 e PA-033 ora si svolgono qui.

File toccati: indice radice, workflow, docs/home-recording, pagine di ambiente, DSP e LaTeX, registro delle pendenze, mappa delle fonti, catalogo, registro operativo, timeline, roadmap e strumenti di verifica, contesto, memoria e ripresa.

## 2026-12-01 - Ritiro del repository home recording precedente, MS-340

**Template:** nessuna propagazione. Il ritiro riguarda la copia precedente di questo progetto.

Commit di base: 664e819, verificato su origin/main. Dopo la conferma del proprietario, rimossa la sola cartella precedente dopo il confronto integrale di 2673 file con lo ZIP privato. Verificata l’assenza del percorso e l’impronta dell’archivio.

GitHub CLI è passata temporaneamente all’account personale. Il conteggio iniziale di PowerShell interpretava la risposta vuota come un elemento; il conteggio API e la verifica Git hanno confermato zero tag. Corretta anche la sintassi del primo rilancio. Verificati bersaglio, permesso, ramo, assenza di contenuti GitHub da migrare e cancellazione con risposta HTTP 404. L’account aziendale è stato riattivato e verificato via API.

File toccati: contesto corrente, indice e registro della memoria, ADR-064, registro operativo, timeline e ripresa.

## 2026-12-01 - Gain staging e tracciabilità delle letture, MS-341

**Template:** nessuna propagazione. Il metodo e la bibliografia servono questo progetto.

Base 48bcee1. Il proprietario ha chiesto quali opere alimentano i risultati e se i registri sono aggiornati. Rilevati due riepiloghi con conteggi superati e una data fissa nella mappa degli usi. La mappa calcola ora i conteggi per stato e mostra l’ultima verifica registrata. L’indice del vault collega le 450 schede dei lotti, il vault privato con 7.822 schede e la relazione locale. Le ricevute esaminate attestano OCR ed elaborazioni a lotti. L’attribuzione dei singoli lotti alla GPU richiede una ricevuta specifica.

Il report PA-021 riusa gli appunti EEASE, la nota di Bohn, lo standard SMPTE e la guida UMC1820. Il modello individua nell’esempio della batteria circa 1,90 dB oltre il massimo nominale e 2,90 dB oltre la taratura illustrativa. I calcoli verificano perdita di carico, conversione di picco, guadagno, rumore e somma. Taratura, percorso analogico e livelli effettivi restano dipendenti da PA-012.

STACK.md riletta dopo il rilievo di Test-Allineamento sulla modifica in 664e819. Verificati comando dell’ambiente, collocazione delle relazioni e stato del repository precedente. Aggiornata su 48bcee1 con il metodo corrente.

File toccati: docs/latex con TeX, PDF e manifesto, indice home recording, pendenze, stato, artefatti, log e timeline, anagrafiche web e usi, catalogo documentale, tools/gain_staging.py e generatori, controlli, roadmap, memoria, contesto e ripresa.

## 2026-12-02 - Letture PA-033 offline e riuso del BibTeX, MS-342

**Template:** nessuna propagazione. Riutilizzate localmente le funzioni del template per la conversione e la cache.

Base 12c0cfa. Il proprietario ha autorizzato sei fonti e la verifica della libreria ELE. Catturati cinque documenti di studio e un campione di preset, 1.097.301 byte di estratti verificati. La seconda acquisizione ha riutilizzato tutti e sei. Il formato XPS del campione ha restituito un errore al primo tentativo. La firma ha identificato un preset XML. Ora ogni estratto valido aggiorna il manifesto senza aspettare la fine del lotto.

I passaggi letti sono collegati all’esercizio Ardour. SHA-256 della libreria su J uguale alla copia locale. Le parti I e II di Small sono candidate per funzione di trasferimento, perdite, escursione e condotto. Metadati e abstract riscontrati presso AES. Il PDF Allen e Berkley è già registrato come scaricato.

File toccati: strumenti offline, test e controlli, indice home recording, biblioteca e vault, pendenze, roadmap, registro operativo, timeline, stack, memoria, contesto e ripresa.

## 2026-12-02 - Recupero degli estratti storici e spoglio acustico, MS-343

**Template:** nessuna propagazione. Il controllo di parità passa fuori dal sandbox Windows dopo il blocco di accesso sulla directory temporanea, poi rimossa.

Base 0c15525. Nei due ultimi lotti 45 estratti superano la soglia e 19 fonti restano senza estratto. Verificati indice e registro comune per impronta. Registrate tre ulteriori letture del lotto pilota. Copia di appoggio aggiornata e ricontrollata sul Desktop. L’OCR e il confronto degli usi proseguono localmente.

File toccati: biblioteca e vault delle fonti, pendenze e roadmap, registro operativo e timeline, stack, contesto e memoria, ricevute private, indice della cache e ripresa.

## 2026-12-02 - OCR completo e rimozione dei metadati AppleDouble, MS-344

**Template:** nessuna propagazione. Esecuzione locale con Tesseract, PyMuPDF e cache per pagina.

Base 0c15525. Elaborati 58 PDF e 6.878 pagine, riviste per impronta e presenza nell’indice. Il censimento esclude otto metadati rimossi dopo verifica di copie identiche e otto PDF leggibili nello ZIP. Il rilancio dell’indicizzatore conserva l’esclusione. Verificato il registro comune e aggiornato il PDF di appoggio con misure sintetiche e totali aggregati.

File toccati: tools/indicizza-lotti.py, biblioteca e vault, roadmap e pendenze, registro e timeline, stack, contesto e memoria, cache e ricevute private, ripresa e copia di appoggio.

## 2026-12-02 - Basi EEASE e Small per la modellazione dei diffusori, MS-345

**Template:** riusati book-digest, senior-researcher, citation-tracker e la parità dei client. La skill EEASE è privata nel progetto.

Base 0c15525. Esclusi 13 PDF protetti e verificati gli originali per hash. Due revisioni di appunti con testo identico e 52 commenti recuperati. OCR su 28 pagine di Small e riscontro visuale dei passaggi citati nelle parti I e II. Verifica del termine motorio su sei punti e dodici prove del cabinet superate. Coda di 56 richieste preparata. L’account GPU richiede autenticazione interattiva per il blocco della sospensione.

File toccati: indicizzatore e inventari privati, registro comune, cache e commenti EEASE, skill privata e wrapper, vault, schede Small e manifesto, pendenze e roadmap, registro operativo, timeline, memoria, contesto e ripresa.

## 2026-12-03 - Riscontro Small ed EEASE nel modello reflex, MS-346

**Template:** L-010, refuso verificato sul facsimile e prova con mutazione. Usati PdfCraft e le procedure LaTeX già istanziate. Le prove del rapporto richiedono l'esecuzione fuori dal sandbox Windows per leggere le directory temporanee create dai test.

Base 0c15525. Riscontro in Small pp. 439, 553 e 636. La prova complessa B4 su 161 frequenze respinge il decimale 3,1412 e la fase coniugata con mutazioni in memoria. 12 prove acustiche e 6 prove del rapporto completate. A24 reflex 40 Hz, 30 mm e Qp 10 a 90 dB nominali, da 8,37 mm a 2,47 mm di picco con HP35. Nessun aggiornamento dei coefficienti operativi dal confronto nominale.

File toccati: `tools/test_acustica_cabinet.py`, capitolo 64 e PDF, tesi LaTeX e bibliografia privata, mappa delle fonti, schede Small, registro operativo e timeline, contesto e memoria.

## 2026-12-03 - Fonti citate nel punto d’uso, MS-347

**Template:** L-008 e L-009 raccolte nel template. Usati il controllo locale dei documenti, la mappa delle fonti e la compilazione LaTeX già istanziata.

La richiesta del proprietario diventa criterio per ogni nuova consegna tecnica. Verificati gli ID GPU delle cinque pagine Small citate e dei quattro estratti EEASE II. La tesi ora cita i passaggi sul modello della stanza e sui filtri e lega misure previste, quote e risultati nominali ai riscontri locali. Il capitolo 64 cita le sorgenti degli scenari, dei calcoli, dei datasheet e delle prove CAD, con il ruolo di ciascuna fonte esplicitato.

File toccati: protocollo bibliografico, guida LaTeX, relazione e bibliografia private, capitolo 64 e PDF, anagrafiche web e mappa delle fonti, registro operativo e timeline, contesto e memoria.

Aggiornate le voci operative che riportavano ancora il lotto in attesa. Il raccoglitore del template ha rilevato L-008-L-010 nel registro del progetto.

## 2026-12-03 - Relazione verificata, fonti e prove offline, MS-348

**Template:** usati PdfCraft, il registro bibliografico e l'impianto LaTeX esistente.

Acquisito il facsimile Müller e Massarani e lette le due pagine citate. Aggiornati i report 62 e 63 con i riferimenti puntuali e corretta la descrizione dei profili già implementati. La relazione risolve 23 voci in 18 pagine. SoundCraft ufficiale 0.21.0 ha prodotto due bounce identici in una prova di 192.000 frame stereo. Il controllo delle pendenze leggeva la differenza rispetto ai vecchi inventari come coda OCR. Espone ora il conteggio osservato e rimanda alle ricevute per gli esiti.

File toccati: capitoli LaTeX e PDF, protocollo di misura, vault e mappa delle fonti, stato, pendenze, home recording, `tools/check-pending-actions.py`, roadmap, registro operativo, timeline, contesto e memoria.

La suite ha rilevato le impronte delle consegne A24 rimaste al tema precedente. Le tavole e gli assiemi sono stati rifatti e confrontati con le quote e i riscontri originari. Le consegne aggiornate hanno 31 e 55 file verificati. Aggiornati i relativi CAD, i due manifesti di riscontro, la ricevuta della consegna nominale e il catalogo.

## 2026-12-03 - Bersaglio del diffusore e verifica alla seduta, MS-349

**Template:** usati la lettura delle fonti con identità e copertura registrate, il manifesto dei paper e la compilazione LaTeX esistente.

Verificati i facsimili Toole 2006 e 2015 e usati i passaggi in cui discutono la posizione in ambiente e il limite delle misure finestrate. L'esemplare del libro del 2008 era presente nell'indice GPU e nella cache. Il PDF originale non era raggiungibile dal percorso registrato e il libro resta un candidato. La relazione ha 18 pagine e 25 voci citate. La scheda A24 ora registra le prove dirette e alla seduta su righe distinte.

File toccati: capitolo di progetto, procedura e scheda A24, stato e recap, tesi LaTeX privata, schede Toole, mappa e registro dei paper, pendenze, roadmap, registro operativo, timeline, contesto e memoria.

## 2026-12-03 - Fonti selezionate e ricostruzione della relazione, MS-350

**Template:** usati i registri delle fonti, la procedura di verifica e PdfCraft per i facsimili. Le edizioni consultate sono indicate nei riferimenti.

Riconciliate le dodici voci mancanti. Quattro edizioni esatte acquisite. Consultati anche l'Olson originale del 1951 e il Toole 2008 presente su J. Individuati otto residui di acquisizione. Il capitolo di collaudo e la tesi usano Struck e Temme per le condizioni di raccordo nel basso. Riletti 14 file da un archivio temporaneo, compilazione riuscita in una cartella vuota con testo identico su 18 pagine e 26 voci.

File toccati: capitolo 50, procedura e scheda A24, fascicolo, stato e recap, registri e schede bibliografiche, tesi privata, pendenze e roadmap, registro operativo e timeline, contesto e memoria.

## 2026-12-03 - Raccordo acustico riproducibile, MS-351

**Template:** usati i controlli locali dichiarati dal progetto e la procedura di verifica con caso positivo e controlli negativi.

Il comando conserva copie esatte dei due input, controlla la qualità delle bande usate e compara le risposte nella transizione dopo la correzione dichiarata. La prova analitica recupera una risposta di ritardo noto da griglie indipendenti e attraversa entrambi i comandi. Le prove con disaccordo, griglia insufficiente e scarsa coerenza verificano il blocco del dataset. Un controesempio espone l'opposizione di fase fra campioni concordi entro 10°. L'export FRD conserva frequenze distinte anche a distanza di un ULP.

File toccati: `tools/raccordo_acustico.py`, relativo test, controlli di progetto, capitolo 65, procedura e fascicolo A24, pendenze, roadmap, registro operativo, timeline, contesto e memoria.

## 2026-12-03 - Campagna direzionale su file, MS-352

**Template:** usati i controlli locali di progetto e le prove del comando con ingressi positivi e negativi.

Il manifesto di campagna riusa i raccordi individuali e genera un dataset con riferimento comune. Le tre prove aggiunte verificano lo scostamento di 3,2 dB a +10° verticale dopo la reimportazione, la campagna incompleta, i riferimenti discordanti e le direzioni duplicate. Il controllo rileva anche la sostituzione di un originale copiato nel pacchetto.

File toccati: raccordo e relativo test, capitoli 65 e 70, fascicolo, pendenze, roadmap, registro operativo, timeline, indici delle fonti, contesto e memoria.

## 2026-12-03 - Collaudo acustico e recupero delle evidenze, MS-353

**Template:** usati i controlli locali di progetto e la rigenerazione del recap con WordCraft e PdfCraft.

Il software confronta i dataset dei due A24 e gli sweep in ambiente con bersagli dichiarati. Le prove distinguono ripetibilità e variazione spaziale, riconoscono scarti nel campo diretto e alla scrivania e bloccano un falso esito con copertura insufficiente. Lo ZIP conserva le sorgenti e ripete il calcolo senza la cartella iniziale. Il banco sintetico passa anche dalla campagna di raccordo e dalla ricostruzione isolata.

File toccati: collaudo A24 e relativo test, test di ricostruzione, controlli, procedura e scheda A24, fascicolo e recap, registri operativi, pendenze, roadmap, indici delle fonti, contesto e memoria.

## 2026-12-04 - Esercizio di mixing con fader ed EQ isolati, MS-354

**Template:** usato Craft Apps per il motore audio installato e riusati repertorio delle fonti e controlli locali.

Il banco legge il mixer e verifica l'effetto sul PCM di confronti controllati. Lo ZIP contiene cinque WAV, guida A/B e ricevuta. Due corse complete ripetono lo stesso archivio. Verifiche analitiche su codifica PCM, livelli e selettività smentiscono un confronto che confonde EQ e attenuazione uniforme.

File toccati: esercizio di mixing e relativo test, controlli, guida home recording, ricevuta e mappa delle fonti, pendenze e roadmap, registro operativo, timeline, contesto e memoria.

## 2026-12-04 - Copia e recupero dei dati della ricerca, MS-355

**Template:** confrontato il catalogo con il perimetro di ricerca e riusato il criterio di verifica per impronta.

Il comando raccoglie sei gruppi locali, blocca una base SQLite con modifiche nel WAL e rilegge i dati prima di pubblicare lo ZIP. Sei prove coprono i casi negativi e il recupero a sorgenti scollegate. Due prove reali con J indisponibile recuperano 4.979 file, verificano due SQLite, 23 facsimili e tutti i 4.279 mirror con voce attiva. Le 18 pagine della tesi si ricompilano con testo identico. Le copie di prova sono state eliminate e la ricevuta resta privata.

File toccati: comando e test del backup di ricerca, piano, controlli, guida della biblioteca e mappa delle prove, pendenze, roadmap, registro, timeline, indici delle fonti, contesto e memoria.

## 2026-12-04 - Ripartenza del pannello di ascolto, MS-356

**Template:** usate le procedure per prove mirate, banco remoto e consegna LaTeX.

Il test iniziale ha riprodotto il motore ancora attivo a -24 dB dopo la perdita del pannello. Il recupero sorveglia il profilo valido anche senza una sessione preparata e legge mute e livello prima di confermare. Il collaudo con CamillaDSP reale ha terminato il pannello con SIGKILL e ha verificato l'uscita a quattro vie prima e dopo la riapertura, a 44,1 e 48 kHz. La prima lettura HTTP conferma mute e -60 dB, e l'avvio senza nuova preparazione viene respinto. Diciassette test del pannello includono ritentativo e rifiuto delle scritture verso profili estranei o versione diversa.

File toccati: tools/pannello_ascolto.py, tools/collauda-controllo-ascolto.py, test del pannello e del rapporto, README del kit, rapporto del banco, manuale CamillaDSP, capitolo LaTeX e PDF, mappe e registro delle prove, roadmap, timeline, contesto e memoria.

## 2026-12-04 - Recupero campionato da Veeam, MS-357

**Template:** confrontato il pacchetto veeam-linux e riusate la procedura di montaggio e la ricevuta per impronta. Usati WordCraft e PdfCraft per il recap esistente.

Riletti 20.995.877.838 byte su J. Archivio e descrittore del punto locale corrispondono alle due impronte. Da quel punto Veeam sono stati estratti otto file per 8.224.032 byte. Il comando rilegge la copia e verifica gli SHA-256 e i permessi ordinari. Montaggio, recupero, verifica e smontaggio si sono conclusi in 5,13 s dopo il riscontro del Full. Il catalogo dei quattro punti resta identico. Cinque test coprono anche alterazione a pari lunghezza, assenza e percorsi oltre la sorgente.

File toccati: tools/prova_recupero_ubuntu.py, tools/test_prova_recupero_ubuntu.py, controlli, guida backup Ubuntu, recap e PDF, registro operativo, timeline, mappa delle prove, roadmap, contesto e memoria.

## 2026-12-04 - SoundCraft su Ubuntu e confronto del crossover con CamillaDSP, MS-358 e MS-359

**Template:** usate Craft Apps, procedura per il banco remoto e prove con mutazioni dei segnali.

Sul banco Ubuntu, SoundCraft 0.21.0 x86-64 con archivio verificato ha ripetuto i cinque bounce. Il residuo massimo RMS rispetto a Windows è 2,04 × 10⁻⁶ del fondo scala. Il confronto resiste a un cambio minimo del PCM e respinge un ritardo e una misura isolata alterata. Il crossover SOS diventa un profilo CamillaDSP solo su file. Su tre casi a 48 kHz e due lati l'errore elettrico massimo è 5,04 × 10⁻⁸. La somma ricostruita dai file ha errore normalizzato massimo 5,31 × 10⁻⁸. I casi invertito e ritardato restano fuori bersaglio nel modello.

File toccati: esercizio di mixing e test, collaudo CamillaDSP della somma e test, controlli, rapporti nel vault, guida di mixing, capitolo 66, recap e PDF, registro operativo, timeline, mappe delle fonti, pendenze, roadmap, contesto e memoria.

## 2026-12-04 - Prova Ardour separata e verifica dei cinque ingressi, da MS-360 a MS-362

**Template:** usato il banco remoto isolato e applicata la procedura delle mutazioni significative.

La sessione vuota Ardour si crea, mentre Lua si arresta in libardour con Dummy anche dopo aver isolato i plugin LV2. Il banco WAV separato dispone cinque sweep da -18 dBFS su posizioni distinte. Misura lo scarto fra tracce e rileva inversione, contaminazione, segnale assente e saturazione. Cinque test mirati coprono questi casi e il ritardo comune. La verifica indipendente dopo conversione FFmpeg da PCM24 a PCM16 riesce a 44,1 e 48 kHz con zero campioni di scarto. Correlazione minima 0,999999947.

File toccati: tools/collaudo_ingressi_daw.py, tools/test_collaudo_ingressi_daw.py, controlli, ricevuta del banco, guide e microstep, recap e PDF, catalogo, fonti, pendenze, timeline, contesto e memoria.

## 2026-12-04 - Risoluzione del blocco Ardour e sessione A24, da MS-363 a MS-366

**Template:** usato il perimetro del banco remoto, applicati i test con mutazioni significative e ricompilato il recap con Craft.

La riapertura minima raggiunge il marcatore anche dentro `xpcall`. Il percorso di creazione usa le firme Ardour 9.0 con argomenti espliciti e cerca la traccia per nome. La prova salva cinque ingressi mono a 48 kHz e li rilegge nel secondo processo con il master stereo. Nel pacchetto non si salvano porte esterne o metadati del backend. Nel secondo processo Ardour collega automaticamente le sole uscite virtuali del master. Sette test locali esercitano la verifica del grafo.

File toccati: tools/sessione_ardour.py, tools/test_sessione_ardour.py, controlli, guida home recording, ricevuta DAW, recap e PDF, mappa delle prove, registro operativo, timeline, fonti, pendenze, roadmap, contesto e memoria.

## 2026-12-07 - Master stereo Ardour e ripetibilità, da MS-368 a MS-371

**Template:** usato il banco remoto isolato con controllo sui campioni, controprova con input scambiato e WordCraft/PdfCraft per il recap.

Il CLI Ardour esporta da cinque playlist PCM24 il master a 48 kHz con batteria sui lati, resto al centro a -3 dB per lato. Residuo di picco 6,56 × 10⁻⁸ del fondo scala, sotto soglia 2,38 × 10⁻⁷. La controprova sale a 0,12589. Il controllo locale ha riprodotto il falso rifiuto della connessione del metronomo nella sessione Dummy. Corretto il caso e verificati otto nuovi avvii. Il master da una sessione appena generata coincide per SHA-256. Lo strumento delle pendenze legge le ricevute PCM e la prova SoundCraft su Ubuntu.

File toccati: tools/sessione_ardour.py, tools/test_sessione_ardour.py, tools/collaudo_ingressi_daw.py, tools/test_collaudo_ingressi_daw.py, tools/check-pending-actions.py, tools/roadmap-items.yml, ricevuta DAW, guide e mappe, fonti, recap e PDF, pendenze, timeline, contesto e memoria.

## 2026-12-07 - Ricognizione del setup dopo la chiusura, MS-373

**Template:** usate la ripresa verificata, la roadmap rigenerata e la ricognizione SSH in sola lettura.

Chiusura della milestone Ardour sul commit 2c7e91d. Verificato che la copia del pannello su Studio ha ancora l'impronta di MS-317, mentre il kit con MS-356 passa il controllo sulla postazione. CamillaDSP abilitato, pannello attivo in mute e disabilitato al login. Veeam conferma quattro Full con limite quattro e ultimo del 19 novembre. Al prossimo intervento PC si collega la distribuzione del kit aggiornato al Full e al successivo collaudo di recupero.

File toccati: ricognizione Ubuntu, registro operativo, timeline, roadmap e memoria.

## 2026-12-07 - Pannello, consegna Full e manutenzione, MS-374 a MS-376

**Template:** usati rinnovo del banco isolato, prove con errore indotto e registrazione del perimetro di consegna.

Controllate le impronte del kit in esercizio. L'operatore ha aggiornato il pannello con ritorno datato e attivazione al login. L'API ha confermato Inactive, mute attivo, -60 dB e hardware false. La sonda di systemd ha confermato il target di login.

Alzato da quattro a cinque il limite Veeam per salvare tutti i punti presenti. Full del 7 dicembre Success, rispetto dei cinque punti e 21.105.003.653 byte pubblicati fuori macchina dopo confronto di entrambi gli SHA-256. Controllo di manutenzione con esito 1 prima della pubblicazione e 0 dopo. L'anteprima Windows crea la definizione settimanale per l'utente interattivo. La registrazione è manuale. Rimossa la cartella vuota generata da una prova Python.

File toccati: tools/aggiorna_pannello_studio.py, tools/consegna_full_studio.py, tools/manutenzione_studio.py, tools/programma-manutenzione-studio.ps1, tools/test_backup_ubuntu.py, tools/test_consegna_controllo.py, guide ambiente, stato, pendenze, registro operativo, timeline, agenda, contesto e memoria.

## 2026-12-07 - Recupero e secondo avvio in QEMU, MS-377

**Template:** usata la prova in ambiente separato e riusato il manifesto per verificare il campione. WordCraft e PdfCraft per il recap.

La coppia da J è stata appoggiata localmente e riletta per SHA-256. Ubuntu 26.04 in UEFI ha importato il Full con Veeam 6.3.2.1405 offline, dopo l'autorizzazione dell'utente sui termini. Copiati 35 file per 8.556.721 byte e smontato il Full. Il secondo boot da QCOW2 autonomo ha ricalcolato le 35 impronte e trovato pannello, DSP e PipeWire attivi. API Inactive, mute e -60 dB. La consegna ripetuta del Full ha verificato entrambe le impronte già pubblicate. La prova dell'esclusione concorrente passa su Windows e rimuove il blocco temporaneo.

File toccati: guida backup, ricognizione Ubuntu, tabella delle prove, recap e PDF, fonte Veeam, registro, timeline, pendenze, roadmap, contesto e memoria di progetto.

## 2026-12-07 - Agenda di manutenzione sulla macchina Ubuntu, MS-378

**Template:** usate procedura di rilascio manuale e prova di riuso con input alterato. Riletta la semantica dei timer utente dalla documentazione systemd.

Le scadenze vengono ricalcolate al login del gestore utente e poi ogni giorno. Full e banco audio dopo 30 giorni, recupero dopo 90, copia esterna dopo ogni nuovo Full. La revisione software si registra dopo il controllo, il suo intervallo è 30 giorni. Ricevuta della copia aggiornata dal flusso Linux dopo verifica integrale. L'anteprima Windows è stata ritirata. Verificati salute e Veeam su Studio con sonda di sola lettura, unità e fixture di copia in WSL. La guida descrive l'attivazione manuale sulla macchina.

File toccati: config/systemd/user/diy-studio-maintenance.service, config/systemd/user/diy-studio-maintenance.timer, tools/manutenzione_studio.py, tools/consegna_full_studio.py, tools/aggiorna_pannello_studio.py, tools/test_backup_ubuntu.py, piano, prove, roadmap, registro, timeline, recap e memoria.

## 2026-12-07 - Audit manutenzione e contratto locale degli agenti, MS-379 e MS-380

**Template:** consultato il catalogo per evitare un servizio aggiuntivo. Usate le regole del design personale, la verifica visiva e le prove con alterazione della ricevuta.

Il controllo ha ora un timer persistente a calendario oltre al login. Guasto Veeam e altre scadenze si leggono insieme. La copia lega sessione, archivio e punto per distinguere Full dello stesso giorno. Agenda Studio è una pagina locale dal menu. Riletti 48,1 GiB su radice e 243,9 GiB su home, con gli stessi cinque servizi. Verifica Linux della consegna e della coppia corretta riuscita in fixture e nella rilettura di Studio.

CLI comune con azioni a contratto, prove e report atomico versionabile. Ricevuta reale QEMU importata due volte da due stati locali, stesso SHA del rapporto. Banco CamillaDSP su Studio riuscito a 44,1 e 48 kHz con test PCM e routing. La ripetizione ha riusato la riga. Avvio Full e modifiche di sistema restano gesti dell'operatore. Prove degli interventi consolidate in docs/10-ambiente/rapporto-interventi-studio.md.

File toccati: tools/agenda_studio.py, tools/interventi_studio.py, tools/test_interventi_studio.py, tools/manutenzione_studio.py, tools/consegna_full_studio.py, tools/test_backup_ubuntu.py, timer, regola di progetto, guide, rapporto Markdown, catalogo, timeline, registro, temi dell'agenda e memoria.

## 2026-12-09 - Timer Studio in esercizio e revisione software, MS-381

**Template:** usata la prova con caso alterato. L-011 conserva la distinzione fra data del dato e data del controllo.

L'installazione utente del 7 dicembre ha abilitato timer e menu. Lettura da Studio del 9 dicembre, ultima corsa automatica riuscita alle 00:00:54 CET. Notifica desktop da provare al login grafico.

APT usciva 100 con il vincolo sugli archivi già scaricati. La data del Release base rendeva inoltre scaduta la cache a ogni prova. La correzione usa la sola simulazione con divieto di rimozioni e data la cache dal marcatore APT di Ubuntu. La CLI in RAM ha generato un esito reale, riusato alla seconda chiamata. La revisione conta 191 aggiornabili e 15 trattenuti. La riga è nel rapporto di progetto. Il clone Studio deve ricevere la modifica e sincronizzare il calendario.

File toccati: tools/interventi_studio.py, tools/test_interventi_studio.py, tools/roadmap-items.yml, docs/10-ambiente/lavoro-remoto-e-tracciabilita.md, docs/10-ambiente/rapporto-interventi-studio.md, docs/PENDING-ACTIONS.md, docs/OPERATIONS-LOG.md, docs/TIMELINE.html, research-vault/anagrafiche-fonti-web.json, research-vault/usi-fonti-progetto.json, docs/90-riferimenti/fonti-progetto.md, .claude/context/current-work.md, .claude/context/roadmap.md, .claude/context/refactor-10-sorgenti-e-risorse.md, .claude/memory/index.md, .claude/memory/lezioni-template.md, .claude/memory/progress.md.

## 2026-12-09 - Consegna sul futuro deposito di backup, MS-382

**Template:** usato il registro di lavoro con prova della prima copia e prova di riuso della ricevuta. La regola di tracciamento delle prove resta la stessa.

Il log dell'operatore attesta la sincronizzazione del clone Studio e il controllo con zero avvisi. La storia riscritta sul remoto contiene la revisione APT pubblicata. Il proprietario lascia sulla postazione Windows il supporto della copia già verificata. L'agenda nomina il deposito definitivo. La scelta e il collaudo di quel deposito restano aperti, con VBK e VBM da verificare insieme. Il test copre la prima verifica senza ricevuta e la chiusura con il punto corretto. La dicitura aggiornata entra al prossimo rilascio del controllo utente su Studio.

File toccati: tools/manutenzione_studio.py, tools/consegna_full_studio.py, tools/test_backup_ubuntu.py, tools/roadmap-items.yml, docs/10-ambiente/lavoro-remoto-e-tracciabilita.md, docs/PENDING-ACTIONS.md, docs/OPERATIONS-LOG.md, docs/TIMELINE.html, docs/90-riferimenti/fonti-progetto.md, research-vault/usi-fonti-progetto.json, .claude/context/current-work.md, .claude/context/roadmap.md, .claude/memory/index.md, .claude/memory/progress.md.

## 2026-12-09 - Ripristino delle consegne e collaudi, MS-383

**Template:** usate le prove per mutazione, la rigenerazione dei riferimenti, PdfCraft, WordCraft e CADCraft. L-012 registra il collaudo necessario dopo una riscrittura Git.

Nel punto pubblicato erano invalidi sette import e risultavano scadute le impronte di varie consegne. Verificata la sintassi dei 141 script Python sotto tools. Font personali ripristinati e kit v4 compatibile in verifica con i tre schemi precedenti. Il collaudo browser conferma font caricati e badge leggibile durante l'ascolto su desktop. CamillaDSP reale su Studio riesegue il banco su file a 44,1 e 48 kHz e i dodici casi del basso.

I risultati numerici LR4 coincidono con quelli precedenti. Ricostruite figure, tavole e kit nominale. CADCraft rilegge 12 profili per variante e 22 profili per la tavola dei fianchi. FreeCAD conserva nativi e STEP verificati con gli input corrispondenti. Cinque PDF ricompilati con ispezione visiva campionata. Relazione privata ricompilata in 18 pagine con pdfLaTeX e Biber, 26 chiavi di citazione e riferimenti risolti. La scheda A24 indica come provare spina e cavo nelle posizioni simmetriche già scelte.

Il timer utente di Studio è attivo. L'inventario rileva le uscite integrate del PC. Il kit v4 e la dicitura aggiornata del deposito restano da rilasciare manualmente. Notifica al login, deposito di backup definitivo e collaudi fisici conservano le proprie dipendenze.

L'anteprima ha verificato il manifesto installato attraverso SSH. La prova positiva legge lo stato corrente e quella alterata respinge l'applicazione priva dell'impronta attesa. Il nuovo lettore ha trovato cinque punti e riletto i due file del Full locale della sessione Success del 7 dicembre. Le prove del deposito sono state ripetute con fixture su Ubuntu. La scheda deployment e le scadenze riflettono il deposito definitivo da scegliere.

Il proprietario ha installato il kit v4 dal bundle completo. Controllo successivo in sola lettura con clone pulito e allineato al bundle, 29 file verificati, pannello attivo e abilitato, timer attivo e impronta della manutenzione coincidente. L'esecuzione delle 15:46 CET è riuscita. La chiamata di notifica e la lettura delle informazioni D-Bus di Plasma hanno raggiunto il timeout a sessione Wayland attiva. Aggiornati registro operativo, deployment, lavoro corrente, indice e progresso.

File toccati: tools/aggiorna_pannello_studio.py, tools/cabinet-cadcraft.py, tools/cabinet-dettagli-cadcraft.py, tools/collauda-pannello-browser.py, tools/consegna_completamento.py, tools/consegna_controllo.py, tools/consegna_documenti.py, tools/consegna_full_studio.py, tools/manutenzione_studio.py, tools/controlli-progetto.txt, tools/figure_completamento.py, tools/font_personali.py, tools/font_Org-A.py, tools/pannello_ascolto.py, tools/rendi-studio-cabinet.py, tools/test_consegna_completamento.py, tools/test_consegna_controllo.py, tools/test_font_personali.py, tools/test_font_Org-A.py, tools/test_ricostruzione_sorgenti.py, tools/verifica-matematica-crossover.py, tools/visualizza_simulazioni.py, config/controllo-ascolto, data/scadenze.json, docs/latex, docs/figure, catalogo, mappa delle fonti, report di banco nel vault, stato, schede di progetto, cronologia e memoria.

## 2026-12-09 - Ripristino della notifica Plasma, MS-384

**Template:** usata la verifica in esercizio con confronto delle dipendenze prima dell'intervento e dei processi dopo.

Nel bus utente rispondevano il daemon e KWin. La richiesta di sola lettura al servizio notifiche di Plasma andava in timeout. Riavviata soltanto la shell grafica utente. Systemd ha terminato il processo che non rispondeva all'arresto. KWin, il pannello audio, CamillaDSP e PipeWire hanno conservato i loro PID. Plasma 6.6.6 ha risposto di nuovo. Agenda Studio alle 15:56 CET ha notificato la sola scadenza della copia esterna Veeam, con esito del controllo 0 e zero avvisi. Il banner al prossimo login resta un riscontro visivo.

File toccati: docs/OPERATIONS-LOG.md, docs/10-ambiente/lavoro-remoto-e-tracciabilita.md, docs/PENDING-ACTIONS.md, docs/TIMELINE.html, tools/roadmap-items.yml, .claude/context/deployment.md, .claude/context/current-work.md, .claude/memory/index.md, .claude/memory/progress.md.

## 2026-12-10 - Rilettura del Full esterno e continuità del deposito, MS-387

**Template:** usate le prove di non vacuità sul confronto col Full sorgente e sulla condizione di montaggio prima di scrivere.

Riprodotti due esiti errati. Una coppia diversa con ricevuta internamente coerente veniva accettata alla rilettura. Il comando tentava la pubblicazione se il mount scompariva dopo l'ispezione del Full. Le regressioni hanno fallito prima della correzione e sono passate dopo. Le due suite hanno eseguito 26 casi per piattaforma. In Linux isolato, pubblicazione e rilettura su un mount distinto con una coppia di banco e ricevuta locale verificata. La prova temporanea è stata rimossa. L'aggiornamento di Studio si prepara dopo la chiusura. Resta la prova sul deposito domestico effettivo.

File toccati: tools/check-pending-actions.py, tools/consegna_full_studio.py, tools/test_backup_ubuntu.py, tools/roadmap-items.yml, docs/OPERATIONS-LOG.md, docs/10-ambiente/lavoro-remoto-e-tracciabilita.md, docs/PENDING-ACTIONS.md, docs/TIMELINE.html, docs/90-riferimenti/fonti-progetto.md, research-vault/usi-fonti-progetto.json, .claude/context/STACK.md, .claude/context/current-work.md, .claude/memory/index.md, .claude/memory/progress.md.

## 2026-12-10 - Consegna degli strumenti Veeam su Studio, MS-388

**Template:** usata la verifica in sola lettura dei riferimenti di rilascio e dei file di esercizio dopo l'applicazione dell'operatore.

Chiusura cumulativa verificata a `0225995`. Preparato e provato il bundle completo in Linux isolato. L'operatore ha applicato un fast-forward da `f066389` su Studio. Confermati HEAD, upstream, origine bundle, albero pulito, due script coincidenti col commit e avvio della CLI. Agenda disponibile con zero avvisi e una sola voce aperta, la copia Veeam sul deposito definitivo. Il timer è attivo e abilitato. Per la prossima chiusura cumulativa aggiornati registro, guida, pendenze, timeline e roadmap.

File toccati: docs/OPERATIONS-LOG.md, docs/10-ambiente/lavoro-remoto-e-tracciabilita.md, docs/PENDING-ACTIONS.md, docs/TIMELINE.html, tools/roadmap-items.yml, .claude/context/current-work.md, .claude/context/deployment.md, .claude/memory/index.md, .claude/memory/progress.md.

## 2026-12-10 - Deposito domestico scelto e blocco locale collaudato, MS-389

**Template:** usata la verifica di non vacuità sul blocco della consegna e registrate le fonti primarie per la scelta del deposito.

Ricognizione in sola lettura su Studio. Catalogo con cinque punti, zero segnalati e ultimo Full del 7 dicembre. Nessun filesystem esterno montato nel perimetro del comando di copia. Il proprietario ha delegato la scelta. ADR-065 individua una share SMB su dataset cifrato di TrueNAS domestico, ancora da predisporre. Spostato il blocco nello stato locale di Studio, comune alle consegne e alla ricevuta. La regressione Linux ha rilevato la mancanza del file sul codice precedente. Durante il passaggio, una fixture lasciava il nuovo file nello stesso percorso dei dati di prova. La suite ora usa e rimuove una cartella di stato di prova dedicata. Le due suite hanno superato 27 casi Linux e 26 Windows. Restano rilascio, predisposizione del deposito e collaudo dal Full reale.

File toccati: tools/consegna_full_studio.py, tools/test_backup_ubuntu.py, tools/roadmap-items.yml, docs/OPERATIONS-LOG.md, docs/10-ambiente/lavoro-remoto-e-tracciabilita.md, docs/PENDING-ACTIONS.md, docs/TIMELINE.html, docs/90-riferimenti/fonti-progetto.md, research-vault/anagrafiche-fonti-web.json, research-vault/usi-fonti-progetto.json, .claude/context/current-work.md, .claude/memory/decisions.md, .claude/memory/index.md, .claude/memory/progress.md.

## 2026-12-10 - Sospensione del collaudo TrueNAS fino alla rete domestica, MS-390

**Template:** aggiornati ADR, scheda corrente, pendenze e roadmap quando il proprietario ha precisato la condizione esterna.

Il proprietario conferma TrueNAS come deposito previsto e chiede di sospendere le prove. Studio e TrueNAS devono essere sulla rete domestica prima di configurare e collaudare la condivisione reale. Il giro aggiorna la documentazione locale.

File toccati: .claude/memory/decisions.md, .claude/memory/index.md, .claude/memory/progress.md, .claude/context/current-work.md, docs/OPERATIONS-LOG.md, docs/10-ambiente/lavoro-remoto-e-tracciabilita.md, docs/PENDING-ACTIONS.md, docs/TIMELINE.html, docs/90-riferimenti/fonti-progetto.md, research-vault/usi-fonti-progetto.json, tools/roadmap-items.yml.

## 2026-12-10 - Rilascio offline di Agenda preparato, MS-396

**Template:** usata la procedura di rilascio su macchina separata con riscontro in lettura e prova del ritorno. `7915d59` contiene i due blocchi dell'ultima chiusura. Studio ha clone pulito a `0225995`, origin sul bundle MS-387, modulo anteriore e timer attivo.

Preparato il bundle completo di 39.838.210 byte. Undici casi in Linux senza rete con timer simulato. Prima applicazione 2,408 s, ritorno del modulo 0,620 s. Impronte, tre file rimasti invariati, comandi e prove nel registro. Guida, pendenze, timeline e memoria aggiornate. Resta l'applicazione manuale su Studio con riscontro dello stato.

Controlli ordinari verdi. Il manifesto e il sorgente dello script coincidono con i file trasferibili. La chiusura del blocco segue il riscontro dell'applicazione su Studio.

File toccati: tools/rilascia-agenda-studio.sh, tools/roadmap-items.yml, docs/10-ambiente/lavoro-remoto-e-tracciabilita.md, docs/OPERATIONS-LOG.md, docs/PENDING-ACTIONS.md, docs/TIMELINE.html, .claude/context/current-work.md, .claude/context/STACK.md, .claude/context/deployment.md, .claude/memory/index.md, .claude/memory/progress.md.

## 2026-12-14 - Gate dei pacchetti, MS-405 in corso

**Template:** nessuna. Il 14 dicembre il proprietario sceglie di valutare i nuovi pacchetti. Ripresa coerente a 561b387 e dieci adozioni complete; 97 voci del catalogo non erano ancora passate dal gate. Le decisioni dipendenti dai fatti vengono separate dalle nuove adozioni da confermare. Il proprietario adotta anonymization e micro-passi (ADR-066 e ADR-067). Riconoscitore, regola e norma istanziati; 23 autotest, 12 prove locali e prima scansione reale riusciti. Le eccezioni locali riguardano righe esatte; dati operativi privati e storia distinta in PA-042. Il proprietario adotta anche tutti i 16 comandi-ragionamento: skill canoniche copiate e wrapper Codex verificati. Otto controprove della configurazione reale riuscite. Il gate resta aperto su 94 voci ancora prive di decisione; nessuna tornata conclusa registrata. PA-033 resta il fronte di sviluppo da riprendere dopo il gate; TrueNAS e prove fisiche restano differiti. La parità ha superato la riprova autorizzata dopo un errore del sandbox sui temporanei. Quattro schede hanno ancore storiche arretrate e zero difetti strutturali; nessuna firma avanzata senza rilettura. Il rapporto di sicurezza manca: nessuna scansione o certificazione dedotta. La prova in sola lettura di guardia-pubblicazione produce dieci riscontri, fra cui timeline e PDF pubblicati intenzionalmente; il modello attuale richiede una valutazione di compatibilità prima dell’adozione.

Il primo audit trova identificativi locali nei documenti storici e nei trasferimenti. Corretto il contenuto corrente, con mappa privata; trasferimenti tramite alias studio. Le eccezioni locali usano categoria, percorso e SHA-256 della riga intera. Due fallimenti attesi prima della correzione, poi nove prove riuscite. Una decima prova riproduce la categoria dei percorsi personali omessa dal riepilogo; correzione e nuovo giro in corso. Il sandbox nega le cartelle temporanee: le prove autorizzate fuori sandbox funzionano; i residui restano nello scratchpad fino alla pulizia. Tre adozioni istanziate. Il primo giro completo di chiusura si ferma sul confronto del modello e su due schede arretrate: riconciliati codice e verificatore nel bundle locale, distinta per percorso esatto la regola da adattare. Due rossi attesi nell'autotest, poi zero errori; file omonimo sotto tools ancora divergente. Deployment e roadmap riletti integralmente e corretti, con due firme aggiornate dopo la lettura; tutti i 151 script risultano citati in STACK. Primo perimetro di 89 file verificato negli hook; il perimetro finale va ricalcolato dopo queste correzioni. Il secondo giro completo ferma solo le quattro fini riga CRLF introdotte in deployment, corrette a LF dopo confronto con HEAD. Gli hook passano sul perimetro di 94 file. Dettagli ed esiti finali nei rapporti privati citati da MS-405. Zero subagenti.

## 2026-12-11 - Edizioni dei libri di mixing, MS-404

**Template:** L-017. Chiusura MS-403 confermata in e864a1e: i 14 file coincidono con la prova hook, albero pulito e riferimento locale origin/main uguale. Prosecuzione sui tre libri dello stesso lotto PA-033-01 già autorizzato, senza altri documenti o acquisizioni. Letti per i metadati i frontespizi e colophon: Izhaki pp. 4-5, Senior pp. 2-3, Moylan pp. 4-5, dopo la ricognizione dei campi nelle prime dodici pagine.

LoC conferma ISBN, autori, titoli e date. Izhaki è la terza edizione, anno del volume 2018; Crossref registra l’ebook online nel 2017. La chiave preesistente izhaki2008mixing non viene trasferita. Senior è identificato per ISBN e 2011, senza inventare un numero di edizione. Moylan è la seconda edizione con copyright 2007; i DOI di capitoli restituiti dalla ricerca non sono assegnati al libro. Le letture tecniche restano parziali. Nessun nuovo BibTeX o cambiamento al registro generato delle altre edizioni.

Le pagine web provate non sono state qualificate come lette. Il recupero curl del percorso Routledge ha risposto 404. Il primo accesso Python a Crossref era negato dal sandbox e la riprova autorizzata è riuscita; una ricerca Senior ha risposto 429 ed è conservata come tale. Le API MARCXML hanno fornito i tre record. Risposte e impronte nel livello privato e nella ricevuta pubblica. I grezzi sotto _notes/fonti erano fuori dal piano di copia; la copia aggregata in _notes/biblioteca è inclusa nella selezione reale di backup_ricerca.scan e recupera le quattro risposte byte per byte. Nessun nuovo backup creato. Nessuna modifica al runtime o scelta architetturale, quindi nessuna nuova voce didattica.

File toccati: ricevuta PA-033, fonti tracciate, anagrafiche e mappa delle fonti, guida home recording, pendenze, roadmap, registro operativo, timeline, schede di lavoro e roadmap, snapshot, progress, lezioni-template e file di ripresa. Zero subagenti.

## 2026-12-11 - Fonti di mixing e dipendenze operative, MS-403

**Template:** nessuna. Dopo la chiusura a99ef87, il proprietario precisa che TrueNAS deve ancora essere preparato e chiede di proseguire con altro. La preparazione precede il collaudo alla rete di casa; il banner e le altre prove fisiche restano differiti. La precedente risposta li aveva riproposti come pendenze dell’utente senza nominare questa preparazione. Corrette le viste correnti.

Per PA-033, riconciliate le letture già autorizzate: cinque documenti parziali, dodici pagine PDF già indicate e apertura degli appunti, più una identificazione di preset. Il controllo offline verifica sei estratti e 1.097.301 byte. Nessuna nuova lettura. La nuova ricevuta collega impronte, copertura e uso. PA-034 soddisfa il proprio criterio ufficiale/fork con il rilascio ufficiale 0.21.0 verificato su entrambe le piattaforme; chiusa l’11 dicembre e tolta dalle attività aperte, con catena reale ancora in PA-012 e PA-021. Nessuna scelta architetturale o modifica al runtime, quindi nessuna nuova voce didattica.

File toccati: ricevuta delle letture PA-033, guida home recording, pendenze, roadmap, registro operativo, timeline, mappa delle fonti, catalogo documentale, schede di lavoro e roadmap, snapshot, progress e file di ripresa. Zero subagenti.

## 2026-12-11 - Schema 2 del mixing su Ubuntu Studio, MS-402

**Template:** nessuna. Chiusura precedente pubblicata in `3f73fb5`, riscontrata su origin/main. Il banco esistente di PA-033 e PA-034 passa su Ubuntu Studio con Python 3.14.4, NumPy 2.3.5 e SoundCraft 0.21.0 portabile. Due ZIP identici. Le isolate sono ricalcolate dai WAV di entrambi gli archivi. Nove prove automatiche e tre controprove CLI riuscite. Windows rilegge lo ZIP Linux e conferma le soglie. Il rapporto massimo RMS su limite è `0.20434690710202902`.

Il clone Studio resta pulito a `7915d59` e il banco temporaneo remoto è rimosso. Il primo accesso Docker e il primo riscontro Git remoto erano negati dal sandbox, poi riusciti con autorizzazione. La verifica usa Studio con NumPy già disponibile. La ricevuta pubblica conserva parametri, comandi, tempi, tutte le misure e le impronte. La prima scrittura di tre blocchi documentali tramite pipe PowerShell aveva sostituito gli accenti con punti interrogativi. Corrette le sole aggiunte, usando una trasmissione ASCII con Unicode esplicito, e riletti i byte prima della verifica. File toccati: guida home recording, ricevuta mixing, registro operativo, timeline, pendenze, roadmap, stack, lavoro corrente, scheda roadmap, snapshot, progress e file di ripresa. Zero subagenti.

## 2026-12-11 - Falsi positivi del presidio dei segreti, MS-401

**Template:** L-016. Il tentativo manuale supera le suite e la guardia del perimetro, poi l'hook rileva cinque impronte nel sorgente distribuito dello scanner. Quattro riscontri appartengono a commenti dimostrativi e uno a una stringa dell'autotest. Confermata l'identità della copia con la fonte. Registrate le cinque eccezioni motivate nel livello privato prescritto dal programma.

La prova in uno scratchpad usa una copia dello stesso HEAD e dei 73 file proposti. Dieci casi verificano rifiuto iniziale, accettazione con le eccezioni, ritiro di ogni singola impronta, rifiuto di un valore diverso, ripristino e hook effettivo. L'indice del progetto resta intatto. Ricevuta in `_notes/sicurezza/prova-hook-ms401.json`. La precedente verifica di chiusura aveva coperto le suite e il perimetro, mentre questo hook usa un'ulteriore copia dello scanner. File toccati: snapshot, lavoro corrente, stack, registro operativo, guida del flusso remoto, lezione per il template, timeline, mappa delle fonti e file privati di eccezioni, prove e ripresa. Zero subagenti.

## 2026-12-11 - Trascrizione recuperata e perimetro di chiusura, MS-400

**Template:** L-015. La prima ricerca non aveva trovato la trascrizione nelle radici degli account e nella quarantena. La copia shadow del profilo creata il 10 dicembre alle 18:16 conserva la sessione fino alle 18:07:14. Il recupero ha verificato l'identità del progetto, tutte le 34.176 righe JSON e l'impronta SHA-256 della copia privata. Il finale coincide con lo screenshot e chiede il riscontro del rilascio, acquisito in MS-397. La precedente affermazione di aver recuperato tutto era prematura rispetto alla copertura di quella ricerca.

Il controllo `verifica-milestone.py` ha riprodotto il blocco sui 55 file consegnati. `chiudi -SoloControlli` usciva prima di questa guardia. Il marcatore deriva dalla passata di questa stessa sessione, riscontrata nel suo verbale. La consegna è acquisita nella milestone locale con copia del marcatore e inventario privati, La stessa guardia supera poi il controllo sui 73 file previsti, con stage intatto. Prima di proporre nuovamente `chiudi` si ripetono i controlli prescritti. File toccati: snapshot, lavoro corrente, registro operativo, guida del flusso remoto, lezione per il template, timeline, mappa delle fonti e file privati di recupero, diagnosi, ripresa e chiusura. Zero subagenti.

## 2026-12-11 - Template allineato e consegna ripresa, MS-398 e MS-399

**Template:** L-014. I dieci pacchetti in uso sono completi, con 20 file censiti. La passata al commit `c0bd16e` risolve il conflitto nello script di allineamento e la seconda misura non propone scritture. Restano 97 opzioni da decidere. Lo screenshot mostra la vista in cache e l'invio sospeso, mentre il log specifica `thread not loaded`. Le tracce consultate non stabiliscono la causa a monte. Questa sessione ha ricostruito la preparazione e ha acquisito la ricevuta dell'operatore in MS-397. Il primo controllo di chiusura ha rilevato la mappa fonti da aggiornare dopo il collegamento al sorgente Codex. Registrata la lettura parziale della fonte e rigenerati mappa Markdown e usi JSON, con verifica successiva senza divergenze. File toccati: registro dei pacchetti, ricevuta e marcatore di allineamento, copie elencate nella ricevuta, registro operativo, timeline, anagrafiche e mappa delle fonti, lezione per il template e file privati di ripresa e diagnosi.

## 2026-12-11 - Agenda Studio aggiornata in esercizio, MS-397

**Template:** nessuna per il rilascio, che segue la procedura già verificata. La ricevuta dell'operatore attesta preflight, fast-forward a `7915d59`, impronta prevista del modulo e lettura del calendario con zero avvisi. Prima di questa acquisizione, il registro dichiarava il bundle pronto e l'applicazione in attesa. Il banner e la prova TrueNAS hanno riscontri distinti. File toccati: guida del rilascio, registro operativo, timeline, pendenze, roadmap, schede di lavoro e deployment, snapshot e file di ripresa.

## 2026-12-10 - Concorrenza e ripresa del calendario Studio, MS-395

**Template:** usata la verifica di non vacuità sui due punti d'ingresso. Prima della modifica scompariva `banco_audio` durante la conciliazione e una registrazione identica riscriveva il file. Un blocco condiviso garantisce la sequenza di lettura, conciliazione e scrittura del calendario. La prova del timeout recupera la data dopo il salvataggio del rapporto e mantiene gli stessi byte.

17 prove verdi su Windows e Linux nel container isolato. Due sincronizzazioni del rapporto corrente restituiscono rispettivamente `modificato: true` e `modificato: false`. Il JSON di 106 byte conserva SHA-256 e tempo di modifica. I tre interventi storici sono visibili nella CLI. Guida, registro, timeline, stack e roadmap aggiornati. Rilascio su Studio manuale e deposito TrueNAS in attesa della rete domestica.

Controlli ordinari verdi per il blocco cumulativo MS-394/395. Confermati autore locale e remoto personale prima della chiusura manuale.

File toccati: tools/interventi_studio.py, tools/manutenzione_studio.py, tools/test_interventi_studio.py, tools/roadmap-items.yml, docs/10-ambiente/lavoro-remoto-e-tracciabilita.md, docs/OPERATIONS-LOG.md, docs/PENDING-ACTIONS.md, docs/TIMELINE.html, research-vault/usi-fonti-progetto.json, docs/90-riferimenti/fonti-progetto.md, .claude/context/current-work.md, .claude/context/STACK.md, .claude/context/deployment.md, .claude/memory/index.md, .claude/memory/progress.md.

## 2026-12-10 - Archivio di mixing verificabile dai WAV, MS-394

**Template:** usata la verifica di non vacuità sul rapporto numerico con impronte coerenti. Il verificatore ora ricalcola dai PCM pubblici le misure di mix. Lo schema 2 contiene anche i PCM isolati e la ripetizione. La regressione cadeva prima della correzione.

Due generazioni SoundCraft 0.21.0 Windows hanno prodotto lo stesso ZIP di 13 file e 8.917.623 byte. Il PCM dei cinque WAV pubblici coincide col riferimento Windows storico. Passati nove test e tre controprove CLI con codice 2 atteso. In `ms394` si conservano impronte, rapporti, diagnostica della CLI e misure. Kick -14,9999992 dB, selettività Bass 8,1427640 dB, scarto A/B 1,4026277 × 10⁻⁷ dB. Guida, registro, timeline, mappa delle prove e roadmap aggiornati.

Controlli ordinari verdi. Ubuntu WSL non aveva NumPy e si è fermato prima della verifica dello ZIP. Le misure del nuovo archivio sono verificate sulla postazione Windows.

File toccati: tools/esercizio_mixing.py, tools/test_esercizio_mixing.py, tools/roadmap-items.yml, research-vault/esercizio-mixing-20261204.json, research-vault/usi-fonti-progetto.json, docs/home-recording/README.md, docs/90-riferimenti/artefatti-e-prove.md, docs/90-riferimenti/fonti-progetto.md, docs/OPERATIONS-LOG.md, docs/TIMELINE.html, .claude/context/STACK.md, .claude/context/current-work.md, .claude/context/roadmap.md, .claude/memory/index.md, .claude/memory/progress.md.

## 2026-12-10 - Numeri e ricevuta ripetibile del collaudo DAW, MS-393

**Template:** applicata la prova del valore a destinazione, verificando che il rapporto esponga candidato, guadagno, soglia ed esito del singolo criterio. Le prove sui nuovi campi erano rosse prima della correzione.

Il comando `--report` raccoglie 22 prove. Due esecuzioni producono lo stesso JSON. Rilette le 20 tracce dei quattro banchi, con scarto zero. La rilettura del master ritrova il picco di 6,558535077527683 × 10⁻⁸ al frame 20.879 dei due lati e il rapporto col limite 0,2750848990981467. Zero campioni oltre soglia. La ricevuta esistente conserva tutte le osservazioni, incluse la prova di due e tre passi PCM e la misura di diafonia 0,020000014712377095. Guida, registro, timeline e mappa delle prove aggiornati. Collaudi fisici e deposito domestico restano alle condizioni registrate.

Controlli ordinari verdi al secondo giro, dopo la correzione del segno meno nella guida. Verificata la coincidenza di `main` locale e remoto in sola lettura. Pronta la chiusura cumulativa MS-392/393.

File toccati: tools/collaudo_ingressi_daw.py, tools/test_collaudo_ingressi_daw.py, tools/test_sessione_ardour.py, tools/roadmap-items.yml, research-vault/collaudo-ingressi-daw-20261204.json, research-vault/usi-fonti-progetto.json, docs/home-recording/README.md, docs/90-riferimenti/artefatti-e-prove.md, docs/90-riferimenti/fonti-progetto.md, docs/OPERATIONS-LOG.md, docs/TIMELINE.html, .claude/context/STACK.md, .claude/context/current-work.md, .claude/context/roadmap.md, .claude/memory/index.md, .claude/memory/progress.md.

## 2026-12-10 - Master Ardour verificato prima della scrittura, MS-392

**Template:** usata la verifica di non vacuità sul caricamento in una playlist alternativa e sulla pubblicazione di un WAV illeggibile. La CLI ha ricevuto un master silenzioso e ha conservato il rapporto con uscita 1 e destinazione assente quando richiesto.

Verificati 22 casi Ardour e PCM, i cinque WAV di riferimento e il master già esportato da Studio. Il master conserva impronta e residuo di picco di 6,56 × 10⁻⁸ del fondo scala. La ricevuta include le impronte di tracce, sessione e master. Guida, stato, timeline e PDF di recap aggiornati. La suite completa di `chiudi-sessione.ps1 -SoloControlli -NoWipe` è verde. Interventi TrueNAS e collaudi fisici restano sospesi secondo le condizioni già registrate.

File toccati: tools/sessione_ardour.py, tools/test_sessione_ardour.py, tools/collaudo_ingressi_daw.py, tools/test_collaudo_ingressi_daw.py, tools/roadmap-items.yml, docs/home-recording/README.md, docs/STATO-PROGETTO.md, docs/PENDING-ACTIONS.md, docs/OPERATIONS-LOG.md, docs/TIMELINE.html, docs/90-riferimenti/fonti-progetto.md, docs/latex/pdf/manifest.json, docs/latex/pdf/recap-progetto.pdf, research-vault/usi-fonti-progetto.json, .claude/context/current-work.md, .claude/context/roadmap.md, .claude/context/STACK.md, .claude/memory/index.md, .claude/memory/progress.md.

## 2026-12-10 - Riferimento comune A24 e conteggio bibliografico, MS-391

**Template:** usate le prove di non vacuità su esito acustico e archivi, con una misura corrente in roadmap.

L'audit ha riprodotto esito 0 per due diffusori valutati a riferimenti differenti, unità diverse e archivio con rapporti incompatibili. Ora generazione e verifica confrontano unità e valore fra sinistra e destra e il rapporto mostra il riferimento comune. Ripetute 61 prove audio. Rigenerati il fascicolo nominale da 31 file e il demo acustico da 52 file nei percorsi esistenti di `build`. La roadmap esegue il controllo della mappa e legge il conteggio corrente, 340 fonti e 574 usi al momento della verifica. Registrata la lezione L-013.

File toccati: tools/collaudo_a24.py, tools/test_collaudo_a24.py, tools/roadmap-items.yml, docs/70-realizzazione/70-realizzazione-e-verifica.md, docs/OPERATIONS-LOG.md, docs/TIMELINE.html, .claude/context/current-work.md, .claude/memory/index.md, .claude/memory/progress.md, .claude/memory/lezioni-template.md.

## 2026-12-09 - Ricalcolo delle scadenze alla riapertura, MS-385

**Template:** usata la prova di non vacuità sui due punti d'ingresso e sul rapporto dell'ultima rilevazione.

Dopo la registrazione del recupero la CLI indicava il 9 marzo 2027. Nelle due viste il recupero risultava dovuto il 9 dicembre. La prova è caduta in entrambe, poi è passata con il calcolo condiviso. La stessa prova verifica che `ultimo.json` mantenga i suoi byte. Il nuovo codice è pronto sulla postazione per il rilascio manuale su Studio.

File toccati: tools/manutenzione_studio.py, tools/agenda_studio.py, tools/interventi_studio.py, tools/test_interventi_studio.py, tools/roadmap-items.yml, docs/10-ambiente/lavoro-remoto-e-tracciabilita.md, docs/PENDING-ACTIONS.md, docs/OPERATIONS-LOG.md, docs/TIMELINE.html, docs/90-riferimenti/fonti-progetto.md, research-vault/usi-fonti-progetto.json, .claude/context/STACK.md, .claude/context/current-work.md, .claude/context/deployment.md, .claude/memory/index.md, .claude/memory/progress.md.

## 2026-12-10 - Agenda aggiornata e verificata su Studio, MS-386

**Template:** usata la verifica di rilascio in sola lettura con riferimento esatto, impronte dei file installati e stato del servizio utente.

Chiusura MS-385 su `f066389`, confermata su GitHub. Preparato il bundle completo e provato su clone Linux isolato. Il proprietario ha applicato il fast-forward su Studio. Verificate le due impronte installate, timer attivo e abilitato, stato utente e pagina HTML. Ultimo controllo precedente all'installazione alle 00:00:54 CET con esito 0 e zero avvisi. Unica scadenza aperta per la copia Veeam. Prossima corsa l'11 dicembre alle 00:00 CET. Pannello in attesa silenziata a -60 dB. Dettaglio delle scadenze e perimetro di verifica nel registro operativo.

File toccati: docs/OPERATIONS-LOG.md, docs/10-ambiente/lavoro-remoto-e-tracciabilita.md, docs/PENDING-ACTIONS.md, docs/TIMELINE.html, tools/roadmap-items.yml, .claude/context/deployment.md, .claude/context/current-work.md, .claude/memory/index.md, .claude/memory/progress.md.

## 2026-12-14 - Censimento degli hook e isolamento dei temporanei, MS-406

**Template:** L-019. Il 14 dicembre il proprietario conferma con procediamo il censimento di hooks-starter proposto nel gate. Quattordici file già presenti e identici ai modelli sono registrati come adozione esistente; il catalogo ha ora 14 decisioni e 93 voci senza decisione. La prosecuzione rileva un residuo vuoto della prova tipografica nel repository: creato alle 13:00:29 dal tentativo precedente, risultava illeggibile a Git ed era sfuggito alla pulizia dello scratchpad. Dopo verifica del percorso e del contenuto vuoto, viene spostato nello scratchpad e rimosso con lo strumento prescritto. Non conteneva file da recuperare.

L'audit degli eventi tempfile della suite trova 16 creazioni nel repository nonostante l'esito verde delle verifiche tipografiche. Una prima patch si ferma sul controllo delle ancore prima di scrivere; la seconda osservazione riproduce lo stesso rosso. La correzione usa la cartella temporanea assegnata e un repository Git isolato con copie dei tre strumenti effettivi. Rimangono verificate la prosa corretta e la protezione dei modelli, con e senza override. La suite e l'audit passano con 16 creazioni nell'area assegnata e zero residui osservati. Modello locale aggiornato con gli stessi byte. La fonte canonica esterna non è modificata. Nuove verifiche di chiusura da legare al perimetro aggiornato.

File scritti: .claude/pacchetti.json, tools/test-tipografia.py e suo modello locale, memoria, contesto, registro operativo, lezione e approfondimento didattico; ricevute private sotto _notes/gate-pacchetti-20261214.

## 2026-12-14 - Tutor locale configurato, MS-407

**Template:** nessuna nuova lezione; applicata la distinzione fra stato, prova e assenza di risposta. MS-407 configura learning-agent su consenso esplicito: dalle basi al livello avanzato con rigore matematico, tutti i formati, tempo e cadenza non noti. Il profilo LEARNER_PROFILE.md usa unita logiche a richiesta e una mappa delle dipendenze; nessun modulo e ancora superato. Tre ruoli, tre skill e comandi di ingresso istanziati; wrapper Codex verificati. Knowledge MCP e Anki assenti. Il gate ha 24 decisioni, di cui 16 adozioni e otto rinvii motivati, e 83 voci ancora prive di decisione. PA-033 resta da riprendere dopo il gate; le prove fisiche rimangono sospese.

Otto rinvii motivati dai fatti riguardano incompatibilita con consegne pubbliche, gancio globale diverso, README breve, automazioni LLM non richieste, profilo generico duplicato, guida alle capacità del client non richiesta, ruoli già coperti e assenza di VPS pubblica. Operations-log e censita come pratica già obbligatoria di CLAUDE. Il confronto in sola lettura col template trattiene cinque conflitti: due copie della prova tipografica corrette, regola di anonimizzazione adattata e due documenti autoriali. Nessun aggiornamento applicato. L-020 corregge il blocco --risolto, che veniva eseguito prima del perimetro dei pacchetti e rifiutava le istanze con uscita 2. Tre prove isolate verificano firma e ritorno al conflitto dopo una modifica. Due nuove regressioni cadono sul codice precedente; otto casi preesistenti passano. La verifica del digest normalizza LF, come il contratto, anche nelle fixture CRLF. Suite del contratto dei pacchetti: dieci casi riusciti. Cache pytest di questo giro rimossa dopo verifica; inventario Git senza avvisi. Le differenze intenzionali si registrano contro la testa confrontata dopo le ultime scritture e si verificano nello stage simulato.

File scritti: LEARNER_PROFILE.md, tre agenti, tre skill, tre comandi, riferimento pedagogico e wrapper generati; registro pacchetti, ADR-068, memoria, contesto, approfondimento 15 e master didattico. Rapporti e risposte esatte restano nel livello privato.

## 2026-12-14 - Chiusura verificata e gate ripreso, MS-408

**Template:** nessuna nuova lezione; applicata la distinzione del gate fra fatti e scelte del proprietario. MS-408 verifica la chiusura dell'utente a 4c8c772: 120 file salvati e albero pulito prima di riprendere. Censiti i tre rifiuti storici ADR-031 e diciassette rinvii decisi dai fatti; il gate ha ora 44 decisioni, con 16 adozioni, 25 rinvii e tre rifiuti, e 63 voci ancora prive di decisione. In attesa della conferma per censire doc-ingest, book-to-skill, knowledge-wiki e latex già in uso. Il tutor resta configurato senza avviare lezioni durante lo sviluppo; nessuna prova fisica riaperta.

I rinvii riguardano trigger assenti (conformità, conversione DOCX, renderer .mmd, reverse engineering, SEO, Figma, Vercel, Linear, Sentry, impresa, Zotero e voce interattiva), il percorso codebase-learning non aperto e tre suoi strumenti, e l'audit delegato incompatibile con token-economy. Ogni voce conserva il motivo nel registro; un cambiamento del presupposto consente di rivalutarla. La fonte canonica esterna non è modificata. Nessuna installazione e nessun subagent avviato. La conferma dei quattro censimenti resta pendente.

File toccati: .claude/pacchetti.json, .claude/context/current-work.md, .claude/memory/index.md, .claude/memory/progress.md, docs/OPERATIONS-LOG.md e derivati documentali; ricevuta e ripresa nel livello privato.

## 2026-12-14 - Quattro pacchetti in uso censiti, MS-409

**Template:** nessuna nuova lezione; il consenso al censimento conserva le personalizzazioni e non autorizza nuove installazioni. MS-409 registra la conferma esplicita del proprietario per doc-ingest, book-to-skill, knowledge-wiki e latex già in uso. Tredici file di istanza censiti, verificati e conservati senza modifiche. Il gate ha 48 decisioni: 20 adozioni, 25 rinvii e tre rifiuti; restano 59 voci senza decisione. Nessuna nuova installazione, compilazione, connessione o lezione del tutor.

Il confronto per contenuto trova identiche le due utilità di ingestione, la skill book-digest, la skill wiki-digest e i quattro script e la skill LaTeX. Schema e diario della wiki e manifesto LaTeX restano autoriali. Tredici impronte prima e dopo verificano che il censimento non modifichi i contenuti. La presenza dei file viene distinta dal collaudo di estrazione, ingestione o build, che non viene simulato da un semplice censimento.

File toccati: .claude/pacchetti.json, .claude/context/current-work.md, .claude/memory/index.md, .claude/memory/progress.md, docs/OPERATIONS-LOG.md, tools/roadmap-items.yml e derivato docs/TIMELINE.html; ricevute e ripresa sotto _notes.

Verifiche MS-409: Il controllo strutturale conferma le quattro istanze: book-to-skill 1/1 file, doc-ingest 2/2, knowledge-wiki 3/3 e latex 7/7. L'audit generale restituisce 1 soltanto perché micro-passi è una convenzione normativa senza file richiesti, classificata non-verificabile: non è una nuova istanza mancante e non viene trasformata in una prova di comportamento. Resta aperto questo limite del riepilogo automatico. Valutato senza installazione verifica-link: 482 file tracciati, 397 indirizzi noti nei tre registri e 137 indirizzi non classificati in 36 file, nessun breve irrisolto. La scansione non legge cache o appunti privati e non usa la rete; i 137 indirizzi non equivalgono a 137 fonti mancanti. Proposta la nuova adozione al proprietario; risposta pendente, nessuna configurazione attivata nella chiusura.

## 2026-12-14 - Verifica-link collaudato e lezioni alla fonte, MS-410/411

**Template:** L-001 a L-022 recepite nella fonte canonica, con riferimenti di attuazione e parità; prove e ricevute distinguono scrittura dalla futura pubblicazione. MS-410 adotta e collauda verifica-link su conferma esplicita: sette controprove e 37 prove del pacchetto passano; tre casi tornano rossi sulla configurazione alterata, senza cambiare gli originali. La CLI classifica tutti gli indirizzi dei 545 file tracciati misurati, conservando i quattordici riferimenti storici da riconciliare. MS-411 porta tutte le 22 lezioni alla fonte canonica e ne registra le ricevute, con tre righe di parità per i due client. Fonte e copie locali coincidono sui file trasferiti; pubblicazione e distribuzione ancora manuali. Il gate resta aperto con 49 decisioni, di cui 21 adozioni, 25 rinvii e tre rifiuti, e 58 voci senza decisione. Nessuna lezione del tutor avviata e nessuna prova fisica riaperta.

La prova iniziale della configurazione link rileva due fallimenti e un errore per esclusione delle skill e regole non ancora istanziate. La fixture intermedia che ignorava Git leggeva anche il registro privato; corretta mantenendo la selezione del consumatore. Le prove verdi vengono accompagnate da una mutazione della configurazione su una copia: tre fallimenti pertinenti e nessun originale modificato. La fonte canonica riceve anche dieci regressioni generiche dell'anonimizzazione, tre delle quali falliscono sul consumatore precedente; suite tipografica verde, dieci casi delle istanze passati e self-test delle copie verde. In corso i controlli finali di parità e chiusura; nessun esito futuro viene dedotto. Il limite del riepilogo automatico su micro-passi, privo di file d'istanza, resta dichiarato.

File toccati: CLAUDE.md, registro dei pacchetti e delle lezioni, ADR-069, memoria e contesto, approfondimento 16, controllo link e configurazione, controprove, guida e piano, controlli del progetto, anagrafiche delle fonti e relativi derivati; file e ricevute nel template canonico; dettagli privati sotto _notes/gate-pacchetti-20261214.

Riscontri intermedi MS-411: Il primo preflight completo si ferma sul progetto per i riferimenti di verifica delle schede dopo 4c8c772 e per i due script link non ancora citati nello Stack. Verificati i delta delle schede contro il commit e le impronte della consegna MS-407; aggiornate le tre firme e aggiunto il nuovo controllo all'inventario dello Stack. Test-Allineamento torna verde su nove controlli e tutti i 153 script risultano citati. Nel template il preflight rileva la copia interna tools/test-tipografia.py ancora identica al modello precedente: confrontata prima della scrittura e aggiornata dal modello corretto, senza sostituire variazioni autoriali. Ora cinque copie sono allineate e nessuna diverge. Entrambi i primi preflight lasciano invariati i file del perimetro e lo stage vuoto. Rapporti originali conservati con suffisso -prima; ripetizione completa in corso sui perimetri aggiornati di 36 e 17 file.

Verifiche conclusive del 15 dicembre 2026: Controlli verdi su entrambi i repository, 36 file nel progetto e 17 nel template. Le verifiche complete non cambiano i contenuti del perimetro e gli indici reali restano vuoti. Le tre firme delle schede, l'inventario dello Stack e l'istanza tipografica interna del template sono stati riconciliati dopo i riscontri intermedi conservati. La matrice del template passa su 18 funzionalità e 82 strumenti; il controllo delle lezioni del progetto riporta zero aperte e 22 recepite. Restano manuali commit, push e distribuzione agli altri progetti. Il gate resta aperto sulle 58 voci non ancora decise; nessuna tornata conclusa registrata.

Ultimo riscontro di pubblicabilità, 15 dicembre: un solo avviso manuale proveniva dal percorso personale fittizio scritto letteralmente nel sorgente della nuova prova generica. Il test nel template e nella copia locale compone ora il dato a runtime, lo scrive completo nella fixture e continua a richiedere il suo rilevamento dalla CLI. Le dieci regressioni passano per entrambi i client; la struttura della matrice resta verde. Nessuna eccezione o esclusione privata aggiunta. La regola riusabile è documentata nel README canonico di anonymization, nel perimetro di L-016/L-018.

## 2026-12-17 - Chiusura integrale preparata dopo il riscontro di 4f99da9

MS-416 registra la chiusura osservata di MS-415: 51 file, main 4f99da9 e origin in pari all’apertura. La richiesta corrente è conservare la sessione e ripartire dopo la pulizia; non riapre sviluppo, tutor o verifiche fisiche. Modelli ricevuti dal pubblicato db8c4ce, conservando bozze e stage altrui nella fonte. Quattro conflitti preservati privatamente e risolti con firme; matrice unita a 21 funzioni. Fonte corretta soltanto per sys inutilizzato oltre al proprio perimetro delle lezioni.

Il comando privato di archiviazione rilegge l’intero prefisso JSONL della sessione corrente e verifica l’archivio decompresso. Undici prove passano; il comando finale prematuro fallisce sul log reale come previsto. La prima fotografia è di 54.495.001 byte e 8.873 record. Il proprietario dovrà eseguire la copia dopo l’ultima risposta e prima di uscire: un archivio preliminare non comprende le risposte future. ADR-072 documenta la richiesta; L-027 ne porta la norma generale alla fonte. Procedura e approfondimento 19 conservano ordine, prove e limiti. Registro delle vulnerabilità assente: non è una certificazione di sicurezza. La prossima sessione deve verificare la ricevuta della chiusura e il proprio albero prima di leggere il prompt privato.

**Didattica:** approfondimento 19, refactor-19-copia-prima-del-wipe.md; la copia precede il wipe e distingue fotografia preliminare e finale.

**Template:** L-027 ricevuta nel pacchetto agenti-terminale; L-021 estesa nel README canonico di verifica-link per il perimetro dei file nuovi prima del commit. Pubblicazione manuale del proprio perimetro, distinta dai lavori concorrenti.

## 2026-12-17 - Riparazione della consegna MS-417

Il proprietario esegue il comando preparato: archivio finale verificato di 59.011.742 byte e 9.675 record, poi commit e push ae0197a dei 56 file di allineamento. I venti file propri restano modificati; chiudi si ferma prima del commit perché due Markdown privati scritti dopo il preflight richiedono una normalizzazione. Il guasto è riprodotto sul testo del generatore e sui due file, con tre fallimenti pertinenti. Comando racchiuso in blocco PowerShell nel produttore e negli output; entrambe le prove e la CLI sugli artefatti passano. Copia precedente conservata privatamente. Nuova qualifica finale dopo tutte le scritture, compresi prompt e capsule private. Il nuovo archivio deve includere il guasto e la correzione; il precedente resta conservato e non certifica messaggi successivi.

**File:** registro MS-417, procedura di chiusura, approfondimento 19, memoria corrente, norma agenti-terminale nelle due copie, produttore privato, due Markdown di ripresa, prova del produttore e marcatore della nuova copia. Nessun commit o push dell’agente.

**Didattica:** approfondimento 19, il controllo finale deve seguire l’ultimo produttore.

**Template:** sviluppo L-027 trasferito alla norma canonica; ricevuta esistente conservata, pubblicazione manuale del template ancora da eseguire.

## 2026-12-18 - Pacchetti pertinenti e token economy, MS-418

Il proprietario delega la scelta dei pacchetti, inclusi quelli di economia, e richiede parità e idempotenza Codex. Corrette le due sonde nei modelli: otto fallimenti su dieci casi iniziali, quindici prove finali verdi. Baseline reale Codex offline di sei giornate con ccusage 20.1.3; somma precedente corretta sui dati validi. I problemi erano errori scambiati per zero e cache scambiata per installazione. Il tentativo di elenco sul profilo acceso resta non qualificato dopo l’interruzione; il lettore nuovo è limitato nel tempo. Account reali e credenziali non modificati dalle prove. Zero subagent.

Scelto l’uso della misura già nella catena di macchina e RTK come primo candidato a un pilota. I quattro motivi di rinvio sono aggiornati per distinguere installazione locale, capacità già disponibile e supporto Codex dichiarato. Nessun tool esterno è promosso come attivo dal solo testo del catalogo. Il backup privato e il suo recupero locale sono il prossimo fronte consigliato; Agenda guidata è una funzione nuova facoltativa. Nessun tutor o collaudo fisico riaperto.

**File:** frontend Consumo-Agenti e Installa-Plugin, codex-plugin-stato.py, test_token_economy.py, matrice e prova di parità, README del pacchetto, registro delle scelte, procedura e approfondimento 20, memoria e derivati. Le prove e la baseline sono private.

**Didattica:** approfondimento 20.

**Template:** L-028 e correzioni trasferite alla fonte con la riga economia-token, preservando gli altri lavori. Pubblicazione manuale separata.

## 2026-12-18 - Copia dei dati privati e recupero verificato, MS-419

Il proprietario conferma la prosecuzione dopo la chiusura 01feb58, sceglie la cartella privata del progetto dopo la misura dell’ingombro e autorizza copia e recupero locali. Il piano v2 nomina sette configurazioni e richiede un gruppo non vuoto di archivi e ricevute. La CLI mantiene il lettore v1 e verifica lo stesso perimetro nel manifesto recuperato.

Quattordici prove passano. Tre mutazioni isolate rendono rosse quattro prove pertinenti, senza toccare il sorgente consegnato. Il lotto reale conserva quindici file e 104.084.881 byte in uno ZIP di 104.000.832 byte. Il recupero parte dal solo archivio con CLI isolata, sorgente e piano esterno inesistenti; quindici confronti di byte e SHA-256 coincidono. Le quattro fotografie della conversazione, due preliminari e due dopo il messaggio finale, coincidono anche con le ricevute originarie fino ai byte decompressi e al numero di record.

La copia e il recupero sono sotto il livello privato ignorato scelto; nessun originale reale modificato, nessun accesso agli store degli account e nessun trasferimento esterno. PA-042 mantiene deposito distinto e storia Git. Procedura in docs/10-ambiente/backup-privati-e-recupero.md, approfondimento 21; evidenze private in _notes/backup-privati-20261218. L-029 e L-030 alla fonte canonica, pubblicazione manuale separata.

**File:** tools/backup_ricerca.py, tools/test_backup_ricerca.py, config/backup-privati.json, procedura, approfondimento 21, PA-042, registro, memoria e derivati. Nessun commit, push o deploy dell’agente; zero subagent.

**Didattica:** approfondimento 21.

**Template:** L-029 e L-030 generalizzate nei riferimenti delle prove e nella regola degli artefatti; fonte aggiornata preservando lo stage e gli altri lavori.

Qualifica del PDF di riepilogo: il primo preflight ha rilevato la sorgente STATO-PROGETTO cambiata e tre controlli dipendenti si sono fermati. Rigenerato recap-progetto.pdf con WordCraft 0.21.0 e PdfCraft 0.23.2, stile confrontato con il deposito privato di macchina senza differenze nei campi di presentazione. Ispezionate le pagine 1, 2, 3 e 11; manifesto e consegna aggiornati. I cinque test del fascicolo A24 tornano verdi. Si applica la lezione già recepita L-012 sulla rigenerazione degli artefatti.
