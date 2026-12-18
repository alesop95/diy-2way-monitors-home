# Progetto audio domestico: stato e documenti

Consegna documentale del 2026-12-16 e copia locale dei dati privati verificata il 18 dicembre; ultimi riscontri su Studio fino al 10 dicembre. Il dossier riunisce stato, report e simulazioni. Controllo DSP, confronto reflex e direttività, cabinet nominali e tavola delle uscite laterali A24 sono verificati nel modello o su file. Agenda Studio è in esercizio e la copia Veeam del 7 dicembre ha permesso il recupero del campione. Il collaudo del deposito definitivo TrueNAS è sospeso fino al trasferimento di Studio sulla rete di casa. Costruzione, taratura e qualifica dei dispositivi si completano sul prototipo.

## Dati privati e recupero locale del 18 dicembre 2026, MS-419

Quindici file, fra sette configurazioni nominate e quattro archivi delle conversazioni con ricevute, sono copiati e recuperati con confronto dei byte e delle impronte. Verificate anche le ricevute degli archivi fino ai dati decompressi. Lo ZIP locale misura 104.000.832 byte; [procedura e limiti](10-ambiente/backup-privati-e-recupero.md). PA-042 mantiene il deposito su un supporto distinto e la valutazione della storia Git.

## Consegna locale del 16 dicembre 2026, MS-413/415

Registri attivi riconciliati e storia conservata; tutor sospeso; gate concluso sulle 107 voci consegnate; sei elementi del primo lotto di mixing utilizzabili offline e banco su file riletto. La [procedura fino alla rete di casa](10-ambiente/arrivo-sulla-rete-di-casa.md) indica ordine, comandi futuri, esiti attesi e arresti. Lo sviluppo locale previsto dal piano arriva alla consegna; la macchina e il NAS non sono stati collaudati sulla LAN domestica.

Da fare fuori da questo sviluppo: chiusura manuale del lavoro; trasferimento e indirizzo/SSH dal PC effettivo; osservazione di Agenda e banner; preparazione TrueNAS nel proprio progetto e successiva copia/recupero; qualifica hardware e acustica quando disponibili. Copia privata su supporto distinto e scelta sulla storia restano PA-042 e le relative voci della roadmap. Le sezioni datate sotto conservano la storia.

## Fonti di verità: una per funzione

| Funzione | Fonte canonica |
|---|---|
| Modelli e relazione tecnica | [Capitolo 63](latex/sorgenti/63-sistema-autonomo-driver-e-collaudo.md) |
| Catena di riferimento, distinta e budget | [Capitolo 67](70-realizzazione/67-catena-di-riferimento-e-dipendenze-esecutive.md) |
| Schema delle quattro vie e conversione di linea | [Capitolo 68](70-realizzazione/68-cablaggio-quattro-vie.md) |
| Fianchi A24 e cablaggio | [Tavola dei fianchi](figure/fianchi-a24-20261130/fianchi-a24.pdf), [discesa sullo ST-120](70-realizzazione/69a-discesa-cavi-st120.md) |
| Stato Ubuntu e backup | [Ricognizione corrente](#macchina-e-backup-verifica-del-7-dicembre-2026) |
| Manutenzione software | [Piano e controlli periodici](10-ambiente/lavoro-remoto-e-tracciabilita.md#piano-di-manutenzione) |
| Uso e controllo del DSP | [Manuale CamillaDSP](60-dsp/61-camilladsp-manuale-tecnico.md) |
| Montaggio e collaudo | [Procedura 70](70-realizzazione/70-realizzazione-e-verifica.md), [scheda 70a](70-realizzazione/70a-scheda-collaudo-a24.md) e [fascicolo A24](70-realizzazione/70b-fascicolo-a24.md) |
| Pendenze e verifiche sospese | [PENDING-ACTIONS.md](PENDING-ACTIONS.md) |
| Decisioni e motivazioni | [Registro ADR](../.claude/memory/decisions.md) |
| Cronologia, comandi, errori e prove | [OPERATIONS-LOG.md](OPERATIONS-LOG.md) |
| Dati numerici e configurazioni | `data/`, `config/` e rapporti del [vault del sistema](../research-vault/sistema-autonomo-20261120/brief.md) |
| Provenienza delle fonti | [Pedigree e punti d'uso](90-riferimenti/fonti-progetto.md); bibliografia canonica `research-vault/fonti.json` |
| Lezioni tecnico-didattiche | [Master didattico](../.claude/context/studio-didattico-master.md) |
| PDF correnti | `docs/latex/pdf/`, cinque documenti e manifesto di impronte; gli intermedi restano in `build/` |
| Relazione complessiva locale | `docs/latex/relazione/main.pdf` e [procedura LaTeX](latex/README.md) |

Il catalogo è un elenco generato, la roadmap è una vista dell'agenda e le pagine di memoria servono alla ripresa tecnica: non sono altre versioni del progetto da scegliere. I PNG di controllo e i PCM sintetici non sono documenti da conservare dopo la verifica. Le fonti originali, i risultati e le decisioni rimangono disponibili.

## Che cosa stiamo realizzando

Il progetto comprende una macchina Ubuntu Studio per progettare e fare home recording, una coppia di monitor attivi a due vie costruita su misura, la catena di ingresso e amplificazione, un percorso di ascolto a PC spento e lo studio degli amplificatori già posseduti. La documentazione deve permettere sia di realizzare il sistema sia di capire perché ogni scelta è stata presa.

Lo stato complessivo è questo: la preparazione software ha superato i collaudi descritti nei registri; il fascicolo A24 riunisce assiemi verificati, distinta e prove. Restano la prova a secco, l’approvazione per il taglio, gli acquisti, il montaggio e la taratura acustica. Gli esemplari del progetto sono ancora da costruire e misurare.

## Stato dei sei fronti

| Fronte | Risultato disponibile | Limite attuale |
|---|---|---|
| Ubuntu Studio | Ambiente di lavoro ricostruito, programmi di progettazione e CAD collaudati, profilo CPU corretto, DSP e MIDI verificati anche dopo riavvio/accesso. | Prestazioni con la futura interfaccia e il carico reale di registrazione da qualificare. |
| Protezione del setup | Cinque Full locali. Full del 7 dicembre verificato su J. Recupero di 35 file e avvio del pannello e del DSP su una base Ubuntu separata. | Ripristino a livello di file. Un SSD vuoto richiede una base Ubuntu installabile. |
| Monitor a due vie | Confronto chiusa/reflex, direttività ideale e livelli; tre assiemi nominali con frontali, incassi e rinforzo, nativi/STEP/DXF e distinte. | Giochi di lavorazione, fissaggi, ingombri reali, giunzioni, appoggi e risposta acustica restano da approvare sul prototipo. |
| DSP sul PC | CamillaDSP 4.1.3 persistente e banco virtuale verificati; filtri, volume, mute, separazione delle vie e ripartenza controllata. | Il servizio è intenzionalmente in attesa silenziata senza profilo finale; il banco non è il crossover calibrato dei diffusori. |
| Ascolto autonomo e controllo comune | Pannello Mix/Ascolto, WebSocket reale, volume/mute, osservazione ALSA/clock, grafo PC PipeWire e sorveglianza sviluppati; prova audio su file a 44,1/48 kHz e browser desktop/mobile. | Il pannello aggiornato è attivo in laboratorio e abilitato al login. Identità, jack, clock e percorso fisico PC/Pi restano da qualificare. |
| Amplificatori posseduti | Schede Marshall MG15, Fender Frontman 65R ed EKO basso da 30 W, manuali e studio precedente acquisiti. | Nessuna caratterizzazione completa degli esemplari o diagnosi del guasto EKO eseguita. |

Le prove sulla macchina sono descritte in [collaudo dopo riavvio](10-ambiente/collaudo-dopo-riavvio-2026-11.md), [servizio DSP](10-ambiente/camilladsp-servizio-utente.md), [MIDI](10-ambiente/fluidsynth-diagnosi-e-collaudo.md) e [backup finale](10-ambiente/backup-finale-setup-2026-11.md). Non occorre ripetere installazioni, riavvio o backup per poter continuare il progetto teorico.

## Macchina e backup, verifica del 7 dicembre 2026

### Stato letto su Ubuntu Studio

Ubuntu 26.04.1 LTS con radice e /home sullo stesso SSD NVMe. Il 7 dicembre la radice aveva 48,1 GiB liberi prima del Full, /home 243,9 GiB dopo il Full. Per la prossima misura si usa il [controllo di manutenzione](10-ambiente/lavoro-remoto-e-tracciabilita.md#piano-di-manutenzione).

| Area | Esito verificato | Uso pratico |
|---|---|---|
| CPU e audio di base | Il servizio CPU è abilitato e ha terminato regolarmente con codice 0. PipeWire, WirePlumber e FluidSynth erano attivi. | Usare la postazione per studio, simulazione, MIDI e preparazione di sessioni. Il carico della DAW e la latenza di registrazione vanno misurati con l’interfaccia scelta. |
| CAD e software Windows | Launcher FreeCAD 1.1.4 eseguibile e pacchetti Wine 10.0, incluso i386, presenti. Apertura e salvataggio CAD già collaudati. | Aprire i modelli A24 e continuare a lavorare con il corredo già installato. Vincoli di licenza e import dei GLL sono nella documentazione dei programmi. |
| DSP e pannello | Unità attive e abilitate al login. Il pannello aggiornato risponde in laboratorio con Inactive, mute attivo e livello -60 dB. | Aprire il pannello per il banco virtuale. Jack, clock e autonomia del Pi richiedono la qualifica fisica. |

### Che cosa si può recuperare

Veeam Agent 6.3.2.1405 in variante veeam-nosnap salva i file di / e /home. Il deposito locale, le directory di sistema virtuali, /tmp, /snap e i mount di /mnt e /media sono esclusi. Lo stesso SSD contiene il sistema e il deposito locale. La [guida Veeam al backup di file](https://helpcenter.veeam.com/docs/agentforlinux/userguide/file_backup.html) descrive il recupero di file e directory inclusi. Per riportare in servizio un SSD vuoto occorrono un sistema installabile e una procedura di ricostruzione, oppure un’immagine di volume predisposta a parte. [Ripristino di volume Veeam](https://helpcenter.veeam.com/docs/agentforlinux/userguide/restore_volume.html)

| Copia o risorsa | Riscontro | Copertura |
|---|---|---|
| Deposito Veeam su Ubuntu | Cinque Full del 17 e 21 settembre, del 18 e 19 novembre e del 7 dicembre. Cinque punti senza segnalazioni di corruzione. Limite cinque. | Recupero locale di un file o di una configurazione precedente se il disco è leggibile. |
| Full esterno su J: | Coppia del 7 dicembre, archivio da 21.104.959.488 byte e descrittore da 44.165 byte. Entrambe le impronte coincidono con le sorgenti. Copia precedente del 19 novembre disponibile. | Import verificato da copia di J su sistema separato, con 35 file recuperati e riletti dopo l'avvio. |
| Sorgenti Git | Codice, configurazioni, CAD e kit di controllo rigenerato da una copia pulita. | Reinstallazione del pannello di laboratorio e rigenerazione A24. |

Il 4 dicembre è stata ripetuta la verifica SHA-256 dei due file su J. Il Full locale corrispondente è stato montato da Veeam e otto file di avvio, configurazione e software sono stati copiati e verificati in una cartella isolata. La prova copre 8.224.032 byte, inclusi CamillaDSP e i launcher CAD e DAW. Il tempo osservato per montare, recuperare, rileggere e smontare è 5,13 s, ai quali si aggiunge la lettura delle impronte dell'archivio. I quattro punti del deposito sono rimasti invariati. [Prova di recupero Ubuntu](10-ambiente/backup-finale-setup-2026-11.md#prova-di-recupero-in-una-cartella-separata)

Il 7 dicembre è stato aperto il nuovo Full a partire dalla coppia esterna verificata. Dopo il recupero del campione, la VM ha avviato un disco autonomo in UEFI senza rete o sorgente. Le 35 impronte coincidono. Pannello, DSP e PipeWire sono attivi e l'API risponde in attesa con mute e -60 dB. [Procedura di ricostruzione](10-ambiente/backup-finale-setup-2026-11.md#ricostruzione-da-copia-esterna).

Il fascicolo privato su Windows richiede una copia distinta. I sorgenti della tesi in `docs/latex/relazione/`, le copie locali dei paper, il database dello spoglio e gli estratti sotto `_notes/` sono fuori dal versionamento e dal Full di Ubuntu. I registri tracciati conservano metadati e impronte. Il 3 dicembre la prova MS-350 ha riletto 14 sorgenti della tesi da un archivio temporaneo e li ha compilati in una cartella vuota con pdfLaTeX e Biber. Le 18 pagine coincidono nel testo con la consegna. Per la conservazione nel tempo occorre una copia del perimetro privato su un supporto distinto. [Guida LaTeX](latex/README.md#relazione-complessiva) · [Biblioteca offline](90-riferimenti/biblioteca-e-vault-fonti.md#lavorare-anche-con-j-scollegato).

### Come procedere

- **Per usare la macchina oggi.** Lavora su CAD, preparazione delle sessioni e banco DSP con i programmi già disponibili. Il pannello abilitato al login si consulta su Ubuntu all’indirizzo http://127.0.0.1:12342.
- **Per recuperare un file.** Dopo la verifica della ricevuta, monta il punto seguendo la [procedura già provata](10-ambiente/veeam-agent-linux.md). Recupera in una cartella separata e confronta il file prima di sostituirlo. [Ripristino di file con Veeam](https://helpcenter.veeam.com/docs/agentforlinux/userguide/restore_file.html)
- **Per ripartire dopo un guasto dell’SSD.** Prepara Ubuntu Studio e Veeam su un disco di prova o in una VM. Rendi leggibile la copia esterna, ripristina i file in una destinazione separata e ricostruisci pacchetti e unità seguendo la [scheda di reinstallazione](10-ambiente/scheda-reinstallazione.md). Riapplica il [kit di controllo](../config/controllo-ascolto/README.md) e verifica accesso, apertura CAD, MIDI e API DSP in stato silenziato. Un ripristino completo avviato e il tempo necessario restano da misurare.
- **Per mantenere il setup recuperabile.** L'agenda al login di Studio elenca Full, copia esterna, recupero, banco audio e aggiornamenti. Rivedi la conservazione prima del prossimo Full. Per i dati privati usa il perimetro di copia della ricerca. [Piano di manutenzione](10-ambiente/lavoro-remoto-e-tracciabilita.md#piano-di-manutenzione).

Dal terminale di Studio il controllo da ricevuta si ripete col disco collegato. Indica il file accanto a VBK e VBM. Con SHA-256 si legge tutto l’archivio.

```bash
cd "$HOME/diy-2way-monitors-home"
read -r -p "Percorso di verifica-copia.json: " ricevuta
python3 -B tools/check-pending-actions.py --ricevuta-backup "$ricevuta" --sha256
```

## Report dettagliati: come ricostruire il lavoro

La documentazione tecnica esiste per ciascun fronte: comandi, risultato atteso e osservato, errori, correzioni e limiti. Non c'è un unico verbale che contenga ogni battitura del terminale. La ricostruzione usa il report tematico e i microstep cronologici; la [mappa delle prove](90-riferimenti/artefatti-e-prove.md) indica anche gli archivi originali. Un vecchio rapporto conserva ciò che si sapeva allora: gli aggiornamenti successivi non ne cancellano la storia.

| Fronte | Report da aprire |
|---|---|
| CPU, servizi e riavvio | [Ricognizione e diagnosi CPU](10-ambiente/verifica-prima-del-trasferimento.md), [collaudo dopo riavvio](10-ambiente/collaudo-dopo-riavvio-2026-11.md) |
| CAD e formati di scambio | [FreeCAD: installazione e collaudo](10-ambiente/freecad-collaudo-native.md), [studio dei cabinet](50-progettazione/59-studio-ingombri-cabinet.md) |
| DSP, servizio e segnale | [Setup persistente](10-ambiente/camilladsp-servizio-utente.md), [manuale e controllo quotidiano](60-dsp/61-camilladsp-manuale-tecnico.md) |
| MIDI e FluidSynth | [Diagnosi, correzione e prova funzionale](10-ambiente/fluidsynth-diagnosi-e-collaudo.md) |
| Backup e conservazione | [Backup di ottimizzazione](10-ambiente/backup-ottimizzazione-2026-11.md), [backup finale](10-ambiente/backup-finale-setup-2026-11.md) |
| Calcoli, componenti, costruzione | [Relazione tecnica 63](latex/sorgenti/63-sistema-autonomo-driver-e-collaudo.md), [crossover 62](latex/sorgenti/62-confronto-crossover-e-verifica-matematica.md), [realizzazione 70](70-realizzazione/70-realizzazione-e-verifica.md) |
| Registrazione e gain staging | [Report PA-021](latex/pdf/gain-staging.pdf), [fonti e pendenze](home-recording/README.md) |
| Tutti gli interventi e le motivazioni | [Cronologia dei microstep](OPERATIONS-LOG.md), [decisioni ADR](../.claude/memory/decisions.md), [lezioni didattiche](../.claude/context/studio-didattico-master.md) |

## Come vedere le simulazioni e il 3D

Il [completamento nominale](latex/sorgenti/64-reflex-direttivita-e-cabinet-nominale.md) collega i 108 scenari reflex, le mappe di direttività e il calcolo delle protezioni. La [nuova consegna CAD](../build/consegna-completamento-20261125/README.md) contiene frontali con tagli/incassi, rinforzo, FCStd modificabili, STEP, DXF e tavole. Il [PDF matematico e costruttivo](latex/pdf/reflex-direttivita-cabinet.pdf) raccoglie metodo, risultati e limiti.

- [Basso, protezione HP35 e trasformazione LT](figure/sistema-autonomo/fattibilita-basso.svg): sei combinazioni driver/cabinet, diciotto curve e intervalli dei 486 scenari. È un modello a piccoli segnali, non una misura dei diffusori.
- [Modulo e fase LR4](figure/crossover-20261120/lr4-modulo-fase.svg) e [effetti di ritardo e polarità](figure/crossover-20261120/cammino-e-somma.svg): si aprono nel browser; formule leggibili nel [PDF LaTeX](latex/pdf/crossover-pc-pi-analogico.pdf).
- [Confronto dei tre cabinet](../build/consegna-cabinet-20261119/confronto.html): pagina locale con viste, dimensioni e collegamenti ai file. Le immagini mostrano viste statiche.
- Per ruotare davvero il modello in FreeCAD aprire [A24](../build/consegna-cabinet-20261119/cad/A24/studio.FCStd), [B27](../build/consegna-cabinet-20261119/cad/B27/studio.FCStd) oppure [C24](../build/consegna-cabinet-20261119/cad/C24/studio.FCStd). I tre solidi sono esplorativi: non autorizzano il taglio del legno.

Le figure finali sono in docs/figure; build conserva dati di simulazione e pacchetti CAD rigenerabili. Non vengono create immagini permanenti per ogni pagina PDF. Il pannello di laboratorio è stato aggiornato e abilitato al login il 7 dicembre. La [procedura di avvio e consegna](../config/controllo-ascolto/README.md) conserva comandi e verifica.

## Come funzionerà la catena

Il diffusore attivo a due vie richiede due canali di potenza per cassa: uno per il woofer e uno per il tweeter. CamillaDSP riceve lo stereo e produce quattro segnali filtrati. La proposta usa un'interfaccia multicanale e due amplificatori stereo.

```text
Registrazione e lavoro sul PC
Ubuntu / DAW → CamillaDSP PC → interfaccia → quattro canali di potenza
                                             → due woofer e due tweeter

Ascolto con PC spento
CD / sorgente esterna → interfaccia ↔ Raspberry Pi con CamillaDSP
                                     → stessa interfaccia e stessi finali
```

L'ascolto autonomo è obbligatorio. Nella base economica sviluppata, la stessa interfaccia USB appartiene alternativamente al PC o al Pi; i due host non la controllano insieme. Il percorso di registrazione mantiene anche le cuffie su uno stereo a banda intera distinto dalle quattro vie. Gli ingressi digitali del CD richiedono gestione del clock e della frequenza di campionamento.

La proposta è una coppia con profili mix e ascolto. Cambiare profilo può cambiare equalizzazione e livello, ma non elimina limiti di estensione, rumore, escursione o direttività. Un'eventuale seconda coppia consumer rimane una possibilità da motivare, non un acquisto già previsto. Il trasporto può essere bit perfect fino all'ingresso del processore; filtri e volume modificano intenzionalmente i campioni. Il dettaglio è nel [progetto tecnico corrente](latex/sorgenti/63-sistema-autonomo-driver-e-collaudo.md).

## Componenti, mobile e schermo: che cosa è una proposta

La [catena consolidata](70-realizzazione/67-catena-di-riferimento-e-dipendenze-esecutive.md) mantiene UMC1820 per gli otto ingressi condivisi, quattro uscite per le vie, due Fosi V3 stereo e Pi4 completo per l’autonomia. Il proprietario conferma i V3 per priorità al costo, ADR-058. Lo schema numerato delle quattro vie specifica il cavo diretto con ring isolato come prima variante da qualificare. Se serve isolamento, il ramo con due ART DTI aggiunge 154 € per i trasformatori ai prezzi osservati. Livelli, rumore e risposta della linea restano da misurare quando riprenderà il collaudo.

Il cabinet di riferimento A24 è largo 220 mm, profondo 190 mm e alto 430 mm, in MDF da 18 mm, chiuso. I driver candidati sono SB16PFCR25-8 e SB26STCN-C000-4. L'alternativa B27 è larga 190 mm, profonda 180 mm e alta 430 mm e usa il woofer SB15NRX2C30-8. C24 è il confronto di maggiore volume. I tre assiemi nominali dettagliati includono tagli, incassi e rinforzo; il kit conserva sette solidi modificabili per cassa e distinte per coppia. Fissaggi, lavorazione e tolleranze definitive dipendono dai riscontri sospesi.

Sul ripiano Stagecaptain ST-120 da 118 × 30 cm gli A24 sono a specchio, ruotati di 30° verso il centro. Il punto più esterno di ogni cassa è a 10 mm dal proprio lato. Lo schermo si centra a 590 mm da uno dei bordi, con larghezza nominale fino a circa 569 mm cornice inclusa. La base dello schermo resta da verificare sul modello scelto. Il ripiano tocca la parete e il proprietario ha confermato circa 11 cm liberi per ciascun lato. La [discesa laterale](70-realizzazione/69a-discesa-cavi-st120.md) richiede circa 108 mm per sganciare la spina nel modello. Sono disponibili la tavola PDF/DXF e gli assiemi L/R in FreeCAD e STEP. Tenuta, fissaggi e manovra con i connettori reali si verificano a secco.

L'obiettivo storico del diffusore montato è 60 Hz-20 kHz entro ±2 dB, con verifica in asse e a ±10° nei due piani. Il confronto alla scrivania usa misure per canale e un bersaglio in ambiente dichiarato. I risultati restano da misurare sul prototipo. [Criterio di collaudo](70-realizzazione/70-realizzazione-e-verifica.md) · [Toole 2015, p. 518 e §6.1](https://doi.org/10.17743/jaes.2015.0064).

Nel modello chiuso ideale SB16/A24 il volume netto assunto è 9,664 L, la frequenza a -3 dB circa 68 Hz e il livello a 60 Hz circa -4,4 dB. Con il passa-alto protettivo a 35 Hz il risultato è -5,391 dB. La trasformazione nominale recupera +3,391 dB a 60 Hz per arrivare a -2 dB, con circa 2,18 volte la potenza a quella frequenza. Dodici casi sono stati collaudati nel motore e 486 scenari descrivono la sensibilità ai parametri. [Modello, ipotesi e prova su file](latex/sorgenti/63-sistema-autonomo-driver-e-collaudo.md).

## Caratterizzazione su file aperti

Il [capitolo65](50-progettazione/65-caratterizzazione-aperta-e-dati-di-misura.md) aggiunge importazione FRD/OSM, conservazione degli input e controllo di livello, banda, griglia, coerenza e direzioni richieste. Ventisei prove e un esempio sintetico distinguono pacchetto integro da bersaglio rispettato: una curva volutamente fuori limite viene rilevata. Non sono misure del diffusore. La ricerca corregge le vecchie affermazioni su ARTA/GLL e gratuità di SpeakerLab; l’eventuale authoring GLL rimane distinto dall’analisi dei dati.

La [somma dei driver dopo il crossover](50-progettazione/66-somma-acustica-e-crossover-su-file.md) collega le curve importate a filtri, guadagno, polarità e ritardo espliciti. Ventidue prove e tre casi analitici verificano somma coerente, cancellazione e ritardo; input inaffidabili bloccano il dataset risultante. Il calcolo non modifica il servizio audio e non qualifica il diffusore.

Il [collaudo acustico A24](70-realizzazione/70-realizzazione-e-verifica.md#rapporto-acustico-e-archivio-di-un-profilo) confronta cinque direzioni per diffusore e le misure di ciascun canale al centro e nelle posizioni vicine. Verifica la ripetibilità nello stesso punto e misura la variazione fra posizioni. Il rapporto conserva lo scostamento dal bersaglio, l'esito e le evidenze con SHA-256. La prova sintetica ripete il calcolo dal solo ZIP dopo aver spostato gli originali.

## Quali prove ingegneristiche esistono

Il confronto LR4 è riproducibile su 8194 frequenze e distingue filtro analogico/digitale, somma complessa, polarità e ritardo. Le formule e i risultati sono nel capitolo 62 e nel PDF LaTeX. I risultati verificano il modello ideale; non sostituiscono la misura dei driver montati sul frontale.

Sono inoltre disponibili dodici configurazioni dimostrative a 44,1 e 48 kHz, con percorsi PC e due selezioni d'ingresso autonomo simulate su file. Sono state elaborate dal motore CamillaDSP reale, con controllo della sorgente sbagliata e guardie che rifiutano periferiche hardware nel laboratorio su file. Il taglio elettrico dimostrativo a 2600 Hz non è un crossover acustico definitivo.

Il [confronto col motore](50-progettazione/66-somma-acustica-e-crossover-su-file.md#confronto-con-camilladsp-su-file) parte dagli stessi coefficienti SOS della somma su file. A 48 kHz CamillaDSP ha riprodotto allineamento, inversione e ritardo di sei campioni sui due lati. L'errore complesso normalizzato massimo della somma è 5,31 × 10⁻⁸. Per il [mixing offline](home-recording/README.md#verifica-incrociata-con-ubuntu-studio) sono stati confrontati i cinque bounce SoundCraft a 48 kHz su Windows e Ubuntu. Lo scarto RMS massimo fra i WAV è 2,04 × 10⁻⁶ del fondo scala.

I modelli CAD sono stati ricomputati e riaperti; STEP e DXF controllati, compresi casi volutamente alterati. Il kit conserva anche immagini e rapporti. La verifica geometrica non certifica la portata del tavolo, la stabilità degli appoggi o la risposta sonora. Gli script, le configurazioni e i dati permettono di ripetere questi studi dalla postazione.

## Lista della spesa: stato del preventivo

La revisione commerciale del 26 novembre somma 587,25€ per interfaccia, quattro driver, due V3 completi e microfono. Con Pi completo, legno, collegamenti/protezioni/supporti, cavo e asta stimati, il budget è 867,25-1087,25€ senza switch; quello opzionale aggiunge 20-40€. Sono prezzi visualizzati e stime, con IVA di destinazione e spedizione ancora da confermare, non un preventivo italiano o un tetto approvato. Il confronto A800 aggiunge 160€ ed è l’alternativa non scelta.

Sono esclusi schermo, tavolo già comprato, spedizioni, finitura, utensili e differenze IVA di destinazione. Il capitolo 68 stima il costo della variante con isolamento. Il tweeter è in backorder e l’EMM-6 in preordine nella pagina consultata; quantità e date non sono garantite. Nessuna sostituzione automatica dei driver e nessun ordine adesso.

## Apparecchi già posseduti

| Apparecchio | Che cosa abbiamo | Che cosa rimane sospeso |
|---|---|---|
| Marshall MG15 | Manuale MG10/MG15 di dieci pagine, OCR e riscontro visivo di copertina e specifiche; [scheda Marshall](80-strumenti-posseduti/marshall-mg15.md). | Identificazione della revisione fisica, schema corrispondente e misure. |
| Fender Frontman 65R | Manuale ufficiale e studio precedente acquisito e corretto; [scheda Fender](80-strumenti-posseduti/fender-frontman-65r.md). | Riscontro del circuito dell'esemplare e caratterizzazione reale. |
| EKO basso da 30 W | Manuale XL/XB di undici pagine, OCR e immagini 1/10/11 lette; corrispondenza documentale XB30, speaker 10 pollici 8 ohm; [scheda EKO](80-strumenti-posseduti/eko-basso.md). | Diagnosi del suono distorto, trasduttore montato e quote del cabinet; nessun ricambio scelto. |

Le scansioni e gli appunti originali acquisiti restano privati. Reverse engineering significa ancora passare dall'identificazione e dai blocchi funzionali a uno schema verificabile e poi alle misure: non è già disponibile un modello completo dei tre amplificatori.

## Documenti da aprire, in ordine utile

Tutti i percorsi seguenti partono dalla radice locale `E:\diy-2way-monitors-home`. I collegamenti del sorgente Markdown aprono i file nel repository; il catalogo conserva l'elenco completo con percorsi assoluti. Per riprendere non occorre leggere l'intera cronologia.

I capitoli numerati e gli indici tecnici sono sotto `docs/`. Le tre relazioni sono nella cartella `docs/latex/pdf/`, file `crossover-pc-pi-analogico.pdf`, `sistema-autonomo-driver-e-collaudo.pdf` e `reflex-direttivita-cabinet.pdf`; il master didattico è `.claude/context/studio-didattico-master.md`. Il PDF di questo recap è una copia di lettura: per la navigazione cliccabile usare questo Markdown e il catalogo.

| Serve per | Documento da aprire |
|---|---|
| Leggere i modelli e il sistema autonomo | [63-sistema-autonomo-driver-e-collaudo.md](latex/sorgenti/63-sistema-autonomo-driver-e-collaudo.md) |
| Usare e capire CamillaDSP nel nostro setup | [61-camilladsp-manuale-tecnico.md](60-dsp/61-camilladsp-manuale-tecnico.md) |
| Leggere la matematica del crossover | [PDF LaTeX crossover](latex/pdf/crossover-pc-pi-analogico.pdf), sei pagine |
| Leggere componenti, autonomia e protocollo | [PDF LaTeX sistema autonomo](latex/pdf/sistema-autonomo-driver-e-collaudo.pdf), aggiornato con fattibilità del basso |
| Compilare le due relazioni | [Sorgenti e procedura LaTeX](latex/README.md) |
| Confrontare i tre cabinet e gli ingombri | [59-studio-ingombri-cabinet.md](50-progettazione/59-studio-ingombri-cabinet.md) |
| Vedere CAD, viste e file esportati | [Kit CAD: confronto.html](../build/consegna-cabinet-20261119/confronto.html) |
| Trovare tutti i documenti | [catalogo completo dei percorsi](90-riferimenti/catalogo-documentazione.md) |
| Trovare PDF, CAD, manuali e prove private | [Mappa degli artefatti](90-riferimenti/artefatti-e-prove.md) |
| Imparare rileggendo le scelte | [Master didattico e approfondimenti](../.claude/context/studio-didattico-master.md) |
| Sapere perché è stata presa una decisione | [Registro ADR](../.claude/memory/decisions.md) |
| Ricostruire ogni intervento e correzione | [OPERATIONS-LOG.md](OPERATIONS-LOG.md) e [tracciabilità per fase](90-riferimenti/tracciabilita-microstep.md) |
| Capire fonti, pedigree e usi | [Mappa delle fonti](90-riferimenti/fonti-progetto.md) e [metodo delle lezioni](90-riferimenti/metodo-fonti-lezioni-riordino.md) |
| Vedere attività differite e sospensioni | [PENDING-ACTIONS.md](PENDING-ACTIONS.md) e dati in `tools/roadmap-items.yml` |

Il capitolo 55 conserva la prima proposta. Per distinta e budget correnti si apre il capitolo 67. Il capitolo 68 contiene lo schema dei collegamenti e il capitolo 63 conserva i modelli e il progetto di autonomia. La cronologia registra anche le ipotesi poi corrette.

## Dove sono file, dati e copie

La documentazione e il codice canonici sono nel repository Windows. Ubuntu contiene il setup collaudato e il kit CAD trasferito e riletto il 19 novembre. Da MS-339 registrazione e mixing vivono in [docs/home-recording](home-recording/README.md), con catena di ingresso e ambiente condivisi con ascolto e misura. Il [banco WAV](home-recording/README.md#prova-dei-cinque-ingressi-su-wav) verifica cinque ingressi a 44,1 e 48 kHz. La [sessione Ardour A24](home-recording/README.md#sessione-ardour-a24) si genera e riapre a 48 kHz. Sul master PCM24 prodotto su Studio, la verifica per campione di routing, panorama e livelli misura un residuo massimo di 6,56 × 10⁻⁸ del fondo scala, entro il limite di 2,38 × 10⁻⁷. Il comando di banco può verificare il master prima di scriverlo e registra le impronte di sessione, cinque WAV sorgente e master. PA-012 e PA-021 coprono la qualifica della catena reale. [Procedura e prova del master Ardour](home-recording/README.md#dal-banco-a-cinque-wav-al-master-stereo).

`docs/`, `data/`, `config/` e `tools/` conservano documenti, parametri, configurazioni e generatori. `research-vault/` conserva bibliografia, schede, protocollo e risultati di ricerca; `.claude/context/` e `.claude/memory/` conservano stato, decisioni e didattica. `build/` contiene gli output locali, mentre `_notes/` contiene scansioni, acquisizioni e prove private. Gli ignorati non arrivano con un semplice clone Git: vanno conservati con i loro archivi o rigenerati con gli strumenti indicati.

I risultati correnti sono in `build/studio-crossover-20261120-v2/`, `build/sistema-autonomo-20261120-v5/` e `build/collaudo-profili-autonomi-20261120-finale-v5/`. I rapporti leggibili sono copiati nei due topic del vault. I tentativi precedenti, anche falliti, sono nel ZIP `_notes/archivio-prove/20261120/prove-superate.zip`, con 340 file e manifesto dei percorsi originali. La rimozione dei soli espansi ha ridotto di circa 190 MiB lordi le copie, conservando la prova delle correzioni.

La [mappa delle fonti](90-riferimenti/fonti-progetto.md) calcola il totale e lo stato delle letture dagli usi registrati. L’[indice del vault](../research-vault/00-START.md) indica dove si conservano bibliografia, lotti e testi estratti. Linkwitz Lab e OpenCV sono prioritari per indicazione del proprietario. La guida Dayton EMM-6 è stata verificata per calibrazione e alimentazione. Il file individuale si acquisirà al collaudo.

Il [report gain staging](latex/pdf/gain-staging.pdf) documenta formule, dati nominali, esempi e protocollo per la catena multitraccia. Restano le misure della catena reale. Le lezioni da trasferire si consultano nel [registro del template](../.claude/memory/lezioni-template.md). PA-042 conserva la valutazione manuale degli identificatori nelle revisioni Git precedenti.

## Sviluppo e attività residue

Il basso protetto e la trasformazione nominale sono calcolati e verificati nel motore su file. Il controllo comune comprende API reale, osservazione ALSA, percorso PC PipeWire, pannello e sorveglianza: il [manuale](60-dsp/61-camilladsp-manuale-tecnico.md) collega codice, prove e misure. Il pannello è installato, attivo e abilitato al login. Diffusori, jack, clock e livelli acustici richiedono misura sulla catena fisica. Il modulo WebSocket già presente su Ubuntu viene riusato senza aggiungere dipendenze al Python Windows.

Il [fascicolo nominale A24](70-realizzazione/70b-fascicolo-a24.md) riunisce gli assiemi con il foro sul fianco esterno, la distinta dei pannelli, le quattro vie e i report. La scheda si compila con i componenti effettivi, dalla prova a secco al collaudo acustico.

Il [registro delle attività](PENDING-ACTIONS.md#pendenze-correnti-dopo-lo-sviluppo-autonomo) collega i risultati di controllo DSP, reflex, livelli, cabinet e collaudo su file alle verifiche del prototipo. La roadmap generata legge gli stessi fronti dai dati di pianificazione.

I PDF finali sono in `docs/latex/pdf/`, con provenienza e impronte in `docs/latex/pdf/manifest.json`. Le anteprime PNG sono soltanto controlli visivi temporanei: si elimina ogni immagine dopo l'ispezione. `build/` conserva intermedi di compilazione e risultati simulativi rigenerabili, non una seconda consegna dei PDF. Le viste del CAD sono figure di progetto e conservano una funzione distinta dalle anteprime delle pagine.
