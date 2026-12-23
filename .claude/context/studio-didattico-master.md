# Studio didattico: racconto evolutivo del progetto

> Punto d'ingresso del livello documentale didattico, distinto dalle schede tecniche di stato e dal registro delle decisioni. Le schede sotto `.claude/context/` dicono che cosa è vero oggi e si riscrivono quando lo stato cambia; `.claude/memory/decisions.md` fissa quale decisione è stata presa, con motivazione e conseguenze, in forma sintetica; `docs/OPERATIONS-LOG.md` registra ogni intervento con la sua verifica. Nessuno dei tre risponde alla domanda a cui risponde questo documento, cioè perché una certa forma di fare le cose era fragile e perché quella che l'ha sostituita è un salto di qualità.
>
> Cresce per voci numerate in ordine cronologico e non si riscrive né si riordina: ogni intervento che merita una voce la aggiunge in fondo. Un difetto isolato senza portata di metodo non genera una voce. Adottato il 2026-09-09 su richiesta esplicita di chi lavora al progetto, quindi le voci partono da quella data e il passato non viene ricostruito artificialmente.

## 1. Le quattro architetture di Wine, e il controllo di uscita che misurava la cosa sbagliata

Contesto. Dopo la reinstallazione del sistema l'ambiente Wine è stato ricostruito seguendo l'ordine che ADR-016 impone, cioè dichiarare l'architettura `i386` prima di installare Wine, perché AKABAK è un eseguibile a 32 bit. Ogni comando della procedura ha risposto correttamente e il controllo di uscita della fase è passato. Il programma non è partito.

Com'era e perché era fragile. La procedura trattava come una proprietà unica quello che sono quattro proprietà indipendenti: l'architettura che il sistema accetta di installare, la presenza fisica del caricatore a 32 bit sul disco, l'architettura dichiarata dentro il prefix, e l'architettura del comando che si digita. Ne dichiarava esplicitamente due, la prima e la terza, otteneva la seconda per inerzia da una opzione che non poteva produrla, e della quarta non parlava affatto. Su questa distinzione mancante poggiavano due difetti concreti. Il primo è che `apt install --install-recommends wine` non installa `wine32`, che il metapacchetto si limita a *suggerire*, e nessuna opzione tira dentro i suggeriti: la riga prescritta non poteva in alcun caso produrre un ambiente a 32 bit. Il secondo è che il comando `wine` di Ubuntu è un collegamento verso uno script che sceglie il caricatore a 64 bit ogni volta che questo è presente, senza guardare né il prefix né l'eseguibile, e ADR-016 impone di averlo presente: su un prefix a 32 bit quel comando fallisce sempre, per costruzione e non per configurazione.

La fragilità peggiore non era però nei due difetti ma nel presidio. Il controllo di uscita della fase era `wine --version`, che risponde con la versione senza caricare alcun prefix, quindi rispondeva correttamente su un sistema incapace di eseguire il programma. Un controllo così non è debole: misura una cosa diversa da quella che deve provare, e la sua riuscita è una informazione falsa. È il terzo caso della stessa forma in questo progetto, dopo il controllo sul nome del kernel nella fase 6, che avrebbe bocciato una catena audio funzionante, e la lettura dei file dei limiti realtime invece di `ulimit`, che dichiarava in vigore permessi che non arrivavano all'utente.

Il salto senior e perché è meglio. La quarta architettura è ora nominata, e con essa la forma dei comandi: ogni invocazione rivolta a un prefix a 32 bit si scrive con `wine32` e con `WINEPREFIX` dichiarato esplicitamente, perché quello script, se il prefix non è dichiarato, ne impone uno proprio e fa concludere che il programma non sia installato. La riga di installazione nomina `wine32:i386` invece di sperare in una opzione, e il controllo di uscita interroga lo stato che rende possibile l'operazione, cioè `dpkg -l wine32:i386`, invece della versione di uno strumento. Il principio generale, che vale oltre Wine, è che un controllo di uscita deve eseguire l'operazione che deve funzionare oppure interrogare la condizione che la abilita, e mai una proprietà che risponde bene in entrambi i casi.

Un secondo guadagno è arrivato senza essere cercato, e discende dalla decisione di azzerare la radice conservando `/home`. Il prefix `~/.wine`, con AKABAK e VACS installati dentro e l'attivazione della licenza scritta nel suo registro, è sopravvissuto all'azzeramento perché vive in `/home`. Aperto con Wine 10 dopo una copia di sicurezza, si è migrato senza rompersi e il programma ha dichiarato `3.2.4 b126 - 32 Professional`. La fase 8 della procedura, che prevedeva di reinstallare i programmi e riattivare la licenza, si riduce quindi a una verifica: è la prima volta che la separazione fra radice e `/home` produce un risparmio misurabile invece di essere soltanto un presidio contro un rischio.

Nella stessa voce vanno dichiarati due miei errori, perché la loro causa è una regola e non una distrazione. Avevo scritto che una sessione SSH non ha display e che quindi il programma andasse avviato dal desktop della macchina, mentre la finestra è comparsa lanciandolo da remoto: l'assenza di una variabile d'ambiente non dimostra l'assenza della risorsa che indica, perché quasi ogni protocollo ha un valore predefinito, e in questo caso la libreria di Wayland ricade sul socket `wayland-0` dentro `XDG_RUNTIME_DIR`, che la sessione remota eredita. E avevo dichiarato rotti i due lanciatori della scrivania perché invocavano `wine-stable`, nome che credevo inesistente: quel file esiste ed è precisamente lo script a cui `wine` rimanda, quindi la mia correzione era una non-operazione che lasciava intatto il difetto vero, cioè il caricatore sbagliato. La causa è di aver trasferito al binario una conclusione verificata sul pacchetto, che sono due oggetti diversi interrogati da due strumenti diversi, e in Debian il sistema delle alternative fa esistere nomi di comando senza pacchetto omonimo.

Dove leggere il dettaglio: [refactor-01-wine-32-bit-su-ubuntu.md](refactor-01-wine-32-bit-su-ubuntu.md).

## 2. Un prefix non è una cartella, è una installazione di Windows

Contesto. Chiusa la fase 7 e le prime sottofasi della 8, il lavoro è passato all'installazione dei programmi della fase 4a, a cominciare da VituixCAD, che è lo strumento con cui si progetta il crossover tenendo conto della direttività. Servivano un prefix nuovo e il suo runtime. Tre comandi consecutivi hanno fallito o rivelato un'assenza, e nessuno dei tre per la ragione che il comando lasciava intendere.

Com'era e perché era fragile. La documentazione trattava il prefix come un percorso, cioè come una cartella da nominare dentro una variabile di ambiente. Da quella riduzione discendono tutti e tre i difetti. La fase 7 crea quattro prefix con quattro righe consecutive e non crea mai la cartella che li contiene, perché chi l'ha scritta ha pensato che Wine creasse il percorso e non la sola foglia: il primo comando fallisce con `wine: chdir to ... : No such file or directory`, che parla di un accesso e non di una creazione e manda la diagnosi sulla pista sbagliata. La pagina del corredo prescrive per quel prefix `dotnet48` e `corefonts`, cioè elenca dipendenze senza dire come verificarne la presenza, e la verifica ingenua inganna: dentro un prefix appena creato esiste una cartella `gecko` che contiene soltanto un segnaposto, quindi la presenza della cartella non prova l'installazione del componente. E l'architettura del prefix veniva nominata come una proprietà unica, mentre gli assi indipendenti sono cinque, contando quello emerso ora, cioè il modo con cui i processi a 32 bit girano dentro un prefix a 64, che su questa installazione è la modalità wow64 dichiarata sperimentale.

La fragilità di fondo è la stessa della voce 1 in una forma nuova. Là erano quattro architetture trattate come una; qui è uno stato trattato come un percorso. In entrambi i casi la documentazione nominava la cosa senza descriverne le proprietà, e in entrambi i casi il costo si è pagato all'esecuzione, cioè nel momento peggiore.

Il salto senior e perché è meglio. Il prefix viene ora caratterizzato prima di agirci dentro, con quattro letture che costano pochi secondi: l'architettura reale dalla riga `#arch` del registro, la presenza dei runtime dal contenuto delle cartelle e non dalla loro esistenza, il comando corretto per quell'architettura, e l'architettura dell'eseguibile installato letta con `file` a installazione finita. La fase 7 porta la creazione della cartella contenitore come primo passo, con la ragione accanto. E la scelta del runtime è diventata una decisione motivata invece di una prescrizione ereditata: si prova prima Mono, che Wine scarica da sé, e si installa il vero `dotnet48` soltanto se il programma non parte. Il ragionamento è asimmetrico ed è il punto che vale oltre questo caso: se la via leggera basta si è evitato il passo più fragile della fase, e se non basta si è guadagnata la ragione per cui quel passo serve, invece di averlo eseguito per prudenza senza sapere se fosse necessario.

Un guadagno collaterale riguarda il metodo e non l'ambiente. Una inferenza marcata come tale in MS-085, cioè che una certa riga di errore appartenesse a un processo di servizio del prefix e non al programma, è stata confermata cinque giorni dopo da una osservazione indipendente, perché la stessa riga compare durante la creazione di un prefix quando nessun programma è in esecuzione. La conferma sarebbe stata impossibile se quella frase fosse stata scritta come certezza: è la dimostrazione pratica che marcare una inferenza non è prudenza formale ma conserva la possibilità di verificarla.

Dove leggere il dettaglio: [refactor-02-il-prefix-non-e-una-cartella.md](refactor-02-il-prefix-non-e-una-cartella.md).

## 3. Un controllo che risponde alla domanda sbagliata, e la quarta volta che accade

Contesto. Installato VituixCAD nel proprio prefix, andava verificato che l'applicazione fosse davvero a 64 bit come la documentazione afferma, perché su quella affermazione poggia la scelta di avere creato il prefix a 64 bit. La pagina del corredo prescriveva come verifica il comando `file` sull'eseguibile installato.

Com'era e perché era fragile. Il comando ha risposto `PE32 ... Intel i386 Mono/.Net assembly`. Letto come si legge per un programma qualunque, `PE32` significa 32 bit, quindi la verifica smentiva la documentazione e condannava il prefix: la conclusione sarebbe stata distruggerlo e rifarlo a 32 bit. Sarebbe stata falsa. Per un programma tradizionale la variante dell'intestazione e l'architettura di esecuzione coincidono, perché le istruzioni dentro il file sono già istruzioni per un processore preciso; per un assembly .NET non coincidono, perché il file contiene codice intermedio tradotto all'avvio, quindi la scelta dell'architettura può essere rimandata all'esecuzione. Un assembly compilato *AnyCPU* è scritto nella variante `PE32` e gira alla larghezza della macchina, cioè a 64 bit su una macchina a 64. La variante dell'intestazione, per quella categoria di file, non è la proprietà che interessa ma una che le somiglia.

La fragilità non era quindi in un comando rotto ma in un controllo che misura una proprietà correlata a quella cercata: la correlazione regge per quasi tutti i programmi e non per questo, e quando non regge il controllo non fallisce, risponde con sicurezza la cosa sbagliata. È la quarta occorrenza della stessa forma in questo progetto, dopo `wine --version` come prova di un ambiente a 32 bit, la lettura dei file dei limiti realtime invece di `ulimit`, e il nome del kernel come prova della bassa latenza. La differenza è che le prime tre erano troppo deboli, mentre questa era sbagliata di segno: avrebbe fatto smontare una configurazione corretta.

Il salto senior e perché è meglio. La verifica interroga ora la condizione vera, cioè i tre flag dell'intestazione del runtime CLI dentro il file, dove `32BITREQUIRED` spento significa AnyCPU e quindi esecuzione a 64 bit. Su VituixCAD il valore misurato è `0x00000001`, cioè il solo `ILONLY`: il programma è AnyCPU, la documentazione aveva ragione, il prefix è corretto. La lettura è stata trasformata in `tools/arch-dotnet.py` perché non è memorizzabile e rifatta a mano produce errori, ed è stata provata su tre casi e non su uno, cioè un assembly AnyCPU, un eseguibile nativo e un file che non è un eseguibile, perché uno strumento provato sul solo caso che lo ha motivato non è provato.

Il principio generale, che vale oltre Wine e oltre .NET, è che un controllo di uscita deve o eseguire l'operazione che deve funzionare, e allora la sua riuscita è la prova, oppure interrogare la condizione che quella operazione abilita, e allora va verificato che sia la condizione vera e non una che le somiglia. Ne discende una domanda da porsi ogni volta che un controllo passa, e che questo progetto adotta come regola: quel controllo potrebbe passare anche nel caso che deve escludere?

Dove leggere il dettaglio: [refactor-03-file-non-basta-per-dotnet.md](refactor-03-file-non-basta-per-dotnet.md).

## 4. Provare il DSP e rispettare la proprietà della pipeline

Contesto. Il passaggio dal collaudo su file al servizio PipeWire richiede di distinguere disponibilità del motore, proprietà della pipeline e comportamento misurato del segnale. Il banco condivide la sessione audio dell'utente.

Com'era e perché era fragile. Un ACK e un servizio attivo potevano sembrare sufficienti, il finally fermava anche una pipeline rifiutata all'ingresso e il controllo negativo accettava un errore di acquisizione come mutazione rilevata. Anche la shell nascondeva un errore attraverso tee. Le prove iniziali non esercitavano questi percorsi.

Il salto senior e perché è meglio. Profilo, grafo e PCM sono verificati distintamente; il ripristino segue la proprietà acquisita dal banco e il controllo negativo riconosce il difetto specifico. Durata e transitorio sono misurati, i comandi conservano sorgente ed esito, la revisione separata aggiunge casi prima rossi e poi verdi. Il costo è mantenere alcuni controlli di orchestrazione oltre alle misure del filtro.

Dove leggere il dettaglio: [refactor-04-dsp-prove-e-proprieta.md](refactor-04-dsp-prove-e-proprieta.md).

## 5. Separare il filtro dal calcolatore e dal diffusore reale

Contesto. L'utente chiede se CamillaDSP escluda Raspberry Pi e analogico e garantisca il doppio uso mix/ascolto. La risposta richiede un confronto dimostrato, non soltanto una descrizione del software.

Com'era e perché era fragile. Il collaudo virtuale era valido nel suo perimetro, ma poteva essere letto come garanzia della somma acustica o della convenienza del PC per ogni impiego. Una funzione matematica, il calcolatore che la esegue e il diffusore montato non sono lo stesso oggetto.

Il salto senior e perché è meglio. Un modello riproducibile verifica LR4 analogico e digitale, ruolo del Q, ritardo e profilo comune, con controesempi che producono la cancellazione prevista. Le conclusioni distinguono prova teorica, banco già misurato e misure hardware ancora necessarie. Raspberry Pi rimane possibile host dello stesso DSP; il doppio uso resta subordinato alle prestazioni fisiche e non esclusivo del digitale. Protocollo, fonti e risultato sono conservati separatamente.

Dove leggere il dettaglio: [refactor-05-crossover-modello-e-misure.md](refactor-05-crossover-modello-e-misure.md).

## 6. Autonomia, clock e prova leggibile

Contesto. L'ascolto a PC spento diventa obbligatorio e l'utente richiede LaTeX per leggere la matematica, oltre allo sviluppo dei componenti e alla riparazione dei controlli.

Com'era e perché era fragile. Il solo riuso del PC non copriva le sorgenti esterne; il numero di porte non spiegava clock e volume. Il confronto RMS del ramo attenuato confondeva armoniche e fondamentale; l'interpretazione del KO accenti guardava la coda del rapporto invece della causa. Una vecchia preview poteva essere scambiata per il PDF corrente.

Il salto di qualità. Due percorsi espliciti condividono l'interfaccia in alternativa; il modello confronta ingombri e limiti fisici, dodici configurazioni passano nel motore con controllo negativo, la misura coerente isola la frequenza richiesta. La correzione minima della docstring mantiene il controllo intatto. Le formule sono consegnate in PDF compilati, con anteprime aggiornate e identificazione dell'artefatto.

Dove leggere il dettaglio: [refactor-06-autonomia-clock-e-prove-leggibili.md](refactor-06-autonomia-clock-e-prove-leggibili.md).

## 7. Fonti identificabili e prove conservate nel riordino

Contesto. L'utente richiede pedigree univoco per tutte le fonti, punti d'uso, lezioni riunite ed elenco completo dei percorsi, con pulizia delle copie e conservazione di ogni microstep.

Com'era e perché era fragile. Una raccolta di link non distingueva registrazione, lettura e uso. Le copie identiche di risultati potevano essere interpretate come spazzatura anche quando attestavano due corse differenti. Una collisione di ID in un dizionario avrebbe nascosto una fonte prima del controllo finale.

Il salto di qualità. La mappa riusa la bibliografia e collega identità/versione ai documenti; i test esercitano collisioni, alias e stati. Catalogo e mappa degli artefatti rendono espliciti i percorsi, mentre un archivio verificato conserva i run superati e riduce le copie espanse. Le lezioni restano legate a evidenze audio e il confronto dei metodi rispetta il confine sui dati esterni.

Dove leggere il dettaglio: [refactor-07-fonti-lezioni-e-prove-conservate.md](refactor-07-fonti-lezioni-e-prove-conservate.md).

## 8. Controllare il motore reale, il grafo e il silenzio osservabile

Contesto. Completare il selettore e controllo comune PC/Pi e rendere consultabili report e simulazioni, senza richiedere hardware.

Com'era e perché era fragile. Il peer di prova non aggiungeva default né caricava in ritardo; autoconnect nullo non impediva link manuali. Finestre riferite ai campioni inviati in FIFO potevano precedere il PCM prodotto. Un ACK o una pagina visibile non dimostrano il livello effettivo delle quattro vie.

Il salto di qualità. Configurazione canonica riletta, identità/clock/grafo osservati, profili attestati e preparazione revocabile. Banco audio reale e browser sono prove distinte. Il rapporto conserva valori e hash; errori e tentativi di mute non confermati restano visibili. Kit e avvio manuale sono pronti, mentre la qualifica fisica rimane esplicitamente sospesa.

Dove leggere il dettaglio: [refactor-08-controllo-ascolto.md](refactor-08-controllo-ascolto.md).

## 9. Conservare fase, volume e provenienza fino alla consegna

Contesto. Completare il confronto reflex, la direttività e i cabinet nominali, senza riaprire le qualifiche fisiche sospese.

Com'era e perché era fragile. Il modello chiuso non conteneva un condotto e i sei pannelli esplorativi non dimostravano fori o rinforzo. Sommare moduli, dimenticare il volume del tubo o firmare un file cambiato dopo la prova avrebbe prodotto un risultato rassicurante e sbagliato.

Il salto di qualità. Circuito complesso, volume e accordo risolti insieme, geometria analitica confrontata con solidi FreeCAD, formati riaperti e mutazioni rilevate. Il kit confronta gli artefatti con le impronte della prova e verifica anche le sorgenti del PDF prima della firma. I limiti fisici restano visibili nel rapporto.

Dove leggere il dettaglio: [refactor-09-fase-volume-e-consegna.md](refactor-09-fase-volume-e-consegna.md).

## 10. Il verde della postazione e la ricostruzione dai sorgenti

Contesto. Dopo MS-319 una copia dei soli sorgenti non trovava risorse conservate soltanto nel vecchio build.

Com'era e perché era fragile. La prova cambiava la destinazione dei grafici, lasciando disponibili font, CAD e PDF della postazione. Il verde non misurava il comportamento di un clone.

Il salto di qualità. Font come input dichiarato, contratti del manifesto con fixture autonome e processi reali in una copia senza i vecchi build. I controlli sulle alterazioni restano obbligatori; le fixture non sostituiscono il collaudo nativo dei CAD.

Dove leggere il dettaglio: [refactor-10-sorgenti-e-risorse.md](refactor-10-sorgenti-e-risorse.md). La stessa separazione fra sorgente e ambiente di prova si applica al nuovo Full di Studio, con pubblicazione dopo il riscontro delle impronte e prova d'uso in ambiente separato.

## 11. Il file valido e il risultato che non rispetta il bersaglio

Contesto. Preparare il confronto con dati di caratterizzazione senza attendere authoring GLL o misure fisiche.

Com'era e perché era fragile. Formato, salvataggio e qualifica del diffusore erano mescolati. La prima implementazione poteva inoltre nascondere una lacuna ai bordi della banda o perdere il riferimento comune fra direzioni.

Il salto di qualità. Schemi espliciti, fase assente conservata, intervalli originali verificati, byte firmati e due verdetti distinti. La fixture fuori bersaglio produce un pacchetto coerente, senza diventare una prova hardware.

Dove leggere il dettaglio: [refactor-11-dati-e-verdetti.md](refactor-11-dati-e-verdetti.md).

## 12. La somma dei moduli nasconde la cancellazione

Contesto. Collegare i dati importati allo studio del crossover senza attendere nuove misure.

Com'era e perché non bastava. Il confronto dei singoli file conserva la fase ma non costruisce la somma dei driver. Sommare i moduli perde la cancellazione; assegnare fase zero a un nullo inventa una misura.

Il salto di qualità. Somma complessa dopo filtri e parametri espliciti, riferimenti dichiarati, qualità degli input separata e nulli conservati come fase mancante. La mutazione della somma dei moduli viene rilevata; il passaggio al confronto successivo mantiene simulated.

Dove leggere il dettaglio: [refactor-12-la-somma-ha-una-fase.md](refactor-12-la-somma-ha-una-fase.md).

## 13. Distinta, collegamento e compatibilità hanno condizioni diverse

Contesto. Portare la base di componenti già studiata verso il progetto esecutivo, senza fingere una qualifica fisica.

Com’era e perché restava aperto. Nome del componente, numero di uscite e prezzo potevano sembrare una catena completa. Il cavo fra uscita bilanciata e RCA e l’IVA di consegna rimanevano condizioni non risolte da quei numeri.

Il salto di qualità. Quantità e collegamenti numerati, decisione V3 nel suo perimetro, prezzi/stock e stime separati, C-01 esplicito e qualifiche false. La distinta non sceglie la vite dal conteggio dei fori e il download HTML non diventa un PDF letto.

Dove leggere il dettaglio: [refactor-13-distinta-e-compatibilita.md](refactor-13-distinta-e-compatibilita.md).

## 14. Una decisione sui dati deve scadere quando i dati cambiano

Contesto. L'adozione del controllo di anonimizzazione incontra listini pubblici e coordinate numeriche che hanno la stessa forma di dati riservati.

Com'era e perché era fragile. L'esclusione per cartella e categoria offerta dal modello avrebbe ammesso anche una riga futura mai letta. Il riconoscitore dei percorsi personali aveva inoltre una categoria assente dal riepilogo: il dato arrivava al calcolo ma non all'operatore.

Il salto senior e perché è meglio. L'eccezione locale conserva categoria, percorso e impronta della riga completa con la motivazione privata. Una modifica del contenuto invalida la decisione precedente; i numeri delle simulazioni restano intatti. Una prova richiede anche che ogni categoria rilevata arrivi al risultato visibile.

Dove leggere il dettaglio: [Eccezioni che scadono quando cambia il contenuto](refactor-14-eccezioni-che-scadono.md).

## 15. Il tempo non noto e il progresso ancora da dimostrare

Contesto. Il proprietario adotta il tutor e chiede rigore dalle basi al livello avanzato, tutti i formati e un percorso senza un tempo dedicato già noto.

Com'era e perché era fragile. Uno scaffold riempito con minuti e frequenza convenzionali avrebbe attribuito risposte mai date. Una roadmap costruita poteva inoltre essere confusa con conoscenza acquisita, soprattutto in un progetto con molte fonti soltanto censite o lette in parte.

Il salto senior e perché e meglio. Il profilo conserva il tempo non noto e dichiara unita logiche a richiesta. Separa la prossima unita dal progresso verificato; distingue enunciati dimostrati, assunzioni fisiche e misure. Il tutor recupera gli estratti autorizzati e registra il superamento soltanto dopo la risposta del proprietario.

Dove leggere il dettaglio: [Tutor e prove di apprendimento](refactor-15-tutor-e-prove-di-apprendimento.md).

## 16. Verificare la configurazione del controllo

Contesto. Il confronto dei collegamenti deve usare i registri e il perimetro effettivi, oltre a un algoritmo corretto.

Com'era e perché era fragile. La bozza ignorava registri esistenti e nascondeva tutte le skill; una prima fixture leggeva anche il registro privato come documento.

Il salto di qualità. Consumare la configurazione reale con Git isolato e verificare fonte sconosciuta, eccezione nel proprio ambito e mutazione delle esclusioni. Sette prove verdi e tre fallimenti pertinenti sulla copia alterata distinguono i comportamenti.

Dove leggere il dettaglio: [La configurazione del controllo](refactor-16-la-configurazione-del-controllo.md).

## 17. Distinguere il risultato dalla chiusura e dal residuo

Contesto. Il proprietario chiede di concludere lo sviluppo conservando nella timeline e nella documentazione tecnica tutto il percorso, e sospende il tutor.

Com’era e perché era fragile. Le verifiche del 15 dicembre erano nel corpo di una voce intestata al 14. Il controllo della memoria segnalava il commit come successivo al lavoro registrato; alcuni riepiloghi continuavano inoltre a proporre OCR, ricezione delle lezioni e avvio al login già completati.

Il salto di qualità. Registrare la chiusura osservata con data e perimetro, conservare il testo storico e mostrare nell’agenda soltanto il residuo. La sospensione del tutor conserva la decisione e non simula progresso di apprendimento. Il sensore cronologico resta distinto dal controllo dei contenuti e delle prove.

Dove leggere il dettaglio: [Lavoro, chiusura e residuo](refactor-17-lavoro-chiusura-e-residuo.md).

## 18. Verificare una norma e verificare una istanza

Contesto. Il gate segnalava micro-passi come non verificabile anche se era adottato con ADR e non prevedeva file da installare.

Com’era e perché era fragile. Il sensore assumeva che ogni capacità avesse una istanza materiale. Svuotare l’elenco o ignorare il caso avrebbe nascosto errori veri; il rapporto dell’allineatore conservava inoltre una seconda assunzione sul solo stato completo.

Il salto di qualità. Una ricetta normativa esplicita richiede un riferimento documentale reale nel progetto. Il controllo dei file rimane per le ricette materiali, e una prova della CLI verifica anche il rapporto letto dall’utente. Il riscontro dell’ADR resta distinto dall’osservanza umana della regola.

Dove leggere il dettaglio: [Norme e istanze](refactor-18-norme-e-istanze.md).

## 19. Salvare prima dell’evento che cancella

Contesto. Il proprietario chiede una nuova sessione pulita con trascrizione integrale e stato esatto del progetto.

Com’era e perché era fragile. Uscire dal launcher prima di copiare può avviare il wipe e rendere indisponibile la sorgente. Una fotografia anticipata non include i messaggi successivi.

Il salto di qualità. Copia privata prima dell’uscita, confronto dei byte decompressi, identità del progetto e della sessione e ricevuta distinta dopo il messaggio finale. Undici prove misurano anche crescita e modifica del prefisso e verifica senza sorgente. La memoria operativa conserva il prossimo passo senza imporre di rileggere l’intero archivio.

Dove leggere il dettaglio: [La copia prima del wipe](refactor-19-copia-prima-del-wipe.md).

## 20. Distinguere una misura dallo stato che manca

Contesto. Il proprietario chiede pacchetti pertinenti e ottimizzazioni utilizzabili anche in Codex.

Com’era e perché era fragile. Un errore del lettore poteva restare zero; una directory cache poteva essere trattata come installazione. I due controlli ordinari di doppia esecuzione passavano già e non distinguevano questi casi.

Il salto di qualità. Validare il report, distinguere stato indeterminato e disabilitato, riparare una cache orfana e provare il vero frontend su profili isolati. Quindici prove misurano il contratto senza attribuirgli l’efficacia di un hook non osservato nella sessione reale.

Dove leggere il dettaglio: [Misurare stato e costo](refactor-20-misurare-stato-e-costo.md).

## 21 - Il perimetro del backup e la prova del recupero

Un filtro per estensione non descrive le configurazioni private disperse fra file estranei. Il piano v2 nomina i file e mantiene lo stesso confine nel manifesto recuperato. La prova scollega gli originali fittizi; il collaudo reale usa una CLI isolata e riscontra anche gli archivi delle conversazioni. Il deposito su supporto distinto resta un risultato separato. [Approfondimento 21](refactor-21-perimetro-backup-e-recupero.md).

## 22. Gli operatori e la fase nelle formule estratte

Contesto. MS-420 prepara il futuro protocollo del basso A24 dalle fonti originali.

Com'era e perché era fragile. L'estrazione di AN 38 perdeva una radice; il rapporto semplice restava dimensionalmente plausibile. Una somma priva di fase avrebbe nascosto anche la cancellazione delle sorgenti.

Il salto di qualità. Pagina originale, derivazione per portata e controprova con sorgenti opposte distinguono le forme. La ricevuta nomina l'esemplare letto e la scheda di acquisizione conserva superfici, fase, geometria e banda comune. Le misure del prototipo restano da eseguire.

Dove leggere il dettaglio: [Operatori e fase nelle fonti](refactor-22-operatori-e-fase-nelle-fonti.md).

## 23. La pulizia e gli oggetti condivisi

Contesto. MS-421 riproduce il blocco del pulitore sui temporanei Git di Windows.

Com'era e perché era fragile. Le prove con file ordinari lasciavano invisibile ReadOnly. Una correzione generale degli attributi avrebbe cambiato anche una copia esterna collegata allo stesso oggetto. La riga Codex della parità non esercitava il pulitore.

Il salto di qualità. Recupero limitato al file regolare con collegamento unico nel target validato, errori conservati e prova condivisa per i due client. Diciannove casi e la CLI su oggetti Git reali misurano il comportamento; il caso con hard link distingue la guardia necessaria.

Dove leggere il dettaglio: [Pulizia, attributi e parità](refactor-23-pulizia-attributi-e-parita.md).

## 24. La curva vicina e la fase esportabile

Contesto. Dopo la verifica delle fonti, la curva vicina equivalente rimaneva un ingresso da costruire manualmente per il raccordo.

Com'era e perché era fragile. Peso per area, perdita della fase o cambio implicito del riferimento potevano alterare la ricostruzione pur lasciando un file leggibile. Una cancellazione numerica poteva ricevere una fase senza significato.

Il salto di qualità. Pesi per raggio e riferimento esplicito, schema con condizioni del modello, originali e impronte e maschera delle cancellazioni. Le controprove alterano peso e fase; il banco concatena due CLI esistenti senza trasformare il risultato sintetico in una misura.

Dove leggere il dettaglio: [Somma vicina e fase esportabile](refactor-24-somma-vicina-e-fase-esportabile.md).

## 25. Conservare gli ingressi e poter ripetere la derivazione

Contesto. Il bundle vicino archiviava gli originali, mentre il controllo ordinario li cercava ancora nella cartella di acquisizione.

Com'era e perché era fragile. Dopo una copia o un recupero, la presenza di tutti i file e delle impronte non provava che la somma conservata derivasse da quegli ingressi. Scegliere automaticamente un manifesto avrebbe aggiunto una convenzione non registrata.

Il salto di qualità. Identità esplicita del manifesto, verifica dell'inventario prima delle letture e ricalcolo isolato dai soli ingressi archiviati. La controprova aggiorna ingresso e impronte mantenendo il risultato vecchio; il banco CLI funziona senza gli originali fittizi e conserva la consegna. Compatibilità e dipendenza dalle versioni restano dichiarate.

Dove leggere il dettaglio: [Integrità e ricalcolo del bundle](refactor-25-integrita-e-ricalcolo-del-bundle.md).

## 26. Ripetere le campagne dalle evidenze del collaudo A24

Contesto. Il collaudo della coppia archivia e ricalcola i risultati usando i dataset diretti. Una prova precedente portava al collaudo una singola campagna con la curva vicina già pronta.

Com'era e perché era fragile. Il ricalcolo del rapporto poteva riuscire anche se gli allegati avevano perso una sorgente o se entrambe le casse ricevevano la stessa risposta diretta.

Il salto di qualità. Il banco parte dalle sorgenti separate, costruisce entrambe le campagne e ripete somma e raccordo dagli allegati archiviati. Le dieci curve riprodotte vengono confrontate con quelle effettivamente lette dal collaudo e con le risposte attese, distinte per cassa.

Dove leggere il dettaglio: [Recupero delle campagne A24](refactor-26-recupero-delle-campagne-a24.md).

## 27. Collegare il gateway all'interfaccia osservata

Contesto. Il primo accesso a Studio sulla rete di casa richiede l'indirizzo e il MAC della scheda in uso.

Com'era e perché era fragile. L'indirizzo e la route letti in due liste potevano provenire da Ethernet e Wi-Fi diversi. Un indirizzo residuo poteva anche restare visibile dopo la perdita del collegamento.

Il salto di qualità. Il riscontro parte dall'interfaccia dichiarata, lega indirizzo e gateway e distingue una lettura fallita da un dato assente. Le prove alterano il filtro sull'interfaccia e lo stato del collegamento. Il risultato prepara i passaggi successivi del runbook.

Dove leggere il dettaglio: [Scheda LAN dalla console](refactor-27-scheda-lan-dalla-console.md).

## 28. Conservare l'identità di un Full al cambio di percorso

Contesto. Il Full di Studio si può consegnare sulla macchina oppure dalla postazione.

Com'era e perché era fragile. Dalla postazione la cartella portava solo la data. Il secondo Full della giornata entrava in conflitto con il primo, e un vecchio parziale poteva restare fuori dal percorso usato su Ubuntu.

Il salto di qualità. Entrambi i percorsi usano l'orario del Full. La provenienza permette di riprendere le vecchie cartelle, dando precedenza a una consegna completa. La prova verifica le impronte della coppia e intercetta un tentativo di trasferimento superfluo prima che inizi.

Dove leggere il dettaglio: [L'identità della copia Full Veeam](refactor-28-identita-della-copia-veeam.md).
