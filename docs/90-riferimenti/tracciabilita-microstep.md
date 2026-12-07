# Perché ogni microstep serve a due monitor: la catena che lega il registro al progetto

> Pagina di raccordo. Il registro dei microstep dice che cosa è stato fatto, come è stato verificato e con quale esito, ma non dice a quale fase del progetto ciascun intervento serva, e a leggerlo di seguito si ha l'impressione di un lavoro di sistemistica che ha perso di vista il proprio scopo. Questa pagina fornisce il legame mancante, per blocchi e non voce per voce, e dichiara la convenzione che lo rende esplicito nei microstep successivi.

## Perché questa pagina esiste, e perché non si è corretto il registro

La lacuna è reale e va nominata invece di essere aggirata: fino a MS-096 la maggior parte delle voci spiega il perché tecnico dell'intervento, cioè perché quel comando e non un altro, e non il perché di progetto, cioè che cosa di due diffusori da costruire dipenda da quell'intervento. Chi legge il registro dall'inizio incontra fini riga, prefix Wine, allineamenti al template e diagnosi di driver grafici, e può legittimamente chiedersi dove siano finiti gli altoparlanti.

La correzione non poteva però essere la riscrittura delle voci passate, per due ragioni. La prima è che la convenzione del registro lo vieta esplicitamente: non si riscrive una voce passata, e se un intervento successivo la corregge si aggiunge una voce nuova che dichiara di superarla. La seconda è che una riscrittura di novantasei voci fatta a posteriori produrrebbe un documento che sembra essere sempre stato giusto, che è precisamente il difetto che questo progetto evita quando ritira una inferenza invece di cancellarla.

La forma corretta è quindi additiva: il legame si fornisce qui, una volta, per blocchi omogenei, e si rende obbligatorio d'ora in avanti.

## La catena, dall'obiettivo all'ambiente

L'obiettivo è una coppia di monitor da studio a due vie per un punto di ascolto domestico noto, con una risposta lineare entro più o meno 2 dB in asse e fino a più o meno dieci gradi fuori asse, da 60 Hz a circa 20 kHz, misurata al punto di ascolto reale e non in campo libero. Da questo obiettivo discende tutto il resto, e conviene percorrere la catena all'indietro perché è così che si capisce perché si passa il tempo su Wine.

La misura al punto di ascolto reale, e non in campo libero, implica che la stanza entri nel progetto come vincolo e non come disturbo: è ADR-002, ed è la scelta che dà forma a tutto. Se la stanza entra nel progetto, serve un modello della stanza validato contro una misura reale, che è il ramo delle fasi 1, 2 e 3. E serve uno strumento capace di mettere insieme il modello della stanza e il modello del diffusore in un solo calcolo, perché il comportamento al punto di ascolto non è la somma di due simulazioni fatte separatamente: è la fase 5.

Quello strumento è Akabak, e la ragione per cui il progetto gli dedica tanta documentazione è che è l'unico gratuito a fare elettroacustica e acustica ambientale insieme. Akabak è un programma Windows, non ha equivalente libero per questo compito, e la stessa cosa vale per VituixCAD nella fase 4a, dove serve il crossover multivia con la direttività. Ne discende che il progetto ha bisogno di Wine, e che la parte fragile del setup non è Linux ma Wine: è la ragione per cui l'ambiente ha una cartella di documentazione propria invece di una nota a margine.

Da qui la conseguenza che spiega la forma del registro. Ogni ora spesa a capire perché il comando `wine` scelga il caricatore sbagliato, o dove un programma scriva le proprie preferenze, non è lavoro di sistemistica che ha sostituito il progetto: è la condizione perché la fase 5 possa essere eseguita. Un ambiente che non parte rende il progetto non eseguibile, non più lento.

## La mappa per blocchi

Aggiornamento del 2026-11-20. La mappa originaria sotto rimane una spiegazione dei blocchi storici; i passaggi recenti si collegano così al progetto. I numeri sono ricercabili nel [registro completo](../OPERATIONS-LOG.md), che conserva comandi, esiti e rettifiche.

| Microstep | Fase e dipendenza costruttiva |
|---|---|
| MS-233-236 | Requisiti e postazione: proposta condivisa, quote ufficiali del ripiano, schermo economico e supporto del falegname. Alimentano gli ingombri della fase 4. |
| MS-237-242 | Quattro vie software, backup e CPU: capacità e reversibilità dell'ambiente che esegue simulazioni e DSP. Nessuna prestazione acustica dimostrata. |
| MS-243-245 | Strumenti posseduti, CAD e autonomia documentata: inventario della catena e strumenti della fase 4b. |
| MS-246-258 | DSP persistente, guasti osservati, controlli negativi e ripristino: rendono ripetibile il banco della fase 4a e distinguono servizio disponibile da audio effettivo. |
| MS-259-263 | Cabinet parametrici, viste, profili e trasferimento: confronto degli ingombri prima del CAD esecutivo e dei tagli. |
| MS-264-269 | Consegna, riavvio e ripetizione dei collaudi: verifica di persistenza prima di portare a casa la macchina; guasto MIDI separato. |
| MS-270-274 | Diagnosi e correzione FluidSynth con controllo senza note: recupero della funzione musicale condivisa con l'home recording e preparazione del backup. |
| MS-275-277 | Backup riletto, copia esterna e pulizia autorizzata: conservazione del setup e dei modelli, con impronte e spazio recuperato. |
| MS-278 | Uso quotidiano CamillaDSP: collega stereo, quattro uscite e quattro canali di potenza, lasciando esplicite le parti hardware mancanti. |
| MS-279-281 | Fonti primarie, modello LR4 e manuale esteso: motivano la scelta PC/Pi/analogico, dimostrano le proprietà ideali e mostrano perché la fase 8 richiederà misure reali. La mappa documentale collega cronaca, procedure e didattica. |
| MS-282 | Copertura dell'indice, link, PDF e controlli finali: conserva prove e limiti della consegna, distinguendo i rilievi generali di chiusura dalle misure acustiche ancora mancanti. |
| MS-283-285 | Requisito di autonomia obbligatorio, ritiro della diagnosi errata del KO e progetto dei due host: collegano sorgenti esterne, clock, canali e volume alla catena condivisa. |
| MS-286-287 | Modelli dei driver e dodici elaborazioni con controesempio: sviluppano la base di componenti e profili per la fase 4, mantenendo aperta la qualificazione fisica della fase 8. |
| MS-288-289 | LaTeX/PDF leggibili, artefatti identificati e controlli di chiusura riparati: rendono riutilizzabile il progetto teorico e verificabile la sua consegna. |

La mappa è per blocchi omogenei e non voce per voce, perché molti microstep servono lo stesso scopo e ripeterlo novantasei volte sarebbe rumore. Per ogni blocco si dichiara a quale fase del workflow serve e che cosa sarebbe impossibile senza di esso.

*Impianto documentale, indicativamente da MS-001 a MS-014 e da MS-017 a MS-020.* Conversione del documento sorgente in un albero navigabile, verifica che la copertura sia integrale, impianto degli strumenti di verifica e delle regole. Serve tutte le fasi e, soprattutto, serve il secondo esito dichiarato del progetto, che non è l'oggetto ma la comprensione: un percorso documentato che spieghi perché ogni scelta è stata fatta, riutilizzabile su un progetto successivo. Senza questo blocco il progetto avrebbe un documento sorgente in formato binario, non diffabile e non verificabile, e la catena delle decisioni vivrebbe nella memoria di una persona sola.

*Accesso alla macchina e sua fotografia, indicativamente MS-008, MS-015, MS-016 e da MS-027 a MS-033.* La macchina Ubuntu Studio è il luogo dove girano le fasi da 1 a 5. Senza accesso remoto amministrarla costa una sessione fisica per ogni comando; senza la fotografia dello stato iniziale la decisione fra aggiornare e reinstallare sarebbe stata presa al buio, e dopo la formattazione quelle informazioni non sarebbero più state recuperabili. Questo blocco ha inoltre prodotto la scoperta che ha corretto tre decisioni successive, cioè che Akabak è a 32 bit.

*Corredo software e trasferimento, indicativamente da MS-021 a MS-026, MS-034 e da MS-039 a MS-048.* Il corredo contiene gli installer di VituixCAD per la fase 4a, di EASE Focus con il database dei GLL, di ARTA per la fase 8, e il database dei GLL è materiale della fase 5 quando si confronta il proprio diffusore con modelli commerciali. Il trasferimento verificato per impronta è ciò che consente di cancellare le copie esterne senza perdere nulla, ed è la ragione per cui esiste PA-010.

*Licenza di Akabak, indicativamente MS-050, da MS-051 a MS-053, MS-085, MS-089 e MS-094.* Akabak è lo strumento della fase 5 e la sua licenza è legata all'identificativo della macchina. Verificare che il codice sopravviva alla reinstallazione non è pignoleria amministrativa: se non fosse sopravvissuto, la fase 5 sarebbe stata bloccata da una trattativa con l'autore del software invece che da un problema tecnico, e la reinstallazione stessa sarebbe stata una scelta da rivedere.

*Reinstallazione del sistema, indicativamente da MS-059 a MS-077.* Il sistema precedente era su un rilascio fuori supporto, quindi ogni intervento successivo avrebbe accumulato attrito, e la ricostruzione pulita dell'ambiente Wine risolveva nello stesso passaggio i guasti registrati. La conservazione di `/home` è la parte che si è rivelata decisiva per il progetto, perché ha fatto sopravvivere il prefix Wine con i programmi installati e la licenza attiva, riducendo le sottofasi 8.1, 8.2 e 8.4 a verifiche.

*Ambiente Wine, indicativamente MS-050, da MS-081 a MS-087, MS-090 e da MS-093 a MS-096.* È il blocco che a leggerlo sembra più lontano dagli altoparlanti ed è quello senza il quale le fasi 4a e 5 non esistono. Le scoperte di questo blocco hanno una conseguenza diretta sul lavoro di progettazione: il comando corretto per un prefix a 32 bit decide se Akabak parte, il modo di trasferimento verso VACS decide come si guardano i risultati di ogni iterazione della fase 5, e la cartella di lavoro decide dove si accumulano i dati spettrali di quelle iterazioni.

*Catena audio e interfaccia, indicativamente MS-030, MS-035, MS-036 e MS-079.* La fase 1 è la misura reale della stanza con microfono calibrato, e la fase 8 è la verifica finale con lo stesso strumento. Entrambe richiedono un ingresso microfonico con alimentazione phantom, che questa macchina non ha: è il solo blocco del progetto che non dipende da lavoro ma da un acquisto, tracciato come PA-012, e da esso dipende la scelta del microfono in un ordine non invertibile. I parametri di avvio e i limiti realtime verificati in questo blocco servono perché una misura acustica con buffer sottodimensionati produce artefatti che si scambiano per comportamento della stanza.

*Igiene documentale e strumenti, indicativamente MS-014, MS-056, MS-062, MS-063, MS-071, MS-078, MS-088, MS-091 e MS-092.* Questo blocco non serve alcuna fase del progetto, e dirlo è più onesto che forzare un legame. Serve il secondo esito dichiarato, cioè che la documentazione resti affidabile: uno strumento tipografico che corrompe i file che deve correggere, o un registro che mescola fini riga, degradano il documento che dovrà spiegare fra un anno perché il crossover è quello e non un altro.

## La convenzione, valida dai microstep successivi

Dal 2026-09-14 ogni microstep nuovo dichiara in apertura, subito dopo il perimetro, a quale fase del workflow serve e che cosa del progetto dipenda da esso. La forma è una frase, non una sezione, e quando l'intervento non serve alcuna fase lo dichiara, come fa il blocco dell'igiene documentale qui sopra: un legame inventato è peggio di un legame assente, perché fa credere che tutto sia giustificato.

La convenzione è scritta anche nella sezione `Convenzione` del registro, così che chi scrive una voce nuova la trovi dove la cerca invece che in questa pagina.

## Riordino con conservazione, MS-292/294

Il nuovo blocco serve il secondo esito del progetto, cioè poter ricostruire e imparare ogni scelta, e trasversalmente le fasi che dipendono da manuali e dati. MS-292 collega identità delle fonti e usi senza sostituire la bibliografia; MS-293 comprime le prove superate mantenendo percorsi e impronte; MS-294 riunisce metodo, lezioni e catalogo. I percorsi storici `build/...` ricollocati si ritrovano nel manifesto `_notes/archivio-prove/20261120/manifest.json` e nel corrispondente ZIP. Nessuna voce cronologica precedente viene corretta per far sembrare che l'archivio esistesse già.

## Controllo quotidiano e accesso ai report, MS-308 e successivi

Serve le fasi DSP/integrazione PC e autonomia, con qualifica fisica sospesa. MS-308 definisce il piano e riusa le dipendenze disponibili; MS-309/311 documentano normalizzazione, FIFO, pannello, prove e figura del basso; MS-312 chiude la guardia del grafo e la perdita di identità. I passi successivi registrano la correzione delle finestre PCM, la consegna documentale e il gate. Il manuale 61 contiene procedure e limiti, il deep dive 8 le motivazioni e STATO-PROGETTO i collegamenti a tutti i report tematici e alle simulazioni. Non esiste un nuovo registro concorrente di pendenze.

## Evidenze dal MS-353 al MS-359

Questi rimandi completano le voci del [registro operativo](../OPERATIONS-LOG.md). Per ogni passaggio indicano gli ingressi, la sonda che distingue il caso riuscito e l'artefatto da rileggere. Gli archivi temporanei eliminati dopo la verifica si ricostruiscono con i comandi dei rispettivi capitoli.

| Microstep | Ingressi, verifica ed esito | Collegamento al progetto |
|---|---|---|
| MS-353 | Due dataset direzionali, sweep sintetici ripetuti e bersaglio dichiarato. Il comando produce 52 voci con impronte e ricalcola dal solo ZIP. Una deviazione in un singolo sweep fa scattare il controllo della ripetibilità. Undici prove. | Consegna indipendente dalla cartella originale e futuro confronto acustico della coppia. [Procedura A24](../70-realizzazione/70-realizzazione-e-verifica.md#rapporto-acustico-e-archivio-di-un-profilo) |
| MS-354 | Demo SoundCraft 0.21.0, finestra da 10 a 14 s. Varianti di fader ed EQ isolate, confronto spettrale e pareggio RMS. Due generazioni producono lo stesso ZIP. Cinque prove. | Esercizio di mixing su file. [Misure e comandi](../home-recording/README.md#esercizio-su-fader-ed-eq) |
| MS-355 | Piano a sei gruppi, due SQLite e sorgenti LaTeX. Due recuperi con J indisponibile, 4.979 file, 23 facsimili e 4.279 mirror attivi. La tesi si ricompila in 18 pagine con testo identico. Il test intercetta WAL attivo e dati alterati a parità di lunghezza. | Conservazione privata di letteratura, letture e tesi. [Procedura di recupero](biblioteca-e-vault-fonti.md#copia-e-recupero-dei-dati-della-ricerca) |
| MS-356 | SIGKILL del pannello con CamillaDSP ancora in funzione. La prova misura segnale durante l'interruzione e la prima risposta HTTP al riavvio. A 44,1 e 48 kHz si confermano mute, -60 dB e rifiuto dell'avvio prima di preparare. | Ripartenza software della catena d'ascolto. [Banco e manuale](../60-dsp/61-camilladsp-manuale-tecnico.md#prova-reale-e-risultati-conservati) |
| MS-357 | Due impronte su J confrontate con il Full Veeam locale. Da quel punto montato si recuperano otto file per 8.224.032 byte, con verifica di contenuto e permessi ordinari. Si controlla che il mount sia chiuso e il catalogo invariato. | Recupero campionato di Ubuntu. [Procedura e copertura](../10-ambiente/backup-finale-setup-2026-11.md#prova-di-recupero-in-una-cartella-separata) |
| MS-358 | Tarball Linux del rilascio ufficiale verificato. Il banco Ubuntu e quello Windows esportano la stessa finestra. Il residuo massimo RMS dei cinque WAV è 2,04 × 10⁻⁶ del fondo scala. | Portabilità del laboratorio offline di mixing. [Confronto fra piattaforme](../home-recording/README.md#verifica-incrociata-con-ubuntu-studio) |
| MS-359 | Dai tre manifesti SOS a tre profili PCM. Impulso distinto per lato e trasformata su 242 frequenze. Errore normalizzato massimo della somma 5,31 × 10⁻⁸, con inversione e ritardo ancora fuori bersaglio. | Verifica del passaggio dal modello al motore DSP. [Metodo e risultati](../50-progettazione/66-somma-acustica-e-crossover-su-file.md#confronto-con-camilladsp-su-file) |

## Evidenze dal MS-360 al MS-367

| Microstep | Ingressi, verifica ed esito | Collegamento al progetto |
|---|---|---|
| MS-360 | Sessione vuota Ardour e arresto dell'interprete Lua riprodotto su Ubuntu. | Il [registro operativo](../OPERATIONS-LOG.md) conserva il primo esito, approfondito nei passi successivi. |
| MS-361 e MS-362 | Cinque WAV a 44,1 e 48 kHz, conversione PCM24→PCM16 e scarto fra canali pari a zero campioni. | [Banco ingressi](../home-recording/README.md#prova-dei-cinque-ingressi-su-wav) per la futura lettura delle esportazioni. |
| MS-363 | Sessione vuota, GDB, backend Dummy e marcatore di apertura raggiunto. | La riapertura minima fa proseguire la diagnosi del generatore Ardour. |
| MS-364 | Quattro esecuzioni isolate, tre riaperture riuscite e arresto durante la prova che crea una traccia. | Il guasto viene circoscritto alla fase di costruzione della sessione. |
| MS-365 | Firme dell'API verificate sul sorgente Ardour 9.0. Creazione e salvataggio della prima traccia con collegamento al master. | Base per il generatore ripetibile. |
| MS-366 | Creazione, pubblicazione su ZIP e riapertura in un secondo processo. Verificati 48 kHz, cinque playlist, panorama, dieci collegamenti interni e assenza di destinazioni esterne memorizzate nello ZIP. | [Sessione riusabile](../home-recording/README.md#sessione-ardour-a24) prima della qualifica su dispositivi reali. |
| MS-367 | PDF personale rigenerato, pagina cambiata ispezionata e sei cartelle Xvfb rimosse. Controlli mirati dello Stack e della consegna PDF ripetuti. | [Recap corrente](../latex/pdf/recap-progetto.pdf) e diario operativo. |

## Evidenze dal MS-368 al MS-372

| Microstep | Ingressi, verifica ed esito | Collegamento al progetto |
|---|---|---|
| MS-368 | Help dell'esportatore installato. Confermati formato PCM24, master e intervallo di sessione. | Scelta del punto d'ingresso nativo per il collaudo PA-021. |
| MS-369 | Cinque WAV nelle playlist Ardour, master stereo da 48.000 frame e guadagno centrale -3 dB. Residuo massimo 6,56 × 10⁻⁸. | [Controllo digitale del master](../home-recording/README.md#dal-banco-a-cinque-wav-al-master-stereo). |
| MS-370 | Scambio dei riferimenti batteria respinto sul PCM. Al primo nuovo progetto emerge l'esito intermittente del secondo salvataggio. | Controprova del banco e regressione della rigenerazione isolata. |
| MS-371 | Identificate le connessioni del metronomo su Dummy. Otto generazioni riuscite dopo la correzione, poi master ripetuto a parità di impronta con sessione nuova. | [Ricevuta del collaudo DAW](../../research-vault/collaudo-ingressi-daw-20261204.json). |
| MS-372 | Le pendenze leggono le ricevute. Impronta del WAV verificata, viste temporanee rimosse e pagine 8 e 9 del recap controllate. | [Recap corrente](../latex/pdf/recap-progetto.pdf) e diario operativo. |
