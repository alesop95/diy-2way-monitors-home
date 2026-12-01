---
generated-from-commit: 17a70affed584c1b7443d0f250e5cbd552b980f8
generated-from-branch: main
generated-date: 2026-09-04
covers-paths:
  - docs/**
last-verified-commit: 0d95d2efec703c8605e398eca9de6403b941f441
---

# Roadmap

## Direzione corrente

Realizzare una postazione per registrazione multitraccia, formazione al mixing, misura e ascolto autonomo a PC spento con due monitor attivi A24. Il target storico al punto di ascolto è 60 Hz-20 kHz entro ±2 dB, da dimostrare sugli esemplari. L’[indice home recording](../../docs/home-recording/README.md) porta agli ingressi e alla produzione. Lo [stato tecnico](../../docs/STATO-PROGETTO.md) collega modelli numerici, macchina e backup.

Il prossimo sviluppo documentale di registrazione è PA-021. Il metodo per calcolare il gain staging parte dai dati di targa. La scelta e le misure degli apparecchi seguono PA-012. Per le letture di produzione vale PA-033. SoundCraft per la formazione e il Pico da banco hanno criteri e decisioni propri, PA-034 e PA-043.

## Stato del percorso

Controllo API/ALSA/PipeWire e pannello sviluppati e collaudati su file; installazione verificata in MS-317, enable al login manuale. Modelli HP35/LT, reflex/direttività e cabinet con frontali/rinforzo consegnati in MS-319. Ricostruzione da sorgenti e risorse esplicite verificata in MS-320, commit19e56b3. Nessuna qualifica fisica dedotta e nessuna ripetizione del setup richiesta.

MS-321 sviluppa il confronto dei dati su file: FRD/OSM, riferimento comune, copertura/griglia/coerenza/direzioni e integrità. Ventisei prove, esempio sintetico con quattro curve entro i limiti e una fuori. La ricerca distingue export della misura, authoring GLL e autorizzazione Focus. Nessuna installazione o acquisizione nuova; PA-014 resta aperta per la scelta e qualifica della catena reale e l’eventuale authoring.

MS-322 aggiunge somma complessa dei driver con filtri e riferimenti espliciti,22 prove e tre casi LR4. Qualità insufficiente degli input blocca il dataset; i due casi negativi conservano outside_bounds anche con integrità verde. Il risultato rimane simulato, non una qualifica del prototipo.

MS-323 consolida la catena in docs/67 e data/catena-riferimento.json. V3 confermati per costo, ADR-058; distinta e budget tracciabili. MS-324 documenta C-01 e lo schema numerato delle quattro vie nel capitolo68. La qualifica resta differita. MS-326 dispone il retro A24 con piastra e passaggio a quattro poli. La riserva posteriore proiettata supera i 300 mm del ripiano. MS-327 confronta quattro layout di discesa in docs/69a. Soglie di servizio nominali 80, 54 e 33 mm per gli scenari ammessi. Restano distanze effettive, scelta di variante e fabbricabilità del vano.

MS-328 consolida il percorso dal preventivo alla taratura nei capitoli 70 e 70a. Il ripiano a filo parete e il corridoio laterale confermato orientano la costruzione verso le prese sui fianchi esterni. Il capitolo 69a consegna tavola, DXF e assiemi L/R con le piastre, verificati in FreeCAD e STEP. Restano i riscontri a secco e le prove elettriche e acustiche sui componenti reali.

MS-331 raccoglie la revisione corrente nel fascicolo A24 del capitolo 70b. Il collaudo della consegna è riproducibile dai file versionati e la guida Dayton è verificata. Per CAD e acustica restano i passi sugli esemplari.

MS-332 verifica via SSH servizi e quattro Full. Il Full esterno del 19 novembre corrisponde alla ricevuta per SHA-256. Per includere il pannello installato il 23 novembre serve un nuovo punto da pianificare, oppure la reinstallazione dal kit versionato al ripristino.

MS-333 aggiorna la timeline attraverso il registro operativo e riordina l’accesso ai documenti e alle relazioni. La chiusura della verifica Ubuntu e della riorganizzazione usa come base il commit di allineamento b860d48.

## Priorità e dipendenze

PENDING-ACTIONS è il solo registro corrente e roadmap-items.yml fornisce i dati della vista generata. I blocchi software sviluppati non vanno riaperti come lavoro mancante a ogni ripresa. Restano scelte esecutive e di spesa, fonti e attività nei progetti competenti. Le voci interamente fisiche sono sospese per ADR-055; nessuna scadenza o richiesta automatica di misure.

Costruzione e collaudo dipendono dai componenti definitivi e dalla riapertura volontaria delle verifiche. La pipeline distingue coerenza del calcolo e rispetto del bersaglio sui campioni, e mantiene hardware_qualified falso. Commit, propagazione al template e valutazione della storia Git restano gesti manuali.
