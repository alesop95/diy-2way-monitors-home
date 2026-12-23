---
generated-from-commit: 713fd8ff6e990fedb59c226a2fe708c1ec574bd1
generated-from-branch: main
generated-date: 2026-09-04
covers-paths:
  - docs/**
  - tools/**
  - .claude/**
last-verified-commit: 0e6b126c6661b7ebe6eb7e7554dbd38ccd8b1b2d
---

# Lavoro corrente

## Aggiornamento dal template, MS-431

Il progetto è al template 11ebe94, senza conflitti residui. Alla prossima apertura restano da vedere le due voci nuove del gate dei pacchetti. Il fronte attivo è PA-044: revisione della prova di recupero Ubuntu e registrazione della coppia VBK/VBM su dati di prova.

## Preparazione di PC-06 per la rete di casa, 23 dicembre 2026

MS-428 chiusa in 14981ce con albero pulito e remoto coincidente. Ubuntu Studio entra come PC-06 nel piano di home-lab-cybersec-networking. Per ogni attività che dipende dalla rete si rileggono la topologia e le pendenze nel progetto di rete e si concorda il riscontro tramite il registro delle consegne. Nell'ambiente audio restano recupero Ubuntu, registrazione VBK/VBM, copie di cautela e preparazione del rilascio locale. Prima connessione e deposito reale hanno prerequisiti distinti. La sequenza di preparazione è nella guida all'arrivo sulla rete di casa.

Il banco 3D locale affianca questo lavoro. ArtCraft integra la catena già presente su Ubuntu Studio con Blender e FreeCAD. SolidCraft 0.67.1 su Windows ha riletto gli STEP A24 e risposto a una prova MCP su stdio. Prossimo riscontro: assieme nominale e stanza fittizia, trasferimento delle mesh con unità e orientamento controllati, qualifica della singola applicazione ArtCraft su Ubuntu.

Le sezioni sotto sono cronologia.

## Consegna del Full Veeam, MS-428 del 23 dicembre 2026

MS-427 chiusa in 3f0ff95 con remoto e perimetro verificati. Il lotto MS-428 di PA-044 uniforma i nomi delle nuove consegne del Full fra postazione e Ubuntu. I nomi datati restano utilizzabili con la stessa provenienza, e la copia completa ha precedenza su una parziale. Ventidue prove passate su Windows e diciannove del percorso Veeam in Linux isolato. Prossimi sottolotti di PA-044 dedicati alla prova di recupero e alla registrazione della coppia. Il deposito fisico attende TrueNAS pronto e PA-022.

Le sezioni sotto sono cronologia.

## Revisione dei backup della postazione, MS-427 del 22 dicembre 2026

MS-426 chiusa in b2dde8f. MS-427 revisiona backup_ricerca.py e prova i piani della postazione in PA-044. L'opzione --piano confronta ora il piano atteso in verifica e ripristino. Senza l'opzione vale il piano dello ZIP. L'inventario rifiuta una ricevuta selezionata dal piano e riporta gli errori di risoluzione. Ventidue prove, incluse forme equivalenti dei percorsi Windows e nomi dei file ausiliari SQLite. Banco locale sui piani versionati: recuperati otto file fittizi dei privati e dodici della ricerca con due SQLite verificati. Il deposito su supporto distinto resta PA-042.

Le sezioni sotto sono cronologia.

## Revisione del controllo LAN, MS-426 del 22 dicembre 2026

MS-425 chiusa in 7bb7034 con ventuno file e remoto verificato. MS-426 apre PA-044 e revisiona il controllo da console Studio. Il filtro IPv4 faceva omettere il MAC dalla risposta di iproute2 e poteva far sparire un'interfaccia senza IPv4. La CLI conserva i dati di collegamento scegliendo gli IPv4 nel parser. Otto prove verdi. Su iproute2 6.1.0 reale in un container, la versione consegnata usciva 1 e quella corretta 0 sulla stessa interfaccia. La prima LAN reale resta PA-022.

Le sezioni sotto sono cronologia.

## Prima LAN Studio, MS-425 del 22 dicembre 2026

MS-424 chiusa in 484dd2e. MS-425 aggiunge tools/osserva_lan_studio.py come riscontro da console per PA-022. Legge IPv4 con prefisso, MAC e gateway della stessa interfaccia e marca preparazione coerente, dati incompleti o errore di lettura. Sette prove e tre esiti della CLI in Linux isolato. Due mutazioni rilevano la route attribuita all'interfaccia sbagliata e il collegamento inattivo. Il runbook mantiene i comandi manuali e registra il recupero dei privati concluso in MS-419. Sullo Studio reale restano da osservare lease, impronta host e autenticazione dal client domestico.

Le sezioni sotto sono cronologia.

## Recupero delle campagne A24, MS-424 del 22 dicembre 2026

MS-423 chiusa in e1e31b8. MS-424 verifica il percorso sintetico A24 per entrambe le casse, da woofer e condotto separati al raccordo nelle cinque direzioni, al collaudo e al recupero dallo ZIP. I due dataset e le dieci curve dirette rigenerate coincidono con le copie archiviate. Quindici prove A24 verdi. Due controprove mostrano che il ricalcolo finale può riuscire anche con canali duplicati o un ingresso grezzo omesso, difetti intercettati ripetendo le derivazioni a monte. La guida 70c indica gli allegati da conservare. PA-014 attende la catena reale e il prototipo. Preparazione fino alla rete di casa già consegnata.

Le sezioni sotto sono cronologia.

## Bundle vicino autonomo, MS-423 del 22 dicembre 2026

MS-422 chiusa e riscontrata in 0e6b126, ventisei file, albero pulito e remoto coincidente. MS-423 aggiunge --verify e --replay a tools/campo_vicino.py: integrità del bundle e ricalcolo dai soli ingressi archiviati, con identità esplicita del manifesto sorgente. I precedenti bundle senza tale identità restano verificabili; il ricalcolo viene rifiutato senza deduzioni. Il banco CLI funziona con gli originali fittizi assenti e conserva tutti i byte della consegna. Quarantuno prove; le mutazioni ricalcolo omesso e impronta ignorata causano due e un fallimento attesi. Guida 70c e approfondimento 25 documentano compatibilità e confronto esatto legato alle versioni. PA-014 rimane aperta per la catena reale; preparazione LAN già consegnata, tutor e prove fisiche sospesi. La pubblicazione del template resta assegnata alla sessione claude-account3 di my-cv. Le sezioni sotto sono cronologia.

## Somma in campo vicino su file, MS-422

MS-421 chiusa in 5fe07a2 con diciannove file, albero pulito e remoto verificato. Il proprietario affida la pubblicazione del template alla sessione claude-account3 di my-cv e autorizza la prosecuzione locale. MS-422 implementa tools/campo_vicino.py: ricostruzione numerica da sorgenti separate, peso per raggio, fase conservata, schema e riferimenti espliciti, geometria e banda dichiarate, controlli di griglia e coerenza disponibile. Originali e impronte nel bundle; nessuna esportazione per il raccordo se la fase è indefinita. Ventisette prove verdi; due mutazioni isolate causano cinque e due fallimenti attesi. Banco CLI sintetico concatenato al raccordo esistente: dataset disponibile, scarti di 0 dB e 0 gradi sui due campioni comuni. Demo e guida 70c, approfondimento 24. Non sono misure A24. Tutor e verifiche fisiche restano sospesi; pubblicazione del template assegnata all'altra sessione. Le sezioni sotto sono cronologia.

## Pulizia Windows e parità, MS-421

MS-420 chiusa dal proprietario in 3db5797: trentatré file, albero pulito e remoto verificato. MS-421 corregge il pulitore Windows sui file temporanei ReadOnly: diciannove prove, CLI su tre oggetti Git reali e sentinella conservata. Nessuna modifica degli attributi per hard link o target esterni; altri errori propagati. La riga Codex della parità ora esegue anche la pulizia; il guasto iniettato viene rilevato da entrambi i client. L-032 e codice alla fonte canonica, con 55 altri file locali e stage preservati; pubblicazione e distribuzione separate. Controllo aggiunto alla chiusura del progetto. Dettaglio didattico 23 e ricevute in _notes/pulizia-scratchpad-20261221. Preparazione fino alla LAN già consegnata; tutor, TrueNAS e verifiche fisiche mantengono le dipendenze precedenti. Le sezioni sotto sono cronologia.

## PA-027: lotto campo vicino concluso, MS-420

Lotto locale PA-027 concluso sul perimetro di MS-420: tre PDF acquisiti con impronte e metadati, lettura mirata e protocollo A24 precisato. AN 38 p. 2 perde la radice nel testo estratto; immagine, Keele e controprova per portata confermano il peso sqrt(S_i/S_1). La cancellazione sintetica restituisce zero col peso corretto, 0,5 senza radice e 2 senza fase. Il nuovo facsimile Keele ha byte diversi dall'esemplare J e mantiene la propria ricevuta; coperture parziali esplicite. AN 39 dichiara ultimo aggiornamento 2022-12-19, verificato a p. 7. L-031 trasferita al template con ricevuta; altri lavori, stage e HEAD preservati. Dossier research-vault/nearfield-raccordo, scheda acquisizione A24 e approfondimento 22. PA-027 resta aperta per altre letture e vault su J, ora assente. Tutor e prove fisiche sospesi. Le sezioni sotto sono cronologia.

## Backup privati e recupero locale, MS-419

MS-419 estende il motore esistente al piano privato: sette configurazioni nominate e quattro archivi con ricevute, quindici file e 104.084.881 byte. ZIP di 104.000.832 byte, recupero indipendente dagli originali verificato; quattordici prove e quattro fallimenti attesi su tre mutazioni isolate. Procedura in docs/10-ambiente/backup-privati-e-recupero.md. Il deposito su supporto distinto e l’audit storico restano PA-042. Nessun tutor, collaudo fisico, rilascio o trasferimento esterno. Le sezioni sotto sono cronologia.

## Pacchetti pertinenti e token economy, MS-418

Il proprietario delega la selezione e chiede compatibilità e idempotenza anche per Codex. La misura resta nella catena di macchina già disponibile; RTK è il primo candidato a un pilota, senza hook attivati. I due frontend sono corretti e quindici prove isolate passano. Il registro distingue errori da zero e plugin attivo, disabilitato, assente o non verificabile. L-028, codice e prove sono alla fonte canonica, con pubblicazione manuale separata e lavori concorrenti preservati. La parità del sistema non certifica ogni plugin esterno o un hook non osservato in esercizio.

Il prossimo sviluppo consigliato è completare conservazione e recupero dei dati privati esclusi dal backup attuale, con prova locale. La base fino alla prima LAN resta consegnata; TrueNAS nel proprio progetto, tutor e prove fisiche sospesi. Le sezioni sotto sono cronologia.

## Chiusura interrotta e riparata, MS-417

Il proprietario ha salvato la trascrizione finale e pubblicato i 56 file di allineamento in ae0197a. La chiusura dei venti file propri si è fermata prima del commit: due Markdown privati generati dopo il preflight richiedevano una normalizzazione. Produttore e artefatti sono corretti e la regressione è passata dal rosso al verde. La nuova qualifica segue tutte le scritture; la nuova copia deve comprendere il guasto e questa riparazione. L’archivio precedente resta conservato. L-027 è estesa alla fonte canonica; nessun nuovo sviluppo o collaudo fisico. Le sezioni sotto sono cronologia.

## Chiusura e ripresa integrale preparate, MS-416

Il 17 dicembre è riscontrata la chiusura precedente in 4f99da9: 51 file, albero pulito e origin in pari al controllo iniziale. Il proprietario richiede adesso la chiusura con pulizia degli store e conservazione integrale. La procedura è in docs/10-ambiente/chiusura-e-ripresa-sessione.md; comando privato, prove e ricevute in _notes/chiusura-sessione-20261217. La copia preliminare conserva 54.495.001 byte e 8.873 record; quella finale deve essere eseguita dopo il messaggio conclusivo e prima di uscire dal launcher. Undici prove passano, compreso il rifiuto della copia prematura sul log reale. La memoria operativa resta distinta dall’archivio della conversazione.

Modelli allineati al commit pubblicato db8c4ce del template, con firme conservative dei conflitti. Le nuove consegne persistenti e il controllo Craft entrano nella parità. L-023-L-027 e la correzione della sola importazione sys inutilizzata sono alla fonte canonica; la loro pubblicazione è manuale e separata dai lavori concorrenti. Prima chiusura canonica dell’allineamento limitata a questo progetto, poi chiudi ordinario, poi nuovo launcher e /riprendi oppure $riprendi. Non aggirare il marcatore di allineamento e non pulire a forza lo store attivo.

Lo sviluppo fino alla rete di casa resta consegnato, con 27 voci residue generali. Nessun tutor o collaudo fisico da avviare. TrueNAS va preparato nel proprio progetto prima della qualifica della copia esterna, senza bloccare la prima connessione LAN. PA-042 conserva backup privati e decisione sulla storia. Il controllo delle prove di vulnerabilità restituisce rapporto assente: nessuna qualifica di sicurezza dedotta. Le sezioni sotto sono cronologia.

## Consegna fino alla rete di casa, MS-413/415

Il lavoro locale autorizzato è preparato: registri riconciliati, gate in pari sulle 107 voci del catalogo consegnato, lotto PA-033-01 concluso per il banco su file e procedura operativa della prima connessione domestica scritta. Il tutor è sospeso. I tre censimenti di pratiche già adottate o confermate portano il registro a 24 adozioni, 80 rinvii e tre rifiuti. L’audit delle istanze passa; il vault ha zero problemi alla verifica locale. La lezione L-025 distingue norme documentate e istanze materiali, con controprove e rapporto effettivo.

La sequenza da eseguire è in [arrivo sulla rete di casa](../../docs/10-ambiente/arrivo-sulla-rete-di-casa.md): chiusura locale, trasferimento, console e DHCP, SSH dal client effettivo, Agenda e pannello. TrueNAS va preparato nel proprio progetto prima della qualifica della copia esterna, senza bloccare il primo collegamento LAN. Interfaccia, Pi, clock e catena acustica restano sospesi. La conservazione privata e la decisione sulla storia sono ancora PA-042; i nuovi lotti di fonti sono differiti. Nessun commit, push o deploy eseguito dall’agente.

L-023, L-024, L-025 e L-026 sono trasferite alla fonte canonica con ricevute; commit del template e distribuzione agli altri progetti restano manuali. Timeline e livello tecnico-didattico conservano le decisioni e le prove, compreso ciò che è uscito dall’agenda attiva. Le sezioni sotto sono cronologia, non una nuova lista da eseguire.


## Sviluppo fino alla rete di casa, MS-413

ADR-070 recepisce l’ordine del proprietario del 16 dicembre: prima registri e controlli, poi gate pertinente, poi fonti ed esercizi di mixing autorizzati. Il tutor è sospeso e non è un prerequisito della consegna. L’obiettivo è un percorso operativo con prerequisiti, passi ed esiti attesi dalla postazione attuale alla prima connessione di Studio sulla rete di casa. La preparazione di TrueNAS resta nel suo progetto; nessuna verifica fisica è riaperta.

Le chiusure sono riscontrate: progetto 776bbb8, ventidue lezioni nel template da 294e844 e correzione del template adce611. MS-412 registra date, perimetri e prove. MS-413 riconcilia agenda e archivio; il piano vive in docs/superpowers/plans/2026-12-16-consegna-prima-della-rete-di-casa.md. Le sezioni precedenti sotto conservano la storia e non riaprono attività concluse.

## Controllo dei collegamenti e lezioni alla fonte, MS-410/411

MS-410 adotta e collauda verifica-link su conferma esplicita: sette controprove e 37 prove del pacchetto passano; tre casi tornano rossi sulla configurazione alterata, senza cambiare gli originali. La CLI classifica tutti gli indirizzi dei 545 file tracciati misurati, conservando i quattordici riferimenti storici da riconciliare. MS-411 porta tutte le 22 lezioni alla fonte canonica e ne registra le ricevute, con tre righe di parità per i due client. Fonte e copie locali coincidono sui file trasferiti; pubblicazione e distribuzione ancora manuali. Il gate resta aperto con 49 decisioni, di cui 21 adozioni, 25 rinvii e tre rifiuti, e 58 voci senza decisione. Nessuna lezione del tutor avviata e nessuna prova fisica riaperta.

Verifiche conclusive del 15 dicembre 2026: Controlli verdi su entrambi i repository, 36 file nel progetto e 17 nel template. Le verifiche complete non cambiano i contenuti del perimetro e gli indici reali restano vuoti. Le tre firme delle schede, l'inventario dello Stack e l'istanza tipografica interna del template sono stati riconciliati dopo i riscontri intermedi conservati. La matrice del template passa su 18 funzionalità e 82 strumenti; il controllo delle lezioni del progetto riporta zero aperte e 22 recepite. Restano manuali commit, push e distribuzione agli altri progetti. Il gate resta aperto sulle 58 voci non ancora decise; nessuna tornata conclusa registrata.

## Quattro pacchetti in uso censiti, MS-409

MS-409 registra la conferma esplicita del proprietario per doc-ingest, book-to-skill, knowledge-wiki e latex già in uso. Tredici file di istanza censiti, verificati e conservati senza modifiche. Il gate ha 48 decisioni: 20 adozioni, 25 rinvii e tre rifiuti; restano 59 voci senza decisione. Nessuna nuova installazione, compilazione, connessione o lezione del tutor.

Il controllo strutturale conferma le quattro istanze: book-to-skill 1/1 file, doc-ingest 2/2, knowledge-wiki 3/3 e latex 7/7. L'audit generale restituisce 1 soltanto perché micro-passi è una convenzione normativa senza file richiesti, classificata non-verificabile: non è una nuova istanza mancante e non viene trasformata in una prova di comportamento. Resta aperto questo limite del riepilogo automatico. Valutato senza installazione verifica-link: 482 file tracciati, 397 indirizzi noti nei tre registri e 137 indirizzi non classificati in 36 file, nessun breve irrisolto. La scansione non legge cache o appunti privati e non usa la rete; i 137 indirizzi non equivalgono a 137 fonti mancanti. Proposta la nuova adozione al proprietario; risposta pendente, nessuna configurazione attivata nella chiusura.

## Ripresa dello sviluppo e censimento del catalogo, MS-408

MS-408 verifica la chiusura dell'utente a 4c8c772: 120 file salvati e albero pulito prima di riprendere. Censiti i tre rifiuti storici ADR-031 e diciassette rinvii decisi dai fatti; il gate ha ora 44 decisioni, con 16 adozioni, 25 rinvii e tre rifiuti, e 63 voci ancora prive di decisione. In attesa della conferma per censire doc-ingest, book-to-skill, knowledge-wiki e latex già in uso. Il tutor resta configurato senza avviare lezioni durante lo sviluppo; nessuna prova fisica riaperta.

## Tutor matematico e stato del gate, MS-407

MS-407 configura learning-agent su consenso esplicito: dalle basi al livello avanzato con rigore matematico, tutti i formati, tempo e cadenza non noti. Il profilo LEARNER_PROFILE.md usa unita logiche a richiesta e una mappa delle dipendenze; nessun modulo e ancora superato. Tre ruoli, tre skill e comandi di ingresso istanziati; wrapper Codex verificati. Knowledge MCP e Anki assenti. Il gate ha 24 decisioni, di cui 16 adozioni e otto rinvii motivati, e 83 voci ancora prive di decisione. PA-033 resta da riprendere dopo il gate; le prove fisiche rimangono sospese.

## Censimento degli hook e temporanei delle prove, MS-406

Il proprietario autorizza anche learning-agent con la risposta si certo che voglio aggiungerlo: istanziazione del tutor locale in corso. Knowledge MCP e Anki restano fuori da questa autorizzazione. Censita operations-log già prescritta in CLAUDE; otto pacchetti rimandati per trigger assente, duplicazione o compatibilità da risolvere. Ventitre decisioni registrate prima dell'adozione del tutor; gate complessivo ancora aperto.

Il 14 dicembre il proprietario conferma con procediamo il censimento di hooks-starter proposto nel gate. Quattordici file già presenti e identici ai modelli sono registrati come adozione esistente; il catalogo ha ora 14 decisioni e 93 voci senza decisione. La prosecuzione rileva un residuo vuoto della prova tipografica nel repository: creato alle 13:00:29 dal tentativo precedente, risultava illeggibile a Git ed era sfuggito alla pulizia dello scratchpad. Dopo verifica del percorso e del contenuto vuoto, viene spostato nello scratchpad e rimosso con lo strumento prescritto. Non conteneva file da recuperare.

## Gate dei pacchetti, MS-405 in corso

Il 14 dicembre il proprietario sceglie di valutare i nuovi pacchetti. Ripresa coerente a 561b387 e dieci adozioni complete; 97 voci del catalogo non erano ancora passate dal gate. Le decisioni dipendenti dai fatti vengono separate dalle nuove adozioni da confermare. Il proprietario adotta anonymization e micro-passi (ADR-066 e ADR-067). Riconoscitore, regola e norma istanziati; 23 autotest, 12 prove locali e prima scansione reale riusciti. Le eccezioni locali riguardano righe esatte; dati operativi privati e storia distinta in PA-042. Il proprietario adotta anche tutti i 16 comandi-ragionamento: skill canoniche copiate e wrapper Codex verificati. Otto controprove della configurazione reale riuscite. Il gate resta aperto su 94 voci ancora prive di decisione; nessuna tornata conclusa registrata. PA-033 resta il fronte di sviluppo da riprendere dopo il gate; TrueNAS e prove fisiche restano differiti.

## Edizioni dei libri di mixing, MS-404

MS-404 identifica le edizioni dei tre libri già autorizzati in PA-033-01. Izhaki: terza edizione, colophon e LoC 2018, ebook online 2017. Senior: esemplare 2011 identificato per ISBN senza dedurre il numero di edizione. Moylan: seconda edizione e copyright 2007. Risposte LoC e Crossref conservate per impronta; lettura tecnica ancora parziale. [Dati e riscontri](../../docs/home-recording/README.md#edizioni-identificate-nel-lotto-pa-033-01). TrueNAS resta da preparare prima del futuro collaudo; nessuna operazione fisica richiesta.

## Fonti di mixing e dipendenze corrette, MS-403

MS-403 chiarisce che TrueNAS deve ancora essere preparato, prima del futuro collaudo sulla rete di casa. Nessuna operazione fisica richiesta adesso. Il giro sulle fonti di mixing riconcilia cinque letture parziali e un campione di preset, con sei estratti verificati offline. La decisione PA-034 è conclusa con il rilascio ufficiale; la catena dal vivo resta in PA-012 e PA-021. [Copertura e usi](../../docs/home-recording/README.md#prime-letture-del-lotto-pa-033).

## Schema 2 su Ubuntu e Windows, MS-402

SoundCraft 0.21.0 ha rigenerato due ZIP identici su Ubuntu Studio con Python 3.14.4 e NumPy 2.3.5. Le misure isolate sono ricalcolate dai WAV di entrambi gli archivi. Rapporto massimo picco su limite `0.1537799835205078`, RMS su limite `0.20434690710202902`. Nove prove automatiche e tre controprove CLI passano su Linux. Windows rilegge lo ZIP Linux e conferma il confronto. Il banco temporaneo è rimosso, clone Studio pulito a `7915d59` prima e dopo. Il capitolo home recording e la ricevuta `ms402` riportano le misure complete. La chiusura MS-396 a MS-401 è pubblicata in `3f73fb5`.

## Hook del commit verificato, MS-401

I cinque riscontri del tentativo di commit appartengono agli esempi del sorgente del template. `_notes/sicurezza/segreti-eccezioni.txt` conserva le impronte motivate. La prova in un repository temporaneo riproduce il rifiuto senza eccezioni, l'accettazione con le cinque impronte e il rifiuto di un valore diverso. L'hook dei segreti passa con il contenuto proposto. La ricevuta privata conserva impronte dei file ed esiti. La chiusura resta manuale.

## Chiusura dopo il recupero, MS-400

La trascrizione precedente è recuperata fino alla risposta mostrata nello screenshot. Il rilascio Agenda è acquisito in MS-397. Il blocco di `chiudi` derivava dal marcatore scritto dalla passata locale di questa stessa sessione. Conservati elenco e impronta della consegna, l'allineamento confluisce nella milestone locale. Verificare anche `verifica-milestone.py` prima di proporre la chiusura. Le verifiche TrueNAS e il banner seguono i riscontri già previsti.

## Agenda Studio in esercizio, MS-396 e MS-397

MS-396 prepara il bundle e lo verifica in 11 casi isolati. L'operatore applica il bundle su Studio e trasmette la ricevuta. MS-397 registra il fast-forward da `0225995` a `7915d59`, il modulo con l'impronta prevista, il timer attivo durante il preflight e il calendario leggibile dopo l'applicazione. Restano il riscontro del banner al login e il collaudo TrueNAS alla rete di casa. [Verifica in esercizio](../../docs/10-ambiente/lavoro-remoto-e-tracciabilita.md#rilascio-offline-di-agenda-studio).

## Calendario Studio condiviso, MS-395

Gli aggiornamenti di `scadenze.json` usano un blocco nella cartella di stato locale condivisa. La conciliazione conserva la data più recente e la ripetizione lascia i byte intatti. In caso di blocco occupato il rapporto conserva la prova e il nuovo tentativo ripristina la data. Passati 17 test su Windows e Linux. Rilascio su Studio documentato in MS-397. TrueNAS attende la rete di casa.

## Banco di mixing verificabile, MS-394

`esercizio_mixing.py` ricalcola le misure dai WAV archiviati. Lo schema 2 conserva quattro bounce isolati e la ripetizione del mix oltre ai cinque file d'ascolto. Due generazioni SoundCraft 0.21.0 su Windows hanno prodotto lo stesso ZIP. Cinque PCM pubblici identici al riferimento Windows storico. Tre controprove con impronte coerenti vengono respinte. La ricevuta MS-394 conserva misure esatte e rapporti. Le prove hardware restano sospese.

## Misure e controprove DAW, MS-393

Il report identifica marcatori candidati, criteri per traccia e numeri per i due lati del master. Nella ricevuta DAW, la sezione `ms393` conserva la rilettura di 20 WAV, l'esito della sessione, il residuo del master già esportato e 22 casi automatici. Al picco il master usa il 27,5084899% della soglia senza campioni fuori limite. Due passi al frame 100 destro raggiungono il limite e passano. Tre passi lo superano. Guida, registro, timeline, mappa delle prove e roadmap aggiornati.

## Collaudo Ardour prima della consegna, MS-392

Il render seleziona le playlist attive per ID e rifiuta ambiguità negli ID. Il comando `--require-pass` scrive il master soltanto dopo il confronto numerico e riporta le impronte dei cinque WAV, della sessione e del master. L'esportatore che dichiara successo con un file illeggibile restituisce errore. Riletto il master prodotto su Studio con residuo di picco 6,56 × 10⁻⁸ del fondo scala. Guida, roadmap e dossier aggiornati. Registrazione e prestazioni della catena fisica seguono PA-012 e PA-021.

## Pannello, Full esterno e manutenzione, MS-373 a MS-390

Il pannello aggiornato su Studio risponde in laboratorio a -60 dB con mute attivo. Unità attiva e presente nel target di login. Veeam ha cinque Full. Il più recente, del 7 dicembre, è su J con entrambe le SHA-256 verificate e il precedente conservato. Le modalità di recupero e manutenzione sono nel blocco ambiente.

Dalla copia di J, la prova in QEMU offline ha recuperato 35 file. Un disco ricostruito si è avviato senza sorgente ed esposto il pannello in attesa silenziata, con CamillaDSP e PipeWire attivi. Prova circoscritta al campione ripristinato su base Ubuntu.

MS-378 sposta l'agenda e la copia Veeam su Studio per il futuro cambio rete. Alla prima sessione utente vengono ricalcolate le scadenze usando l'ultimo riscontro, poi ogni giorno di attività.

MS-379 verifica il recupero delle scadenze dopo spegnimento o sospensione e aggiunge Agenda Studio al menu. MS-380 usa il comando locale per Claude e Codex. MS-381 verifica il timer e corregge la revisione APT. Rapporto sincronizzato su Studio il 9 dicembre, con zero avvisi. MS-382 lascia la copia del 7 dicembre verificata sulla postazione Windows e rinvia il collaudo della consegna periodica al deposito definitivo. Notifica al login grafico da verificare.

MS-383 ripristina le consegne invalidate dalla riscrittura Git e installa il kit v4 su Studio. Verificati i 29 file, il pannello in mute a -60 dB e il timer dopo il rilascio. Su Studio CamillaDSP passa a 44,1 e 48 kHz e il banco del basso conferma i dodici casi. L'inventario ALSA mostra le uscite integrate del PC. I PDF tematici usano il preambolo LaTeX tecnico. La tesi privata è stata ricompilata e resta nel percorso locale.

MS-384 ripristina la risposta del servizio notifiche di Plasma. Il controllo ordinario delle 15:56 CET ha notificato la scadenza della copia esterna. KWin e servizi audio hanno conservato i loro processi. La comparsa del banner al prossimo login si verifica dalla postazione.

MS-385 corregge la scadenza rimasta vecchia nelle viste subito dopo una registrazione. Il 10 dicembre il proprietario applica MS-386 su Studio. Clone, bundle e file installati verificati. La pagina e il terminale segnalano solo la prima verifica della copia Veeam sul deposito definitivo. Pannello in attesa silenziata e timer attivo. Il riscontro visivo del banner resta da fare dalla postazione.

MS-387 confronta le impronte della ricevuta esterna con il Full sorgente e ricontrolla l'identità del mount prima della pubblicazione e prima della registrazione in Agenda. Verifiche su Windows e su un mount Linux di banco. MS-388 rilascia e verifica i due strumenti nel clone Studio al commit `0225995`. ADR-065 sceglie TrueNAS domestico. MS-389 prova il blocco locale, da rilasciare. MS-390 sospende la predisposizione e il collaudo del NAS fino alla rete di casa.

## Master Ardour e rigenerazione, da MS-368 a MS-371

Il generatore costruisce una copia di banco con le cinque playlist alimentate dai WAV e l'esportatore Ardour la rende in 48.000 frame stereo PCM24. Verificati i lati della batteria, -3 dB per ciascun lato delle piste centrali e l'errore di picco 6,56 × 10⁻⁸. Il master rigenerato ha la stessa impronta. La prova respinge il master prodotto con i due riferimenti batteria scambiati. Riconosciute le connessioni temporanee del metronomo Dummy che rendevano intermittente la rigenerazione. Locazioni, ricevuta e comandi nella guida home recording.

## Sessione Ardour e banco WAV, da MS-360 a MS-366

L'arresto emerso in MS-360 è stato riprodotto nella costruzione della traccia. Con le firme Lua complete e la ricerca per nome, Ardour 9.0 genera e riapre la sessione A24 con cinque piste mono a 48 kHz. Il file consegnato omette destinazioni esterne e configurazione del backend. Il salvataggio del secondo processo conferma il grafo e registra soltanto le due uscite virtuali del master. Restano nel rapporto anche le prove PCM24 e PCM16 del banco a 44,1 e 48 kHz.

## SoundCraft su Ubuntu e confronto crossover, MS-358 e MS-359

Cinque WAV di SoundCraft 0.21.0 su Ubuntu Studio rispettano le soglie del confronto con Windows. Il test produce il rapporto PCM per canale. Sul crossover, CamillaDSP 4.1.3 riproduce le configurazioni allineata, invertita e con ritardo intero. I rapporti nel vault collegano ingressi, binari e metriche. I profili generati sono di laboratorio su file.

## Recupero campionato da Veeam, MS-357

Il Full del 19 novembre e il suo descrittore su J coincidono per SHA-256 con la ricevuta e con il deposito Ubuntu. Montato il punto locale corrispondente e recuperati otto file in una cartella separata. Il campione comprende CamillaDSP e integra la verifica dei file di configurazione. Il catalogo Veeam è invariato. Montaggio e cartella temporanea chiusi.

## Ripartenza del pannello di ascolto, MS-356

Su Ubuntu un processo CamillaDSP 4.1.3 è rimasto a -24 dB dopo SIGKILL del pannello. Il nuovo pannello ha confermato mute e -60 dB nella prima risposta HTTP. Il banco su file ha ripetuto il risultato a 44,1 e 48 kHz e ha respinto l'ascolto senza nuova preparazione. Il kit aggiornato è in build. Il rapporto del banco è nel vault e il controllo del servizio principale ha dato lo stesso esito prima e dopo.

## Recupero dei dati della ricerca, MS-355

Provata la copia di 4.979 file con J scollegato. Sono stati riaperti 23 facsimili, tutti i mirror indicizzati come attivi e due database SQLite. La tesi si ricompila in 18 pagine con testo uguale. Il comando usa un piano esplicito, controlla il perimetro e recupera in una cartella nuova. La prova è locale e la ricevuta privata conserva conteggi, tempo e impronte.

## Banco di mixing su file, MS-354

SoundCraft 0.21.0 produce i quattro mix e la base pareggiata in RMS. Le misure su Kick e Bass isolati attribuiscono separatamente i cambi di fader ed EQ. Due esecuzioni complete producono lo stesso ZIP. Il progetto conserva la ricevuta e la guida all'ascolto.

## Collaudo acustico e recupero delle evidenze, MS-353 e MS-391

Un manifesto per profilo raccoglie i dataset diretti di entrambi gli A24 e gli sweep alla scrivania. Il rapporto distingue scostamenti dal bersaglio, ripetizioni nello stesso punto e variazione fra posizioni. Il file ZIP conserva input, rapporti, profilo e allegati. Le prove sintetiche verificano il passaggio dal raccordo al collaudo e ripetono il calcolo dal solo archivio quando gli originali sono stati spostati.

MS-391 verifica che i due rapporti diretti A24 usino lo stesso riferimento numerico e la stessa unità. Il valore comune compare nel rapporto. Tre regressioni verificano lo scarto di 6 dB nascosto da due riferimenti, le unità incompatibili e la verifica degli archivi precedenti. La roadmap legge il conteggio attuale delle fonti dal controllo della mappa.

## Campagna direzionale su file, MS-352

Il comando di raccordo raccoglie una campagna per esemplare e profilo, con riferimento comune e riscontro per direzione. La caratterizzazione importa le cinque curve sintetiche mantenendo lo scarto fuori asse. Un raccordo respinto o una direzione assente bloccano il dataset complessivo e rimangono nel rapporto.

## Raccordo acustico su file, MS-351

`tools/raccordo_acustico.py` compone campo vicino e misura finestrata con modulo e fase, su griglie diverse e riferimenti dichiarati. Verifica banda e accordo prima della fusione complessa. Il dataset ammesso entra in `caratterizzazione.py`. Le prove da terminale controllano recupero del caso noto, difetti numerici e integrità del pacchetto.

## Raccordo nel basso e verifica di ricostruzione, MS-350

Il fascicolo A24 indica i dati da conservare per estendere la misura finestrata: banda comune, frequenza di raccordo, livello, ritardo e curve originali. La bibliografia riscontra il metodo su Struck e Temme. La prova d'archivio ha riletto e ricompilato i 14 sorgenti locali della tesi in una cartella vuota con testo identico. Il ripristino di Ubuntu resta una verifica distinta.

## Bersaglio e protocollo di misura, MS-349

Verificati due articoli di Toole, del 2006 e del 2015. La relazione, il recap e la scheda A24 specificano il bersaglio del diffusore montato, i cinque orientamenti minimi e la verifica alla scrivania per canale. La banda scoperta da una misura finestrata va dichiarata fino a una prova di estensione al basso.

## Relazione, fonti e verifica del lavoro aperto, MS-348

Consolidati i capitoli 62 e 63 collegando fonti e ricevute nel punto d'uso. Acquisito il paper Müller e Massarani, letto alle pp. 444 e 452. La tesi a 18 pagine risolve 23 voci e il protocollo di misura collega sweep, finestra e confronto fra posizioni al riferimento originale.

Il primo esercizio offline SoundCraft usa il rilascio ufficiale 0.21.0. Il PCM cambia rispetto alla base nella finestra con le tracce attive. I due bounce a pari impostazioni coincidono anche per SHA-256. Corretto il controllo delle pendenze che segnalava ancora OCR sulla base del solo confronto con gli inventari storici. Restano le prove sugli esemplari, il recupero completo su una seconda installazione e i perimetri privati da conservare a parte.

## Citazioni nel punto d’uso, MS-347

Su richiesta del proprietario, ogni affermazione sostanziale nei documenti tecnici ha un riferimento vicino al passaggio. Per la letteratura si parte dallo spoglio GPU, poi si controlla l’originale e si cita il localizzatore. Per i risultati propri si citano dati e calcolo, oppure misura e ricevuta. La regola è nel protocollo bibliografico e nella guida LaTeX. Prima applicazione alla relazione complessiva e al capitolo 64.

## Verifica su Small e relazione acustica, MS-346

Verificati facsimili di Small a pp. 439, 553 e 636 e integrati nella relazione con il circuito EEASE. La prova B4 confronta 161 risposte complesse e respinge il decimale difforme stampato per il coefficiente quadratico e una fase coniugata. Lo scenario reflex A24 a 40 Hz, porta 30 mm e 90 dB nominali passa da 8,37 mm di corsa di picco senza protezione a 2,47 mm con HP35. La prova riguarda il modello. La validazione si esegue con i parametri del driver e i riscontri sul prototipo.

## Spoglio delle fonti e collegamento con harmony-book

Il registro privato per SHA-256 si ricava dagli inventari di entrambi i progetti con `tools/confronta_fonti_j.py`. I documenti di home recording legano cinque letture effettive alle rispettive impronte. Le corrispondenze con l’originale e con l’esemplare letto hanno evidenza distinta. Il riparto e il benchmark sono nella ripresa privata. Per l’invio di testi alla GPU occorre la verifica attuale dell’istanza isolata descritta nel metodo di harmony-book.

MS-343 aggiunge cinque letture acustiche parziali registrate nel metodo offline. I due ultimi lotti hanno recuperato altri 45 estratti. Il residuo OCR da elaborare è di 58 PDF e 6.878 pagine. Le ricevute restano nel progetto con i derivati e il registro comune.

MS-344 completa quel residuo. L’indice locale copre 4.279 estratti e il registro storico conta 4.292 fonti. L’inventario mantiene l’esclusione degli otto metadati rimossi. I PDF corrispondenti restano nell’archivio originale.

MS-345 esclude dal lavoro i 13 PDF protetti su richiesta del proprietario. La priorità passa agli appunti EEASE della magistrale e a Small. Il metodo offline collega la skill privata e il riscontro matematico. Il primo lotto GPU ha prodotto 55 risposte JSON da verificare sulle fonti e una risposta interrotta al limite di generazione.

Il proprietario ha autorizzato nel terminale SSH il blocco della sospensione limitato al worker. La sonda ha verificato swap e core dump a zero e confinamento delle scritture in RAM. Elaborate le 56 richieste in 296,5 s osservati, con picchi di 72 °C sulla GPU e 74 °C sulla CPU e zero pause. Arresto verificato con chiusura del listener e del tunnel, rimozione della cartella in RAM e rilascio del blocco. Le ricevute restano nel livello privato del progetto.

Il lotto lungo ha completato 3.762 prime classificazioni e la ripresa del pilota in una sola sessione, senza code pendenti. Finestra 6.208,6 s, 1.208 campioni, picchi GPU 71 °C e CPU 77 °C, nessuna pausa termica. Arresto e rimozione della RAM temporanea verificati. Quattro schede sono state rilette dai mirror e confluiscono nella tabella privata `revisioni_locali`. Aggiornato il PDF anonimizzato sul Desktop. L’adozione delle evidenze nella tesi prosegue dalle fonti originali.

## Primo lotto PA-033 utilizzabile offline, MS-342

Base 12c0cfa. Cinque documenti e un campione di preset schedati con usi in docs/home-recording/README.md. Estratti e impronte nel manifesto locale sotto la cache PA-033. Il controllo offline legge soltanto file del progetto. Ogni esito di acquisizione viene salvato in modo atomico, con deduplicazione del testo per impronta. Il campione XPS ha firma XML di preset e la sua estensione da sola non identifica un documento. La copia locale della libreria JabRef coincide con J. Le parti I e II di Small restano priorità di acquisizione.

## Gain staging e stato delle fonti, MS-341

Base 48bcee1. Il report PA-021 usa pdfLaTeX e Latin Modern. Livelli, carico, margine, rumore e picco del bus provengono da tools/gain_staging.py. Le specifiche nominali UMC1820 e gli esempi hanno colonne distinte. La taratura degli ingressi, il rumore effettivo e la prova del routing si completano con i dati di PA-012.

Il riepilogo delle fonti deriva dalla mappa generata. Letta la parte pertinente di SMPTE ST 2095-1:2023, RaneNote 135 e della guida UMC1820 v8. Il vault collega il materiale dei lotti e gli usi nei capitoli. L’inventario bibliografico del 5 ottobre resta datato. Il registro conserva lotti e OCR con evidenze separate. L’associazione dei lotti alla GPU non ha un dato nel materiale verificato.

## Registrazione, mixing e monitor nello stesso progetto, MS-339

Base 0e4978d. Importato per intero lo studio della catena di ingresso, comprese le fonti e lo stato delle letture. Ambiente, ingresso, ascolto e misura condividono la stessa documentazione operativa. In Obsidian si parte da docs/home-recording/README.md. Il comando ordinario di verifica dell’ambiente lavora dalla radice di questo repository.

Roadmap aggiornata su PA-012, PA-021, PA-033, PA-034 e PA-043. L’archivio privato della copia precedente è stato ripristinato in prova con 97 commit e 12 modifiche locali. Unificazione pubblicata nel commit 664e819. MS-340 registra il ritiro della vecchia cartella e del repository GitHub.

## Struttura documentale e sottoprogetto di registrazione, MS-338

Base a39320c. L’indice tecnico apre i capitoli di stanza, progettazione, DSP e realizzazione dalle rispettive cartelle. L’impianto LaTeX contiene sorgenti tematici, PDF pubblicati, manifesto e relazione complessiva locale. I percorsi di pubblicazione sono aggiornati nei generatori. Il fascicolo A24 v2 e il kit di ascolto v3 conservano la verifica delle copie precedenti.

Nel vault locale, home-recording apre la documentazione del repository adiacente. I 26 documenti Ubuntu coincidono dopo il riallineamento dei tre riferimenti cambiati. La mappa dei punti d’uso è rigenerata a partire dalle anagrafiche e dai capitoli ricollocati.

## Audit software e avvio autonomo, MS-337

Il controllo su ac7f66e ha trovato il pannello ALSA già implementato e la sua unità di sistema per il Pi mancante dal kit. Il kit v2 include motore e pannello di sistema, con configurazione qualificata richiesta e ascolto abilitato soltanto a comando. Le copie precedenti restano verificabili. La verifica del fascicolo A24 richiede tutti i 31 file della revisione. Il kit v2 usa lo stesso elenco di 29 file per costruire la consegna e controllare il ripristino. Una configurazione privata accanto agli esempi resta fuori dal kit.

La sintassi delle unità è stata verificata con systemd-analyze su Ubuntu WSL usando eseguibili sostitutivi. Avvio su ARM, clock USB, assegnazione dei jack, taratura e ripristino integrale restano da qualificare sulla catena reale.

## Riordino, fonti e prove della tesi, MS-336

[Indice documentale](../../docs/README.md), [prove e metodo](../../docs/90-riferimenti/artefatti-e-prove.md) e [ingresso del vault](../../research-vault/00-START.md) sono i tre accessi correnti. Il vault locale usa il pacchetto del template e cinque giunzioni. La biblioteca su J conserva i suoi originali. Nel registro web sono distinte 69 letture parziali documentate e 164 voci da riconciliare. I dieci PDF del manifesto sono stati verificati per impronta.

Dieci cartelle superate di CAD e figure sono state tolte da build dopo verifica di tutti i 150 file nel relativo ZIP. La tesi resta in docs/latex/relazione, con pdfLaTeX e Biber. L’home recording è collegato come sottoprogetto con storia propria. I documenti comuni sull’ambiente sono 26 e il controllo non rileva deriva. Il prototipo e le misure fisiche seguono ADR-055.

## Ripristino del pannello da sorgenti e chiusura verificata, MS-335

MS-334 pubblicata in d260cc3. Il commit si era fermato a lungo nel controllo HTML sulla timeline. La scansione delle regole CSS parte ora da ogni confine fra blocchi, e l’analisi dell’intera timeline passa in circa 0,13 secondi sulla postazione. Il test copre anche contrasto e classi in HTML.

Il kit del pannello risolve i font di account, si rigenera da una copia senza build e rifiuta un manifesto incompleto. Il banco file riusa soltanto codice e configurazioni ed è stato ripetuto su Ubuntu a 44,1 e 48 kHz con esito positivo. Il servizio principale è rimasto nello stesso stato. Resta la prova di ripartenza completa dopo guasto. Le verifiche fisiche degli A24 seguono ADR-055.

## Chiusura e parità dei client, MS-334

Il 1 dicembre il commit di allineamento 49b41bf ha aggiornato i due script di chiusura. Il controllo di parità è passato nel tentativo dell’utente. Il perimetro di 46 file è stato verificato sul nuovo HEAD, con i tre percorsi del template già riservati.

## Riordino documenti e timeline, MS-333

Il commit di allineamento b860d48 ha reso obsoleto il perimetro preparato su 850b5cc. I 18 file MS-332 erano ancora locali. Il perimetro nuovo li include insieme alle correzioni documentali verificate. I tre file della consegna separata restano sotto il marcatore esistente.

La relazione complessiva ora vive in docs/latex/relazione. Compilata in 17 pagine con pdfLaTeX e Biber, con la precedente dipendenza dallo stile personale rimossa. I capitoli pubblicati recuperano il preambolo precedente e il recap WordCraft conserva lo stile personale. In harmony-book, il preambolo editoriale risale a e0fca8c. Nessuna scrittura su quel repository.

Timeline aggiornata con le intestazioni datate del registro e controllo in chiusura. Il piano DSP eseguito è in docs/piani. L’ingresso alla documentazione è docs/README.md, con stato, percorso tecnico, timeline e relazioni. Le due cartelle vuote della suite tipografica sono state rimosse.

## Stato Ubuntu e backuppabilità, MS-332

MS-331 chiusa in 850b5cc. Il 30 novembre Ubuntu risponde via SSH: 49 GiB liberi sulla radice e 264 su home, CPU riuscita, PipeWire, FluidSynth e DSP attivi. L’API del pannello di laboratorio legge Inactive, mute attivo e -60 dB. Il pannello resta disabled al login.

Quattro Full locali, stesso SSD, copia esterna del 19 novembre su J: riletta integralmente dal controllo della ricevuta. Il Full precede il pannello del 23 novembre. Il kit del pannello è ricostruibile dal repository. Report e sequenza per il recupero in docs/STATO-PROGETTO.md. Un nuovo Full richiede scelta di conservazione. La ripartenza da disco sostitutivo resta da provare.

## Fascicolo nominale A24, MS-331

MS-330 chiusa in 6482943. Il fascicolo in build/fascicolo-a24.zip contiene 31 file controllati con SHA-256. Comprende FreeCAD e STEP L/R, tavola e DXF, distinta dei pannelli e piastre, mappa delle quattro vie, report e scheda di collaudo. Ricostruzione identica da 64 file sorgente, senza intermedi di build.

La guida Dayton EMM-6 è stata verificata per collegamento, phantom e file di calibrazione individuale. Il file dell’esemplare si acquisisce al collaudo. Aggiornati il recap in stile personale e la roadmap. Restano la prova a secco, il banco PC/Pi e le misure sul prototipo, differiti da ADR-055. L’avvio del pannello al login resta un gesto manuale.

## Assiemi A24 con prese laterali, MS-330

MS-329 chiusa in 8b230e0.

MS-330 riusa il nativo A24 verificato del 25 novembre e integra foro MDF e piastra sul fianco esterno. Due FCStd e due STEP in docs/figure/fianchi-a24-20261130/assieme, con 8 solidi ciascuno. Vista salvata nello stile personale. Il rapporto accanto ai file contiene impronte e risultati.

FreeCAD 1.1.4 ha misurato volumi e sovrapposizioni, riaperto i nativi con gli otto solidi visibili e reimportato gli STEP. Inversione L/R respinta e quote del foro spostate di 5 mm con ricomputazione, poi ripristinate. La riserva della presa lascia 11,7 mm lungo la profondità davanti all'inviluppo dei driver. Il corridoio HF attraversa la finestra del rinforzo.

Per A24 restano la prova a secco di innesto e sgancio, appoggio, ferramenta e tenuta, poi banco PC/Pi e misure per la taratura. ADR-055 governa la riapertura delle verifiche fisiche.

## Fianchi A24 e relazione, MS-329

MS-329, 30 novembre. Il corridoio di circa 11 cm per lato sullo ST-120 orienta il progetto verso le prese sui fianchi esterni A24. Tavola PDF e DXF con 22 profili riletti da CADCraft. La diagonale M3 invertita sul solo fianco destro viene respinta. Il modello richiede 108 mm per lo sgancio. Appoggi, fissaggi, tenuta e manovra con presa e cavo effettivi restano nella prova a secco.

ADR-061 adotta lo stile personale. Tavola e quattro PDF correnti in blu ardesia, Georgia per il corpo dei rapporti e Segoe UI per i titoli sulla postazione. La relazione complessiva locale report/main.pdf compila in 17 pagine con bibliografia. Comprende i sette capitoli completati con stato del rilievo, modello, percorso delle due vie e criteri per la verifica. Le figure tecniche integrate provengono dalle prove già registrate.

Restano prototipo, misure della stanza e qualifica fisica PC/Pi con la distinta già definita. L'attivazione al login del pannello e il versionamento sono manuali. Pendenze, prove e dipendenze si consultano nel recap e nel registro unificato. Il risultato del software e dei modelli riguarda il banco disponibile.

## Montaggio e collaudo, MS-328

MS-327 pubblicata in 124a454. MS-328 consolida la preparazione documentale dal preventivo alla taratura. Capitolo70, procedura con sei passi e criteri di avanzamento. Capitolo70a, scheda vuota per montaggio, cablaggio, banco, acquisizione e accettazione. Riscontri per esemplare e profili solo dopo riapertura delle verifiche. Il workflow storico rimane sotto, con marcatura esplicita.

Quattro vie confrontate con la distinta r4 e i contatti NL4MPXX. Prima continuità senza alimentazione, poi misura con carichi fittizi fra i poli, ingresso differenziale adeguato a tensione e commutazione. Limiti di banco e operativi distinti. Qualifica C-01, mappa PC/Pi, protezioni e arresto espliciti. La scheda di misura conserva eccitazione, origine comune, riferimenti, banda, fase e filtri presenti. Il dato di fase mancante non è zero. La misura già filtrata non può ricevere lo stesso crossover nella predizione. Nota TI e due pagine REW registrate con copertura. Il caso sintetico allineato rientra, quello a polarità invertita risulta fuori bersaglio a file integri. Riutilizzati i tre controlli su file con rapporto d'impronte, hardware_qualified sempre falso.

Fonti 230/66 curate/164 storiche, 154 file e 414 usi. Catalogo 207 e didattica13. Guida Dayton ancora non letta. Il taglio del contesto nella mappa lasciava uno spazio finale. Accorciata la frase dell'export nel sorgente, mappa rigenerata e diff pulito. Recap aggiornato con WordCraft/PdfCraft, pagine 1/7 viste e le altre cinque identiche per SHA. Quattordici render temporanei rimossi con impronte conservate. Nessun nuovo modulo, test, hardware, accesso a host o a foto. Il rapporto dopo la persistenza si legge in _notes/montaggio-collaudo-20261127/chiudi-finale.txt prima della proposta manuale.

Il proprietario riferisce che il ripiano superiore ST-120 tocca la parete. Al punto di contatto la luce utile è zero. Per il prossimo confronto si assume che il bordo posteriore sia privo di un varco praticabile. Le discese posteriori modellate nel capitolo 69a richiedono almeno 33 mm circa. Con gli A24 ai lati dello schermo, si può studiare la discesa dai bordi laterali esterni e verificare ingombro e accesso alla spina.

ADR-060 fissa la simmetria degli A24 rispetto ai bordi dello ST-120 e lo schermo sulla mezzeria del ripiano. Base nominale a 30° verso l'interno, con la sagoma a 10 mm da ciascun bordo laterale esterno e a circa 13 mm dal bordo anteriore. Mezzeria a 590 mm da ogni lato. Tra gli inviluppi dei cabinet restano circa 589 mm. Con 10 mm per lato di riserva, la larghezza nominale massima dello schermo è circa 569 mm. Quote e limiti nel capitolo 69a.

Il 30 novembre il proprietario ha confermato il corridoio richiesto su entrambi i lati del ripiano ST-120, circa 11 cm e passaggio verso il basso. Il modello richiede circa 108 mm per lo sgancio. Il capitolo 69a quota la piastra sui fianchi esterni e il passaggio interno HF. La misura puntuale e la manovra con presa e spina montate rientrano nella futura prova a secco.

Restano A24, V3 e vincolo PC/Pi. La revisione esecutiva della tavola, gli ordini, il montaggio e la taratura restano differiti secondo ADR-055. Enable pannello al login e PA-042 manuali, gate pacchetti senza risposta, sette lezioni aperte, sicurezza non verificata. Due GRC riservati esclusi, zero subagenti e una sola radice di lavoro.
