# Lezioni per il template

> Le lezioni nate in questo progetto che valgono oltre il progetto, cioè che passano le due domande della sezione 16 di `.claude/PROJECT-SYSTEM.md`: restano vere tolti i nomi propri, e non sono già nella testa di chi lavora bene. Una voce per lezione, creata con `python .claude/templates/tools/lezioni-template.py nuova` nel giro di lavoro in cui la lezione nasce. Lo stato non si scrive qui: una lezione è recepita quando il template la elenca in `.claude/templates/lezioni-recepite.json`, che arriva con l'allineamento.

Adottato il: 2026-11-20

## L-001 - 2026-11-20 - Identità della fonte, lettura e uso sono tre contratti distinti

Nel progetto audio il nuovo registro collega ID, versione, alias e citekey ai punti di uso. Il censimento trova anche vecchi riferimenti: marcarli tutti letti sarebbe falso. La registrazione, la verifica dei metadati e la copertura della lettura hanno campi separati. Prova locale: tools/test_mappa_fonti.py verifica che un riferimento non curato rimanga da verificare e da riconciliare; research-vault/usi-fonti-progetto.json elenca sezioni e righe. La regola vale per ogni progetto che usa un corpus senza averlo letto integralmente.

## L-002 - 2026-11-20 - Rifiutare collisioni prima di costruire una mappa

L'unione dei seed in un dizionario perde un ID duplicato prima che il conteggio finale possa rilevarlo. Il nuovo seed_index rifiuta il doppione prima dell'assegnazione; alias_index rifiuta un URL assegnato a due ID. I test sono stati rossi e poi verdi. Una conta degli identificativi dopo una sovrascrittura non misura l'unicità degli input. Evidenza: tools/test_mappa_fonti.py, MS-292.

## L-003 - 2026-11-20 - Una guardia di laboratorio deve agire prima del processo esterno

Il banco CamillaDSP destinato ai file deve rifiutare backend hardware, percorsi e formati estranei prima di avviare il motore. La prova usa un binario inesistente: un errore di avvio dimostrerebbe che la guardia è arrivata troppo tardi. Due sottocasi alterati sono rifiutati prima del processo. Evidenza locale: tools/test_studio_sistema.py e MS-291. Il principio è riutilizzabile per ogni collaudo che promette isolamento.

## L-004 - 2026-11-20 - Le anteprime devono identificare l'artefatto che rappresentano

Una vecchia immagine della relazione faceva apparire tagliato un PDF successivamente corretto. Le anteprime correnti sono state rigenerate dai due PDF finali e associate alle loro impronte. La verifica del sorgente o di una PNG precedente non certifica il documento consegnato. Evidenza: MS-286/290, docs/latex/README.md e rapporto preview-consegna-v5. Lo stesso vincolo vale per screenshot, rendering CAD ed export.

Sviluppo MS-300/305: le immagini QA diventano effimere dopo l'ispezione; il manifesto corrente conserva l'identità del PDF e dei sorgenti, e tools/test_verifica_documenti.py rileva anche un sorgente cambiato con PDF integro. Non serve conservare ogni bitmap per mantenere controllabile la provenienza.

## L-005 - 2026-11-20 - Le verifiche specifiche appartengono alla chiusura ordinaria

La chiusura generica non eseguiva le suite DSP e geometriche del progetto. Registrarle in tools/controlli-progetto.txt rende il controllo ripetibile su Windows e Unix, senza una lista ricordata dall'agente. Il nuovo generatore di fonti aggiunge sia il confronto dell'output sia le regressioni: una suite solo sintattica non avrebbe rilevato il KeyError sul censimento reale. Evidenza: MS-291/292 e i comandi locali di chiudi.

## L-006 - 2026-11-20 - Comprimere le prove superate conserva la storia senza copie espanse

Trecentoquaranta file di run e preview precedenti sono stati archiviati con percorsi originali, elenco esatto e SHA-256 ricalcolato su ogni membro. Solo dopo sono state rimosse quattordici cartelle espanse, ricontrollando contenimento e originali. Restano anche i run falliti, perché spiegano le correzioni. Evidenza: MS-293 e manifest/ricevuta privati indicati nella procedura docs/90-riferimenti/metodo-fonti-lezioni-riordino.md. L'archivio sullo stesso disco non è un backup.

## L-007 - 2026-11-20 - Un confronto fra metodi non autorizza il trasferimento dei dati

Il proprietario ha autorizzato il confronto di regole documentali imponendo un confine assoluto fra ambiente aziendale e progetto privato. Si applicano soltanto principi generici e prove nate nel progetto audio. Non si importano nomi, percorsi, dati, esempi o casi aziendali, neppure negli ignorati. La procedura descrive il perimetro senza allegare i documenti esterni. Il controllo di privacy del repository resta distinto dalla legittimità della lettura autorizzata.

## L-008 - 2026-12-03 - Il riscontro accompagna la conclusione fino al documento consegnato

Una relazione compilava con le chiavi bibliografiche risolte, mentre alcune tabelle numeriche rimandavano soltanto al capitolo generale. Al punto d'uso registra il localizzatore della fonte per una nozione, dati e calcolo per una derivazione, strumento e ricevuta per una misura, configurazione o decisione per una scelta. Per figure e tabelle con origine comune il riferimento va nella didascalia o nel testo che le introduce. Il controllo finale comprende riferimenti risolti e resa nel documento consegnato. Evidenza: audit della relazione e dei PDF in MS-347.

## L-009 - 2026-12-03 - Una scheda di spoglio si riprende per impronta di origine ed estratto

In un lotto automatico tutte le risposte erano decodificabili, mentre quattro avevano campi di classificazione incompleti. La ricevuta porta impronta dell'esemplare, posizione del passaggio e impronta dell'estratto. La ripresa riusa una scheda per lo stesso input e lascia da verificare un estratto cambiato. Controllo dello schema e possibile troncamento precedono la promozione. Una revisione locale riferita allo stesso passaggio preserva la risposta originale e si registra a parte. Il risultato resta uno spoglio fino al riscontro sull'originale. Evidenza: prova di ripresa e ricevute private del lotto.

## L-010 - 2026-12-03 - Un decimale divergente dalla formula richiede una verifica indipendente

Il facsimile di un articolo riportava insieme una formula esatta e un decimale incompatibile. L'OCR riproduceva fedelmente il valore stampato. Il riscontro indipendente usa un'identità o un risultato fisico noto e misura l'effetto delle due interpretazioni. La scheda conserva pagina, forma stampata, correzione motivata e copertura. Una prova inietta il valore divergente e verifica che il confronto lo respinga. Evidenza: riscontro al modello e mutazione del coefficiente in MS-346.

## L-011 - 2026-12-09 - La data del contenuto e quella del controllo rispondono a domande diverse

Un indice statico conservava la data di pubblicazione anche dopo l'aggiornamento della cache. Per calcolare una prossima scadenza, usare il riscontro prodotto dal controllo riuscito e verificare la presenza dei dati che gli servono. La prova tiene fermo un contenuto vecchio e varia il riscontro fra recente, scaduto e assente. Evidenza in MS-381 e tools/test_interventi_studio.py.

## L-012 - 2026-12-09 - Dopo la riscrittura rileggere il codice e rifare le consegne

Una sostituzione con un trattino ha reso invalidi sette import Python. Altri file cambiati dalla stessa riscrittura avevano ancora impronte riferite alle versioni precedenti. Prima di pubblicare una storia riscritta, analizzare la sintassi, eseguire i test di ricostruzione e rigenerare gli artefatti che dipendono dai sorgenti cambiati. Passare le prove complete tanto sul lavoro locale quanto sulla versione candidata alla pubblicazione. Evidenza in MS-383.

## L-013 - 2026-12-10 - Il confronto richiede la stessa unità e lo stesso riferimento

Due risposte dirette rientravano entrambe in tolleranza pur essendo traslate di 6 dB, perché ogni cassa usava il proprio livello come riferimento. Prima di unire gli esiti, confrontare unità e riferimenti dichiarati e conservarli nel rapporto aggregato. Ripetere il confronto anche quando si verifica un archivio già prodotto. Un caso di prova deve lasciare entrambi i risultati individuali entro soglia e cambiare soltanto il riferimento della coppia. Evidenza in MS-391.

## L-014 - 2026-12-11 - Una conversazione in cache non conferma la ricezione del messaggio

Un client ha conservato trascrizione e bozza mentre il server rifiutava la lettura del thread. La schermata mostrava lo stop dell'invio. Il registro del client confermava il thread non caricato, con causa a monte indeterminata. Quando l'operatore deve riportare l'esito di un comando, conservare il passo atteso nel progetto e acquisire la ricevuta in una sessione scrivibile prima di chiuderlo. Riconciliare commit, impronta ed esito effettivo con la pendenza, e conservare a parte le verifiche di esercizio che la ricevuta non osserva. Per diagnosticare il client, distinguere l'ID mostrato da quello che fallisce e cercare la coppia ID e timestamp nei log prima di attribuire il caso alla pulizia degli store o ai permessi. Evidenza: MS-397 e MS-399 di questo progetto.

## L-015 - 2026-12-11 - Il preflight di chiusura deve esercitare la guardia del perimetro

La modalità `SoloControlli` ha restituito controlli verdi mentre la chiusura reale era già bloccata dal marcatore di consegna dell'allineamento. La guardia era eseguita soltanto nel ramo di commit, dopo l'uscita anticipata della modalità di controllo. Prima di dichiarare una milestone pronta, invocare lo stesso controllo del perimetro che precede lo stage, conservando lo stage intatto. Il preflight deve respingere un marcatore attivo che interseca i file proposti, accettare un perimetro esterno a quei file e riconoscere una presa in carico locale esplicita e tracciata. Nel caso osservato l'allineamento era stato richiesto e prodotto dalla stessa sessione del progetto. La consegna è stata acquisita nella chiusura locale dopo averne salvato elenco e impronta. Evidenza MS-400.

## L-016 - 2026-12-11 - La consegna di uno scanner comprende la scansione del suo sorgente

Lo scanner dei segreti superava l'autotest su dati costruiti e poi impediva il primo commit della propria copia. Cinque esempi nei commenti e nelle stringhe dell'autotest corrispondevano alle sue regole per forma. La consegna va provata passando il diff del sorgente distribuito attraverso il medesimo hook del destinatario. Una copia temporanea con lo stesso HEAD e lo stesso diff consente la prova senza cambiare l'indice del progetto. Ogni falso positivo richiede il riscontro del valore e una motivazione per la sua impronta. La controprova ritira ciascuna eccezione e aggiunge un valore diverso, verificando il rifiuto in entrambi i casi. Nel progetto sono state registrate le cinque eccezioni puntuali nel livello privato previsto dal programma, in attesa della revisione degli esempi alla fonte. Evidenza MS-401 e ricevuta privata delle dieci prove.

## L-017 - 2026-12-11 - Opera, edizione e formato hanno identità bibliografiche distinte

Nel registro compare un riferimento Izhaki del 2008, mentre il testo letto appartiene alla terza edizione. L’ISBN collega il colophon 2018 al catalogo del volume; la data online 2017 riguarda l’ebook. Prima di assegnare una chiave, riscontrare autore, titolo, edizione, formato e ISBN o DOI dell’esemplare. Conservare separatamente date riferite a eventi diversi. Un DOI di capitolo non si trasferisce all’intero libro. La verifica dei metadati mantiene distinta la copertura di lettura. Evidenza: frontespizi, colophon, record MARCXML e Crossref in MS-404.

## L-018 - 2026-12-14 - Le eccezioni riguardano il contenuto letto e ogni categoria deve arrivare al riepilogo

Il primo audit di anonymization trova listini pubblici, coordinate SVG e decimali di simulazione che soddisfano la forma di dati riservati. L'istanza locale ammette soltanto righe intere verificate, per categoria e percorso con motivo e SHA-256. Due prove falliscono prima dell'estensione; cambiare contenuto, file o motivo invalida l'eccezione. Una prova separata riproduce i percorsi personali rilevati ma non contati dalla lista ordine della CLI, poi verifica l'avviso corretto. Dodici prove locali e ventitre autotest passano. Proposta per il template: eccezioni puntuali, prove sulla CLI e confronto fra categorie prodotte e riportate. Il riconoscitore e il confronto delle copie sono aggiornati anche nel bundle locale. Una prova protegge l'eccezione della sola regola configurabile contro un file omonimo sotto tools. La fonte canonica esterna non è stata modificata; la lezione resta aperta. Evidenza: MS-405, procedura di anonimizzazione e ricevute private del gate.

## L-019 - 2026-12-14 - Il verde della suite non certifica la destinazione dei suoi temporanei

La suite tipografica passava ma creava 16 temporanei nel repository; una cartella vuota lasciata da un tentativo negato era illeggibile a Git e non compariva nel controllo dello scratchpad. Osservati gli eventi tempfile nel processo della suite: rosso sul perimetro iniziale, verde dopo lo spostamento nell'area assegnata. La prova della guardia usa un repository isolato con copie degli strumenti reali, conservando il filtro Git e i controlli di modifica effettiva. Anche il modello locale e corretto. La fonte canonica esterna resta da aggiornare. Quando un controllo richiama una suite, verificare dove la suite crea le fixture e leggere anche stderr dell'inventario Git. Evidenza: MS-406 e ricevute temporanei-rosso.json e temporanei-verde.json nel livello privato.

## L-020 - 2026-12-14 - La risoluzione si registra dopo avere calcolato il perimetro completo

Il gate censisce istanze che la propagazione conosce dal registro dei pacchetti. Il comando --risolto tentava di cercarle prima di aggiungerle al perimetro: rifiuto 2 per regola, documento autoriale e profilo, pur comparendo nel rapporto finale. Spostato il blocco di risoluzione dopo il calcolo delle istanze. Tre firme locali verificate nella copia isolata; un contenuto cambiato dopo la firma torna conflitto. Le due nuove regressioni su regola e norma falliscono sul propagatore precedente con il rifiuto atteso, mentre le otto prove preesistenti restano verdi. Il controllo delle firme normalizza LF anche quando la fixture Windows scrive CRLF. Il riepilogo CLI dichiara la scrittura del registro quando --risolto e presente, invece di promettere che non sia stato scritto nulla. Correzione nel bundle locale, fonte canonica esterna invariata. Evidenza: MS-407 e test_package_instances.py.

## L-021 - 2026-12-14 - Il perimetro si verifica con la selezione reale dei file

La bozza di verifica-link escludeva tutte le skill e nascondeva anche una skill autoriale nuova. Collegando gli otto registri esistenti, anziché trasformare gli indirizzi in fonti lette, la scansione cresce da 482 a 545 file e i residui scendono da 137 a 34. Quattordici riferimenti sono censiti da riconciliare; gli indirizzi tecnici hanno eccezioni esatte e per file. La prima fixture senza Git leggeva come documento il registro privato delle eccezioni: corretta usando repository isolati e le esclusioni reali. Sette controprove passano; sopprimere documenti e skill su una copia fa fallire tre casi, mentre gli originali restano identici. Evidenza MS-410 e controprove-ms410.json. Generalizzazione nel riferimento delle prove e nel README canonico di verifica-link.

Sviluppo L-021, MS-416 del 17 dicembre: il controllo ordinario precedente non vedeva tools/vault-progetto.py ancora non tracciato. Dopo il commit segnala il prefisso tecnico RAW del catalogo. Classificazione limitata al solo file, nessuna nuova fonte dichiarata letta; la qualifica del perimetro viene ripetuta su stage isolato comprendendo i nuovi file. Il README canonico conserva questa distinzione.

## L-022 - 2026-12-14 - Configurare una capacità non cambia il lavoro in corso

Durante il gate dei pacchetti il tutor viene configurato per uno studio futuro. L'agente interpreta una conferma di prosecuzione come richiesta di lezione e prepara un'unità; il proprietario domanda che cosa si stia facendo e se lo sviluppo sia concluso. La bozza viene ritirata senza erogazione o avanzamento del profilo. L'adozione prepara una capacità: l'attività corrente mantiene il proprio obiettivo e una lezione parte da una richiesta di apprendimento. Il README e il profilo del pacchetto canonico ora dichiarano la distinzione. Evidenza: chiarimento del proprietario, MS-408 e MS-410. Il comportamento futuro dei client non viene certificato dalla sola modifica del testo.

Sviluppo L-022, calibrazione MS-407 e ricezione MS-411: un tempo dichiarato non noto resta una risposta esplicita, distinta da una domanda omessa. Il profilo e il README del pacchetto canonico conservano null e nota di stato, consentono unità logiche a richiesta e impediscono calendari inventati o domande ripetute sulla stessa incertezza.

## L-023 - 2026-12-16 - Registrare la chiusura osservata oltre al giorno di avvio

Un work-log intestato al giorno di avvio conteneva nel corpo le verifiche del giorno successivo, ma il sensore cronologico legge soltanto le intestazioni. Il commit del proprietario risultava successivo al lavoro registrato. Aggiungere un riscontro datato della chiusura, con commit, perimetro e prove, conserva la voce iniziale e rende riconoscibile il fatto osservato. Una data recente senza quel collegamento farebbe soltanto tacere il sensore. Il verde del confronto cronologico non certifica la copertura semantica di tutti i commit. L’agenda attiva mostra il residuo; registro operativo, timeline e livello tecnico-didattico conservano le chiusure e le sospensioni. Evidenza MS-412/413 e approfondimento 17.

## L-024 - 2026-12-16 - Una pratica adottata deve avere i controlli nella sua istanza eseguita

La documentazione tecnico-didattica era adottata e aveva diciassette schede, ma gli strumenti erano rimasti soltanto nel pacchetto modello. Nei progetti chiudi cerca i controlli istanziati in tools/scripts: il linter assente non veniva eseguito. Eseguire il file nel modello non equivale alla sua istanza, perché il percorso dello script determina la radice e la configurazione lette. La ricetta dell’adozione deve dichiarare i file nativi richiesti; la configurazione del progetto dichiara percorsi e inizio del controllo formale senza riscrivere il passato. Istanziati i tre strumenti senza cambiare il modello; il linter riconosce le diciassette schede e rileva davvero una nuova voce priva di dichiarazione didattica, poi passa quando il rimando e registrato. Verificare anche la sua esecuzione nella chiusura ordinaria. Evidenza MS-413 e approfondimento 17.

## L-025 - 2026-12-16 - Una decisione normativa richiede un riscontro diverso da una istanza di file

Il gate confondeva micro-passi, adottato con ADR e senza file da installare, con una istanza materiale non verificabile. Ricetta normativa esplicita, riferimento a un titolo reale nel progetto e stati distinti nel verificatore e nel rapporto di allineamento. Venti prove CLI comprendono rimozione del documento, falso titolo in prosa, percorso esterno e ricetta materiale con elenco vuoto; le controprove iniziali tornano rosse. La presenza dell'ADR non dimostra l'applicazione umana della regola.

## L-026 - 2026-12-16 - La codifica del trasporto precede quella del file scritto

Una pipe di Windows PowerShell con OutputEncoding us-ascii ha convertito gli accenti in punti interrogativi prima di passarli a Python. Il flag UTF-8 del processo e la codifica del file finale non recuperano i byte persi. Usare uno script UTF-8 su file oppure qualificare esplicitamente la pipe con un campione; verificare il contenuto destinazione. Controprova e testi riparati nella ricevuta della consegna MS-415.

## L-027 - 2026-12-17 - La copia integrale precede la chiusura del launcher

Quando il proprietario chiede esplicitamente di conservare integralmente una conversazione prima di un wipe, la copia autorizzata vive nel livello privato ignorato del progetto. Va verificata prima di uscire dal launcher: gli hook di uscita possono cancellare gli store prima che un comando successivo riesca a leggerli. Conservare una fotografia preliminare non comprende i messaggi successivi. La copia finale deve includere l'ultimo messaggio di consegna e distinguersi dalla preliminare con una ricevuta verificabile. Verificare identità della sessione e progetto, completezza dei record, numero di byte e impronte; rileggere i byte decompressi e poterli verificare anche dopo la rimozione dell'originale. Dichiarare il limite del prefisso letto se lo scrittore può ancora crescere. Una memoria operativa aggiornata accompagna l'archivio integrale: la sola trascrizione non è il punto di ripresa. La regola vale per Claude e Codex senza cambiare la pulizia ordinaria, trattenere credenziali o forzare la cancellazione di una sessione attiva. Prova locale MS-416: undici casi, compresi identità errata, record troncato, marcatore nel solo commento, crescita e modifica del prefisso, verifica senza sorgente e archivio alterato; il log reale prima del messaggio finale viene rifiutato come copia finale.

Sviluppo L-027, MS-417: il prompt privato era generato dopo l’ultima verifica verde. La riga PowerShell fuori dal blocco di codice lasciava due artefatti da normalizzare. La regressione legge il produttore e gli output reali; tre fallimenti prima, zero dopo. La norma canonica richiede l’ultima verifica dopo tutti i produttori, compresi quelli del livello ignorato.

## L-028 - 2026-12-18 - Una cache o uno zero non certificano uno stato misurato

Un totale inizializzato a zero prima della lettura può trasformare un errore del backend o uno schema inatteso in una misura inesistente. Una directory cache può analogamente trasformarsi in una falsa prova di installazione. Validare il dato prima di dichiarare lo stato: zero soltanto per un report valido e vuoto; errore con valore nullo quando non si sa; plugin attivo, disabilitato, assente e non verificabile come esiti distinti. La seconda esecuzione senza doppioni deve essere accompagnata dalla riparazione di uno stato incompleto senza forzature e dalla conservazione delle preferenze del proprietario. La prova passa dal frontend realmente eseguito e include errori, schema sconosciuto e timeout con il processo figlio. La compatibilità di istruzioni o di una CLI condivisa non certifica l'efficacia di un hook o di una mod interna in un altro client. Evidenza MS-418: dieci casi iniziali con otto fallimenti e due controlli già verdi; quindici prove finali e baseline Codex offline. Nessun guadagno percentuale di token rivendicato senza confronto sullo stesso compito.

## L-029 - 2026-12-18 - Il perimetro del backup vale anche nel manifesto recuperato

La copia delle configurazioni private richiede nomi esatti; un filtro di estensioni raccoglierebbe file estranei e perderebbe un file senza estensione. Il piano v2 condivide il confine fra sorgente e manifesto e richiede una raccolta non vuota. Quattordici prove passano; reinserire tre difetti su copie rende rosse quattro prove pertinenti. Quindici file reali sono recuperati dal solo archivio e confrontati byte per byte. Norma nel riferimento FONTI-E-ARTEFATTI delle prove, con pubblicazione manuale della fonte. Evidenza MS-419 e approfondimento 21.

## L-030 - 2026-12-18 - Il peso precede la scelta della destinazione di una copia

Alla domanda sulla cartella del backup il proprietario risponde che dipende dal peso. La ricognizione per metadati misura quindici file e 104,08 MB; copia e recupero richiedono circa il doppio e viene comunicato un margine complessivo. Con questi dati il proprietario sceglie la cartella privata del progetto. La norma degli artefatti ora richiede questa informazione prima della domanda sulla destinazione, distinguendo stima e misura. La prova locale resta distinta dal deposito esterno. Evidenza MS-419.

## L-031 - 2026-12-21 - Una formula estratta richiede il controllo degli operatori e un caso discriminante

L'estrazione testuale di AN 38 perde la radice del rapporto delle superfici. Entrambe le forme sono adimensionali. La pagina originale e Keele p. 161 confermano la radice; la relazione indipendente fra portata e pressione, con due sorgenti in opposizione, dà zero col peso corretto e 0,5 con quello alterato. La fase omessa produce invece 2. Conservare pagina, impronta dell'esemplare, ipotesi e controprova prima dell'uso operativo. Evidenza MS-420, dossier nearfield-raccordo; il nuovo facsimile di Keele mantiene una ricevuta distinta dall'esemplare su J. Norma condivisa aggiornata alla fonte canonica; pubblicazione manuale separata.

## L-032 - 2026-12-21 - La pulizia va provata sui file reali e in entrambi i client

Il pulitore falliva sugli oggetti Git ReadOnly di una fixture Windows. Due prove falliscono sul codice precedente; diciannove casi verificano la correzione, i confini, il modo a vuoto e gli errori non legati all'attributo. Una controprova con hard link reale inizialmente cambia anche l'attributo della copia esterna: esclusi i file con più collegamenti. La CLI rimuove un repository Git reale con tre oggetti ReadOnly conservando il file sentinella fuori target. La riga Codex della parità verificava il ponte ma ignorava un guasto del pulitore: l'iniezione lo dimostra e il controllo condiviso ora cade per entrambi i client. Codice, norma e ricevuta sono alla fonte canonica; distribuzione agli altri progetti e pubblicazione rimangono manuali. Evidenza MS-421 e ricevute private.

## L-033 - 2026-12-22 - Un archivio integro deve corrispondere al piano atteso

La CLI di backup accettava in verifica e ripristino il piano dichiarato dall'operatore, mentre controllava soltanto quello incorporato nello ZIP. La validità dei byte e del manifesto non prova la corrispondenza con il piano richiesto. Se il chiamante fornisce un piano atteso, validarlo e confrontarlo prima di creare la destinazione. La controprova usa due archivi integri, destinati a piani diversi. Se l'operatore omette il piano esterno, provare anche il recupero autonomo con il piano incorporato. Evidenza MS-427: due fallimenti quando il vincolo esplicito è ignorato, diciassette prove verdi e banco dei due piani versionati con sorgenti fittizie.

## L-034 - 2026-12-23 - La consegna conserva la propria identità al cambio di canale

La consegna dei Full usava la sola data dalla postazione e data con orario su Ubuntu. Due corse della stessa giornata si contendevano la cartella e un tentativo da un altro canale poteva lasciare indietro la copia parziale. Derivare il nome dal punto sorgente e conservare la stessa provenienza nei due canali. Riutilizzare i nomi precedenti con una provenienza corrispondente. Una consegna completa verificata ha precedenza su una parziale, e un errore di lettura deve fermare il tentativo. Il banco MS-428 distingue due Full della stessa giornata, ripete un tentativo da entrambi i canali e simula una ricevuta illeggibile.

## L-035 - 2026-12-23 - Allineare il modello del registro senza importare voci di esempio

L'anteprima MS-429 segnala conflitto fra il modello operations-log e il registro in uso. Il modello include una voce di esempio, mentre il progetto possiede già la propria MS-001. In un registro operativo avviato, aggiornare le convenzioni applicabili prima delle voci e conservare la cronologia e l'indice dei ritiri. Verificare che il prefisso storico delle voci effettive resti uguale byte per byte e che la Timeline contenga soltanto il microstep nuovo. Se il modello contiene un esempio numerato, mantenerlo nel modello.

## L-036 - 2026-12-23 - Qualificare separatamente il solido, lo scambio delle mesh e il collegamento agente

Per integrare CAD e scene 3D fra strumenti pilotati da agenti, separare il file autorevole del solido dalla sua rappresentazione per scene e materiali. Prima di dichiarare interoperabilità, rileggere lo stesso STEP con l'altro motore e confrontare corpi e quote con un riferimento. Per il collegamento MCP provare inizializzazione e scoperta in locale senza installazione persistente, contare gli strumenti e i byte del catalogo, poi decidere se serva un collegamento o basti la CLI. Il banco MS-429 usa SolidCraft 0.67.1 con due assiemi A24 da otto solidi ciascuno, verifica le quote di un fianco e misura separatamente il catalogo MCP.

## L-037 - 2026-12-23 - Consegnare insieme la risoluzione firmata e il suo contenuto

La chiusura dell'allineamento MS-429 ha ricevuto il registro delle risoluzioni senza il file firmato. Una seconda scansione aveva classificato il file come ADATTATO benché la firma fosse ancora da committare. Verificare in indici separati i percorsi effettivamente scelti per allineamento e progetto. Il rapporto segnala la firma pendente, così la chiusura seleziona insieme il registro e il file già risolto. Il riscontro dell'allineamento continua a trattare il file come ADATTATO. La prova unita dei 56 file passava; la prova selettiva riproduce il rifiuto e accetta la coppia dopo la correzione.

## L-038 - 2026-12-23 - Verificare il budget e i byte delle istruzioni spostate

La passata di MS-430 ha portato il carico iniziale da sotto soglia a 100.735 caratteri senza modificare il CLAUDE.md del progetto. Tre sezioni sono state spostate integralmente in una scheda richiamata da quel file. Il carico è sceso a 88.806 caratteri. Qualificare separatamente il budget e la conservazione del contenuto. Verificare che ogni blocco spostato coincida byte per byte e che l'indice mantenga il rimando nel punto in cui vale la regola.

## L-039 - 2026-12-23 - Qualificare il lint della memoria sui confini del progetto

La revisione della fusione MS-430 ha riprodotto tre esiti del lint della memoria. Un dispatcher hook di progetto rientrava nell'esenzione generica della manutenzione, le date dei commit esenti entravano nel suggerimento di una voce mancante e la citazione di un campo nella prosa veniva contata come campo compilato. Preservare i percorsi locali di codice, usare soltanto le date dei commit soggetti al controllo e cercare la nuova forma del campo a inizio riga. Verificare insieme il campo valido, i tre casi negativi e il registro delle pendenze in prosa.

## L-040 - 2026-12-23 - Pubblicare insieme il preflight e gli strumenti che invoca

Il commit pubblicato 4964ff7 ha introdotto due opzioni nei comandi di chiusura prima che i corrispondenti strumenti pubblicati le supportassero. La copia di progetto ha riprodotto i rifiuti di verifica-schede.py --stage e vault-progetto.py --avviso. I due strumenti completi erano ancora in lavorazione alla fonte. Provare il preflight con il solo contenuto pubblicato e includere ogni nuovo argomento insieme al suo produttore. Conservare la passata incompatibile e usare il riferimento pubblicato coerente più recente fino alla qualifica successiva.

## L-041 - 2026-12-23 - Riprendere dopo un arresto fra pubblicazione e pulizia

La chiusura MS-430 ha pubblicato gli undici file in `beb372f` e ha registrato l'impronta di ripresa. Dopo il push, `Get-FileHash` ha tentato una nuova apertura della trascrizione ancora in uso da Codex e ha fermato lo script prima della ricevuta. La copia finale già salvata è stata riletta con 107.899.172 byte e 18.781 record JSONL. La prova su un file fittizio con un handle di scrittura riproduce l'errore e verifica che la lettura condivisa restituisca l'impronta attesa e rilevi la crescita del file.

Il recupero con `-RiprendiChiusura` riconosce albero pulito, discendenza del commit, perimetro e byte coincidenti e ramo consegnato a origin. Riprende dalla copia e dalla ricevuta prima di domandare l'uscita dal launcher. Il wipe resta legato alla sessione prevista, all'archivio verificato e alla verifica della sessione chiusa.
