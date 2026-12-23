# Snapshot di sincronizzazione

## Stato

MS-430 chiusa in beb372f, sessione Codex chiusa e archivio finale verificato. MS-431 porta il progetto al template 11ebe94: due conflitti risolti, tools/lint-memoria.py fuso con gli adattamenti locali e docs/OPERATIONS-LOG.md firmato di nuovo sul modello invariato. Seconda misura senza file da trattare. Il gate dei pacchetti segnala due voci nuove del catalogo, da vedere alla prossima apertura. Il lavoro da riprendere resta PA-044, recupero Ubuntu e registrazione VBK/VBM.

## Cronologia

### Preparazione della nuova sessione, MS-430

Data: 23 dicembre 2026

MS-429 chiusa in fc724c5 con i due perimetri e l'archivio finale riscontrati. MS-430 prepara la ripresa sulla base già verificata. La prova a 4964ff7 è archiviata e l'anteprima a 8039b76 segnala due fusioni da qualificare. Tre sezioni di CLAUDE.md vivono nella scheda istruzioni-operative.md con identità byte per byte. Il lavoro da riprendere resta PA-044, recupero Ubuntu e registrazione VBK/VBM. Conservati il raccordo di PC-06 col progetto di rete e il piano ArtCraft/Blender.

Le sezioni sotto sono cronologia.

### Preparazione di PC-06 per la rete di casa

Data: 23 dicembre 2026

MS-428 chiusa in 14981ce. Il proprietario chiede di completare tutte le attività preliminari al trasloco di Ubuntu Studio come PC-06 nel progetto home-lab-cybersec-networking. Rileggere lo stato di rete e riconciliare il relativo registro a ogni lavoro che dipende dalla LAN. Prima della prima connessione si possono completare recupero Ubuntu, registrazione VBK/VBM, copie di cautela e preparazione del rilascio. Il progetto di rete deve ancora confermare il raccordo tra il primo collegamento e quello definitivo. Il deposito reale resta successivo alla preparazione di TrueNAS.

Il proprietario chiede di integrare ArtCraft con Blender e con i CAD esistenti. SolidCraft 0.67.1 ha riletto su Windows otto corpi in ciascuno STEP A24 e ha esposto dieci strumenti in MCP locale. Il banco prosegue con mesh ed unità fino a Blender, senza attendere le misure fisiche della stanza.

Le sezioni sotto sono cronologia.

### Consegna del Full Veeam, MS-428

Data: 23 dicembre 2026

MS-427 chiusa in 3f0ff95 con diciannove file e remoto coincidente. MS-428 revisiona la consegna VBK/VBM. I nuovi Full usano data e orario da postazione e Ubuntu. Una vecchia cartella con la sola data può essere ripresa con la stessa provenienza. Una coppia completa precede un parziale già avviato e viene riverificata. Ventidue prove passate su Windows e diciannove del percorso Veeam su Linux isolato. PA-044 prosegue con il recupero Ubuntu e la registrazione. TrueNAS e prima LAN restano dipendenze del collaudo reale.

Le sezioni sotto sono cronologia.

### Revisione dei backup della postazione, MS-427

Data: 22 dicembre 2026

MS-426 chiusa in b2dde8f. MS-427 revisiona backup_ricerca.py e prova i piani della postazione in PA-044. L'opzione --piano confronta ora il piano atteso in verifica e ripristino. Senza l'opzione vale il piano dello ZIP. L'inventario rifiuta una ricevuta selezionata dal piano e riporta gli errori di risoluzione. Ventidue prove, incluse forme equivalenti dei percorsi Windows e nomi dei file ausiliari SQLite. Banco locale sui piani versionati: recuperati otto file fittizi dei privati e dodici della ricerca con due SQLite verificati. Il deposito su supporto distinto resta PA-042.

Le sezioni sotto sono cronologia.

### Revisione del controllo LAN, MS-426

Data: 22 dicembre 2026

MS-425 chiusa in 7bb7034 con ventuno file e remoto verificato. MS-426 apre PA-044 e revisiona il controllo da console Studio. Il filtro IPv4 faceva omettere il MAC dalla risposta di iproute2 e poteva far sparire un'interfaccia senza IPv4. La CLI conserva i dati di collegamento scegliendo gli IPv4 nel parser. Otto prove verdi. Su iproute2 6.1.0 reale in un container, la versione consegnata usciva 1 e quella corretta 0 sulla stessa interfaccia. La prima LAN reale resta PA-022.

Le sezioni sotto sono cronologia.

### Prima LAN Studio, MS-425

Data: 22 dicembre 2026

MS-424 chiusa in 484dd2e. MS-425 aggiunge tools/osserva_lan_studio.py come riscontro da console per PA-022. Legge IPv4 con prefisso, MAC e gateway della stessa interfaccia e marca preparazione coerente, dati incompleti o errore di lettura. Sette prove e tre esiti della CLI in Linux isolato. Due mutazioni rilevano la route attribuita all'interfaccia sbagliata e il collegamento inattivo. Il runbook mantiene i comandi manuali e registra il recupero dei privati concluso in MS-419. Sullo Studio reale restano da osservare lease, impronta host e autenticazione dal client domestico.

Le sezioni sotto sono cronologia.

### Recupero delle campagne A24, MS-424

Data: 22 dicembre 2026

MS-423 chiusa in e1e31b8. MS-424 verifica il percorso sintetico A24 per entrambe le casse, da woofer e condotto separati al raccordo nelle cinque direzioni, al collaudo e al recupero dallo ZIP. I due dataset e le dieci curve dirette rigenerate coincidono con le copie archiviate. Quindici prove A24 verdi. Due controprove mostrano che il ricalcolo finale può riuscire anche con canali duplicati o un ingresso grezzo omesso, difetti intercettati ripetendo le derivazioni a monte. La guida 70c indica gli allegati da conservare. PA-014 attende la catena reale e il prototipo. Preparazione fino alla rete di casa già consegnata.

Le sezioni sotto sono cronologia.

### Bundle vicino autonomo, MS-423

Data: 22 dicembre 2026

MS-422 chiusa e riscontrata in 0e6b126, ventisei file, albero pulito e remoto coincidente. MS-423 aggiunge --verify e --replay a tools/campo_vicino.py: integrità del bundle e ricalcolo dai soli ingressi archiviati, con identità esplicita del manifesto sorgente. I precedenti bundle senza tale identità restano verificabili; il ricalcolo viene rifiutato senza deduzioni. Il banco CLI funziona con gli originali fittizi assenti e conserva tutti i byte della consegna. Quarantuno prove; le mutazioni ricalcolo omesso e impronta ignorata causano due e un fallimento attesi. Guida 70c e approfondimento 25 documentano compatibilità e confronto esatto legato alle versioni. PA-014 rimane aperta per la catena reale; preparazione LAN già consegnata, tutor e prove fisiche sospesi. La pubblicazione del template resta assegnata alla sessione claude-account3 di my-cv. Le sezioni sotto sono cronologia.

### Somma in campo vicino su file, MS-422

MS-421 chiusa in 5fe07a2 con diciannove file, albero pulito e remoto verificato. Il proprietario affida la pubblicazione del template alla sessione claude-account3 di my-cv e autorizza la prosecuzione locale. MS-422 implementa tools/campo_vicino.py: ricostruzione numerica da sorgenti separate, peso per raggio, fase conservata, schema e riferimenti espliciti, geometria e banda dichiarate, controlli di griglia e coerenza disponibile. Originali e impronte nel bundle; nessuna esportazione per il raccordo se la fase è indefinita. Ventisette prove verdi; due mutazioni isolate causano cinque e due fallimenti attesi. Banco CLI sintetico concatenato al raccordo esistente: dataset disponibile, scarti di 0 dB e 0 gradi sui due campioni comuni. Demo e guida 70c, approfondimento 24. Non sono misure A24. Tutor e verifiche fisiche restano sospesi; pubblicazione del template assegnata all'altra sessione. Le sezioni sotto sono cronologia.

### Pulizia Windows e parità, MS-421

MS-420 chiusa dal proprietario in 3db5797: trentatré file, albero pulito e remoto verificato. MS-421 corregge il pulitore Windows sui file temporanei ReadOnly: diciannove prove, CLI su tre oggetti Git reali e sentinella conservata. Nessuna modifica degli attributi per hard link o target esterni; altri errori propagati. La riga Codex della parità ora esegue anche la pulizia; il guasto iniettato viene rilevato da entrambi i client. L-032 e codice alla fonte canonica, con 55 altri file locali e stage preservati; pubblicazione e distribuzione separate. Controllo aggiunto alla chiusura del progetto. Dettaglio didattico 23 e ricevute in _notes/pulizia-scratchpad-20261221. Preparazione fino alla LAN già consegnata; tutor, TrueNAS e verifiche fisiche mantengono le dipendenze precedenti. Le sezioni sotto sono cronologia.

### PA-027: lotto campo vicino concluso, MS-420

Lotto locale PA-027 concluso sul perimetro di MS-420: tre PDF acquisiti con impronte e metadati, lettura mirata e protocollo A24 precisato. AN 38 p. 2 perde la radice nel testo estratto; immagine, Keele e controprova per portata confermano il peso sqrt(S_i/S_1). La cancellazione sintetica restituisce zero col peso corretto, 0,5 senza radice e 2 senza fase. Il nuovo facsimile Keele ha byte diversi dall'esemplare J e mantiene la propria ricevuta; coperture parziali esplicite. AN 39 dichiara ultimo aggiornamento 2022-12-19, verificato a p. 7. L-031 trasferita al template con ricevuta; altri lavori, stage e HEAD preservati. Dossier research-vault/nearfield-raccordo, scheda acquisizione A24 e approfondimento 22. PA-027 resta aperta per altre letture e vault su J, ora assente. Tutor e prove fisiche sospesi. Le sezioni sotto sono cronologia.

### Backup privati e recupero locale, MS-419

MS-419 estende il motore esistente al piano privato: sette configurazioni nominate e quattro archivi con ricevute, quindici file e 104.084.881 byte. ZIP di 104.000.832 byte, recupero indipendente dagli originali verificato; quattordici prove e quattro fallimenti attesi su tre mutazioni isolate. Procedura in docs/10-ambiente/backup-privati-e-recupero.md. Il deposito su supporto distinto e l’audit storico restano PA-042. Nessun tutor, collaudo fisico, rilascio o trasferimento esterno. Le sezioni sotto sono cronologia.

### Pacchetti pertinenti e token economy, MS-418

Il proprietario delega la selezione e chiede compatibilità e idempotenza anche per Codex. La misura resta nella catena di macchina già disponibile; RTK è il primo candidato a un pilota, senza hook attivati. I due frontend sono corretti e quindici prove isolate passano. Il registro distingue errori da zero e plugin attivo, disabilitato, assente o non verificabile. L-028, codice e prove sono alla fonte canonica, con pubblicazione manuale separata e lavori concorrenti preservati. La parità del sistema non certifica ogni plugin esterno o un hook non osservato in esercizio.

Il prossimo sviluppo consigliato è completare conservazione e recupero dei dati privati esclusi dal backup attuale, con prova locale. La base fino alla prima LAN resta consegnata; TrueNAS nel proprio progetto, tutor e prove fisiche sospesi. Le sezioni sotto sono cronologia.

### Chiusura interrotta e riparata, MS-417

Il proprietario ha salvato la trascrizione finale e pubblicato i 56 file di allineamento in ae0197a. La chiusura dei venti file propri si è fermata prima del commit: due Markdown privati generati dopo il preflight richiedevano una normalizzazione. Produttore e artefatti sono corretti e la regressione è passata dal rosso al verde. La nuova qualifica segue tutte le scritture; la nuova copia deve comprendere il guasto e questa riparazione. L’archivio precedente resta conservato. L-027 è estesa alla fonte canonica; nessun nuovo sviluppo o collaudo fisico. Le sezioni sotto sono cronologia.

### Chiusura e ripresa integrale preparate, MS-416

Il 17 dicembre è riscontrata la chiusura precedente in 4f99da9: 51 file, albero pulito e origin in pari al controllo iniziale. Il proprietario richiede adesso la chiusura con pulizia degli store e conservazione integrale. La procedura è in docs/10-ambiente/chiusura-e-ripresa-sessione.md; comando privato, prove e ricevute in _notes/chiusura-sessione-20261217. La copia preliminare conserva 54.495.001 byte e 8.873 record; quella finale deve essere eseguita dopo il messaggio conclusivo e prima di uscire dal launcher. Undici prove passano, compreso il rifiuto della copia prematura sul log reale. La memoria operativa resta distinta dall’archivio della conversazione.

Modelli allineati al commit pubblicato db8c4ce del template, con firme conservative dei conflitti. Le nuove consegne persistenti e il controllo Craft entrano nella parità. L-023-L-027 e la correzione della sola importazione sys inutilizzata sono alla fonte canonica; la loro pubblicazione è manuale e separata dai lavori concorrenti. Prima chiusura canonica dell’allineamento limitata a questo progetto, poi chiudi ordinario, poi nuovo launcher e /riprendi oppure $riprendi. Non aggirare il marcatore di allineamento e non pulire a forza lo store attivo.

Lo sviluppo fino alla rete di casa resta consegnato, con 27 voci residue generali. Nessun tutor o collaudo fisico da avviare. TrueNAS va preparato nel proprio progetto prima della qualifica della copia esterna, senza bloccare la prima connessione LAN. PA-042 conserva backup privati e decisione sulla storia. Il controllo delle prove di vulnerabilità restituisce rapporto assente: nessuna qualifica di sicurezza dedotta. Le sezioni sotto sono cronologia.

### Consegna fino alla rete di casa, MS-413/415

Il lavoro locale autorizzato è preparato: registri riconciliati, gate in pari sulle 107 voci del catalogo consegnato, lotto PA-033-01 concluso per il banco su file e procedura operativa della prima connessione domestica scritta. Il tutor è sospeso. I tre censimenti di pratiche già adottate o confermate portano il registro a 24 adozioni, 80 rinvii e tre rifiuti. L’audit delle istanze passa; il vault ha zero problemi alla verifica locale. La lezione L-025 distingue norme documentate e istanze materiali, con controprove e rapporto effettivo.

La sequenza da eseguire è in [arrivo sulla rete di casa](../../docs/10-ambiente/arrivo-sulla-rete-di-casa.md): chiusura locale, trasferimento, console e DHCP, SSH dal client effettivo, Agenda e pannello. TrueNAS va preparato nel proprio progetto prima della qualifica della copia esterna, senza bloccare il primo collegamento LAN. Interfaccia, Pi, clock e catena acustica restano sospesi. La conservazione privata e la decisione sulla storia sono ancora PA-042; i nuovi lotti di fonti sono differiti. Nessun commit, push o deploy eseguito dall’agente.

L-023, L-024, L-025 e L-026 sono trasferite alla fonte canonica con ricevute; commit del template e distribuzione agli altri progetti restano manuali. Timeline e livello tecnico-didattico conservano le decisioni e le prove, compreso ciò che è uscito dall’agenda attiva. Le sezioni sotto sono cronologia, non una nuova lista da eseguire.


### Sviluppo fino alla rete di casa, MS-413

ADR-070 recepisce l’ordine del proprietario del 16 dicembre: prima registri e controlli, poi gate pertinente, poi fonti ed esercizi di mixing autorizzati. Il tutor è sospeso e non è un prerequisito della consegna. L’obiettivo è un percorso operativo con prerequisiti, passi ed esiti attesi dalla postazione attuale alla prima connessione di Studio sulla rete di casa. La preparazione di TrueNAS resta nel suo progetto; nessuna verifica fisica è riaperta.

Le chiusure sono riscontrate: progetto 776bbb8, ventidue lezioni nel template da 294e844 e correzione del template adce611. MS-412 registra date, perimetri e prove. MS-413 riconcilia agenda e archivio; il piano vive in docs/superpowers/plans/2026-12-16-consegna-prima-della-rete-di-casa.md. Le sezioni precedenti sotto conservano la storia e non riaprono attività concluse.

### Controllo dei collegamenti e lezioni alla fonte, MS-410/411

MS-410 adotta e collauda verifica-link su conferma esplicita: sette controprove e 37 prove del pacchetto passano; tre casi tornano rossi sulla configurazione alterata, senza cambiare gli originali. La CLI classifica tutti gli indirizzi dei 545 file tracciati misurati, conservando i quattordici riferimenti storici da riconciliare. MS-411 porta tutte le 22 lezioni alla fonte canonica e ne registra le ricevute, con tre righe di parità per i due client. Fonte e copie locali coincidono sui file trasferiti; pubblicazione e distribuzione ancora manuali. Il gate resta aperto con 49 decisioni, di cui 21 adozioni, 25 rinvii e tre rifiuti, e 58 voci senza decisione. Nessuna lezione del tutor avviata e nessuna prova fisica riaperta.

Verifiche conclusive del 15 dicembre 2026: Controlli verdi su entrambi i repository, 36 file nel progetto e 17 nel template. Le verifiche complete non cambiano i contenuti del perimetro e gli indici reali restano vuoti. Le tre firme delle schede, l'inventario dello Stack e l'istanza tipografica interna del template sono stati riconciliati dopo i riscontri intermedi conservati. La matrice del template passa su 18 funzionalità e 82 strumenti; il controllo delle lezioni del progetto riporta zero aperte e 22 recepite. Restano manuali commit, push e distribuzione agli altri progetti. Il gate resta aperto sulle 58 voci non ancora decise; nessuna tornata conclusa registrata.

### Quattro pacchetti in uso censiti, MS-409

MS-409 registra la conferma esplicita del proprietario per doc-ingest, book-to-skill, knowledge-wiki e latex già in uso. Tredici file di istanza censiti, verificati e conservati senza modifiche. Il gate ha 48 decisioni: 20 adozioni, 25 rinvii e tre rifiuti; restano 59 voci senza decisione. Nessuna nuova installazione, compilazione, connessione o lezione del tutor.

Il controllo strutturale conferma le quattro istanze: book-to-skill 1/1 file, doc-ingest 2/2, knowledge-wiki 3/3 e latex 7/7. L'audit generale restituisce 1 soltanto perché micro-passi è una convenzione normativa senza file richiesti, classificata non-verificabile: non è una nuova istanza mancante e non viene trasformata in una prova di comportamento. Resta aperto questo limite del riepilogo automatico. Valutato senza installazione verifica-link: 482 file tracciati, 397 indirizzi noti nei tre registri e 137 indirizzi non classificati in 36 file, nessun breve irrisolto. La scansione non legge cache o appunti privati e non usa la rete; i 137 indirizzi non equivalgono a 137 fonti mancanti. Proposta la nuova adozione al proprietario; risposta pendente, nessuna configurazione attivata nella chiusura.

### Ripresa dello sviluppo e censimento del catalogo, MS-408

MS-408 verifica la chiusura dell'utente a 4c8c772: 120 file salvati e albero pulito prima di riprendere. Censiti i tre rifiuti storici ADR-031 e diciassette rinvii decisi dai fatti; il gate ha ora 44 decisioni, con 16 adozioni, 25 rinvii e tre rifiuti, e 63 voci ancora prive di decisione. In attesa della conferma per censire doc-ingest, book-to-skill, knowledge-wiki e latex già in uso. Il tutor resta configurato senza avviare lezioni durante lo sviluppo; nessuna prova fisica riaperta.

### Tutor matematico e stato del gate, MS-407

MS-407 configura learning-agent su consenso esplicito: dalle basi al livello avanzato con rigore matematico, tutti i formati, tempo e cadenza non noti. Il profilo LEARNER_PROFILE.md usa unita logiche a richiesta e una mappa delle dipendenze; nessun modulo e ancora superato. Tre ruoli, tre skill e comandi di ingresso istanziati; wrapper Codex verificati. Knowledge MCP e Anki assenti. Il gate ha 24 decisioni, di cui 16 adozioni e otto rinvii motivati, e 83 voci ancora prive di decisione. PA-033 resta da riprendere dopo il gate; le prove fisiche rimangono sospese.

### Censimento degli hook e temporanei delle prove, MS-406

Il proprietario autorizza anche learning-agent con la risposta si certo che voglio aggiungerlo: istanziazione del tutor locale in corso. Knowledge MCP e Anki restano fuori da questa autorizzazione. Censita operations-log già prescritta in CLAUDE; otto pacchetti rimandati per trigger assente, duplicazione o compatibilità da risolvere. Ventitre decisioni registrate prima dell'adozione del tutor; gate complessivo ancora aperto.

Il 14 dicembre il proprietario conferma con procediamo il censimento di hooks-starter proposto nel gate. Quattordici file già presenti e identici ai modelli sono registrati come adozione esistente; il catalogo ha ora 14 decisioni e 93 voci senza decisione. La prosecuzione rileva un residuo vuoto della prova tipografica nel repository: creato alle 13:00:29 dal tentativo precedente, risultava illeggibile a Git ed era sfuggito alla pulizia dello scratchpad. Dopo verifica del percorso e del contenuto vuoto, viene spostato nello scratchpad e rimosso con lo strumento prescritto. Non conteneva file da recuperare.

### Valutazione dei nuovi pacchetti, MS-405 in corso

Il 14 dicembre il proprietario sceglie di valutare i nuovi pacchetti. Ripresa coerente a 561b387 e dieci adozioni complete; 97 voci del catalogo non erano ancora passate dal gate. Le decisioni dipendenti dai fatti vengono separate dalle nuove adozioni da confermare. Il proprietario adotta anonymization e micro-passi (ADR-066 e ADR-067). Riconoscitore, regola e norma istanziati; 23 autotest, 12 prove locali e prima scansione reale riusciti. Le eccezioni locali riguardano righe esatte; dati operativi privati e storia distinta in PA-042. Il proprietario adotta anche tutti i 16 comandi-ragionamento: skill canoniche copiate e wrapper Codex verificati. Otto controprove della configurazione reale riuscite. Il gate resta aperto su 94 voci ancora prive di decisione; nessuna tornata conclusa registrata. PA-033 resta il fronte di sviluppo da riprendere dopo il gate; TrueNAS e prove fisiche restano differiti.

### Edizioni di mixing identificate, MS-404

MS-404 identifica le edizioni dei tre libri già autorizzati in PA-033-01. Izhaki: terza edizione, colophon e LoC 2018, ebook online 2017. Senior: esemplare 2011 identificato per ISBN senza dedurre il numero di edizione. Moylan: seconda edizione e copyright 2007. Risposte LoC e Crossref conservate per impronta; lettura tecnica ancora parziale. [Dati e riscontri](../../docs/home-recording/README.md#edizioni-identificate-nel-lotto-pa-033-01). TrueNAS resta da preparare prima del futuro collaudo; nessuna operazione fisica richiesta.

### Letture di mixing riconciliate e TrueNAS differito, MS-403

MS-403 chiarisce che TrueNAS deve ancora essere preparato, prima del futuro collaudo sulla rete di casa. Nessuna operazione fisica richiesta adesso. Il giro sulle fonti di mixing riconcilia cinque letture parziali e un campione di preset, con sei estratti verificati offline. La decisione PA-034 è conclusa con il rilascio ufficiale; la catena dal vivo resta in PA-012 e PA-021. [Copertura e usi](../../docs/home-recording/README.md#prime-letture-del-lotto-pa-033).

### Mixing di schema 2 verificato anche su Ubuntu, MS-402

La chiusura precedente è pubblicata in `3f73fb5`. Su Studio due generazioni con SoundCraft 0.21.0 producono lo stesso ZIP. I cinque confronti con Windows rientrano nelle soglie e le misure isolate sono ricalcolate dai WAV di entrambi gli archivi. Nove prove automatiche e tre controprove CLI riuscite. Clone Studio pulito prima e dopo il banco temporaneo. [Numeri e comandi](../../docs/home-recording/README.md#schema-2-su-entrambe-le-piattaforme).

### Hook dei segreti e chiusura, MS-401

Il tentativo di commit ha rilevato cinque falsi positivi negli esempi del sorgente distribuito di `presidio-segreti.py`. Le cinque impronte sono riscontrate e motivate nel livello privato previsto dal programma. Dieci prove su una copia con lo stesso HEAD e i 73 file proposti verificano rifiuto iniziale, accettazione, ritiro delle singole eccezioni, valore diverso e hook effettivo. Il prossimo tentativo di chiusura usa queste eccezioni. L-016 registra il collaudo del sorgente dello scanner attraverso il proprio hook. [Riscontri](../../docs/OPERATIONS-LOG.md#ms-401---2026-12-11---falsi-positivi-negli-esempi-del-presidio-dei-segreti).

### Trascrizione recuperata e chiusura locale, MS-400

Recuperata dal backup shadow la trascrizione della sessione precedente fino alla consegna del 10 dicembre alle 18:07:14, coincidente con lo screenshot. La copia privata conserva 34.176 righe valide e la stessa impronta del sorgente. La ricevuta del successivo rilascio su Studio è acquisita in MS-397. Il blocco di chiusura proveniva dalla prenotazione dei file allineati da questa stessa sessione. La consegna è presa in carico nella milestone locale con elenco e impronta conservati. L-015 registra il controllo del perimetro da eseguire anche prima di dichiarare la chiusura pronta. [Riscontri](../../docs/OPERATIONS-LOG.md#ms-400---2026-12-11---recupero-della-trascrizione-e-presa-in-carico-dellallineamento).

### Allineamento e ripresa, MS-398 e MS-399

Il progetto ha ricevuto il template a `c0bd16e`. I dieci pacchetti già in uso sono censiti come completi e una seconda passata non propone scritture. Il registro del client prova il lookup fallito del thread. La trascrizione recuperata in MS-400 copre l'ultima consegna. La causa del lookup fallito resta indeterminata. La lezione L-014 descrive il passaggio di consegne. [Ricevuta dell'allineamento](../ultimo-allineamento.md).

### Rilascio Agenda su Studio, MS-396 e MS-397

Il bundle da `0225995` a `7915d59` ha superato 11 prove isolate. La ricevuta dell'operatore conferma applicazione su Studio con fast-forward, impronta prevista del modulo e calendario leggibile. Resta il riscontro del banner al login. Il deposito TrueNAS attende la rete di casa. [Guida e riscontri](../../docs/10-ambiente/lavoro-remoto-e-tracciabilita.md#rilascio-offline-di-agenda-studio).

### Blocco del calendario Studio, MS-395

Due scritture concorrenti sullo stesso stato conservano entrambe le date. Una registrazione identica lascia il file invariato. In caso di blocco occupato, la prova salvata nel rapporto permette di riprendere la sincronizzazione. Verifiche Windows e Linux in 17 casi. [Procedura e riscontri](../../docs/10-ambiente/lavoro-remoto-e-tracciabilita.md#dalla-sessione-claude-o-codex-su-studio).

### Archivio di mixing verificabile, MS-394

Il verificatore ricalcola misure di mix e A/B dai WAV. Lo schema 2 include i file per verificare anche guadagni isolati e ripetizione. Su Windows due ZIP identici, cinque PCM come nel riferimento storico, tre incoerenze respinte dalla CLI. [Guida e ricevuta](../../docs/home-recording/README.md#esercizio-su-fader-ed-eq).

### Ricevuta delle prove Ardour, MS-392 e MS-393

Il render usa la playlist attiva, verifica formato e contenuto del master e registra le impronte. L'opzione `--require-pass` vincola la scrittura all'esito. Riletti il master Ardour di Studio e i cinque riferimenti già disponibili. [Banco e comandi](../../docs/home-recording/README.md#dal-banco-a-cinque-wav-al-master-stereo).

La ricevuta comune contiene 20 analisi WAV a 44,1 e 48 kHz, 22 casi automatici e i valori per lato del master. Rapporto picco su limite pari a 0,275084899, zero campioni oltre soglia. [Formule, tabelle e comando per ripetere le prove](../../docs/home-recording/README.md#numeri-del-collaudo-e-controprove).

### Studio, Full esterno e manutenzione, MS-373 a MS-390

Pannello aggiornato e abilitato al login su Studio. Full del 7 dicembre pubblicato e riletto su J da Windows, cinque punti locali conservati. In QEMU recuperati 35 file e verificato l'avvio silenziato senza sorgente. Agenda Studio installata, timer verificato e rapporto sincronizzato il 9 dicembre. Il deposito definitivo scelto è TrueNAS domestico. Il suo collaudo attende la rete di casa. [Piano e riscontri](../../docs/10-ambiente/lavoro-remoto-e-tracciabilita.md#piano-di-manutenzione).

Dopo la riscrittura Git sono stati ricostruiti il kit v4, i documenti pubblicati e la consegna nominale. Banco DSP ripetuto e tesi locale ricompilata. Il kit v4 è installato e verificato su Studio, con Agenda operativa e notifica accettata da Plasma dopo il riavvio della shell. Il deposito definitivo e la qualifica della catena con interfaccia e Pi restano da collaudare.

La correzione MS-385 aggiorna le scadenze dell'agenda alla riapertura dopo una registrazione. MS-386 verifica il rilascio su Studio al commit `f066389`, le due impronte, il timer e la coerenza tra HTML e terminale. La prima verifica della copia Veeam sul deposito definitivo è l'unico intervento scaduto indicato da Agenda.

MS-387 verifica che i due file riletti e la loro ricevuta corrispondano al Full sorgente. Studio ricontrolla mount, dispositivo e directory prima di scrivere e prima di registrare. Isolata e verificata la pubblicazione in Linux con un deposito di prova. MS-388 verifica il rilascio sul clone Studio a `0225995`. ADR-065 sceglie il deposito SMB su TrueNAS domestico. MS-389 collauda nel banco Linux il blocco locale da rilasciare. Con MS-390 configurazione e prove su TrueNAS sono sospese fino alla rete di casa.

### Master Ardour e rigenerazione, da MS-368 a MS-371

Cinque WAV nelle playlist della sessione A24 producono un master PCM24 a 48 kHz verificato campione per campione. Una nuova sessione produce un WAV con la stessa impronta. Lo scambio dei riferimenti batteria fa fallire la verifica. Otto rigenerazioni valide dopo la correzione del controllo del metronomo Dummy. La ricevuta del banco conserva risultati, controprove e impronte.

### Cinque ingressi DAW e sessione Ardour, da MS-360 a MS-366

Disponibile il confronto delle cinque tracce mono con riferimenti noti a 44,1 e 48 kHz. La prova PCM24 e quella convertita in PCM16 rilevano scarto intercanale nullo. La sessione Ardour a 48 kHz è stata generata e salvata dopo la riapertura su Ubuntu Studio. Il pacchetto in build conserva cinque playlist, master stereo e solo routing interno. Esiti e impronte nella ricevuta DAW, diagnosi e microstep nel registro operativo.

### Confronti sul motore, MS-358 e MS-359

SoundCraft 0.21.0 su Ubuntu Studio produce cinque WAV entro le soglie del confronto con Windows. CamillaDSP 4.1.3 riproduce la risposta complessa analogamente al calcolo sui tre casi SOS a 48 kHz. Le misure e le impronte sono nei due rapporti esistenti del vault.

### Recupero campionato da Veeam, MS-357

La copia su J e il Full locale del 19 novembre coincidono per SHA-256. Da un punto Veeam montato sono stati recuperati 8.224.032 byte in otto file, fra cui il binario CamillaDSP e il launcher FreeCAD. La copia e la rilettura hanno verificato impronte e permessi ordinari.

### Ripartenza del pannello di ascolto, MS-356

Al ritorno del pannello il profilo attivo riconosciuto viene riportato a mute e -60 dB, con nuova preparazione obbligatoria. CamillaDSP reale su FIFO e file ha ripetuto la prova dopo SIGKILL a 44,1 e 48 kHz. Guida, kit, rapporto JSON e capitolo LaTeX sono aggiornati.

### Recupero dei dati della ricerca, MS-355

Il piano seleziona sei gruppi di ricerca privata. La prova con J scollegato recupera 4.979 file e riapre due database. Sono verificati facsimili, mirror indicizzati e ricompilazione della tesi. Il comando verifica le impronte e la leggibilità delle copie SQLite prima della pubblicazione.

### Banco di mixing su file, MS-354

Il banco controlla SoundCraft 0.21.0 e distingue -15 dB RMS del fader sul Kick da -9,06 dB nella banda bassa del Bass isolato con EQ. La base pareggiata in RMS è disponibile insieme a quattro bounce e alla guida A/B. Due esecuzioni complete hanno prodotto lo stesso ZIP.

### Collaudo acustico e recupero delle evidenze, MS-353 e MS-391

Il nuovo comando analizza i due dataset direzionali, il bersaglio in ambiente e gli sweep alla scrivania. Controlla copertura, ripetizioni e scostamenti. Costruisce lo ZIP del profilo e permette di verificare le impronte e rieseguire l'analisi senza gli originali fuori dall'archivio. Procedura, scheda, fascicolo e recap collegano lo stesso flusso.

MS-391 rende obbligatorio il riferimento comune dichiarato fra le due casse e lo espone nel rapporto. Le tre regressioni coprono generazione e lettura dello ZIP. La roadmap verifica la mappa corrente delle fonti.

### Campagna direzionale su file, MS-352

Un manifesto per cabinet e profilo collega i raccordi individuali. Il rapporto registra direzioni mancanti, raccordi respinti e deviazioni dal bersaglio. Verificato il passaggio delle cinque curve dalla CLI di raccordo alla caratterizzazione e la conservazione di uno scostamento fuori asse.

### Raccordo acustico su file, MS-351

Il passaggio dal campo vicino e dalla finestra alla curva unica è ora eseguibile. Guadagno, ritardo e tolleranze sono espliciti. Un ingresso insufficiente o un disaccordo nella zona comune blocca l'export. Le prove coprono il raccordo complesso e la reimportazione FRD, anche con due frequenze distinte quasi coincidenti.

### Raccordo nel basso e verifica di ricostruzione, MS-350

Quattro PDF dell'elenco acquisiti e schedati. Ritrovati su J il facsimile di Struck e Temme, il paper di Olive e il libro di Toole del 2008. Il collaudo indica quando raccordare misura finestrata e campo vicino. La tesi a 18 pagine con 26 citazioni bibliografiche risolte si ricompila dai 14 sorgenti conservati. La verifica di ripristino Ubuntu e le prove del prototipo restano aperte.

### Risposta del diffusore e della stanza, MS-349

La relazione e il collaudo distinguono la misura diretta e il riscontro alla scrivania. Il criterio storico di ±2 dB si verifica con un riferimento comune a cinque orientamenti. Le misure in ambiente hanno bersaglio, profilo, posizioni e ripetibilità propri. Due articoli di Toole verificati e citati. La mappa contiene 317 fonti e 541 usi.

### Relazione, riscontri e lavoro aperto, MS-348

Capitoli 62-64, relazione e protocollo di misura collegano passaggi teorici, ingressi di calcolo e collaudi. La relazione ha 18 pagine e 23 voci citate. La mappa conta 315 fonti e 532 usi. SoundCraft ufficiale 0.21.0 verificato per il bounce offline, con confronto della forma d'onda e ripetizione. Corretto il falso residuo OCR del riepilogo. Rimangono le prove fisiche sospese, il ripristino completo da verificare e l'acquisizione dei PDF pertinenti ancora in elenco.

### Citazioni nel punto d’uso, MS-347

Ogni affermazione sostanziale nelle nuove consegne collega fonte verificata, dati e calcolo oppure misura e ricevuta. Il protocollo richiede di consultare prima lo spoglio privato e verificare il passaggio originale. Applicato alla relazione e al capitolo 64 con riscontro delle pagine Small ed estratti EEASE già elaborati.

### Prova complessa del reflex e letteratura, MS-346

Base 0c15525. Rafforzata la prova B4 con coefficienti esatti di Small e controllo della fase. Il confronto reflex A24 quantifica il ruolo dell’HP35 a pari eccitazione nominale. Passaggi e bibliografia aggiornati nel vault, nel capitolo 64 e nella relazione privata LaTeX.

### Basi EEASE e Small per i diffusori, MS-345

Base 0c15525. Il proprietario esclude i 13 PDF protetti dal lavoro. Le versioni attuali di EEASE II e degli esercizi riusano il testo già convertito. I 52 commenti sono in un registro privato. Quattro parti di Small disponibili offline e due passaggi verificati sulle scansioni. Skill privata e metodo nel vault. Pilota GPU concluso con 56 richieste, 55 risposte JSON da verificare e una interrotta al limite di generazione. Ricevuta nel livello privato e arresto dell’istanza con rimozione della cartella in RAM verificati.

Lotto unico successivo concluso con 3.762 classificazioni e la ripresa del risultato troncato. Esiti e quattro revisioni locali in SQLite privato. Ricevuta di chiusura verificata e PDF anonimizzato aggiornato sul Desktop.

### Lotto OCR storico completo, MS-344

Base 0c15525. Elaborati i 58 PDF residui e tutte le 6.878 pagine. Su 4.292 fonti restano 66 estratti brevi e 13 PDF protetti. Il metodo offline spiega la ripresa per pagina e l’esclusione dei metadati, conservati nello ZIP assieme ai PDF corrispondenti. Report aggiornato e verificato sul Desktop.

### PA-026 e PA-027, estratti storici e letture acustiche, MS-343

Base 0c15525. Stato del censimento storico 4.156 estratti con almeno 50 parole, 123 brevi e 19 mancanti. Il metodo offline e le cinque letture acustiche parziali sono in docs/90-riferimenti/biblioteca-e-vault-fonti.md. La ripresa indica i riferimenti privati per ricostruire il conteggio e aggiornare la copia anonimizzata di appoggio.

### PA-033, lettura offline delle fonti, MS-342

Base 12c0cfa. Primo lotto PA-033 in docs/home-recording/README.md. Il metodo per acquisire, riprendere e leggere i mirror quando J è scollegato è in docs/90-riferimenti/biblioteca-e-vault-fonti.md. Nel BibTeX indicato dall’utente non c’è un delta rispetto alla copia locale. La libreria resta consultabile da E.

### Gain staging e bibliografia, MS-341

Base 48bcee1. Metodo PA-021 in docs/latex/pdf/gain-staging.pdf e calcolo in tools/gain_staging.py. I livelli reali, il carico di linea, il rumore e la taratura per via richiedono i dati e i riscontri di PA-012. Le schede EEASE già elaborate servono al metodo. Registrati i passaggi consultati di SMPTE, Rane e Behringer. L’indice del vault porta ai contatori generati e agli originali, alle sintesi e alla bibliografia locale della tesi.

STACK.md verificata su 48bcee1 per il percorso unificato, il ritiro del repository precedente e la consegna PA-021.

### Registrazione e mixing nel progetto, MS-339

Base 0e4978d. Il lavoro applicativo per home recording vive in docs/home-recording. I requisiti degli ingressi e lo studio del 30 settembre sono conservati con le fonti originali. PA-012 riunisce acquisto e qualifica della catena. Il metodo di gain staging, la letteratura di produzione, la scelta SoundCraft e la proposta Pico sono visibili nella roadmap unica.

L’unificazione è pubblicata nel commit 664e819. MS-340 ha chiuso il ritiro della vecchia cartella e del repository GitHub. Lo storico è recuperabile dall’archivio privato verificato. Il ripristino ha confermato 97 commit e lo stato locale con 12 modifiche.

### Struttura documentale e relazioni, MS-338

Base a39320c. Sotto docs restano sette file d’ingresso e di gestione. Ventisei capitoli sono ora nelle cartelle tematiche e tutta la reportistica pubblicata si apre da docs/latex. Compilati e ispezionati quattro PDF. La tesi e la bibliografia locale si aprono da docs/latex/relazione. Metodo e risultati restano nell’indice delle prove.

La giunzione home-recording del vault apre il repository gemello. Tre documenti aggiornati nel blocco comune, 26 su 26 allineati. I risultati storici e le letture di ricerca conservano la propria provenienza.

### Audit software e avvio autonomo, MS-337

Base ac7f66e. Il kit del pannello include da questa revisione i due modelli systemd per il Pi, con dipendenza dal motore, avvio senza login e configurazione ALSA qualificata richiesta. Restano verificabili i kit PC precedenti. Il generatore confronta lo ZIP corrente e il suo manifesto richiede entrambe le unità sui kit v2. Procedura in config/pi/README.md. systemd-analyze su Ubuntu WSL ha verificato entrambe le unità con eseguibili sostitutivi.

L'installazione e la qualifica del Raspberry Pi e della catena USB reale sono differite. Le prove di ripristino coprono anche la perdita contemporanea di un file e della sua voce nel manifesto. Sono richiesti 31 file nel fascicolo A24 e 29 nel kit di ascolto v2. La guida operativa è in config/controllo-ascolto/README.md, quella del fascicolo in docs/70-realizzazione/70b-fascicolo-a24.md.

### Riordino, fonti e prove della tesi, MS-336

Base 2cf14b6. L’indice in docs/README.md porta alla tesi, alla mappa delle prove e alla ricerca. Aprire _vault per navigare in Obsidian. La ricognizione ha trovato 8.194 record bibliografici completi locali, 7.822 schede nel vault su J e 69 letture web parziali con copertura. Gli altri 164 riferimenti web hanno uno stato da accertare. I 150 intermedi rimossi da build sono recuperabili dallo ZIP con manifesto.

Il progetto gemello mantiene registrazione, produzione e fonti della catena di ingresso. I 26 documenti ambiente rimangono sincronizzati secondo ADR-005. La tesi usa pdfLaTeX e Biber e i tre PDF tematici mantengono il proprio preambolo storico. Le prove acustiche e il ripristino completo richiedono esecuzione fisica.

### Ripristino del pannello da sorgenti e chiusura verificata, MS-335

MS-334 pubblicata in d260cc3. Il commit si era fermato a lungo nel controllo HTML sulla timeline. La scansione delle regole CSS parte ora da ogni confine fra blocchi, e l’analisi dell’intera timeline passa in circa 0,13 secondi sulla postazione. Il test copre anche contrasto e classi in HTML.

Il kit del pannello risolve i font di account, si rigenera da una copia senza build e rifiuta un manifesto incompleto. Il banco file riusa soltanto codice e configurazioni ed è stato ripetuto su Ubuntu a 44,1 e 48 kHz con esito positivo. Il servizio principale è rimasto nello stesso stato. Resta la prova di ripartenza completa dopo guasto. Le verifiche fisiche degli A24 seguono ADR-055.

### Chiusura e parità dei client, MS-334

Il 1 dicembre il commit di allineamento 49b41bf ha aggiornato i due script di chiusura. Il controllo di parità è passato nel tentativo dell’utente. Il perimetro di 46 file è stato verificato sul nuovo HEAD, con i tre percorsi del template già riservati.

### Riordino documenti e timeline, MS-333

Il commit di allineamento b860d48 ha reso obsoleto il perimetro preparato su 850b5cc. I 18 file MS-332 erano ancora locali. Il perimetro nuovo li include insieme alle correzioni documentali verificate. I tre file della consegna separata restano sotto il marcatore esistente.

La relazione complessiva ora vive in docs/latex/relazione. Compilata in 17 pagine con pdfLaTeX e Biber, con la precedente dipendenza dallo stile personale rimossa. I capitoli pubblicati recuperano il preambolo precedente e il recap WordCraft conserva lo stile personale. In harmony-book, il preambolo editoriale risale a e0fca8c. Nessuna scrittura su quel repository.

Timeline aggiornata con le intestazioni datate del registro e controllo in chiusura. Il piano DSP eseguito è in docs/piani. L’ingresso alla documentazione è docs/README.md, con stato, percorso tecnico, timeline e relazioni. Le due cartelle vuote della suite tipografica sono state rimosse.

### Stato Ubuntu e backuppabilità, MS-332

MS-331 chiusa in 850b5cc. Il 30 novembre Ubuntu risponde via SSH: 49 GiB liberi sulla radice e 264 su home, CPU riuscita, PipeWire, FluidSynth e DSP attivi. L’API del pannello di laboratorio legge Inactive, mute attivo e -60 dB. Il pannello resta disabled al login.

Quattro Full locali, stesso SSD, copia esterna del 19 novembre su J: riletta integralmente dal controllo della ricevuta. Il Full precede il pannello del 23 novembre. Il kit del pannello è ricostruibile dal repository. Report e sequenza per il recupero in docs/STATO-PROGETTO.md. Un nuovo Full richiede scelta di conservazione. La ripartenza da disco sostitutivo resta da provare.

### Fascicolo nominale A24, MS-331

MS-330 chiusa in 6482943. Il fascicolo in build/fascicolo-a24.zip contiene 31 file controllati con SHA-256. Comprende FreeCAD e STEP L/R, tavola e DXF, distinta dei pannelli e piastre, mappa delle quattro vie, report e scheda di collaudo. Ricostruzione identica da 64 file sorgente, senza intermedi di build.

La guida Dayton EMM-6 è stata verificata per collegamento, phantom e file di calibrazione individuale. Il file dell’esemplare si acquisisce al collaudo. Aggiornati il recap in stile personale e la roadmap. Restano la prova a secco, il banco PC/Pi e le misure sul prototipo, differiti da ADR-055. L’avvio del pannello al login resta un gesto manuale.

### Assiemi A24 con prese laterali, MS-330

MS-329 chiusa in 8b230e0.

MS-330 riusa il nativo A24 verificato del 25 novembre e integra foro MDF e piastra sul fianco esterno. Due FCStd e due STEP in docs/figure/fianchi-a24-20261130/assieme, con 8 solidi ciascuno. Vista salvata nello stile personale. Il rapporto accanto ai file contiene impronte e risultati.

FreeCAD 1.1.4 ha misurato volumi e sovrapposizioni, riaperto i nativi con gli otto solidi visibili e reimportato gli STEP. Inversione L/R respinta e quote del foro spostate di 5 mm con ricomputazione, poi ripristinate. La riserva della presa lascia 11,7 mm lungo la profondità davanti all'inviluppo dei driver. Il corridoio HF attraversa la finestra del rinforzo.

Per A24 restano la prova a secco di innesto e sgancio, appoggio, ferramenta e tenuta, poi banco PC/Pi e misure per la taratura. ADR-055 governa la riapertura delle verifiche fisiche.

### Fianchi A24 e relazione, MS-329

MS-329, 30 novembre. Il corridoio di circa 11 cm per lato sullo ST-120 orienta il progetto verso le prese sui fianchi esterni A24. Tavola PDF e DXF con 22 profili riletti da CADCraft. La diagonale M3 invertita sul solo fianco destro viene respinta. Il modello richiede 108 mm per lo sgancio. Appoggi, fissaggi, tenuta e manovra con presa e cavo effettivi restano nella prova a secco.

ADR-061 adotta lo stile personale. Tavola e quattro PDF correnti in blu ardesia, Georgia per il corpo dei rapporti e Segoe UI per i titoli sulla postazione. La relazione complessiva locale report/main.pdf compila in 17 pagine con bibliografia. Comprende i sette capitoli completati con stato del rilievo, modello, percorso delle due vie e criteri per la verifica. Le figure tecniche integrate provengono dalle prove già registrate.

Restano prototipo, misure della stanza e qualifica fisica PC/Pi con la distinta già definita. L'attivazione al login del pannello e il versionamento sono manuali. Pendenze, prove e dipendenze si consultano nel recap e nel registro unificato. Il risultato del software e dei modelli riguarda il banco disponibile.

### Stato corrente, MS-328

Data: 2026-11-27

MS-327 pubblicata in 124a454. MS-328 consolida la preparazione documentale dal preventivo alla taratura. Capitolo70, procedura con sei passi e criteri di avanzamento. Capitolo70a, scheda vuota per montaggio, cablaggio, banco, acquisizione e accettazione. Riscontri per esemplare e profili solo dopo riapertura delle verifiche. Il workflow storico rimane sotto, con marcatura esplicita.

Quattro vie confrontate con la distinta r4 e i contatti NL4MPXX. Prima continuità senza alimentazione, poi misura con carichi fittizi fra i poli, ingresso differenziale adeguato a tensione e commutazione. Limiti di banco e operativi distinti. Qualifica C-01, mappa PC/Pi, protezioni e arresto espliciti. La scheda di misura conserva eccitazione, origine comune, riferimenti, banda, fase e filtri presenti. Il dato di fase mancante non è zero. La misura già filtrata non può ricevere lo stesso crossover nella predizione. Nota TI e due pagine REW registrate con copertura. Il caso sintetico allineato rientra, quello a polarità invertita risulta fuori bersaglio a file integri. Riutilizzati i tre controlli su file con rapporto d'impronte, hardware_qualified sempre falso.

Fonti 230/66 curate/164 storiche, 154 file e 414 usi. Catalogo 207 e didattica13. Guida Dayton ancora non letta. Il taglio del contesto nella mappa lasciava uno spazio finale. Accorciata la frase dell'export nel sorgente, mappa rigenerata e diff pulito. Recap aggiornato con WordCraft/PdfCraft, pagine 1/7 viste e le altre cinque identiche per SHA. Quattordici render temporanei rimossi con impronte conservate. Nessun nuovo modulo, test, hardware, accesso a host o a foto. Il rapporto dopo la persistenza si legge in _notes/montaggio-collaudo-20261127/chiudi-finale.txt prima della proposta manuale.

Il proprietario riferisce che il ripiano superiore ST-120 tocca la parete. Al punto di contatto la luce utile è zero. Per il prossimo confronto si assume che il bordo posteriore sia privo di un varco praticabile. Le discese posteriori modellate nel capitolo 69a richiedono almeno 33 mm circa. Con gli A24 ai lati dello schermo, si può studiare la discesa dai bordi laterali esterni e verificare ingombro e accesso alla spina.

ADR-060 fissa la simmetria degli A24 rispetto ai bordi dello ST-120 e lo schermo sulla mezzeria del ripiano. Base nominale a 30° verso l'interno, con la sagoma a 10 mm da ciascun bordo laterale esterno e a circa 13 mm dal bordo anteriore. Mezzeria a 590 mm da ogni lato. Tra gli inviluppi dei cabinet restano circa 589 mm. Con 10 mm per lato di riserva, la larghezza nominale massima dello schermo è circa 569 mm. Quote e limiti nel capitolo 69a.

Il 30 novembre il proprietario ha confermato il corridoio richiesto su entrambi i lati del ripiano ST-120, circa 11 cm e passaggio verso il basso. Il modello richiede circa 108 mm per lo sgancio. Il capitolo 69a quota la piastra sui fianchi esterni e il passaggio interno HF. La misura puntuale e la manovra con presa e spina montate rientrano nella futura prova a secco.

Restano A24, V3 e vincolo PC/Pi. La revisione esecutiva della tavola, gli ordini, il montaggio e la taratura restano differiti secondo ADR-055. Enable pannello al login e PA-042 manuali, gate pacchetti senza risposta, sette lezioni aperte, sicurezza non verificata. Due GRC riservati esclusi, zero subagenti e una sola radice di lavoro.
