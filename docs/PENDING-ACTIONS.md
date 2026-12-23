# Azioni differite

> Registro delle azioni che non si possono compiere adesso perché dipendono da una condizione esterna, con la condizione di sblocco di ciascuna e il criterio con cui si stabilisce che sono compiute. Serve a un fine preciso: un promemoria che vive solo in una conversazione è perduto, mentre una voce qui sopravvive alla sessione, al riavvio e a un clone del repository.
>
> Lo strumento `tools/check-pending-actions.py` legge le condizioni verificabili in automatico e dice quali azioni sono diventate eseguibili. Conviene lanciarlo a inizio sessione.

## Verifiche fisiche sospese su richiesta dell'utente

Direttiva del 2026-11-20, MS-298: tutte le verifiche che richiedono presenza, foto, misure, ascolto, collegamenti o interventi fisici dell'utente sono sospese. Nessuna richiesta operativa di questo tipo è da eseguire adesso e non va riproposta come prossimo passo a ogni recap. Si riaprono soltanto su iniziativa o esplicita richiesta dell'utente, senza scadenza automatica. Questa sezione prevale sulle istruzioni operative storiche sotto e sui messaggi del vecchio controllo delle condizioni.

| Verifica differita | Riferimenti | Che cosa continua da qui |
|---|---|---|
| Foto e quote di stanza, seduta, orecchie, pareti e appoggi | PA-020, PA-032; roadmap 13, 26, 30 | Modelli nominali, confronti parametrici e analisi delle ipotesi. Quote pubbliche del tavolo già disponibili. |
| Targhette, pannelli e identificazione degli esemplari | PA-038; roadmap 35, 36 | Schede Marshall/Fender/EKO, manuali acquisiti, studio documentale e protocollo di caratterizzazione. |
| Diagnosi EKO, sigla dello speaker e misure del cabinet | PA-039; roadmap 37 | Compatibilità teorica dal manuale e piano diagnostico; nessun ricambio da ordinare sulla sola ipotesi. |
| Interfaccia e Pi reali, cablaggi, clock, volume e ascolto | PA-012, PA-024, PA-036, PA-041; roadmap 29, 39 | Architettura, configurazioni dimostrative, nucleo del controllo comune sviluppato, integrazione e prove su file. |
| Carico reale DAW, latenza, rumore e collaudo acustico | PA-036, PA-041; roadmap 29, 33 | Protocolli, segnali di prova, limiti attesi e criteri di accettazione. |
| Appoggi, tagli, montaggio, confronto fisico col supporto e prototipo | PA-037; roadmap 32, 33 | CAD parametrico, distinta preliminare, materiali, preventivo e controlli di fabbricabilità nominali. |
| Trasferimento a casa e nuova rete | PA-022; roadmap 34 | Documentazione del setup già collaudato, senza ripetere reboot o backup. |
| Collegamento o ispezione fisica di supporti esterni | PA-004 e richieste analoghe; roadmap 15 | Uso dei documenti e delle prove già acquisiti, senza chiedere di collegare dischi. |

La sospensione non dichiara compiute le prove e non ferma il progetto. Confronti, simulazioni, software e documentazione proseguono con le ipotesi esplicite. Il CAD esecutivo approvato, gli acquisti definitivi e la taratura restano subordinati ai riscontri differiti. La roadmap usa il gruppo 4 per le voci interamente fisiche; le voci miste mantengono attiva soltanto la parte eseguibile dal repository. Le pendenze non fisiche restano aperte, ma non diventano per questo richieste immediate all'utente.

## Pendenze correnti dopo lo sviluppo autonomo

Il [fascicolo A24](70-realizzazione/70b-fascicolo-a24.md) chiude lo sviluppo nominale dei monitor e rende ripetibile la consegna. Le voci storiche sotto conservano apertura, dipendenze ed esiti. Le verifiche fisiche restano sospese.

Precisazione del proprietario dell’11 dicembre 2026, MS-403: la preparazione di TrueNAS deve ancora essere completata. Il successivo collaudo richiede anche la rete di casa. Nessuna di queste due condizioni autorizza una richiesta di collegamento o verifica fisica adesso; il progetto prosegue sugli altri fronti eseguibili.

| Fronte | Sviluppato e verificato | Residuo reale |
|---|---|---|
| Backup e ripristino | Cinque Full Veeam, ultimo del 7 dicembre. Recuperati 35 file in ambiente separato dalla coppia verificata su J. TrueNAS scelto in ADR-065. MS-396 verifica in laboratorio il bundle con i due blocchi locali. MS-397 acquisisce la ricevuta dell'applicazione su Studio a `7915d59`. | Completare prima la preparazione di TrueNAS nel suo perimetro di lavoro; condivisione SMB e collaudo del Full seguono quando saranno disponibili server pronto e rete di casa. Il riscontro del banner segue un accesso grafico scelto dal proprietario. Nessuna operazione fisica richiesta adesso. [Rilascio e verifiche](10-ambiente/lavoro-remoto-e-tracciabilita.md#rilascio-offline-di-agenda-studio). |
| Dati privati della ricerca | [Copia e recupero locale](90-riferimenti/biblioteca-e-vault-fonti.md#copia-e-recupero-dei-dati-della-ricerca) verificati con J scollegato. Riletti 4.979 file, due database e sorgenti della tesi ricompilati. | Destinazione della copia permanente su un supporto separato. |
| Basso e driver | HP35/LT e banco file, più 108 casi reflex con fase/condotto, 27 scenari angolari ideali e 18 elettrici in docs/64; prove su casi analitici indipendenti. | Scelta esecutiva e qualifica dei modelli sui driver montati e nella stanza sospese. |
| DSP e autonomia, PA-041 | API WebSocket reale, observer ALSA/clock, grafo PC attestato, pannello e watchdog; 46 test e banco reale. Pannello aggiornato in esercizio e abilitato al login il 7 dicembre. | Qualifica fisica di identità, jack, clock e volume PC/Pi sospesa. Procedura unificata nel [capitolo70](70-realizzazione/70-realizzazione-e-verifica.md). |
| Home recording e mixing | Catena di ingresso, gain staging, banco WAV, sessione Ardour a cinque tracce verificata su Ubuntu e confronto A/B SoundCraft su Windows e Ubuntu. MS-402 verifica su entrambe le piattaforme anche lo schema 2 con isolate e ripetizione. [Guida e rapporti](home-recording/README.md). | PA-021 qualifica del gain staging, PA-033 letture per esercizi e PA-043 proposta Pico. Ripresa dal vivo e gestione dell’interfaccia seguono PA-012. |
| Caratterizzazione, PA-014 | Importazione FRD/OSM, somma e raccordo verificati. Il [collaudo della coppia](70-realizzazione/70-realizzazione-e-verifica.md#rapporto-acustico-e-archivio-di-un-profilo) integra cinque direzioni per esemplare, confronti alla scrivania e ricalcolo dallo ZIP delle evidenze. | Qualifica della catena di acquisizione e file individuale EMM-6 differiti. Authoring GLL e autorizzazione Focus seguono PA-014. |
| CAD e costruzione, PA-037 | Tre assiemi nominali con tagli, incassi e rinforzo. Il [capitolo 69a](70-realizzazione/69a-discesa-cavi-st120.md) consegna tavola, DXF e assiemi FreeCAD/STEP dei fianchi A24. Il proprietario ha confermato circa 11 cm disponibili da ciascun lato. | Prova a secco con spina e cavo, verifica del fissaggio, tenuta e tolleranze. Tagli e appoggi reali sospesi. La [scheda di collaudo](70-realizzazione/70a-scheda-collaudo-a24.md) collega riscontri, montaggio e verifiche. |
| Spesa, PA-012/024 | Catena e distinta consolidate nel capitolo67; V3 confermati per priorità al costo, ADR-058. Revisione commerciale del26 novembre con IVA/stock e stime separati. | C-01: schema diretto e isolato nel [capitolo68](70-realizzazione/68-cablaggio-quattro-vie.md), qualifica differita. Restano preventivo e disponibilità della variante esatta. |
| Combo, PA-038/039 | Manuali acquisiti, schede e protocolli, EKO 30 W identificato documentalmente come XB30. | Schemi delle revisioni; diagnosi, speaker montato e misure sospesi. |
| Fonti, PA-025/027 | OCR storico e primo spoglio GPU conclusi. La [mappa delle letture](90-riferimenti/fonti-progetto.md) riporta i conteggi e collega fonti e passaggi d'uso. Il recupero dei mirror e dei registri è stato provato senza J. | Otto PDF restano nella lista di acquisizione per le edizioni esatte. Le prossime letture seguono la decisione tecnica da documentare. Il [vault](../research-vault/00-START.md) collega archivio e prove. |
| Versionamento, PA-003/042 | Documenti correnti anonimizzati; ventidue lezioni ricevute e versionate nel template, MS-412. | Verificare il residuo generico storico di PA-003 e la distribuzione manuale. La valutazione della storia Git resta PA-042. |

## Come si legge una voce

Ogni azione ha un identificativo nella forma `PA-NNN`, una data di apertura, la descrizione di che cosa va fatto, la condizione che ne blocca l'esecuzione, il criterio di completamento e lo stato. Una voce non si cancella quando è compiuta: si marca come compiuta con la data, così che il registro resti la storia di ciò che è stato deciso e non solo di ciò che resta da fare.

## Sequenza storica: contesto delle prime operazioni

Questa sezione esiste perché il registro per voce risponde alla domanda sbagliata. Dice per ciascuna azione se è eseguibile, ma non dice in che ordine affrontarle né quali appartengono alla procedura di installazione invece che a questo registro, e chi si siede al lavoro ha bisogno esattamente di quell'ordine. Si aggiorna quando cambia, e ogni voce rimanda al posto dove sta il dettaglio.

Le azioni sono numerate e nell'ordine in cui vanno eseguite. Dove una dipende dalla precedente lo dice; dove è indipendente lo dice, così che si possa saltare senza rompere nulla.

*1. Commit e push dei due repository.* Prima di tutto il resto, perché il lavoro documentale in attesa di commit è l'unica cosa che una sessione perduta porterebbe via. Indipendente da tutto ciò che segue.

*2. Cancellare la copia del corredo sul Desktop. Compiuto il 2026-09-08.* È PA-007, chiusa. Riverifica delle impronte e cancellazione eseguite nell'ordine e a distanza di minuti, 2,3 GB recuperati, nessun dato utile perduto.

*3. Leggere lo SMART dell'SSD esterno. Compiuto il 2026-09-08.* È PA-009, chiusa. Il supporto è sano, quindi delle due cause resta la rimozione senza espulsione: il disco non va sostituito e la regola è espellere il volume prima di staccarlo.

*4. Preparare la chiavetta di installazione. Compiuto il 2026-09-08.* È la fase 2 della procedura, chiusa. L'immagine è in `C:\Users\Utente\Desktop\_iso-ubuntu-studio\`, verificata due volte, per somma di controllo e per firma del file delle somme: è la *26.04.1*, cioè il point release, e non la 26.04 iniziale che la procedura nominava. La chiavetta Kingston da 57,7 GB è stata scritta con Rufus 4.15 portabile, verificato per firma Authenticode, in modalità DD e in otto minuti, e porta la tabella GPT dell'immagine con le sue tre partizioni. La verifica del supporto si fa al primo avvio, dal menu della chiavetta alla voce di controllo dei difetti, e *non* con un confronto di impronte contro l'immagine: su Windows quel confronto produce un falso allarme, per le ragioni registrate in MS-069.

*5. Controllare il firmware.* È la fase 3. Quattro voci nel setup UEFI, e una va cambiata adesso perché dopo costa una sessione: il Wake-on-LAN, senza il quale la macchina che si sospende va risvegliata a mano.

*6. Installare, conservando `/home`.* Sono le fasi 4 e 5, ed è il passo irreversibile. Il presidio contro l'unico rischio reale, l'errore umano nella selezione delle partizioni, è già in posizione: la copia di sicurezza di `/home` esiste su una macchina diversa ed è verificata.

*7. Ricostruire l'ambiente.* Sono le fasi da 6 a 9, cioè catena audio, Wine, programmi e licenza, strumenti nativi. Un avviso che vale più della sequenza: le fasi 7 e 8 sono state corrette il 2026-09-07 per ADR-016, e chi eseguisse una versione precedente otterrebbe un ambiente in cui Akabak non parte, perché l'architettura `i386` va dichiarata e non evitata.

*8. Igiene e chiusura.* Sono le fasi 10 e 11, cioè politica di aggiornamento, sospensione e accesso remoto, chiave SSH, indirizzo stabile, e la fotografia finale da confrontare con quella iniziale.

Restano fuori da questa sequenza le voci a bassa priorità che non dipendono da essa e non la bloccano: PA-002 sulla licenza di Ramsete, PA-003 sulla propagazione al template, PA-004 sul disco `G:`. Si affrontano quando capita l'occasione, non in un ordine.

## Stato corrente e archivio, 16 dicembre 2026

Le ventidue azioni aperte o differite sono raccolte sotto; ventuno azioni concluse conservano il testo nell’archivio finale. Il criterio è l’ultimo riscontro, non la prima formulazione storica della voce. Il manifest di MS-413 conserva le impronte dei quarantatre corpi originali e verifica che nessuno sia perso nel riordino.

Il tutor è sospeso per ADR-070 ed esce dall’agenda di sviluppo attiva. Adozione, configurazione e decisione restano in memoria, timeline e approfondimenti 15/17. Nessuna unità è stata erogata o superata. Le verifiche fisiche restano sospese come dichiarato sopra.

## Azioni aperte o differite

## PA-003 - Propagare al template le correzioni trovate qui

Stato corrente al 16 dicembre 2026: le ventidue lezioni L-001 a L-022 sono ricevute e versionate nel template dal 15 dicembre. Restano distinti i requisiti generici storici di ingestione DOCX con formule, lingua OCR e selezione incrementale degli estratti, oltre alla verifica degli altri casi e alla distribuzione manuale. Questi residui del template non riaprono la consegna nominale dei monitor. MS-412/413 conserva i riscontri; la cronologia seguente resta consultabile.

### Cronologia conservata


Voce aggiunta il 2026-10-06 con MS-218. Lo strumento generico `lavoro-a-lotti/tools/estratti-lotto.py` del template sceglie i documenti con `--salta`, che non basta quando la cache cresce durante il lavoro. Va aggiunta, solo in aggiunta, un'opzione che escluda i documenti già lavorati riconoscendoli da un'impronta del contenuto, come fa `--nuovi` qui.

Voce aggiunta il 2026-10-06. Il commit nel template della sola misura del lotto 4 è stato fermato due volte dal controllo `sync-readme` prima del commit. La causa non era quel file: una sessione precedente, ormai chiusa, aveva lasciato non committato il pacchetto nuovo `verifica-link`, insieme al `README.md` aggiornato, a `PACKAGES.md` e a `chiudi-sessione`. Il controllo vedeva quindi l'indice del `README.md` in stage diverso da quello sul disco. Il lavoro lasciato è additivo e completo, e la soluzione proposta all'utente è un commit unico di tutto con `git add -A`. Il controllo non rallenta i progetti istanziati: gira solo nel template, e ferma un commit quando l'indice dei pacchetti è incoerente.

Voce aggiunta il 2026-10-06 con MS-216. `check-eol.py` conta le fini riga `CRLF` e `LF` ma non segnala le sequenze di due ritorni a capo seguiti da un a capo, né i ritorni a capo isolati, che uno script di sostituzione può produrre senza che nessun altro controllo se ne accorga. Nel template lo strumento va esteso con questi due casi, solo in aggiunta.

Voce aggiunta il 2026-10-06 con MS-213. La lezione sul modello adattivo al compito è stata scritta nel template, in `token-economy.md`, nel `README.md` di `lavoro-a-lotti` e nel nuovo `lavoro-a-lotti/tools/estratti-lotto.py`, insieme alla lezione sulla passata di stile nei registri nel `README.md` di `operations-log`. Il commit del template lo fa l'utente. La propagazione ai progetti, a partire da `E:/lettore-doc`, la decide l'utente.

Voce aggiunta il 2026-10-06 con MS-211. La regola `documenti-personali.md` di ADR-042 è stata scritta nel template, in `E:/template-claude-developing/.claude/rules/`, insieme alla sua riga nell'albero del `README.md`. Non è ancora committata: il commit del template lo fa l'utente. Restano da portare nel template anche l'esclusione negli strumenti, cioè un modulo come `tools/privato_esclusi.py` letto da `doc-ingest.py`, e il caso nella procedura di inizializzazione che crea il file locale degli schemi.

Data di apertura: 2026-09-04. Stato: aperta su due voci su cinque, riscritta sui fatti il 2026-09-12.

Che cosa va fatto. Portare al progetto `template-claude-developing` le correzioni nate qui, così che non vadano perdute alla prossima istanziazione. La voce è stata riscritta il 2026-09-12 perché tre delle quattro correzioni originali erano già state fatte nel template da una sessione che ha lavorato là, e continuare a elencarle come aperte avrebbe fatto rifare lavoro fatto.

Chiusa il 2026-09-09, nel template e non qui. La ripropagazione degli strumenti tipografici nel pacchetto `fix-typography`, che era rimasto indietro rispetto alle copie in `tools/`: il confronto del 2026-09-12 mostra che nel template la copia alla radice e quella nel pacchetto sono ora identiche per tutti e cinque i file, quindi lo sfasamento non esiste più. Chiusa anche l'incoerenza fra le regole di prudenza di `fix-accents.py` e `fix-missing-accents.py`, che corrompeva le forme elise nei file di codice: la versione nuova di `fix-accents.py` porta una funzione dedicata, `togli_residuo`, che rimuove l'apostrofo rimasto dopo una vocale già accentata e lo conta in una voce propria delle statistiche, cioè dichiara quante volte ha riparato invece di quante volte ha convertito.

Conseguenza per questo progetto, ed è il motivo per cui la voce ha prodotto lavoro invece di essere solo aggiornata. Il progetto era rimasto indietro rispetto al template su quattro strumenti su cinque, e le sue copie portavano ventidue apostrofi orfani prodotti proprio dal difetto che il template ha poi corretto: nove in `tools/fix-dashes.py`, due in `tools/md-unwrap.py` e gli undici corrispondenti nelle copie sotto `.claude/templates/`. Adottando le versioni del template le ventidue occorrenze sono sparite, verificato con una ricerca dedicata. Il racconto è in MS-091.

Compiuta sul disco del template il 2026-09-17, e riscritta perché poggiava su un fatto falso. La negazione nel `.gitignore` che rende versionabili i modelli `_notes` sotto `.claude/templates/` è stata aggiunta al template, ma la motivazione con cui questa voce la chiedeva era sbagliata: diceva che chi clona il template non riceve `DIARIO.md`, `RESOCONTO.md`, `RESUME-PROMPT.md` e `TEST-CHECKLIST.md`, mentre `git ls-files` li elenca tutti e quattro come tracciati, perché un pattern del `.gitignore` governa i soli file non tracciati e quei modelli erano entrati nella storia prima che la regola esistesse. La negazione resta giusta con una motivazione diversa, cioè prevenire il caso futuro: un modello aggiunto domani sotto quel percorso sparirebbe in silenzio e `git add` lo rifiuterebbe senza `-f`. Il ritiro e la misura sono in MS-130.

Chiusa il 2026-09-17, e non da questo progetto. La correzione di stile nella skill `studio-didattico` è caduta da sé: il template ha risolto la stessa questione togliendo l'enfasi invece di convertirla in corsivo, il che rispetta la regola allo stesso modo, e la copia qui è stata allineata a quella forma. Non resta nulla da propagare su questa voce.

Compiuta sul disco del template il 2026-09-17, nata lo stesso giorno. La quinta causa nella sezione sul contesto di shell di `git-commands-format.md`, cioè la macchina. Le quattro cause che il template elenca riguardano tutte lo stato di una shell su un computer dato, e nessuna copre il caso in cui il blocco venga incollato su un computer diverso da quello per cui è stato scritto: un alias SSH è una riga nel file di configurazione di una singola macchina e non una proprietà della rete, quindi un blocco che lo nomina è eseguibile su una macchina sola e il suo nome non lo dice. Il caso è stato osservato qui il 2026-09-17 ed è registrato in MS-126; il paragrafo è già scritto nella copia di questo progetto e va portato là. Nel passaggio l'alias concreto è diventato un segnaposto, perché il template non deve nominare la macchina di un singolo progetto e un esempio con un nome reale invita a copiarlo invece che a sostituirlo. Come le altre due voci, resta da committare e da unire: il template è sul ramo `pacchetto-allineamento`.

Aperta il 2026-09-21, ed è il completamento della voce precedente più che una voce nuova. La quinta causa portata al template il 17 settembre prescrive che un blocco contenente `ssh` dichiari di essere per la macchina di partenza, e quella prescrizione è stata rispettata il 2026-09-21 mentre l'errore accadeva ugualmente: il blocco era per la postazione, la prosa accanto lo diceva, e l'utente lo ha incollato in un terminale già aperto sulla macchina di destinazione, dove l'alias non esiste. Il pezzo mancante è che una dichiarazione scritta accanto al blocco non viaggia con il blocco, perché chi copia copia il riquadro e non il paragrafo che lo precede, ed è la stessa ragione per cui la terza causa prescrive di mettere il `cd` dentro il blocco invece di scriverlo in prosa.

Il testo da portare al template dice due cose. La prima è che, quando il lavoro si svolge su una macchina remota, la forma predefinita da consegnare è quella che si esegue su quella macchina, senza `ssh`, perché è la forma che funziona nel terminale dove il lavoro accade; la forma con `ssh` si consegna soltanto quando chi esegue ha dichiarato di trovarsi sulla macchina di partenza, e non per difetto. La seconda è che, quando la forma con `ssh` serve davvero, la dichiarazione della macchina va dentro il blocco come commento sulla prima riga, così da viaggiare con ciò che si copia. Il caso è registrato in MS-152, e come le altre voci di questa pendenza si chiuderà con una unione e non con un commit.

Aperta il 2026-09-21, come candidata e non come presidio già progettato, ed è la terza voce nata dalla stessa giornata. Nessun controllo verifica che un fronte operativo abbia prodotto la propria pagina prescrittiva. La regola che la impone è arrivata il 2026-09-17, la catena di controlli prima di un commit conta sette comandi e nessuno di essi la guarda, e il caso reale è che il fronte della catena audio è rimasto quattro giorni senza pagina senza che nulla lo segnalasse: la lacuna è stata colta il 2026-09-21 scrivendo MS-156, cioè per iniziativa e non per misura. È la stessa forma del buco che `check-copie-modelli.py` ha chiuso lo stesso 17 settembre, dove due esemplari dello stesso strumento non avevano nulla che li tenesse insieme, e ha la stessa conseguenza: il difetto non si manifesta qui ma nel prossimo progetto allineato, che riceve una prescrizione senza il presidio che la rende osservabile.

Perché va dichiarata candidata. Che cosa conti come fronte operativo è un giudizio e non un fatto leggibile dal disco, e un controllo che deve giudicare produce falsi positivi, che è il modo documentato in cui un presidio si impara a ignorare. La forma diretta, cioè chiedere se ogni fronte abbia la sua pagina, non è implementabile per questa ragione. La forma indiretta che ha qualche speranza di funzionare è segnalare quando un microstep nuovo nomina comandi eseguiti su una macchina e nessuna pagina sotto `docs/` risulta toccata nello stesso commit, con la possibilità di dichiarare l'eccezione dentro il microstep stesso, come già avviene per il legame con la fase del progetto quando la fase non c'è. Resta da decidere se il posto giusto sia un controllo nella catena oppure un hook di commit, e la decisione appartiene al template perché là vive la regola. Il caso è registrato in MS-157.

Aperta il 2026-09-22, come constatazione e non come correzione già progettata. Il presidio `check-copie-modelli.py`, nato qui e portato al template, confronta il modello di un pacchetto con la sua copia istanziata dentro lo stesso repository, e per costruzione non può accorgersi che i due esemplari siano indietro entrambi rispetto al template. Il caso reale è del 2026-09-22 ed è in MS-164: il modello di `hooks-starter` qui presente portava tre hook su sette con README e frammenti divergenti, e il controllo riportava quindici copie allineate e zero divergenti, perché la copia istanziata non esisteva e non c'era nulla da confrontare. Il verso discendente resta quindi scoperto da qualunque controllo interno al progetto, ed è la stessa asimmetria che MS-127 aveva enunciato in astratto. La forma di un presidio possibile non è ovvia e va decisa nel template, perché richiede di conoscere il percorso del template da dentro un progetto istanziato, che oggi nessun file dichiara.

Non aperta e non chiusa, perché il confronto non l'ha decisa. La gestione dei percorsi cross-disco nei tre strumenti tipografici, diagnosticata in MS-014: il confronto per occorrenze degli idiomi rilevanti dà lo stesso numero nelle due versioni, quindi l'aggiornamento non l'ha né introdotta né tolta. Va verificata con un caso minimo su due lettere di unità diverse prima di dichiararla in un verso o nell'altro, e il caso minimo è già descritto in MS-014.

In corso, e va verso il template, aggiunta il 2026-09-14 ed eseguita in parte lo stesso giorno. Il registro dei microstep, cioè `docs/OPERATIONS-LOG.md` con la sua convenzione, non esisteva nel template: una ricerca su `PROJECT-SYSTEM.md` non trova alcuna occorrenza né di `OPERATIONS-LOG` né di `microstep`, mentre la forma `append-only` vi compare per `memory/progress.md` e per il registro delle decisioni. È quindi un pattern nato qui, e risolve un problema che i file di memoria del template non coprono, cioè il tracciamento dell'intervento singolo con la sua verifica e il suo esito. È stato quindi creato nel template come pacchetto opzionale `operations-log`, con README, modello del registro, modello della pagina di tracciabilità e riga nel catalogo `PACKAGES.md`, comprese le due regole aggiunte lo stesso giorno, cioè la dichiarazione del legame con lo scopo del progetto e l'indice delle voci superate. È MS-098.

Resta aperta la parte che non dipende da questo progetto: il commit nel template. Il `git status` di quel repository, letto il 2026-09-14, riporta ventidue file modificati e quattro non tracciati, tutti non committati, e fra essi ci sono proprio i file da cui MS-091 ha preso le versioni nuove. Ne discende una correzione di lettura di MS-091: il template è avanti sul disco e non nella storia di git, quindi chi lo clonasse oggi non riceverebbe né la regola `chat-non-e-memoria.md`, né la riparazione degli apostrofi orfani, né i due pacchetti, né il registro dei microstep. Il quadro è stato precisato il 2026-09-14 in MS-099, leggendo il `git status` completo: il template non è su `main` ma sul ramo `pacchetto-allineamento`, allineato con il proprio remoto. Ne segue che la propagazione non si chiude con un commit ma con una unione, perché anche una volta committati quei file resterebbero su un ramo di lavoro e non raggiungerebbero chi clona il template.

Aperta il 2026-09-30, ed è un difetto dello strumento di allineamento e non di questo progetto. `allinea-tutti.ps1` scrive in ogni progetto il marcatore `.claude/allineamento-template.json` alla riga 356 con `ConvertTo-Json`, che sotto Windows PowerShell separa le righe con `CRLF`, e vi accoda un `` `n `` nudo: il file esce con sei fini riga `CRLF` e una `LF`, e `check-eol.py` lo segnala come misto a ogni tornata. Qui è stato rinormalizzato a mano in MS-165, ma la tornata successiva lo riprodurrà, e lo stesso accade in ogni progetto allineato dallo stesso strumento. La correzione nel template è accodare `` `r`n `` invece di `` `n ``, oppure normalizzare l'intera stringa prima di scriverla; la seconda forma resiste anche a un cambio di versione di PowerShell, che sotto PowerShell 7 separa con `LF`.

Aperte il 2026-09-30, tre constatazioni su `chiudi-sessione.ps1` e su `md-unwrap.py` nate dal primo uso di `chiudi` in questo progetto, raccontate in MS-166. La prima: lo script riconosce il bundle da `.claude/templates/PACKAGES.md` insieme a `.claude/PROMPT-nuovo-progetto.md`, e il secondo file può essere stato importato da un progetto, come qui con l'impianto del 2026-09-04. In quel caso lo script attiva controlli e opzioni del template e ferma ogni commit. Un criterio che non dipenda da un file copiabile sarebbe per esempio l'assenza di `.claude/allineamento-template.json`, che esiste soltanto nei progetti allineati. La seconda: `md-unwrap.py --only-tracked` legge l'indice e conta come saltato, con uscita 2, un file tracciato e cancellato dal disco, quindi una cancellazione non ancora registrata ferma la chiusura. La terza: in un progetto `chiudi` esegue soltanto i controlli generici trovati sotto `tools/`, e salta quelli propri del progetto che il suo `CLAUDE.md` prescrive, qui `sync-ambiente.py`, `check-pending-actions.py`, `check-copie-modelli.py` e `test-tipografia.py`. Serve un modo in cui un progetto dichiari i propri controlli, per esempio un elenco in un file letto dallo script.

Aperte il 2026-09-30, tre constatazioni sui pacchetti istanziati in MS-167. La prima: il README di `memoria-di-progetto` chiede di adattare le costanti in testa a `lint-memoria.py`, ma due dei valori da adattare, i prefissi del codice e la data di adozione, sono scritti dentro `main()`, e il controllo sui pendenti chiusi legge soltanto registri in tabella; inoltre `check-copie-modelli.py` non dichiara `lint-memoria.py` fra le copie che divergono per mestiere, quindi ogni progetto che lo adatta riceve una segnalazione perpetua. Qui la dichiarazione è stata aggiunta nelle due copie locali, e va portata nel template. La seconda: l'elenco `dashes-exclude.txt` del pacchetto `fix-typography` non esclude `costruisci-timeline.py`, le cui espressioni regolari contengono di proposito il trattino en, quindi ogni progetto che adotta `timeline-progetto` si vede fallire `fix-dashes.py --check`. La terza: `costruisci-timeline.py` legge la data di un microstep solo dal campo `Data:`, e il modello `operations-log` del template non lo chiede, quindi un registro nato da quel modello produce una linea temporale che omette in silenzio tutte le sue voci.

Aperta il 2026-09-30, MS-169. L'hook `md-unwrap-auto` del pacchetto `hooks-starter` dichiara di toccare soltanto i file dentro la radice del progetto, ma non lo verificava: una modifica fatta da una sessione di questo progetto a un file `.md` di un altro repository ne ha riavvolto l'intero README. La correzione, cioè il confronto del percorso pieno con la radice in entrambe le varianti, è fatta qui nella copia attiva e nel modello locale, identici, e va portata nel template.

Aperta il 2026-10-01, MS-174. Il segno P4 di `lint-prosa.py` del pacchetto `anti-slop` conta come elenco qualunque sequenza della forma «A, B e C» con elementi di una o due parole, e quindi anche un confine di frase o un'apposizione seguiti da una congiunzione, per esempio «a valle, cioè X e X» o «l'esito atteso, si ferma e si». Su undici documenti di questo progetto le corrispondenze a tre elementi erano 110, e 61 non erano elenchi. La prevalenza delle terne che lo strumento segnala è quindi in buona parte un prodotto della misura: la correzione da portare nel template è escludere le corrispondenze il cui primo elemento è introdotto da una virgola di inciso, o che contengono parole funzionali come «cioè», «si», «è», «con» o «dove», e aggiungere alle prove interne un caso negativo per ciascuna forma.

Aperta il 2026-10-01, MS-179. `check-eol.py` del template escludeva `_notes`, `node_modules` e le fixture ma non `.venv`, quindi un progetto con un ambiente virtuale Python riceveva segnalazioni sui file delle librerie installate. La correzione, cioè `.venv` e `venv` fra le cartelle escluse, è fatta qui nelle due copie identiche e va portata nel template. Compiuta il 2026-10-02 con MS-189: il modello del template porta ora `.venv` e `venv` e, in più, rispetta il marcatore `.md-unwrap-ignore` come materiale esterno da non controllare, una regola nata qui quando il vault di ricerca ha ricevuto 4039 file copiati tali e quali; le tre copie sono identiche e la modifica nel template resta non committata.

Aperta il 2026-10-05, MS-191. `doc-ingest.py` del template converte i `.docx` con markitdown, che scarta le equazioni di Word: in un `.docx` di appunti con 2491 equazioni il testo convertito non ne conservava quasi nessuna. pandoc le porta in LaTeX. Qui la correzione vive in `tools/converti-fonti.py`, per non far divergere la copia del modello; nel template va decisa la forma, cioè pandoc come motore dei `.docx` in `doc-ingest` quando è installato, e va aggiunto all'OCR il parametro della lingua, che oggi manca e lascia Tesseract in solo inglese.

Criterio di completamento. Le voci aperte risultano presenti nel template, verificate con un confronto e non con un ricordo, e questa voce si chiude dichiarando la data. La verifica non decisa produce invece un microstep con il suo esito.

Perché non si fa da qui e subito. È una modifica a un altro repository, quindi è una decisione dell'utente su quel progetto, e va fatta aprendo una sessione là invece di scrivere da qui: la direzione di propagazione del blocco dell'ambiente è unidirezionale per scelta, e lo stesso principio vale a maggior ragione fra un progetto e il template da cui discende.

Voce del 2026-10-06, da MS-207: la lezione sulla classificazione a etichette chiuse con un modello economico è scritta nel template, con il validatore `lavoro-a-lotti/tools/valida-etichette.py`, ed è da committare là; ai progetti arriva con la passata `allinea-tutti`, sospesa per scelta dell'utente. Da MS-191 resta da portare al template anche la conversione dei `.docx` con pandoc, che conserva le formule.

## PA-004 - Ispezionare il disco G: e il materiale EASE Focus 3.1.10 del workshop K-array

Data di apertura: 2026-09-07. Stato: *aperta, bloccata*.

Che cosa va fatto. Collegare il disco `G:` e ispezionare il percorso `G:\LIBRARY\LOUDSPEAKERS & ELECTROACOUSTIC\K-ARRAY WORKSHOP\EASE Focus (k-array)`, per stabilire che cosa contenga, se vada trasferito sulla macchina e se contenga materiale non presente altrove.

Da dove viene. In entrambe le copie del corredo, sul Desktop e su `J:`, esiste un collegamento chiamato `EASE_Focus_v3.1.10 (k-array) - collegamento.lnk` al posto della cartella. La lettura del collegamento ha rivelato il percorso di destinazione, che sta su un disco `G:` mai menzionato prima in nessun documento di questo progetto. Il disco non risultava fra le unità montate al momento della verifica, quindi il contenuto non è stato ispezionato.

*Avvertenza sulla lettera, aggiunta il 2026-09-08.* La lettera `G:` non identifica quel disco e non va usata come se lo facesse. Il 2026-09-08 è stata assegnata a una chiavetta Kingston DataTraveler da 57,7 GB collegata per preparare il supporto di installazione, che con il materiale del workshop non ha nulla a che vedere: Windows assegna la prima lettera libera, quindi la stessa lettera indica dispositivi diversi in momenti diversi, e lo stesso dispositivo può presentarsi con lettere diverse. Ne segue che il criterio di riconoscimento del disco cercato è il *contenuto*, cioè la presenza della cartella `LIBRARY` con il percorso completo indicato sopra, e non la lettera. Vale anche per lo strumento di controllo: trovare quel percorso su una lettera è una conferma, non trovarlo significa soltanto che quel dispositivo non è collegato adesso, e la lettera occupata da qualcos'altro non è un indizio di nulla.

Che cosa si sa e che cosa non si sa. Si sa dove punta il collegamento, e si sa dal documento sorgente che il pacchetto della 3.1.10 comprendeva l'installer InstallShield, i due servizi di database AFMG, una cartella di dati, una cartella di configurazione predefinita e una cartella di esempi ed esercitazioni con un progetto di workshop e due GLL, cioè `Concert_v10.gll` e `KS5_v4.gll`. Non si sa se il contenuto su `G:` corrisponda a quella descrizione, né se contenga altro.

Perché la priorità è bassa. La versione da installare è la 3.1.260, per le ragioni discusse in `docs/30-stanza/30-modellazione-e-simulazione.md`: la 3.1.10 e la 3.0.18 sono superate, i file GLL sono retrocompatibili, e tre versioni dello stesso programma in tre prefix sono manutenzione senza ritorno. Il materiale del workshop ha però un valore residuo che vale nominare, cioè i progetti di esempio e i due GLL, che sono materiale didattico e non installazione.

Il criterio di completamento. Un inventario del percorso su `G:`, la decisione se trasferire qualcosa e, se sì, il suo ingresso nel manifest di trasferimento.

Nota metodologica. Questa voce nasce da una inferenza sbagliata corretta: si era concluso che il contenuto della 3.1.10 vivesse sul solo SSD, mentre il collegamento è identico su entrambe le copie e punta a un terzo luogo. La lezione operativa è che un collegamento va letto, non interpretato dal nome: due minuti di lettura del file hanno sostituito una supposizione con un percorso esatto.

## PA-010 - Verificare che i file personali siano tutti sulla macchina, prima di cancellarli altrove

Data di apertura: 2026-09-09. Stato: aperta e dormiente dal 2026-10-01: l'utente ha dichiarato che non ha in programma alcuna cancellazione, quindi l'inventario non si fa finché una cancellazione non viene decisa da lui. Nessuna copia esterna si cancella in ogni caso senza il suo permesso, secondo il vincolo di `CLAUDE.md`.

Che cosa va fatto. Prima di cancellare qualunque copia di materiale personale che oggi vive fuori dalla macchina Ubuntu Studio, cioè sulla postazione Windows, sull'SSD esterno `J:` o sul disco `G:` non ancora ispezionato, va accertato che il corrispondente sia presente e integro dentro `/home/<utente-studio>`. La verifica riguarda i file di lavoro personali e non il solo corredo software, quindi comprende i progetti Ardour, il materiale di acustica della stanza, i simulatori, i documenti sciolti sulla scrivania e tutto ciò che l'utente riconosce come proprio.

Perché conta, ed è una richiesta esplicita dell'utente. Il 2026-09-09 la reinstallazione ha conservato `/home` e la scrivania si è ripresentata con i suoi contenuti, il che rende naturale concludere che non manchi nulla. Quella conclusione non è verificata: si è osservato che le icone della scrivania ci sono e che `~/electroacoustics` conta 281 file per 728 MB come documentato, che sono due controlli su un perimetro molto più ampio. Cancellare una copia esterna sulla base di una impressione visiva è esattamente il genere di passo che non si può annullare.

Condizione di sblocco. Nessuna condizione esterna impedisce la verifica in sé, che si può fare adesso via SSH. La cancellazione delle copie esterne, invece, dipende da questa verifica e non va anticipata. La voce resta aperta finché l'inventario non è fatto e confrontato.

Criterio di completamento. Esiste un confronto documentato fra il contenuto personale delle copie esterne e quello di `/home/<utente-studio>`, fatto per impronta del contenuto e non per dimensione occupata, dato che il tranello del `du -sh` è già costato una inferenza sbagliata in MS-024. Da quel confronto risulta un elenco esplicito di ciò che esiste solo fuori dalla macchina, e ogni voce di quell'elenco è stata trasferita oppure dichiarata volutamente non trasferita.

Nota sul software. La richiesta dell'utente comprende anche l'utilizzo del software, cioè non soltanto i file di dato ma la loro apribilità: un progetto Ardour o un modello Akabak conservato senza il programma che lo apre è un archivio e non un materiale di lavoro. La verifica va quindi estesa a quali formati restano leggibili sulla macchina dopo la ricostruzione dell'ambiente delle fasi da 6 a 9.

## PA-012 - Scegliere l'interfaccia audio, che serve a due progetti e non a uno

Data di apertura: 2026-09-09. Stato: aperta.

Voce aggiunta il 2026-10-06 con MS-223. Con ADR-045 l'interfaccia può fare anche da convertitore dei monitor attivi, se ha quattro uscite analogiche indipendenti: la ricerca è in `docs/60-dsp/54-amplificazione-e-dsp.md`, e consiglia il Behringer UMC404HD con la misura del fruscio al tweeter prima di confermare. La scelta chiude insieme questa voce e PA-024. Il 2026-10-06 l'utente ha scelto la candidata, il UMC404HD, da confermare con la misura del fruscio al tweeter: è ADR-046. Resta da aggiornare la stessa voce nel progetto gemello, in una sessione aperta lì.

Che cosa va fatto. Scegliere e acquisire l’interfaccia audio per la registrazione multitraccia con Ardour, l’ascolto a quattro vie e la misura su Ubuntu Studio. La PA-001 del precedente repository confluisce in questa voce. Il [confronto dei candidati](home-recording/20-catena-di-ingresso.md) conserva requisiti, topologie e fonti del 30 settembre.

Perché conta qui. La fase 8 di questo progetto misura i diffusori costruiti, e una misura acustica richiede un ingresso microfonico con alimentazione phantom per un microfono XLR calibrato, che la scheda integrata `ALC887-VD` non ha. Senza interfaccia la fase 8 non è eseguibile in quella forma, e la scelta del microfono resta bloccata a monte: `docs/30-stanza/20-misura-stanza.md` conclude a favore di un XLR calibrato individualmente soltanto sotto la condizione che l'interfaccia esista, e dichiara che in sua assenza l'UMIK-1 USB sarebbe la scelta giusta senza discussione. Le due decisioni sono quindi in sequenza e non in parallelo.

I due vincoli fissati dall'utente il 2026-09-09, e vanno trattati come requisiti e non come preferenze. Il primo è che l'interfaccia funzioni come dispositivo di classe audio, cioè che il kernel Linux la riconosca senza driver proprietari: elimina la classe di problemi peggiore su questa piattaforma, dove un produttore che rilascia driver solo per Windows e macOS rende l'hardware inutilizzabile a ogni aggiornamento di kernel. Il secondo è che la stessa interfaccia regga anche le misure di questo progetto, non solo la registrazione, quindi serve almeno un ingresso microfonico con phantom a 48 V e una qualità di conversione dichiarata dal produttore.

Due vincoli che l'utente ha esplicitamente non fissato, e la loro assenza va registrata perché altrimenti verrebbe riempita per ipotesi: il numero di ingressi simultanei necessari, che è il parametro che elimina più modelli di ogni altro, e un tetto di spesa. Nessuno dei due va assunto: vanno chiesti quando la valutazione si apre.

Un fatto storico da non ripetere. Le versioni precedenti della documentazione dichiaravano come dato di fatto che la macchina possedesse una Focusrite Scarlett 2i2 di seconda generazione, e l'affermazione derivava da un file alla radice contenente il solo indirizzo della pagina di download dei driver. L'utente possiede quella interfaccia ma non la impiega in questo progetto. Il ritiro è in MS-079, e la lezione operativa per questa voce è che l'inventario dell'hardware si scrive da ciò che si osserva sul bus, non da un segnalibro.

Condizione di sblocco. Nessuna condizione esterna impedisce la valutazione, che si può fare adesso; l'acquisto dipende dai due parametri mancanti, che sono dell'utente. La voce resta aperta finché l'interfaccia non è scelta.

Criterio di completamento. Esiste un documento nel progetto gemello che confronta un numero limitato di candidati sui due vincoli dichiarati, con la verifica esplicita del supporto di classe audio su Linux fatta su fonte primaria e non su un forum, e la scelta è registrata come decisione architetturale in entrambi i progetti. Dopo l'acquisto, il controllo di uscita della fase 6 di `docs/10-ambiente/installazione-pulita-26-04.md` va riscritto nominando il dispositivo reale, e la scelta del microfono in `docs/30-stanza/20-misura-stanza.md` va promossa da condizionale a decisa.


Requisiti dichiarati dall'utente il 2026-09-21, che cambiano la classe del dispositivo e non solo i suoi numeri. L'interfaccia deve permettere di registrare una batteria elettronica e una chitarra elettrica, e di suonare e mixare dal vivo dentro Ardour basso, chitarra, batteria e voce; l'utente considera inoltre di affiancarle un mixer. La voce nasce quindi rifondata: non è più la scelta di una interfaccia da misura che serva anche a registrare, ma la scelta di una catena di ingresso multicanale di cui la misura acustica è il caso più semplice.

Tre punti tecnici che la valutazione dovrà affrontare e che le comparative comuni saltano. Il primo è l'impedenza di ingresso: una chitarra o un basso con pickup passivi sono sorgenti ad alta impedenza, e un ingresso di linea da qualche decina di kiloohm li carica abbassando la risonanza del pickup e togliendo le alte frequenze; serve un ingresso strumento ad alta impedenza, tipicamente attorno a un megaohm, ed è un requisito che elimina molti dispositivi. Il secondo è il numero di ingressi simultanei, che la lista dichiarata porta ad almeno cinque, cioè due per la batteria in stereo più chitarra, basso e voce, e quindi a otto nella pratica: una interfaccia a due ingressi, che sarebbe perfetta per la sola misura acustica, è esclusa. Il conto cambia se il modulo della batteria elettronica espone una uscita USB multitraccia conforme alla classe audio, nel qual caso non occupa alcun ingresso, e il modello del modulo va quindi accertato prima di contare. Il terzo è la topologia, che sono tre strade distinte: una interfaccia multicanale con il missaggio dentro Ardour, un mixer analogico che somma verso due canali di una interfaccia semplice, oppure un mixer digitale che è anche interfaccia multicanale. La seconda costa meno e perde la registrazione separata delle tracce, quindi la possibilità di correggere un bilanciamento dopo; la terza dà i fader fisici e le tracce separate insieme, ed è quella su cui il vincolo di conformità alla classe audio pesa di più, perché molti mixer digitali dipendono da driver che su Linux non esistono.

Parametri dichiarati dall'utente il 2026-09-21, poche ore dopo l'apertura di questo paragrafo. Gli ingressi simultanei sono otto, scelti con margine sulla lista dichiarata e non al minimo, il che porta la valutazione nella fascia dove i mixer digitali con interfaccia multicanale diventano candidati reali. Non esiste un tetto di spesa dichiarato, quindi la ricerca non ha un filtro di prezzo e deve presentare i candidati per fascia dichiarando che cosa si guadagni salendo, con il rischio, che va accettato consapevolmente, di produrre più candidati e una raccomandazione meno netta. Sul modulo della batteria elettronica l'utente ha chiarito il 2026-09-21 che lo strumento non è ancora stato acquistato, e questo cambia la natura del problema invece di lasciarlo aperto: il modulo non è un vincolo da subire ma una variabile da progettare insieme all'interfaccia.

La conseguenza è che le due scelte si condizionano e vanno fatte insieme. Un modulo che esponga una uscita USB audio multitraccia conforme alla classe audio manda al computer i singoli pezzi della batteria su canali separati senza occupare alcun ingresso dell'interfaccia e senza driver proprietari; con un modulo così gli ingressi dell'interfaccia restano tutti liberi per il resto, e la batteria si registra per pezzi invece che in stereo già sommato, che è la differenza fra poter rifare un bilanciamento dopo e non poterlo fare. Un modulo con le sole uscite analogiche ne consuma due e consegna la batteria già mixata. Ne segue che la scelta del modulo non viene dopo quella dell'interfaccia: un modulo con USB multitraccia può permettere una interfaccia più piccola, e una interfaccia a otto ingressi rende meno critico il modulo.

Valutazione avviata il 2026-09-30 per decisione dell'utente (MS-170): una ricerca dei candidati per le tre topologie e per i moduli di batteria con uscita USB multitraccia, con la conformità di classe verificata su fonte primaria e ogni fonte registrata come letta o soltanto elencata. Il documento di confronto nasce nel progetto gemello, come il criterio di completamento prescrive, e la voce resta aperta finché l'utente non sceglie. Scritto lo stesso giorno: `E:\home-recording-training-mixing-setup\docs\20-catena-di-ingresso.md`, MS-172. Dal 2026-10-01 l'acquisto si fa alla fine insieme agli altri, per ADR-027, e i prezzi vanno riletti in quel momento. La raccomandazione della ricerca è la topologia A con la Focusrite Scarlett 18i20 di quarta generazione, con la RME Fireface UCX II a spesa libera e il TASCAM Model 12 se servono fader fisici; nessun modulo di batteria trovato dichiara insieme conformità alla classe e multitraccia, quindi l'interfaccia si dimensiona sulle uscite analogiche del modulo.

Aggiornamento MS-339. Il confronto del 30 settembre è consultabile nella [catena di ingresso](home-recording/20-catena-di-ingresso.md). La [distinta corrente](70-realizzazione/67-catena-di-riferimento-e-dipendenze-esecutive.md) adotta UMC1820 come base nominale. Al momento della scelta esecutiva si riscontrano compatibilità Hi-Z, numero di ingressi reali, clock, monitoraggio, phantom e vie di uscita. Il report sul gain staging è tracciato come PA-021.

## PA-014 - Decidere la via verso il GLL del monitor, dato che ARTA in modalità dimostrativa non salva

Data di apertura: 2026-09-15. Stato: aperta; ricerca e analisi su file sviluppate il 2026-11-26, MS-321.

Rettifica corrente: [ricerca e procedura](50-progettazione/65-caratterizzazione-aperta-e-dati-di-misura.md) distinguono misura e authoring. Le fonti ufficiali non sostengono la precedente equivalenza fra salvataggio ARTA e creazione GLL, né la gratuità di SpeakerLab. La pipeline locale usa dati aperti senza attendere un GLL. Restano da scegliere e qualificare gli strumenti sull’hardware quando le verifiche saranno riaperte; nessuna licenza da acquistare ora. I paragrafi seguenti conservano il ragionamento storico che ha aperto la voce, superato su questi punti.

Che cosa va fatto. Decidere come si produrrà il file GLL del monitor autocostruito, sapendo che la via attribuita finora a questo compito non è percorribile senza spesa.

Perché esiste. ARTA è shareware, e il limite della modalità dimostrativa è stato misurato il 2026-09-15 invece di essere rimandato: il programma è pienamente funzionante tranne che per il caricamento e il salvataggio dei file, come dichiarano concordi la finestra di avvio e il file `Readme.txt`. Produrre un GLL è esattamente un salvataggio, quindi il ruolo che la documentazione di questo progetto assegna ad ARTA non è esercitabile senza licenza. Non è una limitazione aggirabile con un accorgimento, perché non riguarda che cosa il programma sappia fare ma che cosa gli sia permesso conservare. Il racconto è in MS-116.

Voce aggiunta il 2026-10-06 con MS-210. `chiudi-sessione.ps1` lancia `fix-accents.py`, `fix-dashes.py` e `fix-missing-accents.py` su `.` senza escludere i file ignorati da git, mentre `md-unwrap.py` riceve `--only-tracked`. Così una pagina della wiki locale, che non entrerà mai in un commit, ha fermato il commit di MS-209. Nel template lo strumento va corretto con un'opzione equivalente a `--only-tracked`, oppure con il passaggio dei soli file tracciati, e la correzione va riportata qui con `check-copie-modelli.py`.

Condizione di sblocco. Nessuna condizione esterna la blocca in senso stretto, ma non ha senso deciderla adesso: la fase 8 richiede un diffusore costruito e misurato, che non esiste. La voce si sblocca quando il progetto arriva alla caratterizzazione del prototipo.

Direttiva dell'utente del 2026-09-16, che restringe il campo e va rispettata invece di essere riaperta. La via da cercare è un sostituto gratuito e open source che copra quella funzione, non l'acquisto della licenza. L'acquisto resta l'ultima risorsa, da considerare soltanto se la ricerca di un sostituto, fatta e scritta, mostra che non esiste, e quella dimostrazione va fatta e scritta, non assunta.

Criterio di completamento. La via è scelta e motivata, e le alternative scartate sono nominate. La ricerca parte dagli strumenti liberi che misurano una risposta e ne esportano i dati, e deve chiarire un punto che oggi non è chiaro: se il formato GLL sia producibile soltanto con gli strumenti del suo autore, nel qual caso il sostituto non riguarda la produzione del GLL ma il modo di fare il confronto senza di esso. Distinguere le due cose è la prima cosa da fare, perché cercare un sostituto per una funzione che nessuno strumento libero può svolgere sarebbe tempo perso.

Che cosa non va fatto adesso. Comprare la licenza in anticipo perché sembra la via più semplice. Il programma serve alla fine del progetto, i prezzi e le versioni cambiano, e una licenza acquistata oggi per un uso fra molti mesi è denaro immobilizzato su una scelta non ancora istruita.

Aggiornamento locale del 21 dicembre 2026, MS-422. Implementata la [somma in campo vicino](70-realizzazione/70c-somma-campo-vicino.md) da sorgenti separate, con riferimenti e geometria dichiarati, fase delle cancellazioni non inventata e banco sintetico concatenato al raccordo. Le ventisette prove e le controprove numeriche qualificano il trattamento su file; acquisizioni e qualifica del prototipo restano sospese. La voce rimane aperta.

Aggiornamento locale del 22 dicembre 2026, MS-423. Il bundle vicino si verifica e si ricalcola senza gli originali, con identità esplicita del manifesto archiviato e compatibilità per i bundle precedenti. Quarantuno prove e banco CLI con originali fittizi assenti; consegna invariata. Integrità e derivazione numerica hanno esiti separati. La qualifica fisica e PA-014 restano aperte.

MS-424 completa il banco sintetico delle due campagne dal campo vicino allo ZIP A24. Ricostruiti entrambi i dataset e dieci curve dirette dalle evidenze archiviate. La [procedura di recupero](70-realizzazione/70c-somma-campo-vicino.md#consegna-delle-due-casse-e-recupero-dallo-zip-a24) elenca gli allegati necessari. Il passo residuo di PA-014 è la scelta e qualifica della catena di acquisizione, seguite dalla verifica sul prototipo.

## PA-020 - Scegliere come rilevare la geometria della stanza, e rilevarla

Aggiornamento del 23 dicembre 2026: il proprietario include ArtCraft e Blender nel lavoro 3D. Si può preparare un banco con quote nominali e stanza fittizia prima del trasloco. SolidCraft su Windows ha già riletto i due STEP A24 e risposto a una prova MCP locale. Il banco successivo deve verificare unità, orientamento e ingombri fino a Blender, poi qualificare l'applicazione ArtCraft necessaria su Ubuntu Studio. Le misure della stanza reale restano da raccogliere. [Preparazione della catena 3D](10-ambiente/arrivo-sulla-rete-di-casa.md#preparare-la-catena-3d).

Data di apertura: 2026-09-21, da una domanda dell'utente. Stato: aperta, con una condizione di sblocco che dipende da un dato non ancora noto. Dal 2026-10-01 il metro laser si compera alla fine insieme agli altri acquisti, per ADR-027; le tabelle B, C, D ed E del protocollo, che chiedono un metro a nastro, restano eseguibili adesso.

Che cosa va fatto. Scegliere fra le quattro vie descritte in `docs/30-stanza/30-modellazione-e-simulazione.md`, eseguire il rilievo della stanza, verificarne la scala con il metro laser, e ricalcare in Blender il modello pulito a poche facce che la fase 2 richiede, con pareti, soffitto spiovente, mobili, schermo, scrivania, seduta e le posizioni candidate dei monitor.

Perché esiste. La pagina della fase 2 prescriveva che cosa il modello debba contenere e con quale strumento si costruisca, e taceva su da dove escano le dimensioni. Il rilievo si fa una volta sola e rifarlo costa quanto farlo, quindi la scelta del metodo va fatta prima e non durante. La sezione che colma la lacuna è stata scritta lo stesso giorno.

Condizione di sblocco soddisfatta il 2026-09-21: il dispositivo è un Samsung Galaxy S25 Ultra con sistema aggiornato. Da qui discende la via, e la scelta merita tre righe perché non è quella che il titolo della voce faceva prevedere.

Il dato sul sensore, promosso da inferenza a fatto il 2026-09-21 con una ricerca. Il Galaxy S25 Ultra non ha un sensore LiDAR né un sensore a tempo di volo dedicato: Samsung ha abbandonato l'hardware di profondità dedicato dopo la serie S20, e sui modelli Ultra successivi la profondità si ricava dall'autofocus laser e dall'elaborazione su più fotocamere. Il dispositivo supporta però l'interfaccia di profondità di ARCore, che è il requisito che le applicazioni di scansione pongono davvero. Le fonti sono nel registro, e resta valida la verifica da trenta secondi sul dispositivo, che costa meno di quanto costi discutere se la fonte sia aggiornata.

L'applicazione scelta, con il motivo della scelta e quello delle esclusioni. Si usa *Scaniverse*, di Niantic Spatial, per tre ragioni che la documentazione del produttore dichiara: i requisiti su Android sono Android 7 o superiore, 4 GB di memoria e il supporto ad ARCore con l'interfaccia di profondità, che questo dispositivo soddisfa; la modalità fotogrammetrica esiste ed è dichiarata per i dispositivi privi di sensore di profondità; e l'esportazione delle mesh comprende OBJ, con elaborazione interamente sul dispositivo, quindi senza crediti né code di rendering. Polycam è esclusa perché il suo piano gratuito esporta soltanto in GLTF e OBJ richiede un abbonamento, e perché il suo supporto Android è dichiarato meno curato di quello iOS. KIRI Engine resta come riserva, con tre esportazioni gratuite a settimana, che per una stanza bastano. RealityScan è esclusa perché è orientata agli oggetti con molta trama e non agli ambienti.

Due accorgimenti pratici che pesano più della scelta dell'applicazione. Il primo rimedia al difetto strutturale della fotogrammetria, cioè che una parete tinteggiata non offre punti riconoscibili e il modello ne esce bucato proprio dove servono le superfici: si attaccano temporaneamente sulle pareti lisce qualche decina di elementi visibili e irregolari, per esempio foglietti adesivi o crocette di nastro di carta, distribuiti e non allineati, e si tolgono dopo. Il secondo è che il soffitto spiovente va inquadrato deliberatamente, perché è la parte che si tende a saltare ed è quella da cui dipende il comportamento modale.

La conseguenza buona è che questo non riporta il caso alla fotogrammetria pura. ARCore ricostruisce la posa della fotocamera combinando le immagini con i sensori inerziali, quindi la scala esce metrica e non arbitraria, e non serve includere un oggetto di lunghezza nota nell'inquadratura. Resta la deriva di scala su una scansione lunga, che è precisamente ciò che la verifica con il metro laser esiste per cogliere.

Il limite specifico di questa stanza, che non vale in generale e che decide quale applicazione usare. Le applicazioni che producono planimetrie modellano una stanza come pareti estruse verticalmente con un soffitto piano: sono le più comode e sbagliano proprio la caratteristica che qui conta, dato che il soffitto è spiovente e la sua pendenza è ciò che distingue il comportamento modale di questa stanza da quello di una scatola. Serve quindi uno scanner che produca una mesh e non una planimetria.

La via scelta è ibrida e non sceglie fra le due. Il telefono cattura la disposizione reale, cioè dove stanno scrivania, schermo, seduta e mobili, che è la parte che a mano costa ore. Il metro laser prende il guscio, cioè le tre dimensioni principali, le due altezze del soffitto spiovente e la sua pendenza, che sono le quote da cui dipendono le frequenze modali. In Blender si ricalca il modello pulito usando la scansione come sagoma e le quote laser come vincoli. Il metro laser resta un acquisto necessario in ogni caso.

La formulazione generale della condizione, che resta valida per un'altra macchina o un altro dispositivo, era la seguente. Sapere quale dispositivo mobile sia disponibile, perché è il dato che decide la via. Serve sapere se abbia un sensore a tempo di volo e se supporti l'interfaccia di profondità di ARCore: senza almeno la seconda, la scansione degrada a fotogrammetria e conviene valutare il rilievo manuale. La condizione originaria, che resta la formulazione generale, era la seguente. Sapere quale dispositivo mobile sia disponibile, perché è il dato che decide la via. Un iPhone o un iPad Pro dal 12 Pro in avanti porta un sensore LiDAR e rende la scansione la via migliore, con scala metrica per costruzione; un dispositivo Android rende la via possibile ma di resa variabile; l'assenza di entrambi lascia la fotogrammetria, che al chiuso è il caso peggiore del metodo, oppure il rilievo manuale con il metro laser. Il metro laser serve comunque in tutti e quattro i casi per la verifica di scala, quindi il suo acquisto non dipende da questa scelta.

Criterio di completamento. Esiste in Blender un modello a poche facce della stanza, tracciato e non importato grezzo; tre o quattro distanze lunghe prese con il metro laser sono state confrontate con il modello e lo scarto è scritto accanto a esso; e le posizioni candidate dei monitor sono nel modello. La verifica di scala va registrata con i numeri, perché una verifica non ripetibile vale quanto una non fatta.

Protocollo scritto il 2026-09-21, ed è MS-158. La parte di questa voce che non richiede la stanza è fatta: `docs/30-stanza/35-rilievo-geometrico.md` porta la convenzione di origine e assi, la sequenza con i suoi due punti fragili, le sei tabelle da riempire e il ricalco in Blender, e i suoi campi sono l'unione di ciò che le fasi 1, 2 e 3 pretendono invece di un elenco plausibile. Ne è emerso il campo che si dimentica, cioè il materiale di ogni superficie, che serve al calcolo di Sabine nella fase 3 e è il solo non ricostruibile dopo essere usciti dalla stanza. Restano due cose e nessuna è documentale: il metro laser, che serve alla sola tabella A, e la verifica da trenta secondi di Scaniverse sul dispositivo. Le tabelle da B a E si possono riempire con un metro a nastro prima che il laser arrivi.

Due criteri aggiunti il 2026-09-21 dopo il primo tratto della verifica sul dispositivo, perché questa voce non contemplava né il caso del dispositivo non supportato né quello dell'esportazione a pagamento, ed è MS-159. Il primo è che l'applicazione parta e offra una modalità di cattura che produca una mesh e non soltanto splat gaussiani, dato che all'avvio propone due esperienze e la nuova dichiara le funzioni di `Classic` come non ancora presenti: uno splat non è una mesh e da esso non si ricavano superfici a cui assegnare un assorbimento. Soddisfatto lo stesso 2026-09-21: il selettore di cattura offre `Mesh`, descritta dall'applicazione come modalità classica con più opzioni di esportazione, accanto a `Splat`. Il secondo è che l'esportazione in OBJ sia disponibile senza pagare; l'account non serve, perché lo dichiara l'applicazione stessa per `Classic`, mentre sull'esportazione nessuna fonte del progetto si pronuncia. Se il secondo criterio cade, cambia l'applicazione e non il metodo, con KIRI Engine come riserva già annotata.

Misurato il 2026-09-21 e registrato in MS-161, con una conseguenza sulla scelta della modalità. L'applicazione offre due modalità di elaborazione, cioè `Area` per fusione di profondità, dichiarata migliore per stanze e spazi, e `Detail` per fotogrammetria, dichiarata migliore per oggetti con trama e raccomandata dall'applicazione. Ne segue che su questo dispositivo la via per profondità esiste e la scansione non degrada a fotogrammetria, il che conferma per misura il supporto all'interfaccia di profondità di ARCore; e ne segue che per la stanza va scelta `Area` e non la raccomandata, perché la raccomandazione vale per l'oggetto tipico e non per un ambiente. La domanda con cui questa voce era nata, cioè se ci fosse una modalità basata su sensore, era mal posta: il sensore dedicato non c'è e una via per profondità c'è comunque.

Via della scansione abbandonata il 2026-09-22 per decisione dell'utente, ed è MS-162. Resta da accertare se l'applicazione non funzioni su quel dispositivo, perché il rimedio identificato non è stato provato e nessun testo di errore è stato raccolto: risulta soltanto che non ha funzionato nei tentativi fatti. La voce non resta bloccata, perché la scansione era un accorciamento e non un requisito, e il rilievo torna alla quarta via della pagina della fase 2, cioè quella manuale, che il protocollo copre già senza modifiche. Cambia però la natura della voce: non attende più una verifica ma un acquisto, cioè il metro laser, e diventa in questo simile a PA-012. I due criteri aggiunti il 2026-09-21 sulla scala e sull'esportazione decadono con la via che li richiedeva e vanno letti come non più pertinenti invece che come non soddisfatti. KIRI Engine resta la riserva annotata, da valutare solo se il rilievo manuale degli arredi si rivelerà più oneroso del previsto.

Un vincolo di ordine, da non invertire. Il modello non va validato prima della fase 1: il suo criterio di validazione è l'accordo fra i modi che l'analisi in Octave prevede e i picchi che la misura in REW mostra, quindi il modello si costruisce adesso e si valida quando la misura esisterà. Costruirlo adesso è comunque giusto, perché non dipende da alcun acquisto ed è l'unico lavoro di progetto eseguibile mentre PA-012 resta aperta.

## PA-021 - Studio della catena di ingresso e report sul gain staging in LaTeX

Data di apertura: 2026-09-21, su richiesta esplicita dell’utente. Metodo disponibile nel [report LaTeX](latex/pdf/gain-staging.pdf), con fonti nominali, ipotesi dichiarate, formule e protocollo di misura. La qualifica resta aperta per i dati delle sorgenti e i riscontri della catena scelta.

Il metodo copre impedenze, livelli, headroom, taratura della scala digitale, rumore e somma sul bus. Il calcolo è ripetibile con `tools/gain_staging.py`. I valori di prova illustrano il procedimento. Per la scelta finale si registrano valori di scheda o misura per ogni apparecchio.

Il banco WAV verifica identità, polarità e scarto temporale delle esportazioni. La [sessione Ardour a cinque tracce](home-recording/README.md#sessione-ardour-a24) è stata generata e riaperta con backend virtuale. Il [confronto del master](home-recording/README.md#dal-banco-a-cinque-wav-al-master-stereo) verifica sul PCM l'instradamento delle playlist, il panorama e i livelli di riferimento. Per chiudere PA-021 servono i collegamenti verificati, la taratura e le misure sui singoli ingressi della catena scelta.

MS-392 rende disponibile il collaudo prima della scrittura del master di banco. La ricevuta include le impronte delle tracce, della sessione e del WAV finale.

Perché esiste. La scelta dell'interfaccia e del mixer non si fa su una tabella comparativa ma su un calcolo, e il calcolo va scritto perché è la parte che si dimentica e che serve di nuovo a ogni cambio di apparecchio. Il gain staging in particolare è la sequenza dei guadagni che determina dove il rumore entra e dove il segnale satura, e si sbaglia in silenzio.

ADR-022 documenta l’adozione del pacchetto LaTeX il 21 settembre 2026. ADR-064 trasferisce il report sul gain staging nell’impianto LaTeX unificato. Il paragrafo seguente conserva la proposta originaria.

Proposta storica del 21 settembre. Il contenuto era assegnato a `home-recording-training-mixing-setup`, perché là vive la valutazione dell'interfaccia e là stanno gli strumenti musicali; questo progetto ne consuma il solo esito relativo alla catena di misura. La proposta è quindi istanziare il pacchetto `latex` nel progetto gemello e tenere qui la voce già prevista dalla roadmap per il report di progetto dei monitor, che ha un innesco dichiarato alle fasi 4 e 5 e non va anticipato. La decisione resta dell'utente e va scritta qui qualunque sia.

Condizione di sblocco. La stessa di PA-012 per la parte di scelta, cioè il numero di ingressi simultanei, il tetto di spesa e il modello del modulo della batteria elettronica. La taratura richiede l’esemplare e il routing di registrazione e ascolto qualificato.

Criterio di completamento. Compilazione LaTeX verificata. Per chiudere la qualifica, documentare i numeri reali della catena scelta e rifare i calcoli. Per ogni livello e impedenza conservare la scheda tecnica o la misura.

## PA-022 - Indirizzo stabile e accesso alla macchina nella rete di casa, dopo il trasloco

Procedura di consegna MS-415: [arrivo sulla rete di casa](10-ambiente/arrivo-sulla-rete-di-casa.md). La prima connessione LAN precede la qualifica del deposito TrueNAS. Indirizzo reale, interfaccia e PC client si riscontrano a casa, conservando i valori nel livello privato.

MS-425 prepara il [riscontro da console](10-ambiente/arrivo-sulla-rete-di-casa.md#riscontro-di-indirizzo-mac-e-gateway) di IPv4, MAC e gateway dell'interfaccia scelta. Sette prove e banco isolato con tre esiti. Lease stabile, identità dell'host e collegamento dal PC effettivo si verificano durante il trasferimento.

MS-426 verifica lo stesso comando con iproute2 reale e corregge la lettura del MAC. Otto prove, inclusa un'interfaccia con solo IPv6. Per il trasferimento seguire la procedura con la CLI corretta o con i comandi manuali.

Data di apertura: 2026-10-01, da una precisazione dell'utente. Stato: aperta, bloccata dal trasloco della macchina.

Che cosa va fatto. Quando la macchina Ubuntu sarà nella rete di casa, dove vivrà, dare all'indirizzo una forma stabile e rifare il collegamento per nome dalla postazione da cui la si raggiungerà.

Perché esiste. La sottofase 10.4 della procedura di installazione prescrive una prenotazione DHCP sul router per l'indirizzo `192.0.2.22` e il MAC `AA:BB:CC:00:00:01`. Il 2026-10-01 l'utente ha precisato che la rete attuale è quella dell'azienda e non quella finale: la macchina andrà a casa. Una prenotazione fatta oggi starebbe su un router che la macchina lascerà, quindi la sottofase non si esegue adesso. Il MAC resta valido, perché è della scheda e non della rete; l'indirizzo e la sottorete cambieranno.

Conseguenza da non dimenticare. L'alias `studio` nel file `~/.ssh/config` della postazione punta oggi a `192.0.2.22`, e con esso ogni comando di questo progetto che dice `ssh studio`. Nella rete di casa quell'indirizzo non varrà più, e va riletto da quale postazione si raggiungerà la macchina, perché la postazione Windows attuale è in azienda.

Condizione di sblocco. La macchina accesa e collegata nella rete di casa.

Criterio di completamento. Una prenotazione DHCP sul router di casa per il MAC `AA:BB:CC:00:00:01`, oppure un indirizzo statico configurato sulla macchina, con l'indirizzo scritto nella procedura; l'alias `studio` aggiornato sulla postazione da cui la si raggiunge; `ssh studio` verificato con la sola chiave.

## PA-024 - Scegliere il modulo di amplificazione e processore per i cabinet attivi, verificandone il software su Linux

Data di apertura: 2026-10-02, da ADR-033. Stato: aperta. La ricerca è fatta il 2026-10-06 con MS-222 ed è in `docs/60-dsp/54-amplificazione-e-dsp.md`, con il criterio dell'utente di costo minimo e soluzione open source; resta la scelta dell'utente, a partire dalla via d'ingresso del segnale. L'acquisto si fa alla fine con gli altri, per ADR-027.

Che cosa va fatto. Scegliere, per ciascun cabinet, due canali di amplificazione e un processore digitale per il crossover, separati oppure integrati in un modulo da montare sul retro. Dimensionare la potenza sugli altoparlanti che la fase 4a sceglierà.

Il vincolo che pesa più degli altri. Il processore si configura di solito con un programma del costruttore, e la macchina di progetto è Linux. Per ogni candidato va accertato, su fonte primaria, come si caricano i coefficienti biquad esportati da VituixCAD: programma nativo per Linux, programma per Windows che giri sotto Wine, configurazione da un'altra macchina, oppure formato aperto. È lo stesso tipo di verifica fatto per l'interfaccia audio in PA-012.

Condizione di sblocco. Nessuna per la ricerca; la scelta definitiva della potenza dipende dagli altoparlanti della fase 4a.

Criterio di completamento. Un confronto scritto dei candidati con le fonti lette, la verifica della configurazione da Linux per ciascuno, la scelta dell'utente registrata come ADR, e la voce nella lista degli acquisti finali.

## PA-025 - Scaricare i PDF delle fonti selezionate per la tesi

Data di apertura: 2026-10-02, da MS-186 e MS-188. Stato: aperta, dipende da un'azione dell'utente. Al 2026-10-05 sono scaricati e registrati otto lavori: i sette non AES con MS-194 e Leach dalla copia dell'autore con MS-195. Restano 20 lavori AES. Il formato `https://aes.org/publications/elibrary-page/?id=N` è provato nel browser dall'utente con MS-195.

Che cosa va fatto. Scaricare con i propri accessi, cioè AES E-Library, IEEE Xplore, ASA e open access, i PDF delle fonti selezionate e salvarli in `research-vault/papers/` con il nome uguale alla chiave. L'elenco aggiornato, con i collegamenti, è la nota generata `research-vault/04-Paper-da-scaricare.md`; dopo ogni gruppo di file si rilancia `python tools/registro-fonti.py`, che li registra con l'impronta in `papers/manifest.json` e li toglie dall'elenco. Poi l'agente verifica ciascun PDF, cioè titolo, autori, sede e pagine, lo promuove a verificata e lo porta in `research-vault/bibliography.bib`. I PDF della libreria JabRef non esistono, come l'utente ha chiarito il 2026-10-02: i paper della libreria che servono alla tesi si aggiungono alla selezione e si scaricano allo stesso modo.

Condizione di sblocco. Nessuna: dipende dall'utente.

Criterio di completamento. Nessuna voce in `04-Paper-da-scaricare.md`, e ogni fonte selezionata verificata o scartata con il motivo.

Il 3 dicembre è stata acquisita e riscontrata l'edizione pubblicata di Müller e Massarani. Le pp. 444 e 452 entrano nel protocollo di misura e nella relazione. Il [manifesto dei paper](../research-vault/papers/manifest.json) conserva l'impronta. La lista generata ha ancora tredici PDF e riporta il residuo dell'acquisizione, distinto dai riferimenti già citati nella relazione.

MS-349 acquisisce anche i due articoli di Toole del 2006 e del 2015. Il [criterio di uscita](50-progettazione/50-progettazione-monitor.md#il-criterio-di-uscita) usa i passaggi riscontrati per definire banda valida, verifica del diffusore e riscontro in ambiente. La lista generata scende a dodici PDF.

MS-350 recupera quattro delle dodici edizioni richieste, con esiti e localizzatori nelle schede di D'Appolito, Olive, Struck e Temme, e Putzeys. Dalla copia su J è stata verificata anche la prima edizione del libro di Toole. Recuperato l'Olson originale del 1951. La ristampa del 1969 mantiene la propria voce in elenco. L'articolo sulla linearizzazione di fase del 1984 è AES 4468, mentre 11899 è il preprint del 1981. Gli otto PDF ancora mancanti sono elencati con il riscontro bibliografico in `fonti-proposte.json`. Il protocollo A24 usa i passaggi già verificati e può essere applicato al prototipo quando saranno riaperte le prove.

## PA-027 - Censimento completo di `J:`, biblioteca delle fonti alla maniera di JabRef, vault su `J:`

Data di apertura: 2026-10-05, da MS-197. Stato: aperta. Forma decisa in ADR-038; il 2026-10-05, con MS-201, biblioteca e vault sono generati su `J:` da `tools/biblioteca.py`, con 8194 fonti e 208 ancora da classificare. Il 2026-10-05 sera, con MS-206, le voci da classificare sono zero e le fonti 7755, con 439 non pertinenti escluse; il 2026-10-06, con MS-208, il materiale sui pedali per chitarra ha un ramo proprio di nove sottogruppi; la rigenerazione del vault attende il disco `J:`. Restano la classificazione dei residui, l'OCR delle scansioni e la decisione dell'utente sui nomi di persona nei file di `J:`.

Che cosa va fatto. Le richieste dell'utente sono tre.
- Analizzare le fonti, oltre a quelle web, controllando tutte le sottocartelle pertinenti di `J:\MAIN` e di `J:\_____da sistemare ancora`. Il conteggio di partenza per cartella è in MS-197.
- Costruire una biblioteca completa, con tutti i paper e i punti presi nel progetto, suddivisa come l'albero dei gruppi di `ELE_Technical_Library.bib`.
- Costruire dentro `J:\MAIN\LOUDSPEAKERS & ELECTROACOUSTIC` il vault completissimo delle fonti che arrivano da tutte le parti.

Condizione di sblocco. Il disco `J:` collegato, la conferma dell'utente su quali cartelle siano pertinenti, e il suo permesso per scrivere il vault su `J:`. Su `J:` nessun file esistente si cancella o si sovrascrive.

Criterio di completamento. Ogni cartella pertinente indicizzata e convertita. La biblioteca generata da uno strumento, con ogni fonte in almeno un gruppo. Il vault su `J:` aperto in Obsidian, con le note delle fonti e i collegamenti ai capitoli della tesi.

Al 3 dicembre il perimetro storico è indicizzato e il primo spoglio GPU è concluso. Il [metodo offline](90-riferimenti/biblioteca-e-vault-fonti.md#lavorare-anche-con-j-scollegato) collega i materiali locali alla lettura nel progetto. Restano la verifica dei passaggi richiesti dalle nuove sezioni e la manutenzione del vault su disco. MS-420 del 21 dicembre conclude un lotto locale sul campo vicino: tre esemplari, lettura mirata, controllo delle formule e aggiornamento della scheda A24. [Risultato e copertura](../research-vault/nearfield-raccordo/brief.md). J assente; tredici PDF protetti esclusi; voce ancora aperta.

## PA-029 - Portare nei progetti di acustica il rimando al vault delle fonti

Data di apertura: 2026-10-05, da ADR-039. Stato: aperta.

Che cosa va fatto. In ciascun progetto attinente all'acustica si aggiunge al `CLAUDE.md`, o alla regola che governa le fonti, il rimando al vault `J:\MAIN\LOUDSPEAKERS & ELECTROACOUSTIC\_VAULT FONTI\` come base bibliografica comune, con la consegna di ADR-039. I candidati, riconosciuti dal nome della cartella su `E:` il 2026-10-05 e da confermare con l'utente, sono `home-recording-training-mixing-setup`, `feature-based_characterization_loudspeakers`, `rodrainaudio-reverse-eng`, `harmonic-tension-vst3` e `thesis`. Il 2026-10-06 l'utente ha aggiunto il progetto della pedaliera analogica per chitarra, ancora da creare, che è PA-030: userà il ramo Guitar and effects engineering. La regola generale va anche al template, come voce di PA-003.

Condizione di sblocco. Una sessione aperta in ciascun progetto, e la conferma dell'utente sull'elenco.

Criterio di completamento. Ogni progetto confermato porta il rimando, e il template porta la regola generale.

## PA-030 - Creare il progetto della pedaliera analogica per chitarra

Data di apertura: 2026-10-06, da MS-209. Stato: aperta, il momento lo decide l'utente.

Che cosa va fatto. L'utente vuole progettare una pedaliera analogica per chitarra completa, dal circuito al PCB fino all'ordine dei componenti, riprendendo il lavoro avviato con un amico. Quel lavoro sta nella cartella `ragionamenti_MUSIC` di `ANALOG (AUDIO) ELECTRONICS`, con gli appunti sugli amplificatori, la pedaliera con un controller MIDI autocostruito e un documento sui pedali e sulle risposte all'impulso. Il progetto si crea dal template come repository a sé, con la sua ricerca bibliografica, che parte dal ramo Guitar and effects engineering del vault su `J:`, dalla pagina della wiki sul TS808 e dal criterio dello stadio per stadio scritto in `research-vault/08-Piano-ricerca-online.md`.

Condizione di sblocco. L'indicazione dell'utente di creare il progetto, e il nome che vuole dargli.

Criterio di completamento. Il repository esiste, istanziato dal template, con il rimando al vault delle fonti di ADR-039 e la prima ricerca bibliografica sul filone dei pedali.

## PA-032 - Ripartire dalla stanza sistemata: misure, modello in Blender e i tre numeri della fase 4a

Aggiornamento 2026-11-17, MS-233 e MS-234: tavolo ST-120 acquistato e montato; proposta in `docs/home-recording/55-proposta-sistema-home-recording.md`. Ripiano superiore nominale 118 × 30 cm e quota 93 cm verificati sulle fonti ufficiali: chiedere soltanto disposizione, schermo e seduta. Il cabinet esplorativo da 23 × 30 cm di base supera la profondità del ripiano se ruotato di 30°; forma e posizione restano da rivedere. PA-036 conserva il seguito operativo.

Data di apertura: 2026-10-06, da MS-226. Stato: aperta, in attesa che l'utente finisca di sistemare fisicamente la stanza.

Che cosa va fatto. Quando i mobili sono al loro posto, la sessione riparte da qui, in quest'ordine. Primo, i tre numeri dei requisiti della fase 4a, cioè distanza d'ascolto, pressione sonora massima al punto d'ascolto e frequenza più bassa, con la posizione possibile dei monitor che la stanza sistemata consente. Secondo, il protocollo con cui l'utente consegna le misure della stanza: che cosa misurare, con quale strumento, in che unità, rispetto a quale origine e in quale formato di file, così che il rilievo geometrico di PA-020 e il modello della fase 2 partano da dati coerenti. Terzo, il lavoro sulla macchina Ubuntu Studio via SSH con l'alias `studio`: la verifica e il setup degli strumenti della catena che lì sono configurabili, a partire da Blender per il modello della stanza, poi Octave con MATAA, REW e gli strumenti sotto Wine già documentati in `docs/10-ambiente/`.

Condizione di sblocco. L'utente comunica che la stanza è sistemata.

Criterio di completamento. I tre numeri scritti nella pagina della fase 4a, il protocollo di consegna delle misure scritto come pagina prescrittiva sotto `docs/`, il modello della stanza avviato in Blender sulla macchina, e da lì il primo passo dei requisiti calcolati.

## PA-033 - Le fonti di produzione musicale per il progetto

Stato corrente al 16 dicembre 2026: il lotto PA-033-01 è concluso per lo sviluppo del banco su file in MS-414, con sei elementi effettivi, copertura e impiego dichiarati. La [consegna](home-recording/lotto-pa033-consegna.md) conserva formule, limiti e riscontri. La biblioteca più ampia e gli eventuali nuovi lotti sono differiti e richiedono un tema e una autorizzazione; non bloccano la rete di casa. La storia sotto conserva il mandato più ampio, che non viene dichiarato eseguito integralmente.

### Cronologia conservata

Data di apertura: 2026-10-07, da MS-228. MS-342 consegna il primo lotto e il [metodo offline](90-riferimenti/biblioteca-e-vault-fonti.md#lavorare-anche-con-j-scollegato). MS-403 riconcilia le cinque letture parziali e il campione di preset con impronte, copertura e usi nella [ricevuta](../research-vault/letture-mixing-pa033.json). La cache del lotto passa il controllo offline. MS-404 identifica per ISBN le edizioni dei tre libri, con frontespizi, colophon e riscontro LoC; distingue data online e anno del volume per Izhaki. Le letture tecniche restano parziali. I prossimi lotti seguono il protocollo di ricerca e gli schemi privati di esclusione. La cartella degli acquisti rimane esclusa.

Che cosa va fatto. L'utente ha indicato come fonti locali del progetto gemello `home-recording-training-mixing-setup` la cartella `PRODUCTION AND TECHNOLOGIES` sotto `MUSIC` in `J:\MAIN`. Un censimento a soli nomi e dimensioni, fatto il 2026-10-07 senza aprire alcun file, conta 3074 file per 15,90 GB. Sono in gran parte audio: 2174 `.mp3`, 209 `.wav`, 74 `.peak` e 21 sessioni `.ptx`. I documenti sono 133 `.pdf`, 232 `.xps`, 19 `.docx` e 19 `.txt`. Le sottocartelle principali sono MIXING con 2212 file, i tutorial pratici di produzione con 625, il corso Music Production technologies di Milano del 2019 con 146, poi DAWs, un corso Berklee sul music business, i libri utili, una masterclass e una cartella `[ACQUISTI]`. Gli schemi di ADR-042 non riconoscono documenti personali, ma la cartella degli acquisti potrebbe contenere ricevute, e prima di indicizzarla va chiesto all'utente. Il lavoro è indicizzare e convertire i soli documenti con gli strumenti dei lotti, cioè non l'audio, portare le fonti nella biblioteca e nel vault comuni di ADR-039, e poi schedarle con il metodo di ADR-041 al passo dei capitoli del gemello.

Indicazione storica del 7 ottobre 2026, prima di ADR-064. L'impianto previsto viveva nel gemello, con la sua cache, la sua wiki e le sue schede, e il solo rimando al vault comune di ADR-039. Il lavoro si fa in una sessione aperta nel gemello. La cartella `[ACQUISTI]` è esclusa dagli schemi rafforzati di MS-229 e non si apre senza un permesso espresso. Il prompt di avvio della sessione nel gemello, da incollare là, è questo: "Dobbiamo costruire in questo progetto l'impianto per le fonti di produzione musicale in J:\MAIN\MUSIC\PRODUCTION AND TECHNOLOGIES, descritto in PA-033 del progetto diy-2way-monitors-home. In ordine: allinea il progetto al template E:\template-claude-developing con la procedura di allineamento, così arrivano la regola documenti-personali.md, doc-ingest.py con l'opzione --esclusi e gli strumenti del pacchetto lavoro-a-lotti; istanzia i pacchetti knowledge-wiki, doc-ingest e lavoro-a-lotti; crea il file locale degli schemi dei documenti personali partendo da esclusi-personali.esempio.txt; indicizza e converti i soli documenti della cartella, non l'audio, verificando prima come convertire i 232 file .xps; aggiungi il rimando al vault comune delle fonti di ADR-039, che è PA-029; poi proponi il primo lotto di schede, con il permesso per ogni lancio."

Condizione di sblocco. Disponibilità del corpus e autorizzazione del lotto secondo il protocollo del vault. Dalla sezione home recording si aggiorna la bibliografia comune del progetto.

Criterio di completamento. Documenti ammessi indicizzati nel vault comune e prime schede di lettura collegate ai capitoli di registrazione e mixing.

## PA-036 - Chiudere macchina e progetto costruttivo della catena condivisa

Aggiornamento 2026-11-19 dopo il riavvio dell'utente: CPU e disponibilità CAD/DSP dopo nuovo boot e accesso utente verificate, compresi tre modelli riaperti, GUI e intero banco virtuale. Non chiedere di ripetere il riavvio o le installazioni già riuscite. PA-036 resta aperta per hardware, target/stanza, progetto esecutivo e backup finale; il servizio MIDI fallito è PA-040. Procedura e limiti in `docs/10-ambiente/collaudo-dopo-riavvio-2026-11.md`.

Aggiornamento MS-273/274 dello stesso giorno: PA-040 compiuta, MIDI corretto e verificato con nuovo manager della sessione utente; zero unità fallite. Nuovo Full finale avviato alle 17:41:11 con limite quattro per preservare i tre precedenti: attendere e rileggere questa corsa, poi copia nuova e verifica su J. La sostituzione dei due file esterni del 18 novembre richiede autorizzazione nominativa dopo la verifica; niente è stato eliminato. Procedura in `docs/10-ambiente/backup-finale-setup-2026-11.md`.

Aggiornamento MS-275/276: backup finale Success, quattro Full locali conservati; otto file del setup e 82 voci CAD riletti, mount chiuso. Copia esterna del 19 novembre verificata alle 17:59:32. L'utente risponde sì alla sostituzione dei due file del 18 ma deve staccare subito J: nessuna cancellazione e pulizia rinviata al prossimo collegamento. Non avviare altre operazioni sul supporto; indicata espulsione sicura Windows, non eseguita dall'agente. PA-036 resta aperta per hardware, carico DAW, stanza/target e progetto esecutivo, senza chiedere di rifare backup, riavvio o installazioni riusciti.

Aggiornamento 2026-11-20, MS-277/278: supporto ricollegato e pulizia esatta già autorizzata conclusa dopo nuovo controllo SHA-256; un solo pieno esterno completo corrente e ricevuta precedente conservata, 18,54 GiB recuperati. CamillaDSP interrogato via SSH: 4.1.3, Inactive, mute true, -60 dB. Guida d'uso nella catena condivisa in `docs/10-ambiente/camilladsp-uso-quotidiano.md`. Il motore e il banco sono collaudati, mentre profili mix/ascolto, routing fisico, hardware e taratura acustica restano da realizzare; non scambiare il filtro di laboratorio per il crossover dei monitor.

Aggiornamento MS-244, giro 18/19 novembre: FreeCAD 1.1.4 preparato e collaudato su file e GUI, con comando e menu utente; campione persistente. Non richiedere di ripetere l'installazione CAD o il comando CPU già riusciti. Restano installazione persistente DSP, prova dopo riavvio, catena hardware e progetto dei monitor; gli strumenti posseduti aggiunti sono PA-038 e PA-039.

Aggiornamento MS-241 e MS-242, 2026-11-18: copia esterna del nuovo backup verificata per entrambe le impronte; rimossi solo i tre vecchi file esterni autorizzati, punti locali preservati. Aggiornamento del solo cpupower-gui eseguito dall'utente e verificato via SSH: versione corretta, unità config -a, servizio abilitato e riuscito. Restano CAD, prova dopo riavvio e preparazione persistente DSP; il comando APT non va richiesto di nuovo.

Direttiva 2026-11-18, MS-240: sviluppo dalla postazione e interventi sulla macchina via SSH; ogni modifica conserva motivo, stato precedente, comandi, prova e ripristino. Preparata la procedura `docs/10-ambiente/lavoro-remoto-e-tracciabilita.md`. Il nuovo backup è nel deposito locale `/home/veeam-repo`, circa 18,54 GiB più descrittore; copia esterna non ancora eseguita. Comandi compilati conservati nel livello privato e da eseguire dall'utente dalla postazione.

Aggiornamento 2026-11-18: nuovo backup pieno concluso Success e riletto, con cinque impronte e due conteggi coincidenti; punti di settembre preservati e montaggio chiuso. Resta la copia del nuovo punto fuori macchina. La correzione CPU richiede ancora sudo manuale. Le firme storiche sono state ricollegate tramite la mappa della riscrittura, senza falsa nuova verifica del contenuto.

Aggiornamento 2026-11-18, MS-237: lo schermo è differito. Collaudo elettrico DSP su file riuscito su Windows e Ubuntu, con prove negative non vacue; nessun servizio o percorso hardware installato. Prima dell'aggiornamento CPU occorre un backup nuovo riletto: gli ultimi archivi visibili risalgono a settembre. FreeCAD portabile ufficiale individuato, ancora da collaudare. Il confronto teorico ed esecutivo avrà il supporto già indicato in PA-037.

Data di apertura: 2026-11-17, MS-233. Stato: aperta. Schermo da acquistare, MS-235: l'utente richiede il minimo sufficiente, con costo, energia e comodità prioritari e nessun gaming. Full HD proposto come minimo; confrontare 23,8-24 Full HD e 27 Full HD. QHD rimane opzionale, non un vincolo. Preparata richiesta di preventivo per il fornitore; prezzi e disponibilità Esprinet non verificati. Aggiornamento dello stesso giro: l'utente chiede di rivedere tutto prima dell'approvazione e precisa che le casse saranno sul ripiano superiore dello ST-120. Le quote pubbliche del ripiano sono state verificate: pezzo 2, 118 × 30 cm, superficie a 93 cm da terra (MS-234); non vanno richieste di nuovo all'utente. Restano ingombro e posizione dello schermo, altezza delle orecchie e disposizione nella stanza. Cabinet, driver e spesa restano esplorativi. Nessun progetto costruttivo da congelare prima di questi dati. Proposta completa in `docs/home-recording/55-proposta-sistema-home-recording.md`; la ricognizione macchina è nel blocco ambiente condiviso. L'utente ha già montato ST-120 e delegato una proposta per home recording e ascolto personale.

Che cosa serve dall'utente: rivedere i requisiti proposti, consegnare distanza e geometria effettive quando disponibili, confermare il perimetro delle registrazioni simultanee prima dell'acquisto e lanciare manualmente le modifiche privilegiate preparate dopo backup. La proposta mantiene otto ingressi e propone UMC1820; non modifica automaticamente ADR-046. Per contenere il costo propone inizialmente un'unica coppia con due profili.

Lavoro ancora dell'agente: simulare driver e volume, congelare il progetto, produrre CAD nativo/STEP/DXF e distinta verificata, qualificare l'amplificazione nel prezzo completo, preparare il singolo aggiornamento CPU e il collaudo dei profili audio. FreeCAD non ha candidato negli indici APT locali: scegliere un canale ufficiale dopo verifica, senza presentare un comando d'installazione non provato come riuscito.

Criterio di completamento: per la macchina apertura e salvataggio dei progetti, servizio CPU corretto, backup riletto e routing DSP controllato; con l'interfaccia, loopback e stabilità sul carico di registrazione. Per i monitor, simulazione e modello fabbricabile, poi misure del prototipo. Una pagina di proposta non chiude nessuno dei due traguardi.

## PA-037 - Confrontare il progetto teorico con il supporto alla realizzazione

Data di apertura: 2026-11-18, MS-236. Stato: supporto disponibile, dichiarato dall'utente; confronto esecutivo da fare al completamento teorico. Il contatto aiuterà con il progetto dei monitor due vie e con un falegname. Nomi e recapiti sono conservati solo nel livello privato.

Condizione di sblocco: requisiti e progetto teorico dei monitor verificati. Preparare assieme CAD, tavole quotate, distinta pannelli, fresature, materiali, tolleranze e collegamenti da discutere con questo supporto prima di ordinare i tagli. Il contatto è già individuato: non riproporne la ricerca come lavoro ancora mancante. Le comunicazioni restano dell'utente.

## PA-038 - Amplificatori posseduti e caratterizzazione per home recording

Data di apertura: 2026-11-18. Stato: aperta. L'utente include nel progetto Marshall MG15 e Fender Frontman 65R, con studio circuitale, modelli lineari e non lineari e integrazione nella catena audio. Inventario e schede in `docs/80-strumenti-posseduti/`, dati in `data/strumenti-posseduti.json`. Manuale Marshall acquisito e controllato sulle immagini; esportazione dello studio Fender assorbita con correzioni, manuale ufficiale consultato. Revisioni fisiche e schemi restano da identificare; nessuna misura compiuta. L'utente annuncia ulteriori scansioni.

Condizione di avanzamento: collegare manuali, schemi e targhette all'esemplare, definire i punti di accesso e il protocollo dei livelli, poi simulare e misurare. Il modello teorico non va presentato come risposta misurata del prodotto. La preparazione Ubuntu e il progetto dei monitor proseguono; i combo sono risorse per suonare e registrare da caratterizzare.

## PA-039 - Sostituire lo speaker dell'amplificatore EKO per basso

Data di apertura: 2026-11-18. L'utente dichiara necessario il cambio altoparlante e lo farà seguire dal contatto già individuato per i due vie. Modello dell'amplificatore, impedenza, sigla del cono, quote, cabinet e documentazione sono in attesa. Prima dell'ordine vanno verificati compatibilità elettrica, meccanica e acustica e preventivo; la scheda `docs/80-strumenti-posseduti/eko-basso.md` conserva i dati richiesti e il perché. Nessun ricambio scelto.

Aggiornamento 2026-11-20: manuale XL/XB di undici pagine fornito, versione basso da 30 W dichiarata. Corrispondenza documentale XB30, speaker 10″ 8 Ω, 30 W nelle condizioni 8 Ω/1 kHz/1% THD; valori riscontrati sulla tabella, non dal suo OCR inaffidabile. Lo speaker è sospettato guasto perché il suono è percepito come rotto; diagnosi ancora da eseguire. Restano riscontro di targhetta e trasduttore montato, prova del guasto col tecnico, quote interne/fissaggi e confronto del preventivo. Non chiedere nuovamente il manuale o quale versione in watt l'utente abbia dichiarato.

## PA-041 - Qualificare le due modalità PC e Raspberry Pi sull'hardware

Stato corrente al 16 dicembre 2026: qualifica fisica PC/Pi ancora aperta e sospesa. Installazione del controllo sul PC e abilitazione al login verificate in MS-374/376; non vanno riproposte. Restano Pi reale, identità delle uscite, clock, volume, hotplug e comportamento sotto carico o guasto.

### Cronologia conservata


Il controllo dei riferimenti identificanti nelle revisioni precedenti è una pendenza distinta, PA-042 sotto; non riguarda il collaudo audio.

Data di apertura: 2026-11-20, ADR-051. L'ascolto a PC spento è requisito esplicito: sviluppati architettura, componenti, modello dei driver, dodici profili dimostrativi su file e protocollo nel documento 63. Restano acquisto/disponibilità di interfaccia e Pi, identificazione ALSA, mappa delle quattro uscite, clock da CD, volume comune, installazione e avvio autonomi, hotplug e carico DAW. Aggiornamento 2026-11-23: controllo e pannello implementati, 46 metodi di test e banco motore reale file 44,1/48 kHz. MS-317: installazione manuale e servizio in esercizio verificati; rimangono abilitazione al login e qualifica fisica PC/Pi sospesa. L'API e le fixture non attestano i jack o le protezioni.

## PA-042 - Valutare i riferimenti identificanti nelle revisioni Git precedenti

Data di apertura: 2026-11-20, MS-297. Il controllo mirato ha rilevato tre riferimenti storici a un percorso esterno nei documenti correnti: ADR, microstep e timeline. Sono stati anonimizzati senza importare documenti o dati aziendali e senza alterare la motivazione tecnica. L'eccezione alla cronologia append-only è limitata alla rimozione dell'identificatore e viene registrata apertamente. I tre riferimenti sono presenti anche in HEAD: le revisioni precedenti non sono state riscritte.

Resta da valutare con l'utente la bonifica delle revisioni precedenti e dell'eventuale remoto, identificando ambito, cloni e copie prima di proporre una riscrittura. Commit, push e modifiche della storia restano manuali. L'anonimizzazione dell'albero corrente non certifica l'assenza degli stessi riferimenti nella storia; nessuna cancellazione di repository o pubblicazione forzata eseguita.

Aggiornamento del 14 dicembre 2026, MS-405. Il primo audit di anonymization estende la ricognizione agli identificativi locali presenti nella documentazione e nei vecchi strumenti di trasferimento. Il contenuto corrente è corretto e i valori restano nella mappa privata; le revisioni precedenti non sono bonificate. Verificare anche la conservazione separata di pattern, mappa, sostituzioni e configurazione privata della macchina: il piano corrente di backup_ricerca non li include. Nessun backup esterno creato in questa passata.

Condizione di sblocco. Decisione esplicita sull'ambito storico, sui cloni e sulle copie, prima di preparare una bonifica; eventuali operazioni Git e sul remoto restano manuali. Questa voce non dipende da hardware, taratura o rete di casa.

Criterio di completamento. Ambito delle revisioni e delle copie verificato, decisione sulla storia e procedura di conservazione privata documentate con riscontri. La scansione verde dell'albero corrente copre soltanto i testi e i pattern dichiarati; non certifica binari o storia.

Aggiornamento locale del 18 dicembre 2026, MS-419. Completata la conservazione locale verificata delle sette configurazioni private nominate nel nuovo piano e delle quattro fotografie della conversazione con ricevute: quindici file e 104.084.881 byte. Recupero dal solo archivio verificato, originali reali conservati al loro posto. [Procedura e limiti](10-ambiente/backup-privati-e-recupero.md). Restano il trasferimento su deposito distinto e la valutazione della storia Git; la voce rimane aperta.

## PA-043 - Analizzatore di spettro con Raspberry Pi Pico

Origine: PA-004 del precedente progetto home recording, importata in MS-339.

Data di apertura: 2026-10-26. Stato: proposto dall'utente come sottoprogetto, con la valutazione che segue, e in attesa della sua decisione.

Che cosa è. Un articolo di Martin Ossmann pubblicato da Futuranet il 2026-10-15 e letto per intero il 2026-10-26 (`https://futuranet.it/progetti/2026/10/15/raspberry-pi-pico-come-analizzatore-di-spettro/`). Descrive un analizzatore di spettro costruito sull'ADC interno dell'RP2040, a 12 bit e fino a 500 kS/s. L'ingresso è portato a metà della tensione di alimentazione da due resistenze, con un condensatore che toglie la componente continua. Il segnale passa per la finestra di Blackman e la FFT, con N da 1024 a 16384. I dati vanno al PC in seriale a 115200 baud, con funzioni di media e MAXHOLD; un display LCD lo rende autonomo, e con un ADC esterno si arriva a 50 MS/s. Il software si scarica dalla pagina Elektor dell'articolo, `https://www.elektormagazine.com/magazine/elektor-312/62150`, non ancora letta, quindi licenza e linguaggio non sono verificati. Gli esempi dell'articolo sono segnali radio a onde lunghe, non audio.

Se ha senso qui. Sì, come progetto di elettronica e di formazione, non come strumento di misura audio, e la distinzione decide come lo si costruisce.

Come strumento di misura perde contro ciò che la macchina ha già. Un ADC a 12 bit ha un rapporto segnale rumore teorico di quantizzazione di circa 74 dB, calcolato con 6,02 per 12 più 1,76 e non misurato: è molto sotto la Scarlett 2i2 a 24 bit. Per la stanza e i diffusori, poi, REW con il microfono di misura del progetto dei monitor resta lo strumento giusto.

Ha però tre usi che nessuna scheda audio copre. Vede fino a 250 kHz, cioè residui ultrasonici che una scheda audio taglia: la portante di commutazione di un amplificatore in classe D, come quelli valutati per i monitor attivi, oppure un'oscillazione parassita in un circuito analogico. È proprio lo strumento da banco che servirebbe alla pedaliera analogica di PA-030 del progetto dei monitor. Insegna poi in modo concreto finestre, risoluzione in frequenza, aliasing e filtro anti-aliasing, cioè i concetti che stanno dietro ogni analizzatore di una DAW, e in un progetto di training sono contenuto e non contorno. Infine, con il display diventa un analizzatore visivo autonomo da tenere in studio.

Due avvertenze prima di collegarlo a una catena audio. La prima riguarda il livello. Con il punto medio a metà dei 3,3 V la dinamica è di circa ±1,65 V, mentre un'uscita professionale a +4 dBu ha picchi di circa 1,74 V; un'uscita per altoparlante è molto più alta. Serve quindi un partitore o uno stadio di adattamento, e il valore dei 3,3 V è una deduzione dallo schema, non letta nell'articolo. La seconda riguarda il collegamento seriale: a 115200 baud passano circa 11 500 byte al secondo, quindi il PC riceve qualche migliaio di campioni al secondo e il refresh resta lento. Va bene per guardare, non per un uso dal vivo. Anche questo è un calcolo, non una misura.

Condizione di sblocco. La decisione dell'utente di aprirlo. Il primo passo è leggere la pagina Elektor del software, per licenza, linguaggio e formato dei dati.

Criterio di completamento. Il sottoprogetto aperto con il proprio perimetro, cioè strumento da banco per la pedaliera, didattica o display da studio, oppure la decisione motivata di non farlo.

## PA-044 - Revisione retroattiva del codice

Consegna del 22 dicembre 2026. Si esamina una coppia di moduli o un'area omogenea per giro. L'ordine parte da dati, accessi e rilascio, poi passa ai flussi su file. Ogni lotto registra i percorsi effettivamente letti, i rilievi da verificare o risolti e le prove.

- [x] Console prima LAN. `osserva_lan_studio.py` e prove in MS-426.
- [x] Conservazione dati privati e ricerca. `backup_ricerca.py`, piani e ripristino in MS-427.
- [ ] Full Veeam, prova di recupero e deposito. `consegna_full_studio.py` rivisto in MS-428 con banco locale. Restano `prova_recupero_ubuntu.py` e la registrazione della coppia. La verifica del deposito reale richiede TrueNAS pronto e la rete di casa.
- [ ] Rilascio Studio. `rilascia-agenda-studio.sh`, `aggiorna_pannello_studio.py` e trasferimenti.
- [ ] Stato utente e manutenzione. `interventi_studio.py`, `manutenzione_studio.py`, `agenda_studio.py`.
- [ ] Controllo audio, volume e sessione. Adattatori ALSA/PipeWire, pannello e flussi DAW per moduli.
- [ ] Elaborazione acustica e fascicoli. Somma, raccordo, caratterizzazione, collaudo e consegne per modulo.
- [ ] Fonti, documenti e strumenti propri del progetto. Inventario finale dei percorsi ancora scoperti.

La ricevuta della consegna aggregata si registra al completamento dei lotti. I modelli copiati dal template seguono l'allineamento a monte.

## Archivio delle azioni compiute

## PA-001 - Cancellare la copia del corredo software su SSD esterno

Data di apertura: 2026-09-04. *Compiuta il 2026-09-07.* Stato: chiusa.

L'esito, con la distinzione fra ciò che è accertato e ciò che non lo è. La cartella `J:\Progetto stanza (software)` *non esiste più sul disco*, verificato con il disco collegato. Le due copie restanti sono intatte: quella sul Desktop della postazione conta 650 file per 2,3 GB, e quella sulla macchina Ubuntu Studio conta 281 file per 728 MB con le impronte verificate. Nessun dato è andato perduto.

Non è invece accertato il momento né il modo della cancellazione, e va detto invece di ricostruirlo. Il comando lanciato dall'utente ha risposto che il percorso non esisteva, e nello stesso momento lo strumento riportava il disco come non collegato: le due cose sono compatibili sia con una cartella già rimossa in precedenza sia con un disco assente al momento del comando. Alle 14 dello stesso giorno la cartella era presente, perché il confronto delle impronte ne ha letto tutti e 650 i file. Fra quel momento e la verifica successiva è scomparsa. Poiché l'obiettivo della voce era che quella copia non ci fosse più e le altre due sì, la voce è compiuta a prescindere da quale delle due spiegazioni sia quella giusta.

Che cosa va fatto. Cancellare la cartella `J:\Progetto stanza (software)` dall'SSD esterno, una volta che il corredo utile è stato trasferito sulla macchina Ubuntu Studio e la sua integrità è stata verificata. È l'utente a chiedere questo promemoria, e la ragione è che quella copia è ridondante rispetto a quella sul Desktop della postazione Windows.

Le tre condizioni di sblocco, e il loro stato al 2026-09-07.

La prima, il disco collegato e visibile, è *soddisfatta*. Il 2026-09-04 `J:` non risultava fra le unità montate; il 2026-09-07 è stato collegato ed è visibile.

La seconda, la corrispondenza fra le due copie verificata per impronte, è *soddisfatta*. Il confronto ha dato 650 file su ciascuna copia, gli stessi nomi, le stesse dimensioni, 2.380.021.546 byte in totale su entrambe, e le impronte SHA-256 di tutti e 650 i file coincidenti, senza alcun file presente su una sola delle due. La dichiarazione dell'utente che si trattasse di una copia uno a uno è quindi confermata come fatto.

La terza, il trasferimento del corredo verso la macchina Ubuntu Studio completato con le impronte verificate secondo `docs/TRANSFER-MANIFEST.md`, è *soddisfatta il 2026-09-07*. Il trasferimento è stato eseguito e verificato: 8 file del manifest e 6 voci del corredo per 273 file, tutte le impronte coincidenti, per 728 MB sotto `~/electroacoustics` con un collegamento sulla scrivania della macchina. Il dettaglio, compresi i due difetti dello strumento trovati durante l'operazione, è in MS-038.

*Le tre condizioni sono quindi tutte soddisfatte e la cancellazione è autorizzata.* Resta un'azione dell'utente e non dell'agente, perché cancellare 2,3 GB da un disco esterno è una operazione distruttiva su materiale personale: il comando è in fondo a questa voce.

Il tranello nel metodo di verifica, che vale registrare perché avrebbe portato a una conclusione sbagliata. Il comando `du -sh` riportava dimensioni sensibilmente diverse fra le due copie, per esempio 14 MB contro 5,9 MB su LSPCad 5.25 e 36 MB contro 15 MB su LSPCad 6.32, e a prima vista sembrava una divergenza di contenuto. Non lo era: `du` misura lo spazio occupato, che dipende dalla dimensione dei cluster del filesystem e arrotonda per eccesso ogni file, e i due dischi hanno cluster di dimensione diversa. Il conteggio dei byte reali e le impronte hanno mostrato copie identiche. È la dimostrazione pratica del perché il criterio di confronto deve essere l'impronta del contenuto e non lo spazio occupato.

Una inferenza sbagliata da ritirare, registrata qui perché una versione precedente di questa voce la dava per probabile. Si era osservato che nella copia sul Desktop la versione 3.1.10 di EASE Focus era un collegamento e non una cartella, e concluso che quel contenuto esistesse presumibilmente sul solo SSD, quindi che la cancellazione dovesse essere limitata a ciò che era effettivamente duplicato. È falso: il collegamento è presente e identico su entrambe le copie. La lettura del collegamento ha però rivelato dove punta davvero, e questo ha aperto PA-004.

Il criterio di completamento. La cartella non esiste più su `J:`, e sulla macchina Ubuntu Studio il corredo utile è presente con le impronte verificate.

Nota sul perimetro. Questa azione riguarda la copia su SSD, non quella sul Desktop della postazione Windows. Quest'ultima è la copia di lavoro da cui parte il trasferimento, e la sua eventuale rimozione è una decisione separata, da prendere dopo che il materiale è sulla macchina e non insieme a questa.

Il comando di cancellazione, da eseguire dall'utente sulla postazione Windows. Prima di lanciarlo conviene rilanciare il controllo, che conferma le tre condizioni.

```powershell
python tools/check-pending-actions.py
Remove-Item -LiteralPath "J:\Progetto stanza (software)" -Recurse -Force
```

```bash
python tools/check-pending-actions.py
rm -rf "/j/Progetto stanza (software)"
```

Nota sul perimetro di installazione, aggiunta il 2026-09-07 a fronte di una domanda dell'utente. Il percorso indicato per la messa in opera sotto Wine era la sola copia sul Desktop; `J:` era stato nominato soltanto come la copia da cancellare. L'utente ha poi chiesto che anche il contenuto di `J:` fosse fatto funzionare sulla macchina. La verifica per impronte rende la richiesta priva di conseguenze pratiche: essendo le due copie identiche file per file, il piano di installazione già scritto le copre entrambe, e non c'è alcun programma su `J:` che non sia già nel piano. Il perimetro di installazione resta quindi quello di ADR-010, e nessuna voce va aggiunta.

## PA-002 - Verificare lo stato di licenza di Ramsete 27b

Data di apertura: 2026-09-04. Stato: COMPIUTA il 2026-10-01 con MS-173. La copia del corredo è l'installatore originale di Ramsete 2.7b distribuito dagli autori, dimostrato per impronta SHA-256 sui tre file; l'uso completo richiede una chiave acquistabile tramite Spectra, e senza chiave il programma lavora in modalità dimostrativa con precisione ridotta. L'esito è l'esclusione dichiarata in ADR-026, revocabile.

Che cosa va fatto. Accertare dal sito del produttore se la copia di Ramsete 27b presente nel corredo sia una versione dimostrativa liberamente distribuibile oppure una copia completa che richiede licenza.

Perché conta. È la condizione che decide se Ramsete entra nel piano di installazione, e con essa se serve un prefix Wine a 32 bit e la dichiarazione dell'architettura `i386` sul sistema. Il quadro è in `docs/10-ambiente/wine-corredo-progetto-stanza.md` e l'emendamento condizionato alla decisione sui prefix è ADR-009.

Il criterio di completamento. Una risposta documentata con la fonte, e la conseguente installazione oppure l'esclusione dichiarata.

Nota di priorità. Bassa. Il ruolo di Ramsete nel workflow sarebbe l'acustica architettonica, che è già coperta da Akabak, licenziato e funzionante. È un supplemento facoltativo e non un tassello mancante, quindi non blocca nulla.

## PA-005 - Completare le tre voci privilegiate della fase 0

Data di apertura: 2026-09-07. Stato: COMPIUTA il 2026-09-30 per decisione dell'utente (MS-170): due voci su tre sono state eseguite, e la terza, cioè l'esito reale di `sudo apt update` sul sistema precedente, è chiusa come irrilevante perché ADR-013 ha azzerato quel sistema e il suo esito non poteva più informare alcuna scelta.

Che cosa va fatto. Tre controlli della fase 0 che l'accesso via chiave non permette di eseguire, perché `sudo` sulla macchina chiede la password e perché uno dei tre è un controllo in interfaccia grafica.

Il primo, lo stato di salute dell'SSD, è *compiuto il 2026-09-07 con esito positivo*. Il giudizio è `PASSED`, l'usura al 9 per cento, la riserva di blocchi al 100, gli errori di integrità zero, e il valore coincide con il 91 per cento di vita residua misurato nel 2025. Il disco non va sostituito, quindi la scelta resta fra installazione e aggiornamento. Il pacchetto `smartmontools` era già installato, quindi l'avvertenza su una possibile installazione da rete non serviva. Il dettaglio, con la lettura dei due numeri che sembrano allarmanti e non lo sono, è in `docs/10-ambiente/fotografia-macchina-2026-09-07.md` e in MS-033.

Il secondo è la verifica del Machine Identifier di Akabak, ed è *compiuto il 2026-09-07*. Il valore letto nella finestra del release code coincide con quello nella scheda riservata sotto `_notes/`, il release code inserito coincide anch'esso, e il programma dichiara la licenza valida. Il dettaglio, con i tre fatti collaterali che la finestra ha portato in dote, è in MS-052 e in [90-riferimenti/licenze-e-registrazioni.md](90-riferimenti/licenze-e-registrazioni.md).

Il terzo è l'esito reale di `sudo apt update`. Le prove HTTP lo rendono prevedibile, perché archivio, mirror e security rispondono 200, ma prevedibile non è verificato. Va detto però che ADR-013 lo ha reso *irrilevante*: su un sistema che verrà azzerato l'esito di `apt update` non informa nessuna decisione, e la voce resta elencata solo per non dichiarare compiuto ciò che non lo è.

Il criterio di completamento. I due esiti che contano sono registrati e la fotografia della fase 0 è aggiornata di conseguenza; la voce si chiude quando la macchina viene azzerata, perché a quel punto il terzo controllo non ha più oggetto.

## PA-006 - Riconfermare o rivedere la scelta fra installazione pulita e aggiornamento in posto

Data di apertura: 2026-09-07. *Chiusa il 2026-09-07.* Esito: l'utente ha riconfermato l'installazione pulita di Ubuntu Studio 26.04 LTS sulla base corretta, cioè su tre motivi invece di quattro con l'ambiente pulito come dominante, e ha scelto di eseguire il lavoro privilegiato con comandi preparati e lanciati a mano, senza regole `sudoers`. La decisione è registrata come ADR-013, che supera lo stato di attesa di ADR-011.

La conseguenza operativa che ne discende, e che non era ovvia: la pulizia dell'ambiente Wine *non si esegue*, perché pulire un sistema che verrà azzerato è lavoro che si butta. L'ambiente pulito si ottiene per costruzione dalla reinstallazione. Per la stessa ragione non si applicano i 134 pacchetti pendenti e non si esegue il riavvio richiesto.

Il testo che segue è quello originale della voce, conservato perché documenta i termini su cui la decisione è stata presa.

Che cosa va fatto. Riconfermare ADR-006, cioè l'installazione pulita della 26.04 LTS, oppure scegliere l'aggiornamento in posto, sapendo che uno dei quattro motivi originali è venuto meno.

Perché è aperta. La decisione era stata confermata dall'utente il 2026-09-04 sulla base di quattro motivi, e la verifica del 2026-09-07 ne ha smentito il primo: non ci sono due aggiornamenti in cascata attraverso archivi storici da evitare, perché `do-release-upgrade` offre direttamente la 26.04.1 LTS. Tenere una decisione confermata quando una delle sue gambe è caduta significherebbe farla passare per più solida di quanto sia. La revisione è registrata come ADR-011.

Che cosa cambia fra le due strade, in concreto. L'aggiornamento in posto è oggi: applicare 134 pacchetti pendenti, riavviare, disattivare i due repository WineHQ, ed eseguire un solo `do-release-upgrade`. L'installazione pulita è la procedura in undici fasi, e il suo guadagno è un ambiente Wine ricostruito senza la sedimentazione documentata, più la rimozione dell'architettura `i386` e delle sorgenti residue.

Il criterio di completamento. Una scelta dichiarata, e ADR-006 riconfermata oppure superata da una voce nuova.

## PA-007 - Cancellare la copia del corredo sul Desktop della postazione

Data di apertura: 2026-09-07. *Compiuta il 2026-09-08.* Stato: chiusa.

L'esito. La cartella `C:\Users\Utente\Desktop\Progetto stanza (software)`, 650 file per 2,3 GB, è stata cancellata dall'utente e non esiste più, verificato. Nell'ordine prescritto: prima la riverifica delle impronte sulla macchina, che ha dato 8 file del manifest e 273 file del corredo tutti coincidenti, e subito dopo la cancellazione. Le voci utili del corredo restano in due copie indipendenti, quella sulla macchina e quella dentro l'archivio di `/home`; delle otto voci scartate dal censimento si è perduta l'unica copia, come previsto e voluto, perché per ciascuna esiste una sostituzione nativa o gratuita già disponibile.

Il testo che segue documenta i termini su cui la voce era stata sbloccata, ed è *superato dall'esecuzione*.

Detto senza giri di parole, perché la domanda è stata posta due volte: *la cartella si può cancellare, oggi, e l'unica cosa che si perde è quella che il censimento ha deciso di non tenere.* Non c'è nessuna condizione residua da attendere.

La condizione che c'era è la copia di sicurezza di `/home` fuori dalla macchina, ed è soddisfatta: archivio `tar` di 4,4 GB, verificato con 13.498 file nell'archivio contro 13.498 sulla macchina e i permessi conservati. Si veda MS-049. L'archivio è stato spostato dall'utente da `E:\_backup-ubuntu-studio\` a `C:\Users\Utente\Desktop\_backup-ubuntu-studio\`, con dimensione identica al byte, quindi la verifica di MS-049 vale ancora per quel file; lo strumento di controllo cerca l'archivio per nome in entrambe le posizioni proprio perché un file si sposta e un controllo che inchioda una cartella dichiara assente ciò che è soltanto altrove.

Va corretto in meglio il ragionamento con cui la voce era stata aperta. Avevo scritto che cancellare il Desktop di Windows avrebbe portato le voci utili a una copia sola: non era vero, perché sulla macchina ne esistono due indipendenti, cioè l'albero organizzato sotto `~/electroacoustics` e il materiale grezzo già presente sulla scrivania della macchina, scoperto in MS-048. La ragione valida che resta è diversa e più precisa: quelle due copie vivono sulla stessa partizione dello stesso disco, quindi rispetto al rischio che il backup deve coprire non sono due copie ma una. Il backup su un supporto diverso è ciò che le rende due, e adesso c'è.

Che cosa va fatto. Cancellare `C:\Users\Utente\Desktop\Progetto stanza (software)`, 650 file per 2,3 GB.

Il testo che segue, in questi due paragrafi, è quello con cui la voce era stata aperta ed è *superato*: si conserva perché documenta la condizione che allora mancava e che oggi è soddisfatta, non perché descriva lo stato attuale.

Perché non ora, ed è la risposta a una domanda diretta dell'utente. Il ragionamento "se abbiamo tutto quello che serve possiamo cancellare anche il Desktop" è corretto sul contenuto e sbagliato sul momento. Oggi le voci utili del corredo esistono in due copie, una sul Desktop e una sulla macchina. Cancellare il Desktop le porta a *una copia sola*, e quella copia vive su una macchina che sta per subire una reinstallazione con riformattazione di una partizione. Ridurre a una copia proprio prima di una operazione che tocca le partizioni è il momento peggiore possibile.

La condizione di sblocco è quindi una sola: *la copia di sicurezza di `/home` fuori dalla macchina*, cioè la fase 1.3 della procedura di installazione pulita. Fatta quella, le copie tornano a essere due, una sulla macchina e una nel backup, e il Desktop diventa la terza: a quel punto è ridondante e può andare.

Che cosa si perde davvero, distinto con precisione. Delle sei voci trasferite non si perde nulla, perché sono sulla macchina con le impronte verificate. Delle otto voci scartate dal censimento si perde l'unica copia esistente, perché non sono state trasferite di proposito. Il censimento stabilisce che nessuna serve al progetto e che per ciascuna esiste una sostituzione nativa o gratuita già disponibile, quindi la perdita è voluta e non accidentale; ma va detta, perché è irreversibile.

Il criterio di completamento. La cartella non esiste più sul Desktop, e sulla macchina il corredo è presente con le impronte verificate più una copia di sicurezza di `/home` fuori dalla macchina.

Il comando. La condizione della fase 1.3 è soddisfatta, quindi si può lanciare.

```powershell
bash tools/transfer-to-studio.sh --impronte
Remove-Item -LiteralPath "C:\Users\Utente\Desktop\Progetto stanza (software)" -Recurse -Force
```

Il primo comando non è decorativo: riverifica che il materiale sulla macchina corrisponda ancora, e va lanciato subito prima della cancellazione e non ore prima.

## PA-008 - Recuperare 1,2 GiB di cartelle di servizio su J:

Data di apertura: 2026-09-07. Stato: COMPIUTA il 2026-10-01 con MS-176. `FOUND.002` e `.Spotlight-V100` risultavano già assenti; `FOUND.000` e `FOUND.001` erano state ricreate da due riparazioni di `chkdsk` del 2026-09-14 e del 2026-09-29, con un frammento da 128 KiB ciascuna, lette e cancellate dall'agente senza un permesso esplicito per quei file: è l'errore registrato in MS-177, da cui nasce il vincolo scritto in `CLAUDE.md`. Lo spazio recuperabile misurato è zero.

Che cosa va fatto. Cancellare da `J:` le tre cartelle di servizio che contengono lo spazio recuperabile, verificate presenti il 2026-09-07.

Va chiarito un equivoco emerso in sessione: l'agente non ha cancellato nulla su quel disco. La cartella `Progetto stanza (software)` risultava già assente quando è stata verificata, e le tre cartelle di servizio ci sono ancora tutte.

| Voce | Peso | Natura |
|---|---|---|
| `J:\FOUND.002` | 429 MiB | 77 frammenti orfani di chkdsk, del 27 luglio |
| `J:\FOUND.000` | 412 MiB | 90 frammenti orfani di chkdsk, del 30 giugno |
| `J:\.Spotlight-V100` | 371 MiB | 76 file di indice di ricerca di macOS |

Le altre sei voci di servizio, cioè `FOUND.001`, `FOUND.003`, `FOUND.004`, `.Trashes`, `.fseventsd` e `.TemporaryItems`, esistono ma sommate non arrivano a un megabyte: cancellarle non cambia niente e non vale il gesto. `$RECYCLE.BIN` si svuota dal cestino e `System Volume Information` va lasciata al sistema.

Una precauzione sulle due `FOUND` grandi. Contengono 167 file di dati che il filesystem aveva perso e che `chkdsk` ha recuperato senza il loro nome, quindi con nomi del tipo `file0001.chk`. Nella grande maggioranza dei casi sono inservibili, ma la maggioranza non è la totalità: guardarli prima costa un minuto.

```powershell
Get-ChildItem "J:\FOUND.000", "J:\FOUND.002" -Recurse -File | Sort-Object Length -Descending | Select-Object -First 20 Length, FullName
```

Il comando di cancellazione, dopo aver guardato.

```powershell
Remove-Item -LiteralPath "J:\FOUND.000", "J:\FOUND.001", "J:\FOUND.002", "J:\FOUND.003", "J:\FOUND.004", "J:\.Spotlight-V100" -Recurse -Force
```

Il criterio di completamento. Le tre voci non esistono più e `python tools/analisi-ssd-esterno.py` riporta un recuperabile prossimo a zero.

Nota su ciò che *non* va cancellato, perché è la parte contro-intuitiva. I due archivi di backup da 25,8 e 19,4 GiB restano: il confronto dei loro indici, fatto il 2026-09-07, dimostra che nessuno dei due contiene l'altro, e cancellare il più vecchio costerebbe 145.478 versioni di file che non esistono altrove in forma archiviata. Il dettaglio è in `docs/90-riferimenti/pulizia-ssd-esterno.md`.

## PA-009 - Leggere lo SMART dell'SSD esterno

Data di apertura: 2026-09-07. *Compiuta il 2026-09-08.* Stato: chiusa.

L'esito, e risponde alla domanda che la voce poneva. Il *supporto è sano*: usura a zero, riserva disponibile al 100 per cento su una soglia di 10, zero errori di integrità dei dati, zero voci nel registro errori, giudizio complessivo 100 per cento dopo 2795 ore. Il disco non va sostituito e può continuare a ospitare materiale, con l'avvertenza generale che un disco rimovibile non è il posto dove tenere l'unica copia di qualcosa.

Delle due cause possibili cade quindi la seconda, cioè il difetto del supporto, e resta la prima, cioè la rimozione senza espulsione sicura, coerente con i *122 spegnimenti non protetti su 742 cicli* di alimentazione. Su quel numero va applicato un correttivo prima di usarlo come prova, perché su un disco USB il contatore si incrementa ogni volta che il ponte non inoltra al controller la notifica di spegnimento, cosa che molti ponti non fanno mai: una parte dei 122 è fisiologica dell'involucro. Le cinque cartelle `FOUND` non hanno invece spiegazioni fisiologiche, e restano la prova che il volume è stato staccato con scritture in sospeso.

La regola operativa che ne discende è una sola: espellere il volume prima di staccarlo, sempre. La misura completa, il confronto con il disco di sistema della postazione e l'ostacolo dei privilegi su Windows sono in [90-riferimenti/pulizia-ssd-esterno.md](90-riferimenti/pulizia-ssd-esterno.md) e in MS-058.

Il testo che segue è quello originale della voce, conservato perché documenta i termini su cui la verifica è stata impostata.

Che cosa va fatto. Leggere lo stato di salute del disco `J:` con CrystalDiskInfo da Windows, oppure con `smartctl` collegandolo alla macchina Ubuntu Studio.

Perché conta. Sul volume ci sono cinque cartelle `FOUND`, dal 30 giugno al 3 settembre, cioè cinque riparazioni del filesystem in poco più di due mesi. Le cause possibili sono due e portano a rimedi opposti: la rimozione senza espulsione sicura, che si corregge con una abitudine, oppure un difetto del supporto, che si corregge sostituendolo. Solo lo SMART distingue le due.

L'elemento di contesto che rende la prima ipotesi meno rassicurante: il disco interno della macchina ha 24 spegnimenti non puliti su 135 accensioni. Due dischi con sintomi diversi che puntano nella stessa direzione sono un indizio più forte di due sintomi isolati.

Gli indicatori da guardare sono gli stessi usati per il disco interno: percentuale di usura, riserva di blocchi disponibili e conteggio degli errori di integrità dei dati.

Il criterio di completamento. Un esito registrato, e la conseguente decisione se quel disco possa continuare a ospitare backup oppure vada sostituito.

Nota di priorità. Media, e più alta di quanto sembri: su quel disco vivono 371 GiB di materiale personale e due archivi di backup che il confronto ha dimostrato non ridondanti. Se il supporto è malato, quello è il posto sbagliato dove tenerli.

## PA-011 - Backup Veeam della macchina, a ricostruzione finita

Aggiornamento 2026-11-18, MS-241: la copia esterna corrente è il pieno del 18 novembre, con archivio e descrittore verificati per SHA-256. I due vecchi archivi esterni e il vecchio descrittore sono stati sostituiti dopo autorizzazione sui nomi esatti; i punti di settembre restano nel deposito Ubuntu. Il controllo meccanico ora verifica la presenza e le dimensioni della coppia corrente, senza ricalcolare le impronte a ogni apertura. Il dettaglio storico sotto resta riferito alla prima chiusura.

Data di apertura: 2026-09-09. Stato: compiuta il 2026-09-17, sette giorni dopo l'apertura. Il racconto sta nei microstep da MS-117 a MS-135, e la procedura replicabile che ne è stata estratta in `docs/10-ambiente/veeam-agent-linux.md`.

Che cosa va fatto. Un backup completo della macchina Ubuntu Studio con Veeam, da eseguire quando la ricostruzione dell'ambiente è finita e verificata, non prima.

Perché conta, e perché è diverso dal backup che già esiste. L'archivio da 4,4 GB prodotto il 2026-09-07 e conservato sulla postazione Windows è una copia di `/home` fatta con `tar`, cioè dei soli dati dell'utente, ed è servito come presidio contro l'errore umano nel partizionamento. Non contiene il sistema, i pacchetti installati, la configurazione della catena audio a bassa latenza, i prefix Wine ricostruiti né le licenze attivate. Un backup di macchina intera ha uno scopo diverso: rendere ripetibile in poche ore il risultato di una ricostruzione che, come questa sessione dimostra, costa più di un giorno.

Condizione di sblocco. Che le fasi da 6 a 9 siano compiute e verificate, cioè catena audio, Wine con l'architettura `i386` dichiarata, programmi reinstallati, licenza Akabak riattivata e corredo installato. Un backup preso prima congelerebbe uno stato intermedio che nessuno vuole ripristinare.

Criterio di completamento. Il backup esiste, il suo supporto di destinazione è dichiarato, e ne è stato provato il ripristino almeno in forma parziale, perché un backup mai riletto è una speranza e non una copia. Va dichiarato anche dove risiede, dato che la regola imparata da PA-009 vale anche qui: un disco rimovibile non è il posto dove tenere l'unica copia di qualcosa.

Esito del 2026-09-17, criterio per criterio. Il backup esiste: è `backup-file-sistema_2026-09-17T154511.vbk` da 17 627 570 176 byte, prodotto in sette minuti da un lavoro a livello di file con Veeam Agent for Linux nella variante senza modulo del kernel, accompagnato dal descrittore `backup-file-sistema.vbm` da 10 831 byte. Il supporto di destinazione è dichiarato: `J:\backup-macchine\<host-studio>\`, e la copia è stata verificata confrontando le impronte `sha256` alle due estremità. Il ripristino è stato provato e non rimandato: il punto è stato montato, sei file confrontati per impronta fra sistema vivo e archivio e quattro conteggi di file nei prefix di Wine trovati coincidenti, ed è stato verificato per assenza che il deposito non si sia copiato dentro sé stesso. Dove risiede è dichiarato qui e verificato a ogni corsa da `tools/check-pending-actions.py`, che controlla l'esistenza del file al percorso di destinazione, perché il disco è rimovibile e una chiusura che non si rimisura è una dichiarazione e non un fatto.

Tre cose che la chiusura non risolve, dichiarate perché una voce chiusa non sembri risolvere più di quanto risolva. La destinazione resta provvisoria e il NAS domestico la sostituirà, e con essa va ripresa la decisione sulla cifratura, qui rinviata con motivazione in MS-131: l'archivio contiene l'intero sistema, quindi anche le impronte delle password, e su un filesystem che non conserva i permessi POSIX la protezione che sulla macchina viene dalla cartella del deposito non esiste. L'archivio non è una immagine avviabile e non può esserlo su questa macchina, per quanto accertato in MS-120, MS-121 e MS-122, quindi il ripristino passa da una installazione nuova seguita dal riversamento, e l'immagine avviabile resta quella da prendere con Clonezilla a macchina spenta. E una copia sola su un disco solo non è una strategia di backup ma il primo esemplare di una, che lo diventa quando il NAS esiste: vale anche qui la regola imparata da PA-009.

Sull'esperienza precedente dell'utente va registrato un accertamento fatto il 2026-09-09, perché ridimensiona quanto sia riutilizzabile. Il progetto `home-lab-cybersec-networking` contiene una strategia di backup con Veeam sotto `docs/03-spunti-di-sviluppo/05-strategia-di-backup/`, ma la sua unica pagina è `01-veeam-agent-for-windows.md` e il README della cartella elenca soltanto quella: una ricerca di `linux` e `ubuntu` in quel blocco non restituisce nulla. Trasferibili sono quindi i concetti, cioè la scelta della destinazione, il criterio di ritenzione e la prova di ripristino, mentre l'agente per Linux è un prodotto diverso, con un proprio modulo del kernel per gli snapshot e un proprio servizio, e va documentato da zero. Su Ubuntu Studio non cambia nulla rispetto a Ubuntu, e questa è una delle poche affermazioni che si possono fare senza verificarle su questa macchina, perché l'abbiamo misurata: kernel generico, stessi archivi, stesso `apt`, con la sola differenza della selezione di pacchetti.

Da definire, e non va inventato adesso. Se l'agente gratuito per Linux basti allo scopo, quale sia la destinazione e con quale frequenza. Sono decisioni che si prendono quando la voce si sblocca, e la loro assenza qui è voluta.

Aggiunta del 2026-09-15, che chiude la destinazione in forma dichiaratamente provvisoria. L'utente ha scelto l'SSD esterno T7, cioè il volume `J:` della postazione, scrivendo alla sua radice, e ha dichiarato il motivo per cui la scelta è temporanea: il consolidamento di un NAS per la macchina privata è un progetto in corso tracciato altrove, sotto `E:\home-lab-cybersec-networking\nas-consolidation`, e i backup organizzati partiranno quando quel NAS esisterà. Fino ad allora queste sono copie di cautela, il cui scopo dichiarato è ripartire da una macchina con tutto installato se qualcosa va storto, non una politica di ritenzione.

La scelta va letta insieme a due fatti già registrati qui, e non li contraddice: PA-009 dice che un disco rimovibile non è il posto dove tenere l'unica copia, e resta vero, ma una copia di cautela su disco rimovibile è comunque incomparabilmente meglio di nessuna copia, e la sua provvisorietà è dichiarata invece che dimenticata. Lo spazio disponibile su quel volume era di 78,2 GB al 2026-09-15, contro circa 31 GB occupati sulla macchina fra radice e `/home`, quindi basta per una copia e non per molte, il che è coerente con lo scopo dichiarato.

Le alternative scartate e il perché, così che la decisione non vada rifatta da zero. Le due condivisioni di rete `\\NAS-INTRA\Backup` e `\\NAS-INTRA3\Public`, con 2952 e 1529 GB liberi, sono NAS aziendali e il progetto è personale. Un disco interno della postazione, tipicamente `E:`, è stato scartato per una ragione tecnica precisa e non per preferenza, ed è il motivo per cui esiste PA-013.

L'utente ha inoltre fissato l'ordine: il backup si prende dopo avere finito di installare il corredo, ARTA compreso, e non prima. È la stessa condizione di sblocco già scritta qui sopra, ribadita esplicitamente il 2026-09-15.

Aggiunta del 2026-09-16 sulla forma dell'accesso, decisa dall'utente. Il T7 resta collegato alla postazione Windows e non viene spostato sulla macchina, quindi Veeam scrive su un percorso locale della macchina e il risultato viene poi trasferito su `J:` attraverso la rete. La scelta ha due conseguenze che vanno scritte perché non sono evidenti e perché nessuna delle due la rende sbagliata, ma entrambe vanno conosciute prima del ripristino.

La prima è che la copia transita sul disco interno della macchina, cioè proprio il disco che il backup esiste per proteggere: finché il trasferimento non è compiuto, quel backup non protegge da un guasto del disco, e l'unico stato che conta come raggiunto è quello in cui i file sono su `J:`. La seconda è che al momento del ripristino il T7 andrà comunque collegato alla macchina, oppure il backup andrà riportato su di essa attraverso la rete, perché il supporto di avvio di Veeam deve poter leggere l'archivio: lo spostamento fisico viene soltanto rimandato, e al momento peggiore per farlo. Se questo diventasse scomodo, l'alternativa resta collegare il T7 direttamente alla macchina, che era la via più breve.

Accertamento del 2026-09-16 che cambia la natura della copia, e va letto prima di ogni altra cosa. Su questa macchina il backup a livello di volume con Veeam non è disponibile: la variante senza modulo del kernel non lo sa fare su partizioni semplici, e i due moduli esistenti, `veeamsnap` e `blksnap`, non compilano contro il kernel `7.0.0-31-generic` perché appartengono a una generazione precedente. Il racconto è in MS-120, MS-121 e MS-122, e la pagina prescrittiva che ne è stata estratta è `docs/10-ambiente/veeam-agent-linux.md`.

Ne discende che questa voce si soddisfa con un backup a livello di file dell'intero sistema, che conserva i file con permessi e proprietà ma non produce una immagine avviabile. La differenza va dichiarata perché cambia il criterio di completamento: il ripristino non è l'avvio di un supporto che riscrive i volumi, ma una installazione nuova del sistema seguita dal riversamento dei file. Per questo progetto la perdita si misura in un'ora di reinstallazione e non in contenuto, perché ciò che costa ricostruire, cioè i quattro prefix Wine, le licenze attivate e la configurazione della catena audio, vive interamente in file.

Resta aperta e consigliata una seconda via per l'immagine avviabile vera, che non passa da Veeam e non dipende dal kernel installato: Clonezilla avviato da chiavetta a macchina spenta, che copia le partizioni così come sono. Richiede la presenza fisica davanti alla macchina e il disco di destinazione collegato a lei, quindi non sostituisce la copia da remoto ma la completa, ed è il modo ragionevole di avere entrambe.

Un fatto misurato il 2026-09-16 sul supporto: il T7 è formattato exFAT, 500 GB complessivi e 78 GB liberi. Non è un impedimento, perché Veeam vi deposita file e l'exFAT non pone limiti di dimensione che contino a questa scala, ma è il motivo per cui l'archivio non porta con sé permessi e proprietà dei file: quelli vivono dentro l'archivio di Veeam e non nel filesystem che lo ospita, il che è esattamente il comportamento voluto.

Aggiunta del 2026-09-10, che apre una discrepanza invece di chiuderla. L'utente ha riconfermato l'intenzione e ha aggiunto di avere già sperimentato Veeam da Ubuntu proprio nel progetto `home-lab-cybersec-networking`. L'affermazione non coincide con l'accertamento riportato nel paragrafo precedente, che in quel repository ha trovato una sola pagina di strategia di backup, dedicata all'agente per Windows, e nessuna occorrenza di `linux` o `ubuntu` nel blocco. Le due si conciliano in due modi con conseguenze diverse, quindi la discrepanza si dichiara. Se l'esperimento su Linux è stato eseguito e non documentato, esiste esperienza riutilizzabile da recuperare, e la sua assenza da quel repository è un difetto di tracciamento di quel progetto e non di questo. Se invece riguardava l'agente per Windows, come la sola pagina esistente suggerisce, l'agente per Linux resta da documentare da zero e la conclusione qui sopra non cambia. La verifica costa una domanda e va fatta quando la voce si sblocca; fino ad allora nessuna delle due versioni va scritta come fatto.

Chiusura del 2026-09-16, per lettura e non per domanda. La discrepanza si risolve nel primo dei due rami: l'esperienza su Linux esiste ed è documentata, ma non nella cartella della strategia di backup, dove era stata cercata. Sta nel censimento hardware del sottoprogetto di consolidamento, dove una delle due macchine Linux porta installati `veeam-libs` e `veeam-nosnap` alla versione `6.3.2.1307` insieme al pacchetto del repository ufficiale, e sta nel documento di passaggio dello stesso sottoprogetto, che dichiara il backup delle due macchine Linux eseguito e collaudato con un ripristino reale, con le macchine riavviate e verificate dall'interno. Il dettaglio riutilizzabile che conta è la variante `nosnap`, cioè quella che non compila alcun modulo del kernel, ed è la scelta giusta anche qui perché Ubuntu Studio porta un kernel proprio. Il racconto, con il compromesso che quella variante comporta, è in MS-117.

## PA-013 - Escludere i backup Veeam dalla sincronizzazione giornaliera di sync-dev

Data di apertura: 2026-09-15. Stato: COMPIUTA il 2026-09-30 con MS-169: `$ExcludeFiles` di `C:\Scripts\sync-dev\Config-sync-dev.ps1` esclude `*.vbk`, `*.vib` e `*.vbm`, verificato con una corsa a vuoto e il suo controllo negativo, e documentato nel README di quel repository. Il commit in `sync-dev` resta un gesto dell'utente.

Che cosa va fatto. Dichiarare allo script `C:\Scripts\sync-dev` della postazione di ignorare i backup Veeam, sia quello di questa macchina sia gli altri che vi si accumuleranno suddivisi per macchina, finché il NAS domestico non sarà disponibile.

Perché esiste, e perché non è un dettaglio. Lo script copia ogni giorno il contenuto di `E:` verso l'SSD esterno T7, cioè il volume `J:`. Un backup di macchina intera collocato sotto `E:` verrebbe quindi ricopiato integralmente ogni giorno verso `J:`, che è circa 30 GB di traffico e di scrittura quotidiani su un disco a stato solido, per duplicare una copia che non cambia. È il motivo per cui la destinazione scelta in PA-011 è la radice di `J:` e non una cartella di `E:`: si evita il problema invece di risolverlo.

La voce resta aperta lo stesso, e non è una precauzione oziosa. La destinazione attuale è dichiaratamente provvisoria e cambierà quando il NAS esisterà; nel momento in cui un backup finisse sotto `E:`, anche solo di passaggio, l'esclusione diventerebbe necessaria e nessuno se ne ricorderebbe. La conoscenza che serve a scriverla, cioè che lo script esiste e che cosa copia, è disponibile adesso e va fissata adesso.

Condizione di sblocco. Nessuna condizione esterna la blocca: è eseguibile in qualunque momento sulla postazione. Diventa obbligatoria quando una destinazione di backup cade sotto un percorso che `sync-dev` copia.

Criterio di completamento. Lo script porta una regola di esclusione che nomina i backup Veeam per percorso o per estensione, la regola è verificata con una corsa a vuoto che mostra il backup non fra i file da copiare, e il comportamento è documentato nel repository che possiede lo script, che non è questo.

Dove vive la decisione di fondo. Il consolidamento del NAS per la macchina privata è tracciato in `E:\home-lab-cybersec-networking\nas-consolidation`, ed è quello il progetto che chiuderà sia questa voce sia la provvisorietà della destinazione di PA-011. Qui resta il legame, perché una voce che dipende da un altro progetto senza nominarlo è una voce che nessuno sa chiudere.

## PA-015 - Impedire meccanicamente agli strumenti tipografici di scrivere sotto .claude/templates/

Data di apertura: 2026-09-16. Stato: compiuta. Costruita nel template il 2026-09-16 con MS-124, arrivata qui il 2026-09-17 con il riallineamento di MS-129, dove la sua efficacia è stata anche misurata.

Che cosa va fatto. Aggiungere agli strumenti `fix-accents.py`, `fix-missing-accents.py` e `fix-dashes.py` un rifiuto esplicito a scrivere qualunque file che si trovi sotto `.claude/templates/`, con un messaggio che ne spieghi la ragione invece di fallire in silenzio.

Perché esiste. `CLAUDE.md` vieta di correggere in questo repository i file che sono copie del template, perché farlo allarga la divergenza che PA-003 esiste per chiudere. Il divieto è oggi affidato all'attenzione di chi lancia il comando, ed è stato violato due volte nella stessa sessione del 2026-09-15 e 2026-09-16, la seconda meno di un'ora dopo averlo scritto come regola in MS-115. Il racconto della ripetizione e della conseguenza che se ne trae è in MS-123.

Il principio non è nuovo in questo progetto ed è precisamente quello che rende affidabile `md-unwrap`, che si rifiuta di scrivere un file il cui rendering cambierebbe invece di fidarsi di chi lo lancia. Una convenzione che un comando può violare per distrazione va difesa dal comando.

Condizione di sblocco. Nessuna condizione esterna la blocca, ma la modifica non va fatta in questo repository: quegli strumenti sono condivisi con `template-claude-developing` e una modifica locale allargherebbe proprio la divergenza in questione. Appartiene quindi alla propagazione all'indietro tracciata in PA-003, ed è una ragione in più per eseguirla.

Criterio di completamento. I tre strumenti rifiutano un percorso sotto `.claude/templates/` con un messaggio esplicito, il rifiuto è coperto da un caso nella suite `tools/test-tipografia.py`, e la modifica è nel template e non soltanto qui.

Esito del 2026-09-16. Tutti e tre i criteri sono soddisfatti nel template, con una aggiunta che la prova ha reso necessaria: il rifiuto ha un interruttore esplicito, `--includi-modelli`, perché dentro il template quei file sono gli originali e una guardia senza scavalcamento avrebbe impedito la manutenzione tipografica del template stesso. La prova nuova lancia gli strumenti come processi, perché la guardia vive nella raccolta dei file e non nella funzione di trasformazione, ed è stata sottoposta alla verifica di non vacuità prescritta da `prove-che-misurano.md`.

## PA-016 - Riallineare il progetto al template dopo i sei commit dal 2026-09-15

Data di apertura: 2026-09-17. Stato: COMPIUTA il 2026-09-22 con MS-164, che ha deciso l'ultimo criterio aperto, cioè `hooks-starter`; la parte documentale era compiuta lo stesso giorno dell'apertura. La riga di stato è stata riallineata al corpo il 2026-09-30, perché dal 22 settembre dichiarava ancora aperta una voce chiusa. La misura dello scarto è in MS-127, l'esecuzione in MS-129.

Che cosa va fatto. Portare qui dal template `E:\template-claude-developing` quattro cose, in quest'ordine, che è quello di quanto pesano. La regola `prove-che-misurano.md`, che qui non esiste (dal 2026-09-29 non è più una regola ma la norma `.claude/skills/prove-che-misurano/RIFERIMENTO.md`, si veda MS-165). Il paragrafo aggiunto oggi a `interaction-style.md` sull'unica eccezione al divieto di grassetto, cioè l'etichetta di campo nei documenti a record fissi. Le versioni aggiornate dei quattro strumenti tipografici, cioè `fix-accents.py`, `fix-dashes.py`, `fix-missing-accents.py` e `test-tipografia.py`, che qui sono indietro rispettivamente di 56, 50, 165 e 219 righe e che contengono la guardia di PA-015. E la valutazione, che è una decisione e non un travaso, se istanziare qui il pacchetto `hooks-starter` con i suoi quattro hook di ciclo e i due strumenti nuovi `check-catalogo.py` e `check-copie-modelli.py`.

Perché esiste, e perché una delle voci pesa più delle altre. Due delle quattro riguardano file che questo progetto carica a ogni sessione, e una divergenza su un file caricato sempre si applica sempre, in silenzio, senza che nessuno la veda: è il caso di `interaction-style.md`. La terza riguarda la catena di verifica che si esegue prima di ogni commit, e dentro quello scarto c'è la guardia nata da un errore commesso in questo repository e costruita nel template con MS-124, che finché non torna indietro lascia possibile proprio qui l'errore che impedisce altrove.

Il motivo per cui lo scarto si riapre, invece, non è una dimenticanza e va scritto perché si ripeterà. Il verso discendente, cioè dal template ai progetti, non ha alcun automatismo e dipende da qualcuno che se ne ricordi, mentre il verso ascendente è un atto deliberato che si compie quando una cosa nasce quaggiù. Nei cinque giorni fra il 2026-09-12 e il 2026-09-17 il verso ascendente è stato percorso due volte, con MS-124 e MS-125, e quello discendente nessuna.

Condizione di sblocco. Nessuna. Va però eseguita dopo la chiusura di PA-011 e non durante, perché tocca la regola di stile e gli strumenti della catena di verifica mentre un lavoro operativo è aperto, e mescolare i due giri renderebbe ambiguo quale dei due abbia causato un eventuale problema.

Criterio di completamento. La regola nuova è presente sotto `.claude/rules/` e nominata in `CLAUDE.md` fra i satelliti tracciati; `interaction-style.md` porta il paragrafo dell'eccezione; i quattro strumenti coincidono con quelli del template, verificato con un confronto file per file e non a occhio; la catena di verifica prima di un commit passa per intero; e la decisione su `hooks-starter` è registrata, qualunque sia, perché una decisione di non adottare è un esito e non un vuoto. Quando il criterio è soddisfatto, PA-015 si chiude insieme a questa, perché la guardia sarà finalmente presente dove serviva.

Voce discendente aggiunta il 2026-09-17 mentre la propagazione ascendente era in corso, ed è la conferma sul campo di ciò che MS-127 diceva in astratto. Il commit `4b7411d` del template, dello stesso giorno, aggiunge a `git-identity-and-repo.md` un quarto asse di identità, cioè la GitHub CLI con il proprio token OAuth su HTTPS distinto dalla chiave SSH, e nello stesso atto de-istanzia quel file portandolo da un elenco di profili concreti a una procedura di rilevamento. Qui quel file è nella forma istanziata con gli alias, le chiavi e le due identità reali di questa postazione, quindi allinearlo non è una copia ma una re-istanziazione, ed è lavoro diverso da quello già fatto. Va eseguito con il resto di questa voce.

Esito del 2026-09-17, poche ore dopo l'apertura, su istruzione esplicita dell'utente che ha superato la mia proposta di rimandare. Quattro criteri su cinque sono soddisfatti e verificati: la regola nuova è presente e nominata in `CLAUDE.md`, `interaction-style.md` porta il paragrafo dell'eccezione, i quattro strumenti coincidono con quelli del template per confronto byte per byte tramite `check-copie-modelli.py`, e la catena di verifica passa per intero. Sono arrivati inoltre due controlli che l'apertura non prevedeva, cioè `check-copie-modelli.py`, entrato nella sequenza obbligatoria, e `check-catalogo.py`, e i sei pacchetti di modelli che mancavano. PA-015 si chiude con questa, perché la guardia è ora presente qui e la sua efficacia è stata misurata e non solo dichiarata. Resta aperto il quinto criterio, cioè la decisione su `hooks-starter`, che è una scelta e non un travaso: va posta all'utente quando il fronte operativo sarà chiuso.

Voce discendente compiuta il 2026-09-22, ed è MS-163. Il quarto asse è re-istanziato in `.claude/rules/git-identity-and-repo.md` con i valori letti sulla postazione e non con quelli generali del template, come la natura istanziata di quel file richiedeva: GitHub CLI 2.100.0 presente e autenticata sull'account `<utente-studio>`, token nel portachiavi e non in un file, ambiti `gist`, `read:org` e `repo`, e i quattro assi che su questa macchina coincidono tutti sull'identità personale, come fatto misurato e non come necessità. L'avvertenza del template sul riconoscimento del repository attraverso un alias SSH è stata verificata e qui non si verifica, quindi il flag `-R` resta con una motivazione diversa da quella originale. L'autorizzazione OAuth è registrata fra le operazioni manuali in `docs/90-riferimenti/licenze-e-registrazioni.md` con ambiti, luogo del token e pagina di revoca. Resta quindi aperto il solo quinto criterio, cioè la decisione su `hooks-starter`, e la condizione che ne rimandava la posa non esiste più.

COMPIUTA il 2026-09-22, ed è MS-164. Il quinto criterio è soddisfatto: l'utente ha deciso di istanziare `hooks-starter` attivando quattro hook su sette, cioè `session-context` e `apertura-sessione` all'apertura, `md-unwrap-auto` sulle scritture e `protect-sensitive-files` come difesa in profondità. I tre spenti lo sono con motivo registrato: `pre-commit-checks` e `secret-scan` non scatterebbero mai, perché intercettano un `git commit` dell'agente che la baseline dei permessi nega e che qui è comunque un gesto dell'utente nel proprio terminale, invisibile a qualunque hook di Claude Code; `chiusura-sessione` è spento perché registrerebbe l'impronta senza sapere se i commit siano stati fatti, producendo il falso positivo che il `CLAUDE.md` prescrive di evitare. Ciascuno dei quattro attivi è stato eseguito e non soltanto registrato, compresi i due versi di `protect-sensitive-files` e un caso costruito per `md-unwrap-auto`, perché un hook che non trova il proprio strumento esce zero senza fare nulla.

## PA-017 - Secondo backup a setup finito, e la decisione se renderlo incrementale

Aggiornamento 2026-11-18, MS-241: il pieno di settembre resta nel deposito Ubuntu; la sua copia esterna è stata sostituita, insieme alla precedente, dal pieno del 18 novembre verificato. Su disco esterno si conserva un pieno corrente e si sostituisce dopo la verifica del successivo; prima di nuovi backup locali va rivalutato il limite di tre punti. La chiusura storica del secondo punto non richiede di conservarne indefinitamente la vecchia copia esterna.

Data di apertura: 2026-09-17. Stato: COMPIUTA il 2026-09-21. L'esecuzione è in MS-148 per il prerequisito e in MS-149 per la corsa, la rilettura e il trasferimento.

Che cosa va fatto. Prendere un secondo backup della macchina quando la ricostruzione sarà davvero finita, cioè a sottofase 8.6 chiusa e fase 8 superata in tutti e cinque i criteri di uscita, e decidere in quella occasione se il secondo punto debba essere una copia completa nuova oppure un incrementale sul primo.

Perché esiste. L'archivio del 2026-09-17 che chiude PA-011 fotografa una macchina il cui allestimento è superato in quattro criteri su cinque: manca l'import GLL di EASE Focus, e se quel criterio si chiuderà cambiando la provenienza dei pacchetti di Wine, come MS-137 misura, lo stato del sistema sarà sensibilmente diverso da quello fotografato. Un archivio che non contiene l'ultima parte del lavoro protegge dal guasto del disco e non dal rifare il passo che è costato di più.

La richiesta dell'utente del 2026-09-17 parla di un backup manuale incrementale, e la parola incrementale porta con sé una decisione che conviene prendere consapevolmente invece di ereditarla dal comando. Il lavoro è già creato con `--maxPoints 2`, quindi una seconda corsa produce per costruzione un secondo punto di ripristino sulla stessa catena e non una copia indipendente: è il comportamento predefinito e non va chiesto. Il punto è che una catena lega i punti fra loro, quindi il secondo dipende dal primo, e un archivio danneggiato porta con sé entrambi. Una copia piena indipendente costa altri 17 GiB e non ha quella dipendenza.

Condizione di sblocco. Che la fase 8 sia chiusa in tutti e cinque i criteri di uscita, oppure che la sottofase 8.6 sia dichiarata chiusa in altro modo, per esempio rinunciando a EASE Focus. Un backup preso prima ripeterebbe l'errore che PA-011 evitava, cioè congelare uno stato intermedio che nessuno vuole ripristinare.

Criterio di completamento. Il secondo punto esiste, il suo esito è `Success`, è stato riletto con la stessa procedura del primo, cioè montandolo e confrontando impronte e conteggi, ed è stato portato fuori dalla macchina e verificato per impronta. La decisione fra catena incrementale e copia piena indipendente è registrata con il suo motivo, qualunque sia, perché una scelta ereditata da un valore predefinito non è una scelta. Vanno inoltre riprese in quella occasione le due cose che PA-011 ha rinviato dichiarandole, cioè la cifratura e la destinazione definitiva.

Un prerequisito nato il 2026-09-17 e da non dimenticare, perché costerebbe trentacinque gigabyte di archivio inutile. Sulla macchina restano due residui del tentativo di sostituzione di Wine, cioè l'archivio `~/prefix-prima-di-winehq-2026-09-17.tar` da 28 GiB e la copia danneggiata `~/wineprefixes.rotto-winehq` da 7,6 GiB. Sono entrambi sotto `/home`, quindi entrerebbero nel backup. Vanno cancellati prima della seconda corsa, e non prima di aver verificato che il corredo funzioni, il che è stato fatto in MS-142.

La procedura da seguire è quella di `docs/10-ambiente/veeam-agent-linux.md`, che dalla fase 5 in avanti vale identica per una corsa successiva.

Esito del 2026-09-21. Il prerequisito è compiuto: i due residui sono stati cancellati dopo avere verificato per conteggio che i prefix in uso fossero integri e che la loro ridondanza vivesse anche nel punto di ripristino del 17 settembre, e `/home` è passata da 66 a 31 GB. La decisione è registrata ed è stata dell'utente: copia piena indipendente e non incrementale sulla catena, perché il punto precedente fotografa uno stato intermedio che nessuno vorrebbe ripristinare e perché un incrementale non si porta fuori dalla macchina da solo. Il secondo punto è stato prodotto in sette minuti con `--activeFull`, pesa 18 214 821 888 byte, dichiara `Success`, e l'elenco dei punti riporta due voci entrambe di tipo `Full` e non corrotte. La prova di rilettura è stata eseguita montando il punto e confrontando tredici impronte e quattro conteggi, tutti coincidenti, con due controlli in più rispetto a quella di MS-132, cioè che i residui cancellati non siano nell'archivio e che il deposito non sia finito dentro se stesso. L'archivio e il file di metadati sono su `J:` con le impronte verificate alle due estremità.

Restano dichiarate e non risolte le tre cose che PA-011 aveva già rinviato, e vanno ridette invece di essere date per note: la destinazione `J:` è provvisoria in attesa del NAS domestico, la cifratura resta rinviata e va ripresa quando la destinazione diventerà definitiva, e un backup a livello di file non dà una immagine avviabile, che resta da prendere con Clonezilla a macchina spenta. La pagina prescrittiva porta ora una fase 8 per la corsa successiva, scritta in MS-150 insieme al ritiro di una affermazione sbagliata sui privilegi.

## PA-018 - Decidere che fare del repository WineHQ rimasto sulla macchina

Data di apertura: 2026-09-21. Stato: COMPIUTA lo stesso giorno. La misura che la apre è MS-145, l'esecuzione è MS-151.

Che cosa va fatto. Decidere se rimuovere il file `/etc/apt/sources.list.d/winehq-resolute.sources` con la sua chiave in `/etc/apt/keyrings/winehq-archive.asc`, se lasciarlo dove è, oppure se conservarlo disattivato, ed eseguire la decisione presa.

Perché esiste. Il repository è il residuo del tentativo di sostituzione di Wine del 2026-09-17: MS-142 rimosse i pacchetti con purga e rimise quelli della distribuzione, ma il repository restò, e nessuno se ne accorse fino alla fotografia finale della fase 11. Non è una voce urgente, perché nessun pacchetto di quella provenienza è installato e `apt upgrade` non installa ciò che non c'è. È però uno stato dichiarato del sistema che nessuno ha deciso di lasciare, e la ragione per cui merita una decisione esplicita è che la prossima persona che legga quel file concluderà che il progetto usa WineHQ, che è esattamente il contrario di quanto MS-141, MS-142 e MS-145 hanno stabilito.

Le tre opzioni, con il loro costo. Rimuovere il file e la chiave è la scelta che lascia la macchina nello stato che i documenti descrivono, costa due comandi privilegiati e perde soltanto la comodità di riprovare, che oggi non serve a nulla perché MS-145 ha accertato che per Ubuntu 26.04 quel repository non pubblica alcuna metà a 32 bit. Lasciarlo dove è non costa nulla e conserva la divergenza fra documento e macchina, che è il difetto da cui questa voce nasce. Conservarlo disattivato, cioè rinominandolo in modo che apt lo ignori, è la via di mezzo e ha senso soltanto se si prevede di riprovare quando WineHQ pubblicherà di nuovo i386, cosa che nessuno ha annunciato.

La mia raccomandazione, che resta una raccomandazione. Rimuovere entrambi, perché il valore di una configurazione conservata sta nel poterla riusare, e qui la misura dice che non è riusabile su questa versione di Ubuntu. Se la decisione fosse invece di conservarla, va scritta qui con il motivo, perché una configurazione lasciata per scelta e una lasciata per dimenticanza hanno lo stesso aspetto.

Condizione di sblocco. Nessuna. Va eseguita sulla macchina con `sudo`, quindi in un terminale interattivo, secondo la prassi del progetto per cui il lavoro privilegiato si esegue a mano su comandi preparati.

Criterio di completamento. Lo stato delle sorgenti di apt sulla macchina coincide con quanto i documenti dichiarano, verificato rileggendo `/etc/apt/sources.list.d/` e non a memoria, e la decisione presa è scritta qui con il suo motivo qualunque essa sia.

Esito del 2026-09-21. La decisione dell'utente è stata la rimozione di entrambi, con il motivo che MS-145 aveva misurato: per Ubuntu 26.04 WineHQ non pubblica alcuna metà a 32 bit, quindi conservare quel repository non conserva alcuna capacità utile a un corredo interamente a 32 bit. Prima di rimuovere è stato accertato che la chiave fosse referenziata dal solo file di sorgenti che spariva con essa e che nessun pacchetto di quella provenienza fosse installato. Dopo la rimozione le sorgenti sono tre, la cartella delle chiavi è vuota, una ricerca di `winehq` sotto `/etc/apt/` non trova nulla, `winehq-stable` non è più conosciuto da apt, e i sette pacchetti Wine della distribuzione sono intatti alla versione `10.0~repack-12ubuntu1` con il prefix a 32 bit che esegue con stato zero. Il racconto, compreso un mio errore nella consegna dei comandi che ha fatto fallire il primo tentativo senza conseguenze, è in MS-151 e MS-152.

## PA-019 - Verificare la catena audio da una sessione grafica attiva sulla console

Data di apertura: 2026-09-21. Stato: COMPIUTA lo stesso giorno, in tutti e quattro i criteri, per la parte di uscita. L'accertamento che la apre è MS-146, l'esecuzione è MS-154 e MS-155, e la chiusura del quarto criterio dopo il riavvio è MS-156.

Che cosa va fatto. Rifare la verifica della catena audio della fase 6 da una sessione grafica attiva sulla console della macchina, e non da SSH, leggendo che PipeWire veda la scheda integrata, che esistano una uscita e un ingresso reali al posto del dispositivo fittizio, e che una riproduzione di prova si senta.

Perché esiste. La fotografia della fase 11 ha raccolto `pactl info` da una sessione SSH e ha riportato `Default Sink: auto_null`, cioè l'assenza di qualunque scheda, mentre ALSA vede regolarmente la `ALC887-VD`. MS-146 ha isolato due cause indipendenti, e nessuna delle due è un difetto di configurazione: la sessione grafica dell'utente non è la sessione attiva del posto, quindi `systemd-logind` ha assegnato allo schermo di accesso la lista di controllo di accesso sui nodi di `/dev/snd/`, e per giunta il processo `wireplumber` di quella sessione, iniziata il 2026-09-09, non ha i gruppi `audio` e `pipewire` che MS-077 aggiunse lo stesso giorno più tardi. Entrambe cadono con un accesso nuovo alla console.

Il punto che rende questa voce diversa da una semplice verifica rimandata è che l'esito raccolto finora non vale né in positivo né in negativo. Una misura fatta nel contesto sbagliato non dice che la catena audio sia guasta e non dice che funzioni, e trattarla come una delle due cose sarebbe il difetto che la regola sulle prove che misurano chiama vacuità: un risultato che si legge senza esercitare ciò che dichiara di esercitare.

Condizione di sblocco. Che l'utente si trovi davanti alla macchina e faccia un accesso nuovo alla sessione grafica. Non è automatizzabile e non va simulata da remoto, perché è precisamente il contesto a essere oggetto della verifica.

Criterio di completamento. Da una sessione attiva sulla console, `pactl list short cards` riporta la scheda integrata, `pactl info` riporta una uscita reale al posto di `auto_null`, il processo `wireplumber` di quella sessione porta i gruppi 29 e 982, e una riproduzione di prova si sente. L'esito va scritto in un microstep, anche se positivo, perché è la chiusura misurata di una domanda che oggi è aperta.

Esito del 2026-09-21. Tre criteri su quattro sono soddisfatti e il quarto va riformulato invece che spuntato. Collegate le cuffie al jack analogico posteriore, i profili analogici della scheda sono passati da non disponibili a disponibili e PipeWire è passato da solo all'uscita analogica, con porta attiva `analog-output-lineout` e sink predefinito reale al posto di `auto_null`: il rilevamento della presenza sul jack funziona, e l'assenza di uscite misurata in MS-146 descriveva fedelmente una presa vuota. La riproduzione di prova è stata udita. L'ordine dei canali è stato verificato con una sequenza a pausa iniziale dichiarata e risulta corretto, cioè primo tono a sinistra e secondo a destra, dopo una prima prova invalidata da due riproduzioni sovrapposte per mio errore. La simmetria fra i canali è stata misurata su richiesta dell'utente e non presenta alcuno scarto, né nel sink di PipeWire né su alcun controllo stereo del mixer della scheda.

Il criterio sui gruppi del processo `wireplumber` non è soddisfatto e non era soddisfacibile nella forma in cui l'avevo scritto. Quel processo non appartiene alla sessione grafica ma al gestore di servizi dell'utente, che resta vivo finché esiste almeno una sessione di quell'utente, comprese le connessioni SSH; un logout grafico non lo tocca e un riavvio del servizio erediterebbe i gruppi del gestore. L'unica via è il riavvio della macchina, che è comunque opportuno per altre ragioni. Il criterio resta come igiene e non come requisito di funzionamento, e la prova che sia ridondante è che la catena funziona senza di esso, perché l'accesso ai dispositivi arriva dalla lista di controllo di accesso.

Resta dichiarato un limite che questa voce non poteva coprire: la simmetria misurata è quella della catena elettrica e digitale, mentre la sonorità percepita alle due orecchie dipende anche dalle cuffie e non è verificabile senza un microfono di misura, che è ciò che PA-012 blocca.

Chiusura del quarto criterio, lo stesso 2026-09-21 dopo il riavvio della macchina, ed è MS-156. Il processo `wireplumber` è nato con la macchina e porta i gruppi 29 e 982, insieme al 978 di `veeam`, quindi il criterio è soddisfatto nella forma riformulata sopra e la voce è compiuta in tutti e quattro i punti. La stessa lettura ha rimosso un limite che questa voce dava per strutturale: con la sessione dell'utente attiva sul posto, `pactl` interrogato da SSH riporta la scheda e una uscita reale, quindi la non informatività della misura remota era contingente su chi tenesse il posto e non una proprietà del canale.

Due dichiarazioni restano al posto di due lavori, e vanno lette come chiusura e non come residuo. La prima è che dopo il riavvio l'uscita predefinita è tornata quella digitale S/PDIF, e non perché la scelta di MS-154 non sia sopravvissuta: nessuna scelta era stata registrata, perché il file `default-profile` di WirePlumber non esiste e il passaggio all'analogico di MS-154 era una selezione automatica per priorità. A jack analogici liberi il profilo digitale è il più prioritario fra quelli disponibili, dato che una presa S/PDIF non ha rilevamento della presenza e dichiara `availability unknown` invece di dichiararsi vuota, quindi l'uscita analogica torna da sé al collegamento del jack e non c'è alcuna persistenza da configurare. La seconda è che quando arriverà l'interfaccia esterna di PA-012 la macchina avrà due schede e la selezione automatica per priorità non sarà più sufficiente: là il dispositivo predefinito diventerà una scelta da dichiarare, e il posto di quella scelta è la parte di ingresso della fase 6, non questa voce.

Resta registrato un residuo trovato dalla stessa lettura e non da una ricerca: il file `default-routes`, datato 14 novembre 2025 e sopravvissuto dentro `/home` alla reinstallazione, registra i volumi di `hdmi-output-0` a zero senza silenziamento. È inerte finché l'HDMI non è in uso, e la sua voce di troubleshooting sta in `docs/10-ambiente/catena-audio-pipewire.md` perché il modo in cui si manifesterebbe, cioè una uscita muta che sembra guasta, porta a cercare la causa nel cavo.

## PA-023 - Configurare le credenziali dei tre strumenti di ricerca

Data di apertura: 2026-10-01. Stato: CHIUSA lo stesso giorno per rinuncia, ADR-031: l'utente ha deciso di non usare strumenti a consumo, quindi le tre configurazioni non si fanno, `.mcp.json` e `.venv` sono tolti e Feynman è disinstallato. Il testo che segue descrive che cosa sarebbe servito.

Che cosa va fatto. Tre configurazioni che l'agente non può e non deve fare al posto dell'utente, perché passano da login e chiavi che vivono negli archivi privati dei programmi e mai in file tracciati.

OpenAlex. Aprire una sessione nuova di Claude Code nel progetto, approvare il server di progetto `openalex` che legge da `.mcp.json`, e completare il login OAuth con `/mcp`. Verifica: `search_works` su una query breve e `get_work` su un DOI noto.

PaperQA2. È installato nell'ambiente virtuale del progetto, `.venv`, alla versione 2026.8.12, con la riga di comando `.venv\Scripts\pqa.exe`. Serve un modello compatibile con LiteLLM e la sua chiave, oppure un modello locale: la chiave va nel livello privato, per esempio una variabile d'ambiente della sessione, e l'indice in una cartella ignorata indicata con `PQA_HOME`, per esempio `_notes/.pqa`.

Feynman. È installato globalmente con npm alla versione 0.5.19, con la telemetria spenta da `FEYNMAN_TELEMETRY=off`. Va eseguito `feynman setup` per scegliere provider e modello, poi `feynman status` deve dichiarare un modello valido.

Condizione di sblocco. Nessuna: dipende da azioni dell'utente.

Criterio di completamento. Le tre verifiche riuscite, con versione, provider e modello di ciascuno annotati nel registro delle licenze e registrazioni, e nessuna credenziale in un file tracciato.

## PA-026 - Indicizzare e convertire i lotti dal 02 al 09 del materiale di studio

Stato corrente al 16 dicembre 2026: compiuta sul perimetro storico dichiarato, con esiti MS-344/345 del 3 dicembre e riscontro MS-413. Recupero OCR concluso; 66 estratti brevi registrati e 13 PDF protetti esclusi dal proprietario. Nuove letture tematiche e manutenzione del vault appartengono a PA-027 e PA-033, non a una ripetizione del recupero storico.

### Cronologia conservata


Data di apertura: 2026-10-02, da MS-188; riformulata lo stesso giorno da ADR-036. Stato: indicizzazione compiuta il 2026-10-02 (MS-189, MS-190), conversione in corso. Al 2026-10-05 sera sono indicizzati e convertiti undici lotti, con 4357 documenti nel manifesto, di cui 431 sotto le 50 parole; l'OCR prioritario ha reso leggibili 12 documenti, cioè Dickason, le due copie scansionate di Colloms, i due Griffiths, Proakis, le due parti di Small sulla cassa chiusa e Kinsler, mentre Izadian falliva perché il suo percorso supera i 260 caratteri, e dal 2026-10-05 sera, con MS-206, lo strumento legge i percorsi lunghi da una copia a percorso corto. L'OCR delle 424 scansioni restanti gira in locale e senza token, e attende il disco `J:` collegato. Il 2026-10-05, con MS-196, è stato aggiunto il lotto 10: tutte le sottocartelle di `J:\MAIN\LOUDSPEAKERS & ELECTROACOUSTIC`, con 499 documenti nuovi per impronta e 21 archivi da aprire, per i quali serve il permesso di scrittura su `J:`.

Che cosa va fatto. Il materiale resta su `J:` e il progetto ne tiene l'indice. Indicizzare con `python tools/indicizza-lotti.py` le voci dei manifesti `research-vault/fonti-locali/lotti-manifest*.json`; estrarre gli archivi da aprire con `python tools/estrai-archivi.py --dest "J:/MAIN/_ESTRATTI ARCHIVI TESI"`, solo con il permesso dell'utente per la scrittura su `J:`; convertire con `python tools/converti-fonti.py`, poi con `--ocr` o `--engine docling` i documenti sotto le 50 parole; rigenerare il registro con `python tools/registro-fonti.py`. Prima di fidarsi di un indice vecchio, `python tools/indicizza-lotti.py --verifica`.

Condizione di sblocco. Il disco `J:` collegato. Su `J:` nessun file si cancella o si sovrascrive.

Criterio di completamento. Ogni voce dei manifesti registrata, ogni documento convertito, e quelli sotto le 50 parole riconvertiti o dichiarati illeggibili con il motivo.

Al 2026-12-02, MS-343 registra 4.156 estratti con almeno 50 parole, 123 brevi e 19 mancanti nel censimento di 4.298 fonti. I 58 PDF ancora da elaborare, i formati brevi già esaminati e le cause dei mancanti sono documentati nel [metodo offline](90-riferimenti/biblioteca-e-vault-fonti.md#recupero-degli-estratti-storici).

MS-344 completa l’OCR dei 58 PDF residui e toglie dal censimento sei impronte di metadati, conservate nello ZIP di origine. Nel perimetro di 4.292 fonti restano 66 estratti brevi e 13 PDF protetti. I primi comprendono 22 PDF già passati in OCR e 44 documenti di altri formati. In MS-345 il proprietario esclude i 13 PDF protetti dal lavoro e indica gli appunti EEASE della magistrale come materiale prioritario per il modello dei diffusori.

Esito corrente. La conversione e il recupero OCR del perimetro storico sono conclusi con le eccezioni registrate. Il conteggio per impronta di una cache su tutti gli inventari comprende anche voci superate ed esclusioni. La chiusura del lotto si riscontra nelle [ricevute del recupero](90-riferimenti/biblioteca-e-vault-fonti.md#recupero-degli-estratti-storici).

## PA-028 - Titoli di documenti personali nel registro pubblico delle fonti

Data di apertura: 2026-10-05, da MS-201. Stato: compiuta il 2026-10-05, con MS-205: storia riscritta, repository ricreato e di nuovo pubblico, verificato. In precedenza aperta per la sola storia pubblicata. Il 2026-10-05, con MS-202 e ADR-040, il registro tracciato non contiene più le copie locali e ogni commit passa da `tools/check-privato.py`; il repository è privato e il commit della mattina è sostituito da `57ae7f8` (MS-203), ma GitHub lo conserva raggiungibile per hash, quindi prima di tornare pubblici serve la richiesta al supporto di GitHub oppure la ricreazione del repository; restano inoltre le frasi sulla provenienza dei libri nei commit da `1d7c7f9` a `fe303ef` e due nomi di archivi di backup in `9022f68`. La riscrittura è provata su una copia con zero occorrenze in 84 commit (MS-204), e la sequenza per il repository vero, con la ricreazione su GitHub, è consegnata all'utente.

Che cosa va fatto. `research-vault/fonti.json` è tracciato, e il repository è pubblico. Il file contiene i titoli di tutte le copie locali indicizzate su `J:`, compresi documenti personali e amministrativi. Le vie sono due, e si possono combinare.
- Togliere dal registro tracciato le voci locali, o i loro titoli, e tenerle in un registro locale ignorato.
- Ripulire la storia pubblicata con una riscrittura e un push forzato, che sono gesti dell'utente.

Condizione di sblocco. La scelta dell'utente.

Criterio di completamento. Nessun titolo di documento personale in un file tracciato, e la decisione sulla storia registrata come ADR.

## PA-031 - Le copie in testo dei documenti personali già nella cache

Data di apertura: 2026-10-06, da ADR-042 e MS-211. Stato: compiuta il 2026-10-06 con MS-212. L'utente ha permesso di cancellare le copie, se non servono ad altri progetti di ricerca. Per ADR-042 nessun progetto può leggerle, quindi non servono a nessuno. Sono state tolte 69 voci dal manifesto e cancellati 68 file di cache, perché due voci condividevano lo stesso file. L'indice `_INDEX.md` della cache è stato rigenerato con 4251 voci, e gli originali su `J:` non sono stati toccati.

Che cosa va fatto. Gli schemi di `_notes/privacy/esclusi-personali.txt` riconoscono dal solo percorso 69 documenti personali indicizzati su `J:`, e tutti e 69 hanno già una copia in testo nella cache `_notes/.tmp-doc-cache/fonti/`, prodotta dalle conversioni dei giorni precedenti. L'elenco dei soli percorsi è nel file locale `_notes/privacy/esclusi-elenco.txt`. Le copie non sono state aperte, e la biblioteca già escludeva quei documenti come non pertinenti. L'utente sceglie fra due strade. La prima è cancellare le 69 copie, che stanno dentro il repository ma in una cartella ignorata, e togliere le loro voci dal manifesto. La seconda è tenerle, sapendo che nessuno strumento le legge più. Prima di qualunque scelta l'utente rilegge l'elenco, per segnalare un documento non personale finito negli schemi o uno personale sfuggito.

Condizione di sblocco. La decisione dell'utente dopo aver riletto l'elenco.

Criterio di completamento. Le copie sono cancellate o tenute per scelta registrata, e gli schemi sono corretti secondo la rilettura.

## PA-034 - SoundCraft sulla macchina Ubuntu Studio: valutare, poi decidere se serve un fork

Data di apertura: 2026-10-26, da una sessione aperta nel progetto `home-lab-cybersec-networking`, dove la macchina compare nel censimento come `linux-desktop-C`. Stato: compiuta l’11 dicembre 2026 per la decisione fra rilascio ufficiale e fork, MS-403. La stessa voce è PA-003 nel progetto gemello `home-recording-training-mixing-setup` e una pendenza di `docs/pendenze-aperte.md` nel progetto della rete.

Che cosa va fatto. L'utente ha chiesto di fare un fork di SoundCraft, la DAW della suite ArtCraft installata sulla postazione Windows, e di personalizzarlo per Ubuntu Studio. Poi ha precisato che i progetti interessati sono questo e quello di home recording, e ha chiesto prima una spiegazione e solo dopo il dettaglio della personalizzazione. Se il lavoro procede, la valutazione nasce in docs/home-recording e il runbook della macchina sotto docs/10-ambiente.

Che cosa si sa, letto il 2026-10-26 e con le fonti in `docs/90-riferimenti/fonti.md`, sezione sulla DAW pilotabile dall'agente. Per usare il programma non serve un fork: upstream pubblica per Linux deb, rpm, tarball, AppImage e Flatpak, e sulla macchina girerebbe passando da ALSA, quindi dal plugin ALSA di PipeWire. Il fork serve solo a cambiare il codice. Upstream dichiara come blocco dell'alpha la mancanza di JACK e della verifica su Linux, il crate `playback` attiva soltanto la feature `asio` di cpal, il mix gira a blocchi fissi di 512 campioni e non c'è hosting LV2, che è il formato dei plugin di Ubuntu Studio. La CLI 0.10.0 installata su Windows espone 480 comandi e 27 plugin interni, contati come righe di uscita di `soundcraft-cli commands` e `soundcraft-cli plugins` dopo averne controllato la prima e l'ultima riga. La licenza è MIT o Apache-2.0, ma nome e loghi ArtCraft vanno tolti in un fork. L'utente ha scelto un nome neutro, anche perché Soundcraft è il marchio dei mixer Harman.

Valore atteso per questo progetto: basso. Misura, crossover e DSP restano a REW, Octave, VituixCAD e CamillaDSP (`docs/60-dsp/54-amplificazione-e-dsp.md`). Restano due usi: preparare i file di prova con `convert` e con il generatore di segnale, e i bounce scriptati per gli ascolti comparati. Il programma non importa coefficienti biquad e non misura. Per l’home recording il valore atteso è preparare sessioni didattiche, ispezionare gli effetti e automatizzare i bounce accanto al percorso di registrazione in Ardour.

Condizione di sblocco. Il riallineamento con l'utente su che cosa debba ottenere da SoundCraft l'home recording.

Criterio di completamento. Una decisione documentata fra rilascio ufficiale e fork. Nel caso del fork servono anche il nome, la sede del repository e la prima milestone, con la verifica sulla macchina secondo `docs/10-ambiente/catena-audio-pipewire.md`.

Esito del 3 dicembre 2026. Per l'esercizio offline verificato si usa il rilascio ufficiale 0.21.0. Il programma modifica la sessione demo ed esporta due bounce identici a pari impostazioni. Il confronto con la base rileva l'intervento sui campioni. La prova hardware su Ubuntu riguarda l'eventuale adozione locale e resta aperta. Un fork si rivaluta solo in presenza di un requisito concreto del percorso didattico. [Procedura e risultati](home-recording/README.md#bounce-didattico-ripetibile).

MS-358 conferma anche il bounce su Ubuntu Studio. I cinque WAV ricadono nelle tolleranze del confronto con Windows. La verifica con dispositivi reali appartiene al collaudo hardware. [Riscontro di parità](home-recording/README.md#verifica-incrociata-con-ubuntu-studio).

Esito del 4 dicembre 2026, MS-358. Il rilascio ufficiale ha prodotto i cinque bounce su Ubuntu Studio. Il confronto con Windows è entro le soglie su ogni WAV e sulle tre misure isolate. Il requisito di bounce offline è verificato su entrambe le piattaforme. La registrazione con dispositivi reali appartiene al collaudo della catena. [Confronto Ubuntu e Windows](home-recording/README.md#verifica-incrociata-con-ubuntu-studio).

Chiusura dell’11 dicembre 2026, MS-403. Il criterio della voce è soddisfatto: il requisito di bounce didattico usa il rilascio ufficiale 0.21.0, verificato su Windows e Ubuntu fino allo schema 2 di MS-402. Un fork si riapre con un nuovo requisito concreto. Registrazione, dispositivi e prestazioni della catena restano nelle voci PA-012 e PA-021; questa chiusura non ne attesta il collaudo.

## PA-035 - Riallineare `tools/doc-ingest.py` alla versione del pacchetto

Data di apertura: 2026-10-26, rilevata da `chiudi -SoloControlli` lanciato da una sessione nel progetto della rete. Stato: compiuta il 2026-10-26, su richiesta dell'utente nello stesso giorno.

Che cosa va fatto. La copia istanziata `tools/doc-ingest.py`, 272 righe, ultima modifica nel commit `1d7c7f9`, è più vecchia di quella del pacchetto `.claude/templates/doc-ingest/doc-ingest.py`, 386 righe. Le mancano `--autotest`, che `chiudi` richiama, ed è per questo che il controllo fallisce con «the following arguments are required: source». Le manca anche `--esclusi`, l'esclusione dei documenti personali prima dell'apertura, e `tools/converti-fonti.py` importa proprio questa copia. Chiunque converta da quella via non ha il presidio di ADR-042. Va verificato se la copia porta adattamenti locali; se non ne porta, si sostituisce con quella del pacchetto e si rilancia `chiudi -SoloControlli`.

Condizione di sblocco. Una sessione aperta in questo progetto, con l'utente.

Criterio di completamento. `doc-ingest.py --autotest` verde dentro `chiudi`, e `converti-fonti.py` che rifiuta di partire senza il file degli schemi di esclusione, oppure una motivazione scritta per tenerla così.

Esito del 2026-10-26. La copia locale coincideva con una versione storica del pacchetto, quindi non portava adattamenti, ed è stata sostituita con quella del pacchetto, uguale alla testa del template. Insieme sono arrivati `tools/cache-storage.py`, che la versione nuova carica dalla propria cartella, e `tools/esclusi-personali.esempio.txt`, che serve al suo autotest. `doc-ingest.py --autotest` dà 21 file e 0 errori, `converti-fonti.py` carica il modulo nuovo con le quattro funzioni che usa, e `chiudi -SoloControlli` è verde. Gravità valutata sulle date e sul codice, senza aprire documenti. La via ordinaria di conversione, `converti-fonti.py`, applicava già l'esclusione per conto proprio prima di convertire (ADR-042). Le cache di `_notes/.tmp-doc-cache/` hanno l'ultima scrittura il 2026-10-07 alle 13:45, e i lotti risalgono a prima della regola, il che è materia di PA-031. Non risulta quindi nessuna conversione senza esclusione dopo l'introduzione della regola, e la falla era latente sulla sola chiamata diretta dello strumento. La causa è nel template: l'allineamento aggiorna soltanto gli strumenti che nel pacchetto stanno in una cartella `tools/`, mentre `doc-ingest.py` sta nella radice del pacchetto. È registrata come lezione L-007 nel progetto della rete.

## PA-040 - Correggere l'avvio del servizio MIDI FluidSynth

Data di apertura: 2026-11-19. Compiuta il 2026-11-19, MS-270/273. Causa riprodotta e isolata: ProtectKernelModules e ProtectKernelLogs con PrivateUsers provocano rifiuto setpcap nel profilo AppArmor unprivileged_userns. Nuovo drop-in dell'utente con quelle sole opzioni disattivate, unità distribuita identica e policy globale invariata. Prova MIDI con nota e controllo silenzioso riuscita su istanza isolata; servizio originale attivo e abilitato anche con nuovo manager della sessione utente. Zero unità fallite nella lettura finale.

Sono rinunciate due restrizioni supplementari della sola unità, senza attribuire al workaround equivalenza con tutte le protezioni originali. Restano avviso UTS e avvisi GLib non bloccanti, prestazioni sotto DAW e periferiche fisiche da qualificare nei relativi collaudi. Non è necessario un altro riavvio per chiudere questa azione.

Criterio di completamento soddisfatto: avvio corretto con motivo documentato, prova funzionale MIDI pertinente e verifica alla nuova sessione utente. Dettaglio, comandi, limiti e ripristino in `docs/10-ambiente/fluidsynth-diagnosi-e-collaudo.md`; evidenze private e copia persistente sulla macchina. La diagnosi iniziale rimane nel collaudo dopo riavvio, come stato precedente alla correzione.
