# Home recording e mixing

La stessa postazione Ubuntu Studio serve registrazione multitraccia, formazione al mixing, ascolto sui monitor A24 e misura acustica. Ardour è il percorso di lavoro per la registrazione. Il DSP PC/Pi gestisce i quattro canali di uscita dei monitor. Ambiente, backup e manutenzione della macchina si seguono dalla [documentazione Ubuntu](../10-ambiente/README.md) e dallo [stato del progetto](../STATO-PROGETTO.md).

## Catena di registrazione

Il requisito dichiarato era di otto ingressi simultanei. Il minimo di cinque comprende batteria elettronica stereo, chitarra, basso e voce. Chitarra e basso richiedono ingressi ad alta impedenza o un adattamento documentato. Voce e misura richiedono una via microfonica con phantom. Per la misura con riferimento ad anello serve anche un ingresso di linea libero. Il routing di registrazione e i quattro canali di ascolto vanno verificati insieme quando sarà disponibile la catena reale.

Lo studio del 30 settembre confronta interfacce multicanale, mixer analogici, mixer digitali e moduli di batteria USB. La raccomandazione di allora era la Scarlett 18i20 di quarta generazione. La base di progetto successiva usa UMC1820 per la catena condivisa, secondo la distinta corrente. La scelta d'acquisto e il comportamento dei suoi ingressi strumento sul banco si chiudono con PA-012. [Confronto storico e fonti](20-catena-di-ingresso.md) · [Distinta corrente](../70-realizzazione/67-catena-di-riferimento-e-dipendenze-esecutive.md).

## Gain staging

Il [report PA-021 in PDF](../latex/pdf/gain-staging.pdf) calcola il carico d’ingresso, la corrispondenza dBu/dBFS, il margine, il rumore e il picco sul bus. Le tabelle distinguono le specifiche nominali dagli input illustrativi. Il protocollo finale descrive come sostituire le ipotesi con dati delle sorgenti e tarature per ciascun ingresso.

- Il guadagno del primo stadio riprende le [schede EEASE](../../knowledge/wiki/sources/eease-1.md) già elaborate nella wiki e i passaggi sul preamplificatore d’ingresso della [RaneNote 135](https://www.ranecommercial.com/legacy/note135.html).
- Le specifiche nominali dell’interfaccia sono nella guida del costruttore, p. 40 a stampa. [UMC1820 Quick Start Guide v8](https://cdn-media.empowertribe.com/2b9a46d7e1104b78b8881f726c18a4d0/QSG_BE_0805-AAN_UMC1820_WW.pdf).
- Le convenzioni di picco e RMS sono documentate nelle sezioni da 4.2 a 4.8 dello standard. [SMPTE ST 2095-1:2023](https://pub.smpte.org/pub/st2095-1/st2095-1-2023.pdf).

## Lavoro aperto

| Voce | Criterio di completamento |
|---|---|
| [PA-021 · Qualifica del gain staging](../PENDING-ACTIONS.md#pa-021---studio-della-catena-di-ingresso-e-report-sul-gain-staging-in-latex) | Applicare il metodo del report alle sorgenti scelte e registrare taratura, margine e rumore con la catena reale, dopo PA-012. |
| [PA-033 · Fonti di produzione musicale](../PENDING-ACTIONS.md#pa-033---le-fonti-di-produzione-musicale-per-il-progetto) | Censire e acquisire i documenti ammessi dal protocollo del vault. Conservare sezione o pagine lette, copertura e uso. |
| [PA-034 · SoundCraft per la formazione](../PENDING-ACTIONS.md#pa-034---soundcraft-sulla-macchina-ubuntu-studio-valutare-poi-decidere-se-serve-un-fork) | Decidere se il rilascio ufficiale basta per esercizi di mixing e bounce comandati oppure se serve un fork. |
| [PA-043 · Analizzatore con Raspberry Pi Pico](../PENDING-ACTIONS.md#pa-043---analizzatore-di-spettro-con-raspberry-pi-pico) | Decidere se aprire il filone didattico o da banco. Se si apre, verificare prima la licenza e il formato del software. |

[Proposta per il sistema condiviso del 17 novembre](55-proposta-sistema-home-recording.md) · [Fonti della catena di ingresso](20-catena-di-ingresso.md#fonti).
