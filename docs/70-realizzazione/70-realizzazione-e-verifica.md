# Fasi 6, 7 e 8: acquisto, montaggio e verifica finale

Procedura di progetto aggiornata il 27 novembre 2026, MS-328. Riunisce acquisto, giunzioni, cablaggio e taratura. La [scheda di collaudo](70a-scheda-collaudo-a24.md) conserva esiti e prove per esemplare. Il protocollo è pronto per la revisione. ADR-055 mantiene sospesi acquisti, costruzione e verifiche fisiche fino a riapertura esplicita.

## Sequenza corrente per A24

| Fase | Che cosa si approva per avanzare | Dove si registra |
|---|---|---|
| A. Scelta e preventivo | Variante di montaggio della presa compatibile con spazio e manutenzione, sigle effettive, proposta di spesa approvata | Scheda A e distinta 67-69a |
| B. Prova a secco e montaggio | Incastri e appoggi conformi alla tavola esecutiva, tenuta e percorso accessibile | Scheda B e quote riscontrate |
| C. Cablaggio scollegato | Continuità e isolamento delle quattro vie, sigle e polarità coerenti | Scheda C e continuità |
| D. Banco con carichi fittizi | Routing, protezione, guadagno e limiti verificati in PC e Pi | Scheda D, tracce ed esito del pannello |
| E. Misura e crossover | Dati con riferimenti comuni, filtri candidati provati su file e verificati a basso livello | Scheda E, acquisizioni e profili |
| F. Verifica finale | Risposta misurata, avvio e guasti controllati, consegna riproducibile | Scheda F e rapporto di accettazione |

Si avanza con evidenza registrata e firma di chi ha eseguito o revisionato la verifica. Un esito fuori criterio ferma la fase. Si annota la misura, si corregge la causa e si ripetono la prova fallita e quelle che dipendono dall'intervento. Una verifica su PC non compila la riga Pi. Una prova su file vale per il calcolo, con evidenza distinta dal banco.

### A. Prima di ordinare o autorizzare tagli

Usare quantità e sigle del [capitolo67](67-catena-di-riferimento-e-dipendenze-esecutive.md). Verificare apertura, flange e fissaggi contro i disegni della variante esatta. Confrontare stock, prezzo e resi prima dell'approvazione. Una sostituzione di driver riapre geometria, modello e filtro. Annotare ordine e lavorazioni soltanto dopo decisione del proprietario.

Per lo ST-120 a filo parete si sviluppa la variante con prese sui fianchi esterni del [capitolo 69a](69a-discesa-cavi-st120.md). Il proprietario ha confermato la disponibilità di circa 11 cm per lato. Nella prova a secco, mettere il cabinet nella posizione prevista e provare fino in fondo innesto e sgancio della spina con il cavo effettivo in posizione di discesa. Questo passaggio distingue lo spazio libero osservato dalla possibilità di manovrare la ghiera con la mano. Registrare l'esito per L e R. Le soglie delle piastre posteriori nel capitolo 69a restano riferimenti per una postazione con spazio dietro al ripiano.

### B. Prova a secco, poi montaggio

Presentare al supporto il [modello nominale](../latex/sorgenti/64-reflex-direttivita-e-cabinet-nominale.md), gli [assiemi A24 con piastra laterale](69a-discesa-cavi-st120.md#assiemi-3d-dei-due-a24), la relativa tavola e l'elenco dei punti ancora da verificare. Il disegno per la lavorazione porta revisione, facce di riferimento, spessori, giochi, fissaggi, giunzioni e passaggio laterale del cavo. Registrare le tolleranze concordate dal supporto prima del pezzo definitivo.

Montare a secco sei pannelli e rinforzo a finestra. Riscontrare diagonali e profondità dell'assieme, appoggio dei telai e della piastra, accesso agli inserti e corridoio HF. Saggiare tenuta, fissaggio e possibilità di estrarre la piastra senza tirare i faston. Approvare il percorso dell'ansa prima di chiudere il cabinet. Dopo l'incollaggio e la sigillatura ricontrollare giunzioni, guarnizioni e appoggio. Conservare revisione del mobile e riscontro di tenuta con metodo e condizioni. Una perdita cambia la risposta di un cabinet chiuso e va risolta prima della taratura.

### C. Continuità e isolamento a banco spento

Con finale disalimentato e cavo scollegato ai due lati, verificare ogni conduttore da capo a capo, poi ogni coppia distinta di contatti e la separazione dal telaio. Registrare resistenza dei puntali e lettura a puntali aperti. Verificare i quattro contatti sul cabinet sinistro e destro. Sul diretto TRS-RCA il ring deve risultare isolato secondo il [capitolo68](68-cablaggio-quattro-vie.md). La variante isolata ha invece TRS a tre conduttori lato UMC1820 e RCA separato dopo il trasformatore. Confrontare il verso di tutte le etichette con la scheda C. Una coppia invertita o comune va corretta prima di collegare il carico fittizio.

### D. Banco elettrico con quattro carichi fittizi

Qualificare prima il percorso di linea C-01 sui dispositivi effettivi. Controllare mappa, polarità, livello ricevuto, clipping e fondo di rumore del banco. Confrontare risposta D/I al medesimo livello in ingresso al V3. Come budget preliminare il capitolo68 assegna ±0,2 dB al solo collegamento sulla banda 60 Hz-20 kHz, con riferimento a 1 kHz. Registrare limite di rumore, incertezza dello strumento e margini prima della prova. Se il diretto eccede il limite, motivare il passaggio alla riserva isolata e ricontrollare la spesa.

Il carico di prova va fra `+` e `-` di ciascun finale. I finali a ponte richiedono misura differenziale idonea alla tensione di modo comune e ai residui di commutazione. Verificare portata, banda e isolamento dell'ingresso di misura. Il filtro dello strumento deve permettere il confronto nella banda scelta. Tenere i trasduttori scollegati e le pinze a massa lontane dai morsetti. [Nota TI SLOA068A, §3.1](https://www.ti.com/lit/an/sloa068a/sloa068a.pdf).

Per ciascuna coppia registrare resistenza, dissipazione ammessa nella configurazione reale e durata del segnale. Concordare il limite di banco prima di aumentare il livello. Per carichi resistivi la potenza media si ricava da `V_RMS²/R`; i limiti di picco e di durata si annotano separatamente. Provare entro il più restrittivo dei limiti di carico e strumento, fermandosi se compaiono clip, sovratemperatura o anomalie. Conservare il massimo verificato, il guadagno per via e la posizione delle due manopole. Il limite di esercizio dei driver è un limite ulteriore, da motivare con dati e protezioni, e può essere più basso di quello verificato sul resistore.

Percorrere una via per volta, confrontando la fondamentale sulla coppia designata e il residuo sulle altre tre con il fondo strumentale e il limite concordati. Ripetere a 44,1 e 48 kHz sui percorsi applicabili PC/Pi. Verificare cuffie a banda intera su 3/4, protezione passa-alto e guadagno HF, mute, livello di partenza e perdita di clock. Per il dettaglio del controllo comune usare il [manuale CamillaDSP](../60-dsp/61-camilladsp-manuale-tecnico.md). Un guasto invalida la preparazione e richiede riabilitazione esplicita. Misurare separatamente il transitorio del mute e il regime. Disalimentare i finali prima di cambiare i collegamenti o il proprietario USB.

### E. Acquisizione, somma e taratura

Collegare una via alla volta dopo il banco. Per il tweeter verificare passa-alto, protezioni e limite di livello prima di emettere il segnale. La prima misura procede a livello contenuto e nella banda autorizzata. Annotare file di calibrazione del microfono, orientamento, eventuale riferimento assoluto, eccitazione ai morsetti, temperatura, distanza, angolo, finestra e banda valida. A parità di direzione e posizione mantenere riferimento temporale ed eccitazione comuni fra le due vie.

Per la fase usare loopback di linea o riferimento acustico fisso qualificato, con offset annotato. Conservare lo stesso zero temporale per i due driver. [REW, Making Measurements](https://www.roomeqwizard.com/help/help_en-GB/html/makingmeasurements.html).

Conservare sessione `.mdat`, curve con modulo e fase ed eventuali impulsi. Confrontare segno, unità, griglia e fase con la sessione. L'export REW può contenere zeri quando manca la fase. [REW, File Menu](https://www.roomeqwizard.com/help/help_en-GB/html/file.html).

Registrare crossover e protezioni presenti durante ogni sweep. Il [modulo del capitolo66](../50-progettazione/66-somma-acustica-e-crossover-su-file.md) applica il filtro candidato a risposte che lo precedono. Se era attivo un filtro di protezione, conservarne il contributo nella catena di riferimento o rimuoverlo dai dati soltanto con una correzione complessa qualificata nella banda valida. Una misura già passata attraverso il crossover candidato serve al confronto finale e non va filtrata nuovamente. Stabilità dei filtri, risposta in banda, fase, livello e ritardo devono tornare prima di applicare il candidato. Non si rimuove la protezione del tweeter per produrre un file pre-crossover.

La [caratterizzazione su file](../50-progettazione/65-caratterizzazione-aperta-e-dati-di-misura.md) verifica ingressi, unità, copertura e riferimento di livello. Blocca l'uso di dati insufficienti. Il confronto complesso produce una previsione, da confrontare poi con una misura diretta delle due vie insieme. Rettificare prima la causa di cancellazioni o incongruenze. Provare i profili candidati su file e sui carichi fittizi per entrambi i campionamenti prima di affidare il segnale ai driver.

### F. Verifica finale e restituzione

Per ogni cabinet con profilo approvato, acquisire la misura diretta in asse e a ±10° nel piano orizzontale e verticale. Fissare prima il riferimento comune e confrontare ciascuna curva con il target storico di ±2 dB da 60 Hz a 20 kHz. Annotare finestra, ripetibilità e banda valida. Se lo scostamento supera il bersaglio, registrarlo anche quando i file sono integri. [Criterio del diffusore](../50-progettazione/50-progettazione-monitor.md#il-criterio-di-uscita) · [Toole 2015, §6.1](https://doi.org/10.17743/jaes.2015.0064).

Per estendere la misura diretta nel basso occorre una banda in cui entrambe le acquisizioni siano valide. Registrare la banda di sovrapposizione, la frequenza di raccordo e gli allineamenti di livello e ritardo. Il [comando di raccordo](../50-progettazione/65-caratterizzazione-aperta-e-dati-di-misura.md#raccordo-tra-campo-vicino-e-misura-finestrata) conserva gli originali, i parametri, il rapporto e la curva composta se i dati concordano. Se la sovrapposizione manca, registrare copertura incompleta. Una misura a breve distanza dal woofer descrive la sorgente a bassa frequenza nelle condizioni di misura e richiede il raccordo con i dati direzionali. [Struck e Temme 1994, §6, pp. 474-476](../../research-vault/paper/struck1994freefield.md).

Quando le cinque curve richiedono il raccordo, raccogliere i manifesti nella [campagna di un diffusore montato](../50-progettazione/65-caratterizzazione-aperta-e-dati-di-misura.md#campagna-di-un-diffusore-montato), una per esemplare e profilo. Allegare il rapporto con gli scostamenti per direzione. La campagna esporta il dataset comune al completamento di tutti i raccordi utilizzabili.

Per la verifica alla scrivania, conservare le misure di sinistra e destra, la posizione nominale della testa e almeno due posizioni vicine dichiarate. Registrare la ripetibilità dei picchi e delle valli nel basso e lo scostamento dal bersaglio in ambiente scelto prima del confronto. Usare il target storico come riferimento documentale. La taratura in ambiente e l'eventuale differenza fra Mix e Ascolto si decidono a partire da queste misure. [Toole 2006, §7, figura 17](https://aes.org/publications/elibrary/elibrary-page/?id=13686) · [Toole 2015, p. 518 e figura 13](https://doi.org/10.17743/jaes.2015.0064).

Registrare prova a basso livello, ronzio e rumore, comportamento a spegnimento e perdita della sorgente, modalità Mix/Ascolto e autonomia Pi con PC spento. Separare taratura dei driver e interventi sul punto di ascolto. Una variante di EQ per ascolto va verificata con i suoi livelli e il proprio margine. Consegnare foto soltanto se autorizzate, tavole, distinta, `.mdat`, export, profili identificati, rapporto e condizioni di arresto. La scheda distingue dati misurati, dati simulati e punti rimasti aperti.

#### Rapporto acustico e archivio di un profilo

[collaudo_a24.py](../../tools/collaudo_a24.py) analizza i dataset diretti di sinistra e destra, anche se provengono dal [raccordo](../50-progettazione/65-caratterizzazione-aperta-e-dati-di-misura.md#campagna-di-un-diffusore-montato), e gli sweep alla scrivania. Per ciascun diffusore cerca asse e ±10° nei due piani da 60 a 20.000 Hz entro ±2 dB rispetto al riferimento comune. Impostare lo stesso `level_unit` e lo stesso `target.reference_db` nei due dataset. Il programma respinge le coppie con dichiarazioni incompatibili e riporta il riferimento nel Markdown e in `direct_reference` nel JSON. La scheda conserva la calibrazione e le impostazioni condivise della misura fisica. [Criterio direzionale, Toole 2015, §6.1](../../research-vault/paper/toole2015measurement.md) · [Riscontro sul riferimento comune](../OPERATIONS-LOG.md#ms-391---2026-12-10---riferimento-di-livello-comune-nel-collaudo-a24).

Per la scrivania preparare una curva bersaglio FRD con frequenza e livello. Annotare in `reference_basis` il riferimento per tutti gli sweep e nel manifesto indicare banda, limite superiore del basso, tolleranza e soglia di ripetibilità scelte prima della misura. Registrare tre coordinate in metri rispetto alla posizione `center` e almeno due sweep distinti per posizione e canale. Usare FRD o OSM con banda valida dichiarata. Intervalli nativi troppo larghi e coerenza OSM insufficiente rendono la prova incompleta. La fase è conservata negli originali, mentre l'analisi alla scrivania confronta livelli.

Lo scostamento dal bersaglio è il massimo di `|L_misura(f) - L_bersaglio(f)|` fra le ripetizioni. Il risultato conserva frequenza, segno e sweep responsabile. La tolleranza sul bersaglio si applica al centro. La ripetibilità usa il massimo di `max(L_i(f)) - min(L_i(f))`, con `i` sulle ripetizioni nello stesso punto, nella banda bassa. La variazione spaziale è lo stesso intervallo calcolato fra le medie in dB delle posizioni e ha carattere diagnostico. Il calcolo usa tutti i nodi delle curve e gli estremi di banda in una griglia comune con interpolazione lineare in log-frequenza. I massimi sono quelli del modello interpolato. Il confronto fra posizioni riprende la motivazione sperimentale di [Toole 2015, pp. 526-527 e figura 13](../../research-vault/paper/toole2015measurement.md). Le metriche e le soglie del programma sono quelle dichiarate per questa procedura.

Il manifesto `a24-acoustic-check-1` contiene `data_kind` con valore `measured`, `simulated` o `synthetic`, `profile` con `id` e `path`, `direct` con i due manifesti `left` e `right`, e `evidence` con eventuali sessioni REW, calibrazione, ricevute o originali del raccordo. Tutti i percorsi sono relativi alla cartella di `collaudo.json`. La sezione `room` contiene:

| Campi | Contenuto |
|---|---|
| `target_curve`, `level_unit`, `reference_basis` | FRD del bersaglio, `dB_SPL` o `dB_relative` e riferimento di livello documentato. |
| `minimum_hz`, `maximum_hz`, `bass_maximum_hz` | Estremi della banda di confronto e limite superiore per la ripetibilità. |
| `tolerance_db`, `repeatability_db`, `max_gap_octaves`, `minimum_coherence` | Soglie dichiarate per bersaglio al centro, ripetizioni, griglia e coerenza disponibile. |
| `positions_m` | Oggetto posizione-coordinate in metri. Per esempio `{"center":[0,0,0],"vicino-sx":[-0.1,0,0],"vicino-dx":[0.1,0,0]}`. |
| `sweeps` | Oggetto con canali `left` e `right`. Per ogni posizione una lista di record `{"path":"misure/L-centro-1.frd","format":"frd","valid_range_hz":[60,500]}` con gli export distinti. |

```powershell
cd "E:/diy-2way-monitors-home"
python -B tools/collaudo_a24.py --manifest "misure/collaudo.json" --out "build/collaudo-a24.zip"
python -B tools/collaudo_a24.py --manifest "misure/collaudo.json" --out "build/collaudo-a24.zip" --check
python -B tools/collaudo_a24.py --verify "build/collaudo-a24.zip"
python -B tools/collaudo_a24.py --replay "build/collaudo-a24.zip"
```

Lo ZIP conserva rapporti Markdown e JSON, originali con percorsi relativi, profilo, allegati e impronte. `--verify` legge lo ZIP, verifica le impronte e confronta i riferimenti dichiarati nei rapporti delle due casse. Negli archivi precedenti il controllo ricava il riferimento dai due rapporti interni. `--replay` recupera gli input in una cartella temporanea, riesegue l'analisi e confronta le impronte dei risultati con la stessa versione del codice e di NumPy. Un archivio integro può documentare `incomplete` oppure `outside_bounds`. Il programma indica lo stato in `data_status`. Il superamento del collaudo sui file si legge in `within_bounds`. Per le prove sulla catena attiva compilare la [scheda A24](70a-scheda-collaudo-a24.md).

### Riscontro su file del criterio di avanzamento

Sulla postazione Windows con i pacchetti MS-322 già generati, i controlli seguenti ricalcolano allineato, polarità invertita e passaggio a caratterizzazione. I dati sono sintetici. L'allineato rientra nel bersaglio, l'invertito è fuori specifica a integrità verde. Entrambi mantengono la qualifica hardware falsa.

```powershell
cd "E:/diy-2way-monitors-home"
python tools/somma_acustica.py --manifest data/somma-acustica-demo/manifest.json --out build/somma-acustica-20261126/allineato --check
python tools/somma_acustica.py --manifest data/somma-acustica-demo/invertito.json --out build/somma-acustica-20261126/invertito --check
python tools/caratterizzazione.py --manifest build/somma-acustica-20261126/allineato/dataset.json --out build/caratterizzazione-somma-20261126 --check
```

## Note storiche delle fasi 6, 7 e 8

Le sezioni seguenti conservano l'origine del workflow e le ipotesi precedenti. La sequenza corrente, sopra, usa A24, driver e amplificazione della distinta consolidata.

## Lo stato reale di queste tre fasi

Va detto senza attenuazioni: nel documento sorgente le fasi 6, 7 e 8 erano segnaposto. La fase 6 aveva un titolo e un paragrafo di lettere ripetute. La fase 7 aveva un titolo, una sottosezione intitolata ai pannelli di legno e un altro segnaposto. La fase 8 aveva una sola frase di contenuto reale. Anche la sotto-fase 4b, la progettazione meccanica, era in condizioni simili nella parte di ingressi e uscite.

Questa asimmetria non è un difetto della conversione. Riflette lo stato del progetto: la parte simulativa è pensata in profondità, la parte fisica non è ancora iniziata. Registrarla come vuota è più utile che riempirla di contenuto plausibile, perché una pagina inventata verrebbe letta come una decisione presa.

Alle tre fasi si aggiunge un secondo filone appena abbozzato nel sorgente, la personalizzazione di un amplificatore per il basso, che aveva un titolo, una sottosezione sul modello e nessun contenuto. È fuori dallo scopo del progetto dei monitor e resta annotato come possibile lavoro separato.

## Fase 6: acquisto dei driver

Che cosa dovrà produrre: una coppia di woofer e una coppia di tweeter reali, scelti perché i loro parametri Thiele/Small sono quelli su cui la fase 4a ha convalidato il progetto.

Le decisioni che la precedono e che oggi sono aperte. La curva di risposta target va fissata prima, perché è il criterio con cui si giudica un candidato. Il diametro e le caratteristiche del woofer derivano dal volume del box e dall'accordo che la simulazione avrà stabilito; l'ipotesi di partenza registrata negli appunti è quattro pollici. Il tweeter dipende dalla frequenza di incrocio che uscirà dalla fase 4a.

Un vincolo di reperibilità è già noto e va tenuto presente perché può cambiare la scelta: gli appunti registrano che il canale di approvvigionamento professionale usato in passato non è più disponibile, e che l'alternativa ipotizzata è il recupero da magazzino tramite un ex collega. Questo rende la disponibilità un parametro di selezione reale accanto alle specifiche, e suggerisce di verificare che cosa è ottenibile prima di ottimizzare il progetto su un driver che non si può comprare.

## Fase 7: montaggio

Aggiornamento del 2026-11-18, MS-236. L'utente dispone di un contatto che lo aiuterà sia con il progetto dei due vie sia con un falegname per la realizzazione, una volta completato il progetto teorico. Il passaggio pratico ha quindi un supporto già individuato. Nomi e recapiti restano nel livello privato del progetto. Per il confronto si preparano disegni del cabinet, distinta dei pannelli, fresature, materiali, tolleranze, assemblaggio e collegamenti, dopo la verifica teorica.

Che cosa dovrà produrre: i due cabinet costruiti secondo i disegni della fase 4b.

L'ipotesi di realizzazione registrata negli appunti è il taglio dei pannelli di legno da parte di un artigiano, non una fresatura a controllo numerico. È la ragione per cui il formato `.dxf` è, fra le esportazioni di FreeCAD, quella che conta davvero: sono i pannelli da tagliare a misura.

Le decisioni aperte sono il materiale definitivo, con l'MDF fra 18 e 25 millimetri come ipotesi di partenza già usata come parametro nelle simulazioni, il metodo di assemblaggio e la tenuta d'aria, che in un caricamento bass reflex incide direttamente sull'accordo, e lo smorzamento interno, che nella fase 5 è modellato come schiuma acustica o fibra di poliestere e va scelto in coerenza con quanto simulato.

## Fase 8: verifica finale

Che cosa dovrà produrre: la misura dello scostamento fra il progetto simulato e l'oggetto costruito.

La procedura è la stessa della fase 1, con la stessa catena di misura e nello stesso punto di ascolto, ed è precisamente per questo che la fase 1 va documentata con cura: la ripetibilità del setup di misura è ciò che rende confrontabili le due misure a distanza di mesi. Il file di sessione `.mdat` della prima misura conserva quel contesto, e va conservato per questo motivo.

Il criterio di giudizio è la distanza dal criterio di uscita già dichiarato per le fasi 4 e 5, cioè una risposta lineare entro più o meno 2 dB in asse e fino a più o meno dieci gradi fuori asse, da 60 Hz a circa 20 kHz. Lo scarto fra quel bersaglio e la misura reale è il risultato del progetto.

Rettifica del 26 novembre 2026: l’export del programma di misura non crea automaticamente un GLL autorizzato. Il [capitolo65](../50-progettazione/65-caratterizzazione-aperta-e-dati-di-misura.md) separa acquisizione, confronto dei dati e authoring eventuale. La pipeline su file è sviluppata; l’uso futuro di SpeakerLab e l’autorizzazione per Focus restano una decisione distinta, senza acquisti anticipati.

## Il correttivo, che è l'ultima decisione aperta

Gli appunti registrano una domanda mai risolta, e vale lasciarla come domanda invece di risolverla d'ufficio: se dopo la verifica finale resta uno scostamento, lo si corregge intervenendo sul crossover, oppure con una equalizzazione digitale nella catena di ascolto, oppure accettandolo.

Il progetto ha una posizione implicita, perché la sua premessa è progettare il diffusore in funzione della stanza invece di correggere a posteriori, e questo spinge verso l'intervento sul crossover. La decisione però dipende da quanto grande sia lo scarto e da dove cada in frequenza, quindi non si può prendere prima di avere la misura.

## Intervento sull'amplificatore EKO già posseduto

L'utente dichiara nel giro del 18/19 novembre che lo stesso contatto lo aiuterà anche con la sostituzione dello speaker del suo amplificatore EKO per basso. È PA-039: prima del ricambio servono identificazione del modello, carico, quote e cabinet. Il supporto è disponibile per dichiarazione dell'utente; nessun ricambio o incarico è stato deciso dall'agente. La scheda è [EKO per basso](../80-strumenti-posseduti/eko-basso.md).

## Dettaglio nominale completato il 25 novembre

Il [capitolo 64](../latex/sorgenti/64-reflex-direttivita-e-cabinet-nominale.md) completa frontali, incassi, rinforzo e distinta per A24/B27/C24, con nativi FreeCAD, STEP e DXF effettivamente riletti. Il modello mantiene le battute incollate dei sei pannelli e aggiunge un rinforzo a finestra. I cerchi di fissaggio sono centri nominali, senza inventare il diametro pilota di una vite ancora da scegliere.

La [consegna locale](../../build/consegna-completamento-20261125/README.md) permette di aprire l'assieme e discutere quote e lavorazioni col supporto già individuato. Non è un ordine di taglio: restano da confermare processo, giochi, fissaggi, sigillatura, assorbente, connettori e appoggi reali. Il confronto fisico e la costruzione rimangono sospesi. Le verifiche numeriche dei solidi non dichiarano una verifica strutturale della colla o del mobile.

Il [fascicolo A24](70b-fascicolo-a24.md) raccoglie la revisione nominale corrente dei due assiemi, i file di lavorazione, la distinta e la scheda da compilare.
