---
generated-from-commit: 713fd8ff6e990fedb59c226a2fe708c1ec574bd1
generated-from-branch: main
generated-date: 2026-09-04
covers-paths:
  - tools/**
  - docs/**
last-verified-commit: 4f99da9e4e2429428a251a39b05c952215837f35
---

# Stack del progetto

## Strumenti di progetto dal template 11ebe94, MS-431

tools/verifica-schede.py controlla anche la forma di .claude/memory/index.md e, con --stage, rifiuta un commit che tocca un file coperto da una scheda né aggiornata né dichiarata nel work-log. tools/chiudi-sessione.ps1 esegue questa prova alla fine dei controlli, prima del commit. tools/verifica-ripresa.py segnala un file di ripresa più vecchio dell'ultima voce del work-log. tools/lint-memoria.py usa la definizione comune di manutenzione in .claude/templates/tools/manutenzione.py e conserva gli adattamenti locali.

## Consegna della coppia Veeam, MS-428 del 23 dicembre 2026

tools/consegna_full_studio.py usa data e orario del punto per nominare i nuovi Full da entrambi i trasporti. La provenienza autorizza il riuso delle vecchie cartelle datate, compresi i parziali ancora da completare. La rilettura della coppia completa confronta SHA-256 e dimensioni con il Full richiesto. Le prove in tools/test_backup_ubuntu.py esercitano il percorso su Windows e Linux con file fittizi.

## Piano atteso e destinazione dei backup, MS-427 del 22 dicembre 2026

tools/backup_ricerca.py confronta il piano esterno esplicito nelle operazioni verifica e ripristina. Se manca l'opzione, usa il piano incorporato nello ZIP. L'inventario con ricevuta rifiuta i percorsi selezionati dal piano. Per la creazione dello ZIP la guardia copre l'intera directory ricorsiva, dati i temporanei di scrittura. tools/test_backup_ricerca.py ha ventidue prove, inclusi percorsi Windows equivalenti. Entrambi i piani versionati sono stati usati in un banco con sorgenti fittizie, più il recupero dei due database SQLite del caso ricerca. [Contratto e recupero isolato](../../docs/10-ambiente/backup-privati-e-recupero.md).

## Revisione del lettore da console, MS-426 del 22 dicembre 2026

tools/osserva_lan_studio.py legge gli indirizzi senza filtro di famiglia in iproute2; seleziona IPv4 nel parser e conserva il filtro IPv4 per le sole route. Su iproute2 6.1.0 in un container la lettura filtrata perdeva i campi address e link_type. La correzione è verificata confrontando il risultato con i dati letti dal kernel nella stessa esecuzione. Otto prove sotto tools/test_osserva_lan_studio.py, inclusa la distinzione tra interfaccia assente e interfaccia con solo IPv6.

## Riscontro da console per la prima LAN, MS-425 del 22 dicembre 2026

tools/osserva_lan_studio.py legge il JSON di iproute2 con la libreria standard Python. Abbina un indirizzo IPv4, il MAC e il gateway all'interfaccia scelta sulla console e distingue stato incompleto da comando fallito. tools/test_osserva_lan_studio.py verifica errori, ambiguità e due interfacce con route distinte. La prova della CLI usa dati sintetici in Linux isolato. [Procedura da console](../../docs/10-ambiente/arrivo-sulla-rete-di-casa.md#riscontro-di-indirizzo-mac-e-gateway).

## Banco completo delle campagne A24, MS-424 del 22 dicembre 2026

tools/test_collaudo_a24.py esercita anche somma vicina e raccordo per entrambe le casse. Il collaudo archivia i dati diretti e gli allegati dichiarati. Il banco ricalcola dallo ZIP e verifica separatamente che gli allegati permettano di rifare somma e raccordo. Dieci curve rigenerate coincidono con quelle usate dal collaudo e mantengono livello e fase attesi per ciascuna cassa. Il codice di produzione conserva i formati e le CLI esistenti. [Consegna e recupero](../../docs/70-realizzazione/70c-somma-campo-vicino.md#consegna-delle-due-casse-e-recupero-dallo-zip-a24).

## Verifica e ricalcolo del bundle vicino, MS-423 del 22 dicembre 2026

tools/campo_vicino.py aggiunge --verify e --replay sul bundle esistente. Il lettore controlla inventario, nomi, collegamenti simbolici e reparse point, impronte e metadati decisivi prima del ripristino. Il ricalcolo usa soltanto inputs/ in una cartella temporanea e confronta tutti i file derivati, senza modificare la consegna. source_manifest è un campo additivo: i bundle precedenti conservano la sola verifica, senza scelta implicita del manifesto. Il confronto esatto include codice e NumPy registrati.

tools/test_campo_vicino.py passa da 27 a 41 prove senza duplicare i casi esistenti. Controprova con ingresso e impronte aggiornati ma somma vecchia; due mutazioni isolate causano due e un fallimento. Il banco CLI verifica gli originali fittizi assenti e il bundle invariato. Si aggiorna soltanto questa capacità dei due moduli; l'ancora generale e i riscontri storici sotto non vengono promossi a una revisione completa. [Procedura e limiti](../../docs/70-realizzazione/70c-somma-campo-vicino.md).

## Curva vicina equivalente, MS-422 del 21 dicembre 2026

`tools/campo_vicino.py` ricostruisce la risposta vicina equivalente da sorgenti separate, usando Python e NumPy già presenti. Riusa Curve e il parser di caratterizzazione e il manifesto del raccordo. Le superfici danno pesi per raggio; riferimento, posizioni, banda, griglia e coerenza disponibile sono espliciti. Il bundle conserva originali, impronte, contributi e fase indefinita nelle cancellazioni; l'esportazione per il raccordo è disponibile soltanto con fase definita.

`tools/test_campo_vicino.py` verifica il nucleo matematico, il manifesto e la CLI con ventisette casi, compreso il demo versionato. Due mutazioni isolate distinguono peso per area e perdita della fase. Il banco CLI è concatenato al raccordo esistente su dati sintetici, senza qualifica hardware. [Guida 70c](../../docs/70-realizzazione/70c-somma-campo-vicino.md). Questo aggiornamento riguarda i due moduli nuovi; le voci precedenti mantengono il proprio riscontro storico.

## Consegna applicativa del 16 dicembre 2026

Il progetto sviluppa runtime Python, pannello, Agenda e strumenti di collaudo: le descrizioni del solo progetto documentale più sotto conservano l’ambito iniziale. MS-413 istanzia i tre controlli didattici e la CLI del vault; l’indice generato ora rispetta anche la tipografia del progetto. MS-414 conclude il lotto di fonti del banco; MS-415 consegna la procedura fino alla LAN. Nessuna nuova libreria o installazione remota in questa passata.

MS-410 aggiunge `tools/verifica-link-progetto.py` e `tools/test_verifica_link_progetto.py`: consumatore del pacchetto e sette controprove sulla configurazione reale. La CLI offline usa la libreria standard, registri esistenti ed eccezioni URL per file; le prove usano Git e fixture temporanee isolate. Il controllo si attiva nella chiusura quando trova `tools/verifica-link-progetto.json`. Le misure riguardano classificazione e perimetro dei file tracciati, senza attestare lettura o disponibilità web. [Guida e limiti](../../docs/10-ambiente/verifica-dei-collegamenti.md).

MS-402 verifica `esercizio_mixing.py` di schema 2 anche su Ubuntu Studio, con Python 3.14.4, NumPy 2.3.5 e CLI portabile SoundCraft 0.21.0. Il banco usa una copia temporanea dei sorgenti e conserva il confronto numerico con Windows. I quattro WAV isolati e la ripetizione sono verificati nello ZIP su entrambe le piattaforme. [Ricevuta e comandi](../../docs/home-recording/README.md#schema-2-su-entrambe-le-piattaforme).

MS-401 verifica l'hook `.githooks/pre-commit.d/segreti`, che usa `presidio-segreti.py` dalla copia sotto `.claude/templates/tools/`. In questo progetto `chiudi` cerca gli strumenti ordinari in `tools/` e `scripts/`, mentre l'hook considera anche quella copia. La prova sul contenuto del commit deve quindi includere l'hook. Cinque impronte dimostrative del sorgente sono motivate nel file privato di eccezioni previsto dal programma. [Riscontro](../../docs/OPERATIONS-LOG.md#ms-401---2026-12-11---falsi-positivi-negli-esempi-del-presidio-dei-segreti).

Da MS-395 `manutenzione_studio.py` espone l'aggiornamento serializzato di `scadenze.json` nella cartella di stato locale. Lo usano la registrazione manuale e `interventi_studio.py`, con `flock` Linux e `msvcrt` Windows. I lettori usano il calendario pubblicato con sostituzione atomica.

MS-396 aggiunge `tools/rilascia-agenda-studio.sh` per la consegna offline. Il programma usa Bash, Git, `flock`, `sha256sum` e Python 3 già presenti su Ubuntu Studio. Pubblica il modulo con sostituzione atomica e può ripristinarlo dal commit precedente.

MS-394 estende `tools/esercizio_mixing.py` allo schema 2 con cinque WAV di prova e ricalcolo delle misure dal PCM. Il verificatore legge anche lo schema 1. La parità di due archivi indica l'origine delle misure isolate e i rapporti con le soglie.

Da MS-371 `tools/sessione_ardour.py --render` usa `ardour9-export` su Linux per produrre il master stereo dal kit WAV sintetico. `tools/collaudo_ingressi_daw.py --check-master` confronta il PCM24 a 48 kHz con la matrice di panorama, con due passi di quantizzazione di tolleranza. Il controllo della riapertura riconosce le eventuali connessioni del metronomo virtuale. `tools/check-pending-actions.py` legge le ricevute DAW e SoundCraft per PA-021 e PA-034.

Da MS-392 anche `--render` usa NumPy per misurare il master prima della scrittura. `--require-pass` richiede il superamento della soglia. `--build` e `--verify` mantengono le dipendenze precedenti.

MS-393 aggiunge i candidati e i singoli criteri al JSON degli ingressi, la matrice attesa e le misure di residuo per lato al JSON del master. `tools/test_collaudo_ingressi_daw.py --report` esegue entrambe le suite DAW e restituisce le osservazioni delle prove superate.

MS-366 aggiunge `tools/sessione_ardour.py` e `tools/test_sessione_ardour.py`. Il generatore usa `ardour9-lua` su Linux con backend Dummy. La verifica della struttura XML e della ricevuta SHA-256 si esegue anche su Windows. La prova reale riapre e salva la sessione in una seconda directory XDG. I test locali esercitano il rifiuto di tracce e routing incompatibili.

MS-361 aggiunge `tools/collaudo_ingressi_daw.py` e `tools/test_collaudo_ingressi_daw.py`. Il banco NumPy usa WAV PCM mono e misura la correlazione di cinque marcatori. MS-362 verifica la conversione PCM24→PCM16 con FFmpeg. MS-360 registra separatamente il guasto riprodotto nell'utility Lua Ardour 9.0 su Ubuntu.

MS-358 confronta due archivi SoundCraft tramite `tools/esercizio_mixing.py --compare` con metrica PCM24. MS-359 aggiunge `tools/collauda_somma_camilladsp.py` e `tools/test_collauda_somma_camilladsp.py`. Il banco traduce i coefficienti SOS in biquad Free, esegue il motore CamillaDSP con dispositivi file e misura la risposta con NumPy.

MS-357 aggiunge `tools/prova_recupero_ubuntu.py` e `tools/test_prova_recupero_ubuntu.py`. Usa la libreria standard per copiare e rileggere i campioni da una radice di recupero isolata. La prova reale riusa Veeam Agent installato e la ricevuta dell'archivio esterno.

MS-356 riusa `WebSocketPeer` e `Controller.hold` in `tools/pannello_ascolto.py` per silenziare il profilo attivo riconosciuto quando si riapre il pannello. Il banco `tools/collauda-controllo-ascolto.py` interrompe il processo HTTP in Linux, lascia in esecuzione CamillaDSP e verifica le quattro tracce PCM dopo la riapertura.

MS-355 aggiunge `tools/backup_ricerca.py` e il piano `config/backup-ricerca.json`. Il programma usa la libreria standard per inventario, ZIP, impronte e riapertura di SQLite. `tools/test_backup_ricerca.py` verifica recupero isolato, sorgenti mancanti, WAL, alterazioni, database illeggibile e destinazioni già presenti.

MS-354 aggiunge `tools/esercizio_mixing.py` per pilotare il SoundCraft CLI 0.21.0 già installato, misurare il PCM24 stereo e produrre l'esercizio A/B. `tools/test_esercizio_mixing.py` verifica conversione, livelli, selettività dell'EQ e integrità del PCM nel pacchetto. Il banco reale gira su file e conserva parametri e misure nel vault.

MS-353 aggiunge `tools/collaudo_a24.py`. Usa il lettore FRD/OSM e i dataset direzionali, NumPy per il confronto alla scrivania e la libreria standard per lo ZIP di evidenze. `tools/test_collaudo_a24.py` verifica il flusso con dati sintetici e il ricalcolo senza gli originali. Una prova lo ripete anche dalla copia isolata di sorgenti.

MS-352 estende il raccordo con una campagna su più direzioni. I manifesti individuali conservano le proprie bande e correzioni. Il manifesto comune impone unità, provenienza e bersaglio uguali e il dataset raccoglie le FRD senza riscriverle. Le prove attraversano entrambi i comandi e osservano livello, completezza e integrità dei file copiati.

MS-351 aggiunge `tools/raccordo_acustico.py` per comporre due misure FRD/OSM con fase e riferimenti dichiarati. Riusa NumPy e il lettore della caratterizzazione. `tools/test_raccordo_acustico.py` verifica il passaggio fra i due comandi, le opposizioni di fase fra campioni e l'integrità dei file. Il manifesto e i comandi sono nel capitolo 65.

MS-342 usa `tools/fonti_offline.py` per acquisire selezioni autorizzate. Riusa doc-ingest, PdfCraft e cache-storage. Il manifesto viene pubblicato atomicamente dopo ogni estratto. `tools/test_fonti_offline.py` esercita interruzione, riuso, lettura senza sorgenti e corruzione del mirror.

MS-343 usa `tools/confronta_fonti_j.py` per rigenerare il registro privato per impronta da inventari, estratti e letture dei due progetti. `--check` ricalcola il rapporto e confronta i byte. Il recupero storico usa la cache locale e affida a Tesseract i PDF con testo nativo sotto soglia.

MS-344 completa il lotto storico con SQLite privato per i checkpoint per pagina, PyMuPDF per il raster e Tesseract 5.5 per il testo. `tools/indicizza-lotti.py` conserva `escluso-metadati` nei rilanci dell’indice. Verifiche e parametri sono in `docs/90-riferimenti/biblioteca-e-vault-fonti.md`.

MS-341 aggiunge il report di gain staging in `docs/latex` con pdfLaTeX e Latin Modern. `tools/gain_staging.py` calcola le tabelle e verifica carico, conversione di picco, sovraccarico e somma. Il manifesto registra i cinque PDF e gli input. Il fascicolo A24 include i suoi quattro PDF e il corrispondente estratto del manifesto. La mappa della ricerca calcola gli stati di lettura e l’ultima data di verifica registrata.

MS-335 verifica il kit del pannello da una copia pulita con tools/test_consegna_controllo.py. In MS-383 il kit v4 usa font_personali.py e la verifica riapre anche i kit precedenti. tools/test_lint_ui.py verifica il controllo HTML sulla timeline e il riconoscimento del CSS.

Su Studio, `tools/aggiorna_pannello_studio.py --locale` verifica il kit in esercizio e applica il nuovo kit su invocazione manuale, con directory di ritorno e controllo API. Per il Full esterno `tools/consegna_full_studio.py --sessione` legge Veeam e pubblica su un filesystem separato montato in `/media` o `/mnt`. MS-387 lega ricevuta e file alle impronte sorgenti e controlla la continuità del mount prima di pubblicare e registrare. L'unità e il timer utente `diy-studio-maintenance` eseguono `tools/manutenzione_studio.py` al login del gestore utente e poi ogni giorno, con rapporto locale e notifiche delle scadenze sul bus desktop.

`tools/agenda_studio.py` apre dal menu il rapporto locale con il design personale. `tools/interventi_studio.py` è il contratto JSON condiviso fra Claude e Codex. Verifica gli interventi, rigenera `docs/10-ambiente/rapporto-interventi-studio.md` sotto blocco e proietta le date nel calendario utente. MS-385 unifica il calcolo delle scadenze per timer, CLI e viste. Alla riapertura dell'agenda `ultimo.json` fornisce l'ultima rilevazione, mentre `scadenze.json` e `copia-esterna.json` forniscono gli esiti appena registrati. `tools/test_interventi_studio.py` controlla concorrenza, riuso, sincronizzazione, aggiornamento delle viste e rifiuto delle prove incomplete.

Dal commit 49b41bf gli script di chiusura PowerShell e Bash eseguono codex-parita.py --check, cercandolo anche sotto .claude/templates/tools. Le verifiche estese della matrice valgono per la chiusura del template.

MS-333 usa tools/aggiorna-timeline.py per leggere le voci datate, riusando il generatore storico. La relazione complessiva è locale in docs/latex/relazione, con pdfLaTeX e Biber. I capitoli tematici usano il preambolo precedente a MS-329.

MS-332 usa tools/check-pending-actions.py --ricevuta-backup per verificare la coppia VBK e VBM indicata dalla ricevuta. Con --sha256 legge i file per intero. tools/test_backup_ubuntu.py verifica il contratto sul filesystem.

MS-331 usa tools/consegna_a24.py per ricostruire e verificare il fascicolo A24 dai file del progetto. tools/test_consegna_a24.py verifica assiemi, pannelli, pinout, indipendenza da build e alterazioni prima e dopo la consegna.

MS-330 integra foro e piastra laterali nei due nativi A24 con tools/fianchi_a24_freecad.py e tools/fianchi_a24_vista.FCMacro. tools/collauda_fianchi_a24.py gestisce il banco FreeCAD, verifica provenienza e impronte e controlla i risultati locali con --check.

MS-329 aggiunge tools/tavola_fianchi_a24.py, che genera il DXF delle piastre laterali e il relativo PDF. tools/test_tavola_fianchi_a24.py verifica i 22 profili in millimetri e il rifiuto della diagonale M3 destra invertita.

Sviluppo MS-300 e successivi: `tools/fattibilita_basso.py` riusa i dati esistenti e il modello di corsa per calcolare HP35, Linkwitz Transform e 486 scenari; collauda dodici casi nel motore 4.1.3 su PCM temporanei eliminati. `tools/test_fattibilita_basso.py` ha cinque test indipendenti delle equazioni. `tools/controllo_ascolto.py` implementa il nucleo di qualificazione/volume/mute su soli profili di laboratorio; `tools/test_controllo_ascolto.py` ha dieci regressioni, comprese riletture e istanza estranea. Adapter ALSA e interfaccia quotidiana restano da integrare, non hardware collaudato. `tools/Pulisci-Artefatti.ps1` elimina derivati consentiti e archivia sessioni con verifica SHA-256; ricevuta unica sotto _notes/archivio-prove. I tre PDF consegnati sono in docs/pdf; PNG QA eliminati dopo il controllo. `tools/verifica_documenti.py` controlla le impronte di PDF e sorgenti e l’assenza di QA/copie PDF/temporanei rimasti; `tools/test_verifica_documenti.py` dimostra il rifiuto di sorgenti cambiate anche quando il PDF è identico.

Il recap per il proprietario è `docs/STATO-PROGETTO.md`, collegato dalle due README e dall'indice; la copia di lettura PDF vive in `docs/latex/pdf/recap-progetto.pdf`. WordCraft 0.19.1 esporta il Markdown con lo stile personale di ADR-061 e PdfCraft 0.22.0 verifica testo e anteprime; la procedura è in `docs/90-riferimenti/metodo-fonti-lezioni-riordino.md`. Il gruppo 4 nei dati della roadmap raccoglie otto verifiche fisiche sospese su richiesta; il motore esistente le rende senza modifiche. Non sono richieste nuove app o dipendenze e la parte autonoma di simulazioni, configurazioni e CAD prosegue.

Dal 2026-11-20 `tools/mappa_fonti_progetto.py` genera pedigree e punti d'uso dai metadati `research-vault/anagrafiche-fonti-web.json` e dai documenti autorati, riusando normalizzatore URL e rigenerazione protetta del template. `tools/test_mappa_fonti.py` contiene dieci regressioni per identità, alias, collisioni, endpoint, stati e contesto dei collegamenti; il censimento reale verifica anche l'integrazione. `tools/catalogo_documentazione.py` produce catalogo dei percorsi e CSV senza copiarne i contenuti. Entrambi i controlli --check e la suite sono registrati in `tools/controlli-progetto.txt`, che contiene diciannove comandi dopo MS-300/305. Il registro `.claude/memory/lezioni-template.md` è creato con lo strumento già presente nel template; sette lezioni ancora da recepire a monte, nessuna scrittura fra repository. Metodo e riordino sono in `docs/90-riferimenti/metodo-fonti-lezioni-riordino.md`; gli output binari e gli archivi hanno la mappa `docs/90-riferimenti/artefatti-e-prove.md`.

FreeCAD 1.1.4 è ora preparato sulla macchina Ubuntu come AppImage ufficiale verificata, con lanciatore utente e voce menu da `config/freecad/`. `tools/collauda-freecad.py` misura geometria parametrica e round trip FCStd/STEP/DXF su un pannello campione; `tools/collauda-freecad-gui.FCMacro` verifica apertura della vista e cattura grafica, con esito del processo separato. La procedura `docs/10-ambiente/freecad-collaudo-native.md` conserva comandi, risultati e troubleshooting. Non è il progetto del cabinet finale e non richiede nuove dipendenze Wine.

> Documento di recupero: un collega che clona questo repository deve capire da qui con che cosa si lavora e perché. Questo progetto non ha codice applicativo, quindi lo stack non è un insieme di librerie ma la catena di strumenti di progettazione più gli script di manutenzione della documentazione.

## Che tipo di progetto è

È un progetto di ingegneria elettroacustica documentato, non un progetto software. Il repository contiene documentazione tecnica versionata sotto `docs/`, gli strumenti di verifica e manutenzione sotto `tools/`, e il sistema di contesto dell'agente sotto `.claude/`. I materiali binari, cioè installer e pacchetti di esempio, sono deliberatamente fuori dal versionamento e vivono sulla macchina di lavoro.

Ne segue una conseguenza sulla lettura del repository: il valore non sta nel codice ma nella catena di decisioni documentate, e il punto d'ingresso è `docs/README.md`.

## Catena di strumenti di progettazione

Verifica del 2026-11-18: CamillaDSP 4.1.3 eseguito temporaneamente su Ubuntu e Windows con backend su file, non installato come servizio. `tools/collauda-camilladsp.py` misura separazione delle quattro vie, LR4 elettrico, volume e mute usando `config/camilladsp/offline-lr4.json`; con `--mutazioni` deve rilevare lati scambiati e passa alto errato. Configurazione soltanto di laboratorio, non collegabile ai tweeter. Procedura e risultati in `docs/60-dsp/56-collaudo-dsp-offline.md`. FreeCAD 1.1.4 individuato come rilascio ufficiale portabile ma non scaricato o collaudato.

Ricognizione del 2026-11-17: stato reale e limiti in `docs/10-ambiente/verifica-prima-del-trasferimento.md`; sistema e spesa proposti in `docs/home-recording/55-proposta-sistema-home-recording.md`. Il filone 3D è catalogato a monte, non installato qui; Blender osservato 5.0.1 e nessun candidato FreeCAD negli indici APT locali. Le versioni e le installazioni descritte sotto vanno lette con la propria data.


La catena vive sulla macchina Ubuntu Studio descritta in `docs/10-ambiente/README.md`, non su questa postazione. La regola di composizione è nativo Linux dove possibile, Wine dove non esiste alternativa seria.

Nativi: REW per la misura acustica, Blender per la geometria della stanza, GNU Octave con il toolbox MATAA per l'analisi modale e il calcolo dei tempi di riverberazione, FreeCAD per la progettazione meccanica del cabinet.

Sotto Wine, ciascuno nel proprio prefix, con l'architettura che ADR-016 ha corretto il 2026-09-07 e che non è uniforme: Akabak 3 per la simulazione mista elettroacustica e ambientale e VACS come suo strumento di visualizzazione, entrambi in un prefix a *32 bit* e senza alcuna dipendenza installata, e a 64 bit VituixCAD 2 per crossover e direttività, EASE Focus 3.1.260 con il servizio di database AFMG per la verifica di copertura, e ARTA 1.7.1 per produrre un file GLL da un diffusore misurato, con un limite da conoscere: è shareware e la modalità dimostrativa è pienamente funzionante tranne caricamento e salvataggio dei file, quindi quel ruolo non è esercitabile senza licenza e la decisione è tracciata come PA-014. La mappa completa dei prefix con le dipendenze di ciascuno è in `docs/10-ambiente/wine-corredo-progetto-stanza.md`.

WinISD è disponibile ma deliberatamente non installato. Ramsete 27b è sospeso in attesa della verifica del suo stato di licenza. L'affermazione precedente di questa scheda, secondo cui sarebbe il solo a richiedere un prefix a 32 bit per ADR-009, è ritirata: ADR-016 ha stabilito che Akabak e VACS sono a 32 bit, quindi l'architettura `i386` va dichiarata sul sistema in ogni caso e non è una eccezione di un solo programma.

L'hardware di misura non è deciso. Le versioni precedenti di questa scheda dichiaravano come fatto che fosse una Focusrite Scarlett 2i2 di seconda generazione con alimentazione phantom: l'affermazione è ritirata in MS-079, perché derivava da un segnalibro e non da un inventario, e l'utente ha confermato di possedere quella interfaccia ma di non impiegarla qui. Il requisito è un ingresso microfonico con alimentazione phantom e una qualità di conversione nota, più un microfono di misura calibrato individualmente, entrambi da acquisire. Dal 2026-10-02 la catena dei monitor ha un anello in più, il processore digitale che porta il crossover, perché ADR-033 li vuole attivi: il modulo di amplificazione e processore non è scelto, e la verifica che i suoi coefficienti si carichino da Linux è PA-024. La valutazione dell'interfaccia è condivisa con il progetto gemello di home recording, con due vincoli fissati dall'utente: deve funzionare come dispositivo di classe audio senza driver proprietari, e deve reggere anche le misure della fase 8.

## Alternative deliberatamente escluse

Otto voci del corredo software con protezione rimossa o provenienza non lecita, per circa 1,7 GB. Escluse per ADR-010, e la ragione che regge da sola è che nessuna serve al progetto: la motivazione voce per voce, con la sostituzione nativa o gratuita che ne copre il ruolo, è in `docs/10-ambiente/wine-corredo-progetto-stanza.md`.

Una macchina virtuale Windows invece di Wine. Esclusa per tre motivi documentati in `docs/10-ambiente/wine-vs-emulatore.md`: la latenza aggiuntiva sulla catena audio proprio nella fase in cui si misura il tempo, l'identificativo hardware virtuale che invaliderebbe la licenza di Akabak, e il costo di licenza e manutenzione di un sistema ospite.

Pachyderm per l'acustica architettonica. Escluso perché richiede Rhinoceros e Grasshopper, che non girano nativamente su Linux.

EASE JR, che per l'ottimizzazione di monitor in una stanza domestica sarebbe superiore a EASE Focus 3 perché restituisce anche il comportamento ambientale. Escluso perché a pagamento; il suo ruolo è coperto da Akabak, che è gratuito per uso privato e fa elettroacustica e acustica ambientale in un solo passaggio.

EASE Address 2.1. Escluso perché lavora in due dimensioni sulla vista laterale e non gestisce geometrie complesse né riflessioni multiple, mentre la stanza del progetto è irregolare con soffitto spiovente.

WinISD. Non escluso in assoluto ma non installato, perché ridondante rispetto a VituixCAD e Akabak, e perché è il solo programma che richiederebbe un prefix Wine a 32 bit con la classe di problemi che ne deriva.

## Strumenti di manutenzione nel repository

Inventario integrativo verificato il 2026-11-18 sui sorgenti locali: `tools/cache-storage.py` conserva le cache derivate senza ricomprimere i documenti originali; `tools/chiudi-sessione.sh` è la variante Bash della chiusura manuale. `tools/craft-apps.py` rileva e aggiorna le applicazioni Craft verificando le impronte; `tools/craft-mcp.py` prepara il collegamento confinato, `tools/craft_apps_comune.py` condivide il rilevamento delle installazioni e `tools/test-craft-apps.py` ne esercita le prove. `tools/verifica-milestone.py` controlla il perimetro della chiusura e lo stage; `tools/verifica-schede.py` controlla percorsi coperti e validità delle ancore, distinguendo schede superate da riferimenti difettosi.

Gli script sotto `tools/` sono istanziati dai pacchetti del template e servono a far rispettare meccanicamente le convenzioni invece di affidarle alla memoria.

Il file `tools/md-unwrap.py` attua la convenzione della riga sorgente unica per paragrafo, unendo le righe di continuazione senza normalizzare nient'altro, e rifiuta di scrivere un file il cui rendering cambierebbe. La verifica non distruttiva prima di un commit è `python tools/md-unwrap.py --check .`.

Il file `tools/lint-md-commands.py` percorre i blocchi di shell nei file Markdown e segnala continuazioni di riga, heredoc e comandi git che proseguono sulla riga seguente, perché un comando spezzato dentro un blocco recintato non lo corregge nessun altro strumento.

Il file `tools/check-eol.py` segnala i file di testo che mescolano fini riga `CRLF` e `LF`. Esiste perché nessun altro controllo può accorgersene, e la ragione è strutturale: la convenzione prescrive di conservare la fine riga di ciascun file, quindi `md-unwrap` la rispetta e non ne pretende la coerenza interna, mentre il rendering a video di un file misto è identico a quello di uno coerente. Con `core.autocrlf` a `false` e senza `.gitattributes` git registra le interruzioni così come stanno sul disco, quindi un file misto entra nella storia e alla prima riscrittura da parte di qualunque strumento trasforma una modifica di due righe in una modifica dell'intero file. Lo strumento è di sola lettura e non converte niente, perché la scelta di quale formato tenere spetta a chi conosce il file, e indica il prevalente come suggerimento; esclude le fixture di prova di `md-unwrap`, che sono miste di proposito. La verifica prima di un commit è `python tools/check-eol.py .`.

Il file `tools/verify-usb-dd.ps1` verifica che una chiavetta di installazione scritta in modalità immagine DD sia identica all'immagine di origine, confrontando l'impronta SHA-256 dei primi byte del dispositivo grezzo con quella del file. È l'unico caso in cui un supporto di installazione si può verificare invece di essere dato per buono sulla parola dello strumento di scrittura, e la ragione è che in modalità DD la chiavetta è un clone byte per byte: una scritta in modalità immagine ISO contiene un filesystem nuovo che nessuna impronta pubblicata descrive. Richiede privilegi di amministratore, perché legge un dispositivo grezzo e non un file, ed è di sola lettura. Accetta anche l'impronta attesa dell'immagine, così che una sola esecuzione dica se il file è quello pubblicato e se la chiavetta corrisponde al file. Attenzione allo scopo, che è stato corretto il 2026-09-08 e non è quello per cui lo strumento era nato: non appartiene più alla sottofase 2.4 della procedura e non serve a verificare una chiavetta appena scritta su Windows, perché quel sistema monta i volumi da sé e ripara la tabella delle partizioni, quindi le impronte differiscono legittimamente e il confronto genera falsi allarmi. Il suo uso legittimo è confrontare un'immagine con una copia grezza che nessun sistema abbia montato né riparato. La smentita è in MS-069.

Il file `tools/make-scheda-docx.py` genera la scheda operativa di reinstallazione in `.docx`, pronta da stampare, e la scrive sotto `_notes/` oppure dove indica `--out`. Non converte il Markdown: il contenuto vive nello strumento come dati, perché la carta ha vincoli che il Markdown non ha, cioè due pagine di spazio, caselle da spuntare a penna e riquadri colorati sul passo irreversibile, quindi la sorgente `docs/10-ambiente/scheda-reinstallazione.md` e lo strumento vanno tenuti allineati a mano. Non usa librerie di terze parti, perché un `.docx` è un archivio zip di documenti XML e le cinque parti che servono si scrivono direttamente, il che lo fa girare su qualunque Python 3 senza installare nulla, come gli altri strumenti di questo progetto. I dati di licenza di Akabak non entrano nel documento se non lo si chiede con `--con-licenza`, per ADR-017. La ragione per cui è uno strumento e non un documento composto a mano è in MS-070: la versione fatta a mano era rimasta indietro di due minuti rispetto alla procedura e il codice che l'aveva prodotta era andato perduto con la sessione.

Il file `tools/fix-emphasis.py` attua il divieto di grassetto nella prosa prescritto dalla sezione 8 di `.claude/PROJECT-SYSTEM.md`, convertendolo in corsivo. Le esclusioni sono sostanziali e non prudenziali: salta i blocchi recintati e indentati, dove il grassetto è testo e non formattazione, e salta le righe di tabella, dove non è prosa ma segnaletica, come la parola che nella scheda di reinstallazione dice di non formattare una partizione. Salta anche i modelli sotto `.claude/templates/`, che sono copie del template e la cui correzione appartiene a PA-003. Conserva la fine riga di ciascun file e ha una modalità `--check` non distruttiva che esce con codice diverso da zero. La sua prima applicazione, con la misura della deriva, è in MS-078.

I file `tools/fix-accents.py`, `tools/fix-missing-accents.py` e `tools/fix-dashes.py` attuano le convenzioni tipografiche: accenti veri al posto dell'apostrofo, ripristino degli accenti mancanti dove la forma senza accento non è una parola italiana, e trattini brevi al posto dei trattini lunghi. Il file `tools/test-tipografia.py` è la loro suite di prova, e `tools/dashes-exclude.txt` il loro sidecar di esclusioni.

Su questi tre strumenti valeva una doppia avvertenza, diagnosticata con casi minimi in MS-014, e va letta con la sua data. L'incoerenza fra le regole di prudenza di `fix-accents.py` e `fix-missing-accents.py` sulle forme elise, che lasciava un apostrofo orfano su `c'e'` producendo `c'è'`, è stata chiusa nel template e adottata qui il 2026-09-12 con MS-091, e dal 2026-09-17 una guardia impedisce agli strumenti di scrivere sotto `.claude/templates/` (PA-015); la catena si lancia quindi anche in controllo su `.`, come fa `chiudi`. La gestione dei percorsi su un'altra lettera di unità resta invece non verificata in nessuno dei due versi, ed è una voce di PA-003.

Il comando `tools/sync-ambiente.py --check` verifica la presenza locale di ambiente, home recording e LaTeX. L’opzione esplicita per una copia storica conserva la procedura di sincronizzazione unidirezionale.

I file `tools/transfer-to-studio.sh` e `tools/transfer-to-studio.ps1` eseguono il trasferimento dei materiali pesanti verso la macchina di lavoro, con verifica delle impronte, secondo `docs/TRANSFER-MANIFEST.md`. I due non hanno lo stesso perimetro, e la differenza è dichiarata nell'intestazione del secondo: la versione bash copre sia gli otto file piatti del manifest sia gli alberi del corredo software, con confronto ricorsivo delle impronte; la versione PowerShell copre i soli file piatti.

Il file `tools/check-pending-actions.py` verifica quali azioni differite di `docs/PENDING-ACTIONS.md` sono diventate eseguibili, leggendo le condizioni automatizzabili come la presenza di un disco esterno, e con `--confronta` confronta per impronta le due copie del corredo software prima di autorizzarne la cancellazione. È di sola lettura e non cancella nulla.

Il file `tools/latest-screenshot.ps1` restituisce lo screenshot più recente della cartella di cattura, per i passi manuali che l'agente non può osservare da sé.

Il file `tools/arch-dotnet.py` dice l'architettura reale di un eseguibile Windows, ed esiste perché per un assembly .NET il comando `file` risponde a una domanda diversa da quella che si sta ponendo. Per un programma nativo `PE32` significa 32 bit e `PE32+` significa 64, e la lettura basta; per un assembly .NET compilato *AnyCPU* il formato resta `PE32` mentre il programma gira alla larghezza della macchina, quindi a 64 bit su una macchina a 64. Lo strumento legge i tre flag dell'intestazione del runtime CLI che decidono davvero, e sui file nativi dichiara l'assenza di quella intestazione e riporta l'architettura del formato. È di sola lettura, senza dipendenze, e restituisce codice 2 su un file che non sia un eseguibile Windows. La ragione per cui è nato è in MS-101: il controllo prescritto avrebbe fatto concludere che VituixCAD fosse a 32 bit e smontare un prefix corretto.

Il file `tools/analisi-ssd-esterno.py` misura lo spazio recuperabile sull'SSD esterno e segnala gli indizi di guasto, fra cui le cartelle `FOUND.00x` lasciate da più riparazioni di `chkdsk`. È di sola lettura ed è lo strumento dietro PA-008.

Il file `tools/obj-bbox.py` misura il parallelepipedo che contiene una mesh OBJ e lo confronta con una dimensione nota, per verificare la scala di una scansione. È nato per la via della scansione di PA-020, poi abbandonata, e resta l'attuazione delle diagonali di controllo della tabella F del protocollo di rilievo; il suo limite, che i lati orizzontali sovrastimano su un oggetto ruotato, è in MS-160.

Gli strumenti che seguono sono quelli del sistema di progetto, e la ragione per cui sono qui è la stessa degli altri: fare di una convenzione un controllo.

Il file `tools/verifica-ripresa.py` confronta, alla riapertura, l'impronta registrata a fine sessione con lo stato reale di git, e con `--registra` la registra dopo i commit. È eseguito da sé dall'hook `apertura-sessione`, e la skill `riprendi` ne interpreta l'esito.

Il file `tools/check-copie-modelli.py` confronta byte per byte ogni strumento istanziato con il suo modello sotto `.claude/templates/` e fallisce quando divergono, senza scegliere il verso della riconciliazione. Il file `tools/check-catalogo.py` verifica che il catalogo dei pacchetti descriva le cartelle presenti sul disco; qui il catalogo è una copia e non la sorgente, quindi non sta nella sequenza obbligatoria.

Il file `tools/misura-istruzioni.py` somma i caratteri degli instruction file che Claude Code carica a ogni avvio, cioè `CLAUDE.md` e le regole, e fallisce oltre la soglia di guardia di 100 000. Il file `tools/lint-md-tables.py` controlla che ogni cella di una tabella Markdown stia su una riga e che ogni riga porti tutte le colonne, cosa che `md-unwrap` per contratto non guarda. Il file `tools/sync-codex-skills.py` genera sotto `.agents/skills/` i wrapper con cui Codex scopre le skill canoniche, e con `--check` ne verifica l'allineamento. Il file `tools/chiudi-sessione.ps1` è lo script che la funzione `chiudi` del profilo PowerShell lancia: controlli, commit con conferma, push verificato, registrazione dell'impronta e wipe degli account. In un progetto esegue soltanto i controlli generici, e non quelli propri di questo progetto, che è una voce di PA-003.

Il file `tools/lint-memoria.py` segnala i commit più recenti dell'ultima voce del work-log e le pendenze chiuse senza data, ed è adattato ai registri di questo progetto come il suo pacchetto prescrive. Il file `tools/Test-Allineamento.py` legge `data/scadenze.json` e dice quali affermazioni stanno invecchiando: scadenze, misure con una cadenza, asserzioni umane con la loro validità, più quattro invarianti fra cui l'elenco degli strumenti di questa scheda. Gira all'apertura di ogni sessione e attua la regola `affermazioni-verificabili.md`.

Il file `tools/roadmap.py` rigenera la lista di che cosa resta da fare da `tools/roadmap-items.yml`, ordinata per costo e non per importanza, con l'esito dei controlli misurato dal vivo; `--format html --write` scrive una pagina stampabile sotto `build/`, ignorata. Il file `tools/costruisci-timeline.py` rigenera `docs/TIMELINE.html`, la linea temporale che affianca a ogni passo la sua ragione, dai microstep che portano il campo `Data:` e dal work-log. Il file `tools/lint-prosa.py` segnala i segni ricorrenti del testo generato e non riscrive nulla; gira come avviso nel `pre-commit` dei commit manuali, e la guida con le fonti sta in `docs/anti-slop/`.

Strumenti della base di conoscenza, arrivati il 2026-10-01 con MS-179. Il file `tools/doc-ingest.py` converte PDF, DOCX e affini in Markdown con `markitdown`, in locale e senza modelli, nella cache ignorata `_notes/.tmp-doc-cache/` con un indice dei capitoli, e riconverte soltanto ciò che cambia. I file `tools/extract-titlepages.py` e `tools/render-bib-registry.py` sono del pacchetto `book-bib-extract`: il primo rende in immagine le pagine di frontespizio con Poppler, il secondo rigenera la tabella leggibile del registro bibliografico `_notes/book-bib-registry.json`. PaperQA2 e Feynman, installati con MS-179, sono stati tolti lo stesso giorno per ADR-031, perché richiedono un modello a consumo. Il report LaTeX si compila con `scripts/build.ps1 -Main report/main.tex` su TinyTeX, con `biber` per la bibliografia, e le identità matematiche del capitolo sul crossover sono verificate dallo script `report/verifiche/verifica_crossover.py`, locale come il report per ADR-032.

Strumenti del vault di ricerca, arrivati il 2026-10-02 con MS-188 e ADR-035. Il file `tools/registro-fonti.py` rigenera il registro unico delle fonti, `research-vault/fonti.json`, dalle cinque provenienze dichiarate: proposte dell'agente, libreria JabRef di terzi, bibliografia della tesi del 2020, materiale di studio indicizzato su `J:` e PDF scaricati in `research-vault/papers/`. Unisce i doppioni per DOI e per titolo, scrive `papers/manifest.json` con le impronte, genera le note `04-Paper-da-scaricare.md` e `06-Registro-fonti.md` e crea una scheda in `paper/` per ogni fonte selezionata senza mai sovrascriverne una esistente; con `--check` dice se il registro su disco è vecchio. Dal 2026-10-02 il materiale di studio non si copia nel progetto ma si indicizza dove sta, per ADR-036, perché il progetto ha due copie di sicurezza al giorno e 5,6 GiB di doppioni la appesantivano. Il file `tools/indicizza-lotti.py` legge i manifesti `research-vault/fonti-locali/lotti-manifest*.json`, apre ogni file su `J:` soltanto in lettura e registra in `lotto-NN-origine.json` la posizione, l'impronta e l'esito, scartando i doppioni per impronta anche fra lotti diversi; con `--verifica` rilegge tutte le posizioni e controlla che le impronte coincidano ancora. Il file `tools/estrai-archivi.py` estrae con 7-Zip gli archivi che i manifesti elencano come da aprire, in una cartella temporanea del progetto, e scrive nella destinazione indicata con `--dest` soltanto i file nuovi, senza mai cancellare o sovrascrivere nella destinazione; la destinazione scelta dall'utente è `J:\MAIN\_ESTRATTI ARCHIVI TESI`. Il file `tools/converti-fonti.py` converte in Markdown il materiale indicizzato leggendolo da `J:`, con le funzioni di `doc-ingest.py` importate e non duplicate, nella cache `_notes/.tmp-doc-cache/fonti/`, con un manifesto per impronta che registra le parole di ogni documento e segnala sotto le 50 le scansioni da passare all'OCR. Dal 2026-10-05, con MS-191, converte i `.docx` con pandoc 3.12, installato nel profilo utente in `%LOCALAPPDATA%\Pandoc\pandoc.exe`, perché markitdown scarta le equazioni di Word e gli appunti dell'utente ne sono fatti: pandoc le porta in LaTeX, e il manifesto ne conta le espressioni. Con `--ocr` passa le scansioni a Tesseract 5.5 in italiano e inglese, con i modelli di lingua in `_notes/tessdata/`, perché l'OCR di `doc-ingest` lavora in solo inglese; `--nomi` restringe la corsa ai documenti il cui nome contiene un testo dato.

Esclusione dei documenti personali, arrivata il 2026-10-06 con MS-211 e ADR-042. Il modulo `tools/privato_esclusi.py` riconosce dal solo percorso i documenti personali, secondo gli schemi del file locale `_notes/privacy/esclusi-personali.txt`. `converti-fonti.py` e `biblioteca.py` lo usano per saltarli prima di aprirli, e senza quel file si fermano. Con MS-212 è arrivato `tools/estratti-lotto.py`, che prepara da codice gli estratti per le schede di fonte del livello 2 di ADR-041, cioè lo scheletro delle intestazioni e le prime parole di ogni documento di una cartella, esclusi i documenti personali. Il modello economico legge solo quegli estratti. Con MS-218 `estratti-lotto.py` ha preso anche `--nuovi`, che esclude i documenti già schedati riconoscendoli dall'impronta, perché la cache cresce durante l'OCR e le posizioni si spostano. Con MS-213 `tools/converti-fonti.py` ha preso `--cartelle`, che limita la conversione ai percorsi che contengono uno dei testi dati, ed è il modo in cui si rispetta il perimetro di ADR-041. Gli schemi dei documenti personali sono stati rafforzati con MS-229. Con MS-214 la stessa forma ha preso `--pacchetti`, che riunisce 10 estratti in un file per agente, e `tools/scrivi-schede.py`, che scrive le schede dal JSON degli agenti prendendo da codice i campi meccanici.

La biblioteca completa delle fonti e il vault su `J:`, arrivati il 2026-10-05 con MS-201, PA-027 e ADR-038. Il file `tools/biblioteca.py` legge il registro unico, l'indice dei lotti, il manifesto della conversione e le regole `research-vault/biblioteca-regole.yml`, la cui specifica è `research-vault/09-Biblioteca-tassonomia.md`. Assegna ogni fonte ai gruppi di quattro alberi: disciplina, progetto, provenienza e stato. Prima usa i gruppi della libreria JabRef, la tabella delle cartelle di `J:` e le parole chiave sul titolo. Poi, solo sui residui, applica la classificazione di un agente salvata in `_notes/biblioteca/classificazione-agente.json`. Scrive `Biblioteca.bib` per JabRef, con i quattro alberi nel blocco `jabref-meta`, il campo `groups` e il campo `file` verso la posizione su `J:`, e il vault Obsidian con una nota per fonte e una per gruppo. La destinazione è `J:\MAIN\LOUDSPEAKERS & ELECTROACOUSTIC\_VAULT FONTI`. Lo strumento non cancella nulla e conserva la sezione `## Note di lettura` di ogni nota. Con `--prova` stampa i conteggi per gruppo senza scrivere su `J:`. Lo stato intermedio delle assegnazioni sta in `_notes/biblioteca/assegnazioni.json`, locale, perché i titoli del materiale su `J:` comprendono documenti personali. Il file `tools/censisci-cartelle.py` scrive il manifesto di un lotto nuovo percorrendo cartelle intere di `J:` in tutte le sottocartelle, con ogni documento convertibile che non ha ancora una posizione nell'indice e con gli archivi da aprire. Con `--prova` stampa soltanto i conteggi. Ha sostituito gli script temporanei con cui erano nati i lotti 10 e 11. Il file `tools/check-privato.py`, arrivato con MS-202, cerca nei file tracciati e in quelli nuovi non ignorati ciò che viene dall'SSD privato: i termini dell'elenco locale `_notes/privacy/termini.txt`, le tracce di provenienza non ufficiale dei libri e i percorsi di singoli file su `J:`, con le eccezioni dichiarate in `_notes/privacy/eccezioni.txt`; sta nella sequenza di verifica prima di un commit. Dalla stessa data il registro tracciato `research-vault/fonti.json` non contiene più le copie locali, che stanno nel registro completo `_notes/biblioteca/fonti-completo.json`, e le regole che descrivono il disco, cioè cartelle, provenienze dal percorso e documenti non pertinenti, stanno in `_notes/biblioteca/regole-locali.yml`.

## Rapporto con gli altri progetti

Il blocco `docs/10-ambiente/` serve la stessa macchina Ubuntu Studio per registrazione, mixing, ascolto e misura. Dal consolidamento MS-339 l’intero percorso operativo vive qui. Lo studio degli ingressi è in `docs/home-recording/` e il gain staging in `docs/latex/`. MS-340 registra il ritiro del repository precedente e l’archivio privato da cui recuperare lo storico.

Il sistema sotto `.claude/` è istanziato da `template-claude-developing`, che è la sua sorgente, e si riallinea con lo strumento `allinea-tutti.ps1` del template, che registra l'ultimo allineamento in `.claude/allineamento-template.json`. Le due divergenze che questa scheda dichiarava fino al 2026-09-12 non esistono più: la negazione nel `.gitignore` sui modelli `_notes` è stata portata al template il 2026-09-17, e gli strumenti tipografici sono identici ai modelli, come misura `check-copie-modelli.py`. Le copie che divergono per mestiere sono dichiarate in quello strumento, cioè `tools/dashes-exclude.txt` e `tools/lint-memoria.py`.

## Verifica prima di un commit

La sequenza di controllo, tutta non distruttiva, è la seguente.

```bash
python tools/md-unwrap.py --check .
python tools/lint-md-commands.py .
python tools/check-eol.py .
python tools/test-tipografia.py
python tools/sync-ambiente.py --check
python tools/check-copie-modelli.py
python tools/check-pending-actions.py
python tools/misura-istruzioni.py
python tools/lint-md-tables.py .
python tools/sync-codex-skills.py --check
python tools/lint-memoria.py
python tools/Test-Allineamento.py
```

La sequenza è la stessa di `CLAUDE.md`, che ne è la fonte, e va eseguita per intero prima di proporre `chiudi`.

Il file `tools/monitor_dsp.py` controlla il servizio locale CamillaDSP tramite websockets già presente: stato, mute, laboratorio senza autoconnect e ritorno in attesa. `tools/test_monitor_dsp.py` verifica i contratti di isolamento e la distinzione fra profilo accettato e audio in elaborazione. Unità e profilo di partenza stanno sotto `config/systemd/user/` e `config/camilladsp/`; specifica e piano nelle pagine 57 e 58. Il servizio utente è installato e collaudato in attesa; la versione corretta del client e il segnale nel grafo restano da provare, MS-246/250.

`tools/dsp_pipewire.py` contiene guardie dei link e verifica delimitata dell'uscita pw-cat; `tools/collauda-dsp-pipewire.py` orchestra il banco isolato e misura segnale, volume e mute, con `tools/test_dsp_pipewire.py` per i contratti. `tools/installa-dsp-utente.py` prepara soltanto percorsi nuovi o verifica la copia già presente; `tools/test_installa_dsp.py` copre copia e rifiuto senza modifiche parziali. Il comando operativo corrente è diy-monitor-dsp nella home; il prototipo monitor-dsp è preservato e superato per il caricamento. MS-251/256, procedura condivisa e piano 58 aggiornano lo stato precedente del banco ancora da provare.

MS-257: il banco corrente installato è pipewire-bench-1.0.1, separato dal client di controllo dsp-control-1.0.0. Revisione separata e nuova prova reale concluse. Undici test del banco, sette del client e due dell'installatore; otto file correnti verificati su Ubuntu. Le copie precedenti del banco sono preservate ma non sono il comando documentato per le nuove prove.

`tools/studia_ingombri.py` e `tools/test_studia_ingombri.py` verificano pianta, pannelli, volumi e centri baffle dalle ipotesi `config/cabinet/studio-st120.json`. `tools/genera-cabinet-freecad.py` costruisce i solidi parametrici, verifica contatti, pose, ricomputazione e STEP, leggendo sempre un rapporto esplicito. `tools/cabinet-cadcraft.py` produce e rilegge i profili DXF con aree e perimetri controllati; `tools/cabinet-vista.FCMacro` prepara la vista grafica con impostazioni isolate. MS-259/261 e pagina 59 distinguono questi modelli dal cabinet acustico definitivo; output generati sotto build e prove private.

`tools/rendi-studio-cabinet.py` crea l'indice HTML locale del pacchetto con immagini, misure e collegamenti ai file CAD già verificati. Non produce la geometria: consuma i risultati FreeCAD e CADCraft. Il pacchetto ha sorgenti, dati, font di consultazione locale e manifesto delle impronte; nessun servizio web o pubblicazione.

`tools/verifica-matematica-crossover.py` riproduce i modelli ideali del confronto PC/Pi/analogico: LR4 continuo e biquad digitale, mappatura bilineare, profilo comune e controesempi con ritardo/polarità. Richiede NumPy e Matplotlib già disponibili, genera rapporto JSON, CSV e figure in una cartella nuova, senza installare pacchetti o toccare audio hardware. Protocollo e fonti in research-vault/crossover-pc-pi-analogico, spiegazione nella pagina 62 e nella voce didattica 5. Le figure usano i font e i colori del design di account.

`tools/studio_sistema_audio.py` confronta i due woofer di data/driver-candidati.json nei volumi netti ipotizzati dei tre cabinet e genera dodici profili solo RawFile/File, a 44,1/48 kHz. `tools/test_studio_sistema.py` verifica casi fisici indipendenti del modello. `tools/collauda-profili-autonomi.py` esegue CamillaDSP su file, confronta selezioni di ingressi e profili e modifica davvero la selezione per il controllo negativo. Nessuna prova ALSA/ARM/USB è implicata. Fonti e limiti in docs/63; risultati sotto build. I parametri condivisi dei profili provengono dal file dati, senza modificare il servizio installato.

`docs/latex/converti.py` usa Pandoc già installato per i due capitoli 62/63; header Org-A comune, sorgenti TeX versionabili e PDF LuaLaTeX sotto build/relazione-audio-20261120. README nella stessa cartella conserva comandi e ambiente; non modifica il motore pdflatex preesistente del report storico.

`tools/controlli-progetto.txt` attiva nei due script chiudi i controlli locali prescritti (inclusi nuovi Markdown, gemello, copie, affermazioni, privacy e tabelle) e le cinque suite del progetto. I test di profilo rifiutano backend hardware e percorsi estranei prima del processo; i test non qualificano periferiche reali. Il collaudo con CamillaDSP su file si esegue esplicitamente con binario verificato, separato dalle suite senza hardware.

Aggiornamento 2026-11-23: `tools/controllo_ascolto.py` è il nucleo canonico/asincrono con dodici prove in `tools/test_controllo_ascolto.py`. `tools/ascolto_alsa.py` e `tools/test_ascolto_alsa.py` gestiscono manifest/prova attestati, candidato non caricato, identità e clock in lettura. `tools/ascolto_pipewire.py` e `tools/test_ascolto_pipewire.py` sorvegliano il banco virtuale o il grafo PC qualificato, con sink legato alla card e binder di soli link dichiarati. `tools/pannello_ascolto.py` e `tools/test_pannello_ascolto.py` forniscono sessione, sorveglianza e API HTTP locale; interfaccia e configurazioni sono in config/controllo-ascolto. Runtime Python/websockets 15.0.1 già disponibile su Ubuntu; nessuna installazione aggiuntiva sul Python Windows.

`tools/collauda-controllo-ascolto.py` esegue banco FIFO/file con motore reale separato via SSH oppure Linux locale, a 44,1/48 kHz; `tools/test_collaudo_controllo.py` muta il rapporto corrente per verificare falsi verdi. `tools/collauda-pannello-browser.py` usa Edge headless e Node/CDP già presenti: è QA della pagina con peer simulato, distinto dalla misura audio. I rapporti hanno hash delle sorgenti; PCM, FIFO, profilo browser e PNG QA sono eliminati. Il servizio principale non è riconfigurato. L'unità diy-listening-control è preparata per attivazione manuale, non installata automaticamente.

`tools/visualizza_simulazioni.py` produce la figura SVG del basso dai dati canonici con NumPy/Matplotlib e font locali, verifica diciotto curve e conserva provenienza incorporata; --check confronta la figura deterministica. `tools/consegna_controllo.py` produce un kit ZIP con manifesti per installazione manuale e può verificare i file estratti, senza deploy. `tools/consegna_documenti.py` orchestra le tre consegne già previste con WordCraft/Pandoc/LuaLaTeX/PdfCraft installati: ricompila gli input cambiati, verifica copia e testo, registra le impronte e richiede QA visivo esplicito dopo il rebuild. Riusa craft_apps_comune e verifica_documenti, non introduce un nuovo motore documentale.

## Modelli e cabinet dettagliati, 25 novembre 2026

`tools/acustica_cabinet.py` risolve circuito reflex, occupazione del condotto, pistone ideale, somma LR4 e carico RC; `tools/test_acustica_cabinet.py` verifica B4, fase, nulli, geometria del tubo e unità fisiche. `tools/progetto_cabinet.py` riusa panel_specs per i frontali e il rinforzo, con `tools/test_progetto_cabinet.py` per volumi e collisioni. Input canonici nuovi in data/driver-geometria.json e config/cabinet/progetto-candidato.json, senza duplicare le dimensioni dei box.

`tools/studio_completamento.py` produce il rapporto e ne verifica sia hash sia risultati; `tools/test_studio_completamento.py` esercita scalature fisiche e rapporto alterato. `tools/figure_completamento.py` genera quattro figure scientifiche Org-A e controlla i derivati SVG rispetto a dati e codice. `tools/test_figure_completamento.py` riproduce la rigenerazione con figure pubbliche già presenti e verifica gli artefatti ricostruiti. Nessuna nuova dipendenza: NumPy e Matplotlib già presenti, pistone senza SciPy.

`tools/cabinet-dettagli-cadcraft.py` produce tavole/DXF e distinta per coppia, poi rilegge dodici profili per variante. `tools/test_consegna_cabinet.py` usa CADCraft reale e una mutazione del raggio. `tools/cabinet-dettagli-freecad.py` costruisce sette solidi parametrici con incassi e rinforzo, verifica ricomputazione, riapertura e STEP. `tools/cabinet-dettagli-vista.FCMacro` usa viste e colori in configurazione GUI isolata. `tools/collauda-cabinet-dettagli.py` trasferisce soltanto il banco in una cartella temporanea, controlla sorgenti, prova negativa e artefatti: nessun deploy o rimozione remota.

`tools/consegna_completamento.py` raccoglie la consegna nominale con manifesto, controllando che i CAD siano ancora i file della prova; `tools/test_consegna_completamento.py` esercita alterazione di un file e del relativo input prima della firma. La consegna resta locale e non abilita fabbricazione o hardware. La spiegazione e i limiti sono in docs/64, con il quarto PDF corrente e il piano del 25 novembre. Le suite che usano cartelle temporanee su Windows richiedono i permessi di esecuzione appropriati; un PermissionError non è un difetto della fisica.

## Ricostruzione da sorgenti, MS-320

`tools/font_personali.py` seleziona Lato e Roboto Slab da argomento, ambiente, account attivo o font installati. `tools/test_font_personali.py` esercita sei casi di precedenza e rifiuto. I generatori scientifici e CADCraft condividono la selezione. Figure e tavole dichiarano le impronte delle risorse. I font sono distribuiti nel kit locale. I capitoli LaTeX usano i caratteri LaTeX di base.

`tools/test_consegna_completamento.py` ha cinque contratti autonomi con fixture esplicite di soli byte: integrità e composizione, non validità del formato CAD. `tools/test_ricostruzione_sorgenti.py` esegue quattro prove da una copia senza vecchi build: generatori reali, SVG confrontati, dodici profili per tre DXF, contratti del kit senza CAD/PDF preesistenti e risorsa mancante. Il generatore della consegna continua a richiedere gli artefatti realmente collaudati. I due nuovi controlli entrano nella chiusura ordinaria, ora con 39 comandi locali. Il master didattico ha dieci approfondimenti; procedura e limiti nel capitolo64 e nel piano della ricostruzione.

## Caratterizzazione su file, MS-321

`tools/caratterizzazione.py` legge FRD a due/tre colonne e OSM v1.5.2 a quattro colonne, conserva i byte degli input e produce CSV/FRD, rapporto e manifesto. Verifica riferimenti comuni, banda, intervalli originali ai bordi, coerenza e direzioni; niente fase inventata o estrapolazione. `tools/test_caratterizzazione.py` ha 26 prove, incluse alterazioni, collegamento reale esterno rifiutato e caso CLI che separa integrità e bersaglio. NumPy e libreria standard già disponibili, nessuna acquisizione o installazione.

Fixture versionata in data/caratterizzazione-demo, rapporto in research-vault/caratterizzazione-aperta-20261126. Cinque curve, quattro entro i limiti e verticale+10 fuori, scostamento massimo3,29644dB; hardware_qualified sempre falso. I due controlli nuovi portano a41 i comandi locali di chiudi. Procedura e limiti nel capitolo65; ricerca e fonti primarie nel topic del vault, senza nuovi paper nel bib. Authoring GLL distinto dall’acquisizione; OSM analizzato soltanto staticamente nella release identificata.

## Somma acustica su file, MS-322

tools/somma_acustica.py riusa Curve e parser di caratterizzazione, valuta coefficienti SOS digitali espliciti, guadagno/polarità/ritardo e somma complessa. Manifesto con riferimenti comuni dichiarati; griglie identiche, fase richiesta, filtri stabili e frequenze sotto Nyquist. Rapporto separa qualità degli input, rispetto del bersaglio e integrità; coerenza della somma non inventata. Nulli con fase vuota nel CSV e FRD a due colonne; qualità insufficiente blocca dataset/FRD. NumPy e libreria standard, nessuna acquisizione o esecuzione del motore.

tools/test_somma_acustica.py: ventidue test e mutazione della somma dei moduli rilevata con ripristino SHA. Fixture data/somma-acustica-demo con242 frequenze e tre casi LR4; rapporti durevoli nel vault/somma-acustica-20261126. Moduli al taglio1, circa0 e sqrt(0,5), primo entro il bersaglio, gli altri fuori. Tre pacchetti da8 file, downstream reale con caratterizzazione: simulated e hardware_qualified falso. Cinque controlli aggiunti portano a46 i comandi locali di chiudi; metodo e limiti in docs/66.

## Catena di riferimento documentale, MS-323

data/catena-riferimento.json conserva quantità, canali nominali, osservazioni commerciali e lotti stimati; docs/67 è la vista operativa e docs/63 mantiene modelli e relazione tecnica. Confronto con mappa-pc/mappa-alsa example e variante A24 eseguito: indici4/5/6/7 e driver invariati, verified/hardware_qualified/manufacturing_release/purchase_authorized falsi. Nessun nuovo programma o test per modifiche documentali; restano46 comandi locali.

V3 confermati per costo, ADR-058. Subtotale587,25€, budget867,25-1087,25 senza switch; alternativa A800+160€ non scelta. Somme verificate con Decimal, prezzi/IVA/stock separati dalle stime e dal preventivo italiano. C-01 e guadagni/protezioni restano da qualificare. PDF Dayton non letto, portale ufficiale di calibrazione leggibile senza seriale; coperture nel vault/catena-riferimento-20261126. Nessun nuovo accesso host, installazione o acquisizione.

## Controllo dei dati identificanti, MS-405

Dal 14 dicembre 2026 tools/Test-Anonymization.py controlla i testi pubblicabili con configurazione privata. La copia locale aggiunge eccezioni per categoria, percorso e SHA-256 della riga intera e riporta i percorsi personali nel riepilogo. La chiusura Windows/Unix esegue scansione, 23 autotest e la suite locale tools/test_anonymization_progetto.py di 12 prove. La procedura è in docs/10-ambiente/anonimizzazione-e-controlli.md; ADR-066 e L-018 registrano le differenze dal modello. Nessuna modifica remota o riscrittura storica.

## Tutor locale, MS-407

Learning-agent installa i ruoli tutor, kb-retriever ed examiner, le skill build-roadmap, learn-topic e review-session e i comandi /profile, /learn e /review. In Codex si richiamano le tre skill con $ e si usano i ruoli generati da codex-parita. LEARNER_PROFILE.md e lo stato didattico; il riferimento pedagogico e in learning-agent-reference.md. Nessun server aggiunto. Configurazione e progresso osservato restano distinti; il tempo non noto e dichiarato esplicitamente.

## Controllo della documentazione tecnico-didattica

Dal 16 dicembre 2026 la pratica già adottata ha tre strumenti nativi: `tools/lint-didattica.py` verifica dichiarazioni, rimandi e promesse; `tools/indice-refactor.py` genera l’indice; `tools/proponi-covers-paths.py` estrae candidati dai percorsi realmente citati. Le copie coincidono con il pacchetto documentazione-didattica. `tools/didattica.json` dichiara percorsi e data di avvio del controllo formale; la storia precedente resta conservata. La chiusura ordinaria trova ora il linter in tools e lo esegue per il master presente.

## Censimento del vault, MS-413

`tools/vault-progetto.py` è l’istanza della CLI già prevista dal pacchetto. Il censimento è confermato dal proprietario; la verifica locale rileva zero problemi. Nessun comando crea o aggiorna i plugin e le cinque giunzioni restano conservate. La presenza dei file è distinta dalla costruzione di nuove capacità.

MS-416 riceve le consegne persistenti e il controllo Craft dal template pubblicato db8c4ce; il nuovo modello documento-stampa è disponibile nel catalogo. La chiusura integrale richiesta usa una procedura privata verificata prima dell’uscita dal launcher; istruzioni pubbliche in docs/10-ambiente/chiusura-e-ripresa-sessione.md. Nessun nuovo servizio o libreria installato.

MS-418 qualifica i frontend Consumo-Agenti.ps1 e Installa-Plugin.ps1 e aggiunge codex-plugin-stato.py al pacchetto condiviso. La suite test_token_economy.py passa con quindici casi isolati, compresa cache orfana e timeout con figlio. Versione ccusage 20.1.3 fissata; nessun programma o hook installato negli account reali. Ambiti e limiti in docs/10-ambiente/pacchetti-e-token-economy.md.

## Copia dei dati privati, MS-419

tools/backup_ricerca.py accetta piani v1 e v2, gruppi ricorsivi con minimo e gruppi di file esatti. config/backup-privati.json nomina il perimetro privato. tools/test_backup_ricerca.py contiene quattordici prove CLI, eseguite su dati fittizi; tre mutazioni isolate producono quattro fallimenti attesi. Nessuna nuova libreria. La copia reale e il recupero locale sono verificati in MS-419.
