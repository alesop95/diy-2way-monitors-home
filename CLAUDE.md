# diy-2way-monitors-home

> Istruzioni di progetto, versionate. Le preferenze personali vivono in `CLAUDE.local.md` (ignorato).

## Cos'è questo progetto

Progettazione e costruzione di una coppia di monitor da studio a due vie per un punto di ascolto domestico, con il flusso di lavoro su Linux e i programmi Windows indispensabili sotto Wine. Il valore sta nella documentazione tecnica versionata e nelle decisioni motivate. Dal controllo DSP PC/Pi fanno parte del progetto anche runtime Python e pannello locale: codice, configurazioni e prove sono documentati in STACK e nel manuale 61; la qualifica fisica resta distinta dal collaudo software.

L'impostazione che ne determina la forma è descritta in `README.md` e formalizzata come ADR-002: si progetta a partire dalla stanza, non dal diffusore.

## Da dove partire in una sessione nuova

Il primo comando non legge: verifica che ci si possa credere. Lo strumento `python tools/verifica-ripresa.py` confronta l'impronta registrata alla chiusura della sessione precedente, cioè commit e forma dell'albero di lavoro in quel momento, con lo stato reale di adesso, e dice che cosa una sessione caduta a metà non ha scritto. La procedura che ne interpreta l'esito è la skill `riprendi`, da invocare come primo atto di ogni sessione nuova. La ragione è che un file di ripresa non aggiornato ha esattamente lo stesso aspetto di uno aggiornato, e il danno non è perdere il lavoro, che sta su disco e in git, ma costruire sopra una fotografia vecchia senza accorgersene.

Fatta la verifica, leggere `.claude/memory/index.md`, che è lo snapshot di sincronizzazione e dice cosa è fatto e dove si riprende. Poi `.claude/context/current-work.md` per il fronte attivo e i blocchi. Il file di ripresa rapida è `_notes/RESUME-PROMPT.md`, ignorato da git, e non è una seconda fonte di verità: lo stato canonico resta lo snapshot.

L'ultimo atto di ogni sessione, dopo che l'utente ha fatto i propri commit e dopo aver aggiornato il file di ripresa, è registrare l'impronta con `python tools/verifica-ripresa.py --registra`. Registrarla prima dei commit produce un falso positivo alla riapertura, e un presidio che dà falsi positivi è un presidio che si impara a ignorare.

Poi lanciare `python tools/check-pending-actions.py`, che dice quali azioni differite sono diventate eseguibili. Serve perché alcune dipendono da condizioni esterne che cambiano fra una sessione e l'altra, per esempio un disco esterno collegato o no, e un promemoria che vive solo in una conversazione andrebbe perduto.

Il punto d'ingresso della documentazione tecnica è `docs/README.md`. Il registro cronologico degli interventi, con l'esito verificato di ciascuno, è `docs/OPERATIONS-LOG.md`, e ogni intervento nuovo vi aggiunge un microstep numerato con la propria verifica. Le azioni differite stanno in `docs/PENDING-ACTIONS.md`, e una voce compiuta non si cancella: si marca come compiuta con la data.

## Chiusura di ogni risposta

Istruzione vincolante dell'utente del 2026-10-06. Ogni risposta di sessione finisce con tre cose, in quest'ordine. La prima è la roadmap aggiornata, letta da `python tools/roadmap.py` e non ricordata. La seconda sono le pendenze aperte che toccano all'utente. La terza è il momento in cui lanciare `chiudi`: adesso, con il messaggio pronto in `_notes/COMMIT-MSG.txt`, oppure dopo un passo che va nominato.

## Tracciamento integrale: tutto quello che passa in sessione finisce in documentazione

Istruzione vincolante dell'utente, non una preferenza. Tutto ciò che viene detto, deciso, scoperto, sbagliato o corretto durante una sessione va scritto nella documentazione di progetto, sempre e per intero, non riassunto nella risposta e lasciato lì. Una conversazione non è un supporto di memoria: si perde alla chiusura, non si versiona e non arriva a chi clona il repository.

La ripartizione fra i documenti è la seguente, e va rispettata perché ciascuno ha un lettore diverso. Un intervento tecnico, con il comando che lo ha verificato e il suo esito, diventa un microstep numerato in `docs/OPERATIONS-LOG.md`. Una decisione non ovvia diventa una voce in `.claude/memory/decisions.md`. Un impegno che dipende da una condizione esterna diventa una voce in `docs/PENDING-ACTIONS.md`. Una nozione tecnica che serve a capire, e non solo a sapere che è stata fatta, diventa prosa in una pagina di `docs/`. Il meta-stato di sessione va in `.claude/memory/progress.md`.

Dal 2026-09-17 la ripartizione porta un obbligo in più, dato dall'utente come istruzione vincolante e non come preferenza. Ogni fronte operativo, cioè ogni lavoro fatto di comandi eseguiti su una macchina, produce anche una pagina prescrittiva sotto `docs/` che è la sequenza replicabile con i soli comandi nell'ordine in cui vanno eseguiti, seguita da una sezione di troubleshooting dove ogni voce dichiara sintomo, causa e rimedio. Non è un riassunto dei microstep e non li sostituisce: i microstep raccontano che cosa è successo una volta, in ordine cronologico e con i ritiri, e chi deve rifare la stessa cosa fra sei mesi non può ricostruire una procedura leggendo un registro. La pagina prescrittiva risponde a chi esegue, il registro a chi vuole sapere perché.

La forma di riferimento è `docs/10-ambiente/veeam-agent-linux.md`, che porta entrambe le sezioni nella forma attesa. Le regole che le governano sono tre. Un comando che compare nella sequenza è stato eseguito davvero e il suo esito osservato, mai ricostruito a memoria o dedotto da un aiuto. Una voce di troubleshooting nasce da un caso incontrato e non da una previsione, e lo dichiara nominando la macchina e la data quando il caso è specifico. E la sequenza si scrive nel giro di lavoro in cui i comandi vengono eseguiti, non alla fine, per la stessa ragione per cui `chat-non-e-memoria.md` vieta l'aggiornamento differito.

Dal 2026-09-14 ogni microstep dichiara anche a quale fase del progetto serve e che cosa dipenda da esso, e lo dichiara apertamente anche quando non serve alcuna fase, perché un legame inventato è peggio di un legame assente. Per le voci precedenti il legame è fornito per blocchi in `docs/90-riferimenti/tracciabilita-microstep.md`, che è la forma additiva della correzione, dato che la convenzione del registro vieta di riscrivere una voce passata. La stessa convenzione porta ora l'indice delle voci superate, perché in un registro che cresce in avanti una voce smentita non sa di esserlo.

Tre casi che si è tentati di non scrivere e che invece vanno scritti sempre. Gli errori commessi, compresi quelli dell'agente, con la causa e la regola che ne discende: MS-014 e MS-027 sono di questo tipo. Le inferenze poi smentite, ritirate esplicitamente e non cancellate in silenzio, perché altrimenti il documento sembra essere sempre stato giusto e non si impara nulla: MS-024 è di questo tipo. E i comandi esatti eseguiti dall'utente con il loro output reale, quando l'output insegna qualcosa.

## Satelliti tracciati

Consulta l'inventario versionato quando servono hook, presidi o strumenti del progetto. All'apertura si applicano le regole sempre attive, si legge il contesto corrente e si esegue `python tools/Test-Allineamento.py`. [Inventario dei satelliti](.claude/context/istruzioni-operative.md#satelliti-tracciati).

## Materiali e dati

Il materiale scritto a mano vive alla radice come file di testo ed è escluso dal versionamento da pattern ancorati alla radice nel `.gitignore`. I materiali pesanti, cioè installer e pacchetto di esempi, stanno in `Akabak + VACS/`, esclusa per nome, e il documento sorgente della documentazione è archiviato sotto `_notes/`, anch'esso ignorato.

Attenzione a una trappola già scattata una volta: i pattern per tipo di file nel `.gitignore` sono ancorati alla radice di proposito. Se qualcuno li rende globali, tornano a nascondere gli strumenti sotto `tools/` e i modelli sotto `.claude/templates/`, che devono essere versionati.

## Verifica prima di un commit

Prima di proporre la chiusura esegui tutti i controlli prescritti nella scheda [Verifica prima di un commit](.claude/context/istruzioni-operative.md#verifica-prima-di-un-commit). La chiusura resta un'operazione dell'utente.

## Dati personali: nessuna cancellazione senza permesso esplicito

Istruzione vincolante dell'utente del 2026-10-01, data dopo un errore dell'agente registrato in MS-177. Sull'SSD esterno `J:` c'è il materiale personale dell'utente, e la stessa regola vale per ogni disco esterno, per la postazione e per `/home` della macchina Ubuntu. L'agente non cancella, non sposta e non sovrascrive alcun file fuori dal repository senza il permesso esplicito dell'utente dato in quel momento per quei file nominati uno per uno. Collegare un disco, chiedere di smarcare una voce o trovare un comando di cancellazione scritto in una pendenza non sono un permesso: il comando si consegna all'utente, che lo esegue o lo autorizza. L'agente resta inoltre sul perimetro di questo progetto, cioè i monitor e la macchina che li progetta, e non fa manutenzione di dischi o cartelle che al progetto non servono. I documenti personali non si leggono mai: `documenti-personali.md`, ADR-042.

Le fonti non lette restano note (ADR-041): prima di dire che una fonte manca si guardano biblioteca, vault, schede e cache; ogni lotto di lettura parte solo col permesso dell'utente.

## Sviluppo e identità

git locale, identità `<utente-studio>`, alias SSH `github-personal`, remoto `git@github-personal:<utente-studio>/diy-2way-monitors-home.git` già collegato. Commit e push sono sempre manuali dell'utente, e vanno presentati nel formato della regola `git-commands-format.md`.

Regola sempre attiva di riservatezza: `.claude/rules/anonymization.md`, adottata il 14 dicembre 2026. La chiusura esegue scansione reale, autotest e prove delle eccezioni; pattern e mappa vivono nel livello privato ignorato. Durante le procedure manuali del proprietario vale ADR-067: un passo per volta con esito atteso; nelle scelte restano alternative, rischi e consiglio.

## Standard

La struttura standard è in `.claude/PROJECT-SYSTEM.md`. La storia delle adozioni e dei riallineamenti è nella [scheda di riferimento](.claude/context/istruzioni-operative.md#standard).

## Onestà del contenuto, che qui pesa più del solito

Buona parte della documentazione riguarda una macchina che non è quella su cui si apre la sessione, e che al momento della stesura non era raggiungibile in rete. Le pagine che descrivono stati non osservati lo dichiarano in apertura. Nessuna affermazione su quella macchina va promossa da ipotesi a fatto senza averla verificata con un comando eseguito su di essa. La lezione non è teorica: una pagina di diagnosi scritta per ipotesi è stata poi smentita in tre punti su quattro dalla misura, ed è stata rimossa. Il quadro reale è in `docs/10-ambiente/fotografia-macchina-2026-09-07.md`, e il record dell'errore in MS-029 del registro dei microstep.

Norme caricate su richiesta, una riga per situazione con le parole con cui si presenta, così che il caricamento non dipenda dal ricordare che la norma esista.

- `git worktree list` mostra più di un albero, se ne crea o se ne rimuove uno, si deve decidere da dove leggere la memoria versionata: skill `alberi-di-lavoro`.
- Un recupero web fallisce con 403 o con una pagina di verifica anti-bot, la fonte sta su Reddit o su Discord, serve la trascrizione di un video, si sta per annotare una fonte non letta: skill `fonti-non-recuperabili`.
- Si scrive o si valuta una prova automatica, si chiude un difetto, una verifica manuale smentisce una suite verde, si sta per dichiarare completo un intervento il cui scopo era un effetto misurabile: skill `prove-che-misurano`.
- Si inizializza o si allinea il progetto, oppure cambia il modo in cui si prova e si rilascia, e va deciso come separare test e produzione: skill `separazione-ambienti`.
- Si scrive o si rilegge un'affermazione con una citazione bibliografica, nel report o in una pagina di `docs/`, o si promuove una fonte a verificata: norma `.claude/skills/citation-tracker/RIFERIMENTO.md`, che nel pacchetto è la regola `no-uncited-claims` e qui vive su richiesta per il budget delle istruzioni (MS-179).
- Va modificato, ispezionato o convertito un artefatto visivo o documentale, cioè un'immagine, un PDF, un'animazione, un file audio o un impaginato, oppure si deve decidere se collegare uno di questi server a una sessione: skill `craft-apps`, solo se istanziata al gate dei pacchetti.
- Si imposta o si verifica user.name e user.email, si collega o si cambia il remoto o l'alias SSH, si inizializza un repository, un push fallisce per permessi, `/status` mostra un account Claude diverso da quello atteso, si autentica o si usa `gh`: skill `identita-git`.
- Apertura di sessione: le righe di `python .claude/templates/tools/verifica-pacchetti.py --riepilogo` entrano nella prima risposta; se dicono «Gate dovuto» si avvia la skill `gate-pacchetti`.
- Il progetto gira su una VM o su un server, si sta sviluppando sulla macchina remota, si sposta lo sviluppo sulla postazione, si rilascia sulla macchina, si ammette un client o un nome, si irrobustisce la macchina: skill `progetti-su-vm`.

## Tutor locale

Stato dal 16 dicembre 2026: tutor sospeso per ADR-070. Proseguire con lo sviluppo e la consegna verso la rete di casa; la configurazione adottata resta disponibile per una futura riapertura esplicita.

Learning-agent adottato il 14 dicembre 2026. Profilo e progresso didattico in LEARNER_PROFILE.md alla radice; pedagogia in .claude/context/learning-agent-reference.md. I riferimenti relativi dei modelli si interpretano da questi percorsi canonici; il catalogo resta .claude/templates/PACKAGES.md. In Codex si usano build-roadmap, learn-topic e review-session; in Claude Code anche /profile, /learn e /review. Il proprietario dichiara partenza dalle basi fino al livello avanzato, rigore matematico e tutti i formati. Tempo e cadenza non sono noti: usare unita logiche a richiesta, come dichiarato nel profilo, senza inventare un calendario e senza riproporre quella domanda a ogni lezione. Non attribuire prerequisiti o progressi non verificati. Nei file pubblicabili conservare soltanto dati didattici non identificanti; eventuali informazioni personali sensibili restano nel livello privato ignorato. Riutilizzare le sole fonti autorizzate e rispettare la sospensione delle prove fisiche. Knowledge MCP e Anki richiedono scelte separate.

Ogni lezione appresa va propagata al template canonico, come ribadito dal proprietario il 14 dicembre 2026. Portare codice o norma alla fonte, verificarli e registrare la ricezione; il solo aggiornamento del bundle locale non conclude il trasferimento. Per i principi già coperti indicare puntualmente dove sono attuati. Commit, push e distribuzione ai progetti restano manuali.
