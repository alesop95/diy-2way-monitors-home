# Documentazione tecnica

Apri il [report di progetto](STATO-PROGETTO.md) per lo stato attuale, i risultati progettuali e il punto sul backup di Ubuntu. Il [PDF del riepilogo](latex/pdf/recap-progetto.pdf) è la copia da leggere o stampare.

## Da dove partire

| Per fare cosa | Documenti |
|---|---|
| Usare Ubuntu e recuperare i file | [Ambiente Ubuntu Studio](10-ambiente/README.md), [stato e ripristino](STATO-PROGETTO.md#macchina-e-backup-verifica-del-30-novembre-2026) |
| Studiare la stanza | [Misura e requisiti](30-stanza/20-misura-stanza.md), [rilievo geometrico](30-stanza/35-rilievo-geometrico.md), [modellazione](30-stanza/30-modellazione-e-simulazione.md), [analisi con Octave](30-stanza/40-analisi-octave.md) |
| Progettare i monitor | [Progetto del monitor](50-progettazione/50-progettazione-monitor.md), [topologie di crossover](50-progettazione/52-crossover-passivo-o-attivo.md), [ingombri](50-progettazione/59-studio-ingombri-cabinet.md), [dati di misura](50-progettazione/65-caratterizzazione-aperta-e-dati-di-misura.md) |
| Capire e ripetere il percorso audio | [Manuale DSP](60-dsp/61-camilladsp-manuale-tecnico.md), [architettura PC/Pi](latex/sorgenti/63-sistema-autonomo-driver-e-collaudo.md), [kit e verifica dopo il ripristino](../config/controllo-ascolto/README.md), [servizi del Pi](../config/pi/README.md), [progetto del cablaggio](70-realizzazione/68-cablaggio-quattro-vie.md) |
| Preparare la costruzione degli A24 | [Fascicolo](70-realizzazione/70b-fascicolo-a24.md), [distinta della catena](70-realizzazione/67-catena-di-riferimento-e-dipendenze-esecutive.md), [montaggio e verifica](70-realizzazione/70-realizzazione-e-verifica.md), [scheda di collaudo](70-realizzazione/70a-scheda-collaudo-a24.md) |
| Ripetere un calcolo e capire che cosa dimostra | [Risultati, metodi ed evidenze](90-riferimenti/artefatti-e-prove.md#risultati-numerici-e-pipeline) |
| Consultare le relazioni o rigenerare il PDF | [Sorgenti e compilazione LaTeX](latex/README.md#capitoli-tecnici-del-progetto), [PDF correnti](latex/pdf/manifest.json) |
| Ritrovare un paper o una lettura | [Vault di ricerca](../research-vault/00-START.md), [mappa delle fonti effettivamente usate](90-riferimenti/fonti-progetto.md) |
| Registrare e produrre sulla stessa postazione | [Sistema condiviso e accesso al sottoprogetto](home-recording/55-proposta-sistema-home-recording.md#accesso-al-sottoprogetto) |
| Seguire lo storico | [Timeline](TIMELINE.html), [registro operativo](OPERATIONS-LOG.md), [piani datati](piani/) |
| Vedere le decisioni ancora aperte | [Registro delle pendenze](PENDING-ACTIONS.md), [roadmap operativa](../tools/roadmap-items.yml) |

## Percorso di progetto

Il [workflow](00-workflow.md) dà l’ordine delle fasi. Per la stanza si parte dal [rilievo](30-stanza/35-rilievo-geometrico.md), poi si passa a [modellazione](30-stanza/30-modellazione-e-simulazione.md) e [analisi](30-stanza/40-analisi-octave.md). Per i monitor si parte dalla [progettazione](50-progettazione/50-progettazione-monitor.md) e dalla [scelta del crossover](50-progettazione/52-crossover-passivo-o-attivo.md). Il [confronto matematico](latex/sorgenti/62-confronto-crossover-e-verifica-matematica.md), lo [studio del cabinet](latex/sorgenti/64-reflex-direttivita-e-cabinet-nominale.md) e la [somma delle vie su file](50-progettazione/66-somma-acustica-e-crossover-su-file.md) raccolgono le prove riproducibili.

Il [collaudo offline](60-dsp/56-collaudo-dsp-offline.md) e la [specifica del DSP persistente](60-dsp/57-dsp-persistente.md) documentano l’allestimento. La procedura da usare su Ubuntu è nel [runbook del servizio DSP](10-ambiente/camilladsp-servizio-utente.md). Gli [amplificatori posseduti](80-strumenti-posseduti/README.md) hanno una scheda per apparecchio.

## Tesi e progetti collegati

La tesi parte dalla postazione. La domanda è come progettare e verificare una coppia di monitor attivi a due vie per l’ascolto ravvicinato sulla scrivania ST-120, derivando cabinet, crossover e posizionamento da dati della stanza e verificandoli sulla catena reale. Oggi sono disponibili calcoli ripetibili, un progetto nominale A24, verifiche CAD e collaudi DSP su segnali noti. La validazione al punto di ascolto richiede ancora il prototipo e le misure della stanza. La relazione complessiva vive in `docs/latex/relazione/` e la bibliografia si consulta dal vault. [Compilazione della tesi](latex/README.md#relazione-complessiva) · [Domanda e perimetro di ricerca](../research-vault/scope.md).

L’home recording condivide macchina e flusso di ascolto con i monitor. Il sottoprogetto cura registrazione multitraccia, Ardour, catena di ingresso e produzione. Le sue procedure e fonti si consultano dal vault o dal repository adiacente. [Sistema condiviso e accesso al sottoprogetto](home-recording/55-proposta-sistema-home-recording.md#accesso-al-sottoprogetto).

## Consultazione e manutenzione

- [Riferimenti, inventari e fonti](90-riferimenti/README.md), con [catalogo dei percorsi](90-riferimenti/catalogo-documentazione.md) e [indice di artefatti e prove](90-riferimenti/artefatti-e-prove.md).
- Apri `_vault/` in Obsidian per sfogliare documenti, memoria, schede di contesto, ricerca e wiki dalla stessa vista. [Come ricreare la vista](../research-vault/00-START.md#vista-obsidian-del-progetto).
- [Manifesto di trasferimento](TRANSFER-MANIFEST.md) per i materiali già identificati come pesanti.
- Timeline generata dal registro e dalla memoria con `python tools/aggiorna-timeline.py`. La chiusura controlla che l’HTML corrente coincida con la rigenerazione.

Il documento storico `full_electroacoustics.docx` è conservato nel livello privato come sorgente di consultazione. I documenti operativi sono le pagine versionate indicate qui.
