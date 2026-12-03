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

## Prime letture del lotto PA-033

Il primo lotto comprende cinque documenti di studio e un campione di formato. Le pagine indicate sono quelle del file PDF. I riferimenti bibliografici completi si riscontrano sul frontespizio prima di citarli in LaTeX.

| Fonte | Copertura consultata | Uso |
|---|---|---|
| Roey Izhaki, *Mixing Audio*, 3ª edizione | PDF pp. 157-159, sezione sul guadagno | Controllare i livelli a monte dei processori e distinguere il trim d’ingresso dal fader. <!-- fonte-j: 87279fed227e8903a10980489277b8ce5919bd5bb55f665a9ec0e4bf25e88587 parziale --> |
| Mike Senior, *Mixing Secrets for the Small Studio*, 2011 | PDF pp. 140-142, costruzione del bilanciamento iniziale | Partire da livelli e panorama. Annotare quando la dinamica rende instabile il bilanciamento. <!-- fonte-j: e6208a0be370fa7b936d44e8af7507c4b52a6fc37ad1cfda8cc0a97d195da977 parziale --> |
| William Moylan, *Understanding and Crafting the Mix* | PDF pp. 168, 187 e 191, dinamica e ascolto critico | Distinguere le valutazioni sull’insieme dalle prove d’ascolto con le tracce isolate. <!-- fonte-j: 5925d3fef9ea9116fa04af274820ca99e5111645e013e010a26b332dd7ef4758 parziale --> |
| Soundcraft, *The Soundcraft Guide to Mixing* | PDF pp. 10-12, microfono, gain ed EQ | Confrontare ingresso e meter pre-fader. Le indicazioni specifiche del mixer analogico valgono per la sua scala. <!-- fonte-j: a326a87b4db8db0f393590835099ec551467a715fd979c1e06ee3cba1f8de55b parziale --> |
| Appunti Music Production Technologies, 27 settembre 2019 | Apertura «DAW and Recording Chain» | Disegnare il percorso ingresso, traccia, processori, bus e ascolto prima di intervenire sul mix. <!-- fonte-j: 4ee4fdd630abe6857564ac2af03340e042c41baa49bc7b44d654f20eec86008d parziale --> |
| Campione XPS del tutorial | Firma XML riconosciuta come preset audio | Censire tra gli esempi pratici. Il campione non fornisce pagine da schedare. |

Per il primo esercizio in Ardour si prepara una sessione con le cinque tracce previste. Si controllano i picchi all’ingresso, poi si costruisce un bilanciamento iniziale senza processori. Si salva una seconda versione con gli interventi motivati. Al confronto si pareggia il livello di ascolto e si annotano i passaggi in cui cambia il giudizio su voce, basso o panorama. La sessione reale resta da preparare con materiale audio autorizzato.

## Bounce didattico ripetibile

Il rilascio ufficiale SoundCraft 0.21.0 basta per il primo esercizio offline. Il README descrive l'avvio headless e i comandi sul mixer. Ardour resta la DAW prevista per registrare. [SoundCraft 0.21.0, For agents and scripts](https://github.com/storytold/soundcraft/blob/v0.21.0/README.md#for-agents-and-scripts).

La prova del 3 dicembre usa la demo sintetica del binario Windows x86-64. Il comando `run --demo` esporta con `--start 10 --end 14`, dove Kick e Bass hanno clip attive. Nella variante `mix.volume` porta Kick da -3 a -18 dB e `mix.insert` aggiunge `eq_7band` su Bass ai parametri iniziali. Si esportano la base e due ripetizioni della variante. L'esercizio ricalca la separazione fra bilanciamento e inserimento dei processori descritta nelle letture PA-033, in particolare Izhaki pp. 157-159 e Senior pp. 140-142 del PDF.

Il bounce ha 192.000 frame stereo a 48 kHz. Rispetto alla base cambiano 199.768 campioni di canale, con differenza assoluta massima 0,29985 in unità di fondo scala. Le due ripetizioni della variante hanno PCM identico e SHA-256 `2f275b1731f92d9108e181080329b70634c16cd7ff62643dd7e8d19113fe9937`. Nella finestra 0-4 s il confronto era identico perché le clip interessate iniziano a 9,230 s. L'inserimento dell'EQ è verificato dalla risposta del motore. Per misurare il suo effetto serve un secondo contrasto con un parametro di banda modificato. La prova non apre il dispositivo audio e i tre WAV temporanei sono stati rimossi.

## Lavoro aperto

| Voce | Criterio di completamento |
|---|---|
| [PA-021 · Qualifica del gain staging](../PENDING-ACTIONS.md#pa-021---studio-della-catena-di-ingresso-e-report-sul-gain-staging-in-latex) | Applicare il metodo del report alle sorgenti scelte e registrare taratura, margine e rumore con la catena reale, dopo PA-012. |
| [PA-033 · Fonti di produzione musicale](../PENDING-ACTIONS.md#pa-033---le-fonti-di-produzione-musicale-per-il-progetto) | Estendere i lotti verificati sulla base del [metodo offline](../90-riferimenti/biblioteca-e-vault-fonti.md#lavorare-anche-con-j-scollegato). Conservare sezione o pagine lette, copertura e uso. |
| [PA-034 · SoundCraft su Ubuntu](../PENDING-ACTIONS.md#pa-034---soundcraft-sulla-macchina-ubuntu-studio-valutare-poi-decidere-se-serve-un-fork) | Il rilascio ufficiale è sufficiente per l'esercizio offline verificato. L'eventuale adozione su Ubuntu richiede una prova sulla macchina. |
| [PA-043 · Analizzatore con Raspberry Pi Pico](../PENDING-ACTIONS.md#pa-043---analizzatore-di-spettro-con-raspberry-pi-pico) | Decidere se aprire il filone didattico o da banco. Se si apre, verificare prima la licenza e il formato del software. |

[Proposta per il sistema condiviso del 17 novembre](55-proposta-sistema-home-recording.md) · [Fonti della catena di ingresso](20-catena-di-ingresso.md#fonti).
