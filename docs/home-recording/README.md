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

## Prova dei cinque ingressi su WAV

Il banco genera un secondo per ciascuna traccia mono e assegna un marcatore alla batteria sinistra, batteria destra, chitarra DI, basso DI e voce. È uno sweep di 36 ms con finestra di Hann e picco a -18 dBFS. Le partenze sono 125, 270, 415, 560 e 705 ms. I nomi nello ZIP identificano le tracce attese.

Il programma cerca ogni marcatore in un intervallo di ±35 ms. Per ogni posizione calcola il prodotto scalare discreto fra i campioni ricevuti e il riferimento. Il massimo in valore assoluto fornisce la posizione e il segno. Dividendo il prodotto scalare per l'energia del riferimento si stima il guadagno relativo. La correlazione normalizzata misura quanto il segnale ricevuto somiglia al marcatore. [Definizione di correlazione in NumPy](https://numpy.org/doc/2.2/reference/generated/numpy.correlate.html).

Per il banco digitale si richiedono identità e polarità corrette, correlazione di almeno 0,98, contributo degli altri marcatori al massimo pari all'1% e zero campioni ai limiti del PCM. Il comando ammette un ritardo comune e controlla la differenza di ritardo fra gli ingressi. La soglia predefinita è un campione. Queste soglie descrivono il test su file. Il valore temporale è relativo alla finestra esportata. La misura di latenza della catena fisica è nel protocollo PA-041.

```powershell
cd "E:/diy-2way-monitors-home"
python -B tools/collaudo_ingressi_daw.py --reference "build/collaudo-ingressi-daw.zip" --rate 48000
python -B tools/collaudo_ingressi_daw.py --check "build/collaudo-ingressi-daw.zip" --max-skew-samples 0
```

Il comando accetta anche una cartella con le cinque esportazioni, denominate come i WAV di riferimento. Le tracce devono avere lo stesso punto di partenza, durare un secondo ed essere WAV PCM mono a 44,1 o 48 kHz. Il rapporto JSON conserva scarti, livelli, identità, polarità, saturazione e SHA-256 dei WAV effettivamente letti. Esito 0 entro soglia, 1 per una prova fuori soglia, 2 per input illeggibili o incompatibili.

Il banco ha verificato il kit PCM24 e le cinque conversioni FFmpeg a PCM16 per ciascuno dei due campionamenti. Scarto temporale fra le tracce zero campioni. Correlazione minima 0,999999947. I test negativi scambiano tracce, invertono la polarità, contaminano un marcatore, spostano una sola traccia e saturano un campione. [Ricevuta delle prove](../../research-vault/collaudo-ingressi-daw-20261204.json).

### Come leggere il rapporto degli ingressi

Per ciascuno dei cinque marcatori candidati il rapporto riporta l'offset, il guadagno con segno e la correlazione. Con `x` pari al marcatore e `y` alla finestra ricevuta, il guadagno è `dot(x,y) / dot(x,x)`. Il rapporto fra marcatori è il massimo del valore assoluto dei guadagni degli altri quattro, diviso per il valore assoluto del guadagno del candidato riconosciuto. La soglia `0,01` è l'1% in ampiezza, pari a -40 dB secondo `20 × log10(0,01)`. Il campo `checks` espone l'esito di ogni criterio. Il valore `null` indica che manca un marcatore riconosciuto per valutare il criterio. Lo scarto fra tracce è la differenza tra l'offset massimo e quello minimo.

MS-393 rilegge 20 WAV, cinque per riga. I due gruppi PCM16 si ottengono dai rispettivi riferimenti PCM24 con FFmpeg e `-c:a pcm_s16le`, senza ricampionare. Nella ricevuta sono conservati tutti i candidati, i controlli, le cinque SHA-256 per gruppo e le impronte dei due ZIP di riferimento.

| Campionamento | Risoluzione | Correlazione minima | Scarto massimo fra tracce | Esito |
|---|---|---:|---:|---|
| 44.100 Hz | PCM24 | 1 | 0 campioni | Entro soglia |
| 44.100 Hz | PCM16 | 0,9999999473742283 | 0 campioni | Entro soglia |
| 48.000 Hz | PCM24 | 1 | 0 campioni | Entro soglia |
| 48.000 Hz | PCM16 | 0,999999949357926 | 0 campioni | Entro soglia |

## Sessione Ardour A24

Il pacchetto `build/sessione-ardour-a24.zip` contiene `Sessione-A24/Sessione-A24.ardour` e la ricevuta SHA-256. Si estrae la cartella intera e si apre il file in Ardour. La sessione parte a 48 kHz con cinque tracce mono e un master stereo. Batteria L e Batteria R occupano le estremità del panorama. Chitarra DI, Basso DI e Voce partono al centro. Ogni traccia ha una playlist vuota.

In fase di generazione vengono tolti i collegamenti esterni e i riferimenti al backend del banco. Su Ubuntu sono stati verificati apertura e nuovo salvataggio in un secondo processo. Il grafo interno resta lo stesso. Il backend Dummy può collegare automaticamente il master e il metronomo alle uscite virtuali corrispondenti. Il generatore verifica quel caso nella copia temporanea e mantiene lo ZIP privo di connessioni esterne. Nell'uso con la catena reale si controllano ingresso di ciascuna traccia e destinazione del master prima di avviare ascolto o registrazione. [Ricevuta DAW](../../research-vault/collaudo-ingressi-daw-20261204.json).

La diagnosi di MS-360 è stata approfondita fino a isolare la creazione della traccia dalla semplice riapertura. Il generatore chiama le funzioni native con gli argomenti espliciti del rilascio 9.0, ritrova ogni traccia per nome e usa il codice di uscita insieme a un marcatore di salvataggio. [Manuale Lua](https://manual.ardour.org/lua-scripting/) · [Firma di creazione](https://raw.githubusercontent.com/Ardour/ardour/9.0/libs/ardour/session.cc#L2920) · [Firma di salvataggio](https://raw.githubusercontent.com/Ardour/ardour/9.0/libs/ardour/session_state.cc#L710).

Dalla radice del repository su Ubuntu, con `ardour9-lua` installato e un percorso ZIP nuovo.

```bash
python3 -B tools/sessione_ardour.py --build "build/sessione-ardour-a24.zip"
```

Verifica dell'archivio dalla postazione Windows.

```powershell
cd "E:/diy-2way-monitors-home"
python -B tools/sessione_ardour.py --verify "build/sessione-ardour-a24.zip"
```

### Dal banco a cinque WAV al master stereo

Dalla radice del progetto su Ubuntu, con i due ZIP già generati, l'esportatore Ardour e NumPy installati. Il comando usa una copia temporanea e carica ciascun WAV nella playlist attiva della traccia corrispondente. Il file di destinazione deve essere nuovo.

```bash
python3 -B tools/sessione_ardour.py --render "build/sessione-ardour-a24.zip" --references "build/collaudo-ingressi-daw.zip" --out "build/collaudo-ardour-a24.wav" --require-pass
```

La ricevuta JSON lega l'esito alle SHA-256 di sessione, riferimenti e master. Con `--require-pass` l'esito 0 conferma la scrittura di un master entro soglia. L'esito 1 produce il rapporto e lascia libera la destinazione. L'esito 2 indica un errore, come un master illeggibile o una destinazione già occupata. Per conservare un master leggibile durante una controprova si può omettere `--require-pass` e consultare `master.passed` nel rapporto.

Dalla postazione Windows si può ripetere il confronto sul solo WAV già esportato. Il verificatore ricostruisce il master atteso dai cinque riferimenti quantizzati e dal panorama iniziale.

```powershell
cd "E:/diy-2way-monitors-home"
python -B tools/collaudo_ingressi_daw.py --check-master "build/collaudo-ardour-a24.wav"
```

Il test usa 48.000 frame stereo PCM24. Per ogni campione il lato sinistro è la batteria L più la somma di chitarra, basso e voce moltiplicata per 10^(-3/20). A destra vale la stessa relazione con la batteria R. Il verificatore calcola il residuo su tutti i campioni e la proiezione di ciascun marcatore sui due lati. La soglia di picco è due passi del PCM24, pari a 2,38 × 10⁻⁷ del fondo scala. [Panner mono di Ardour](https://manual.ardour.org/mixing/panning/mono_panner/) · [Legge nel sorgente del panner](https://fossies.org/linux/Ardour/libs/panners/1in2out/panner_1in2out.cc).

Su Studio il residuo massimo misurato è 6,56 × 10⁻⁸. Rigenerando la sessione il WAV mantiene la stessa impronta. Scambiando i riferimenti della batteria, Ardour esporta ancora un WAV valido, ma il residuo sale a 0,12589 del fondo scala e il verificatore restituisce 1. Il percorso misurato va dalle playlist di Ardour al master digitale. [Risultati e impronte](../../research-vault/collaudo-ingressi-daw-20261204.json).

### Numeri del collaudo e controprove

Il rapporto misura `e[n] = y[n] − y_atteso[n]` per lato. L'RMS è la radice della media dei quadrati di `e[n]`. Per esprimere il picco in passi PCM24 si moltiplica `max(|e[n]|)` per `2^23`. Per esprimerlo come frazione del limite si divide per `2 / 2^23`. Lo zero dei frame è all'inizio del WAV. Il contatore `samples_above_limit` include i soli campioni con errore strettamente maggiore della soglia.

| Rilettura del master Ardour | Sinistra | Destra |
|---|---:|---:|
| Picco del residuo sul fondo scala | 6,5585350775 × 10⁻⁸ | 6,5585350775 × 10⁻⁸ |
| RMS del residuo sul fondo scala | 1,1443100305 × 10⁻⁸ | 1,1443100305 × 10⁻⁸ |
| Indice del primo frame al picco | 20.879 | 20.879 |
| Picco in passi PCM24 | 0,5501698 | 0,5501698 |
| Picco diviso per il limite | 0,2750849 | 0,2750849 |
| Campioni oltre il limite | 0 | 0 |

Le controprove sotto modificano un master sintetico con la matrice di guadagno attesa. Il master della tabella precedente proviene dall'esportazione già eseguita da Ardour. La ricevuta conserva per entrambe le origini i guadagni attesi e misurati, l'RMS, le impronte e i conteggi per lato.

| Controprova sintetica | Picco diviso per il limite | Campioni oltre il limite L/R | Esito |
|---|---:|---:|---|
| Lati scambiati | 528.031,5 | 3.446 / 3.446 | Respinto |
| Ritardo di un frame | 146.199 | 6.892 / 6.892 | Respinto |
| Guadagno globale 0,99 | 5.280,5 | 6.806 / 6.806 | Respinto |
| Errore di due passi al frame 100 destro | 1 | 0 / 0 | Accettato |
| Errore di tre passi al frame 100 destro | 1,5 | 0 / 1 | Respinto |
| Errore di quattro passi al frame 100 destro | 2 | 0 / 1 | Respinto |

Per ripetere le prove di mutazione e quelle sulla sessione Ardour dalla postazione Windows.

```powershell
cd "E:/diy-2way-monitors-home"
python -B tools/test_collaudo_ingressi_daw.py --report
```

Il comando restituisce 22 esiti con le osservazioni dei casi superati. L'elenco include ritardo comune, scarto relativo, scambio di ingressi, inversione, contaminazione, silenzio, guadagno dimezzato, saturazione, intestazione o dati troncati, playlist e comportamento di esportazione. Per quest'ultimo gruppo l'uscita dell'esportatore è iniettata nel test. Il comando produce solo testo sul terminale e le prove gestiscono le loro cartelle temporanee. La sezione `ms393` conserva la rilettura dei file e la ripetizione delle prove. [Ricevuta DAW completa](../../research-vault/collaudo-ingressi-daw-20261204.json).

| Sintomo osservato | Causa riscontrata | Rimedio |
|---|---|---|
| Riapertura respinta a intermittenza su Studio il 7 dicembre | Nel secondo salvataggio il metronomo prende una o entrambe le uscite virtuali Dummy. | Rigenerare con lo strumento corrente, che verifica quei due collegamenti per nome e canale nel banco temporaneo. |
| Residuo circa 1,06 × 10⁻⁴ applicando 1/√2 al centro | Il panner di prova usa -3 dB esatti, con guadagno 0,70794578. | Usare il confronto del master con la legge misurata e riscontrata sul sorgente. |

## Consegna del lotto per lo sviluppo, MS-414

Il 16 dicembre 2026 il lotto PA-033-01 è riconciliato sui suoi sei elementi effettivi: cinque documenti letti per parti e un preset identificato. La [consegna tecnica](lotto-pa033-consegna.md) collega le fonti al banco, deriva rapporti di ampiezza, somma, flusso PCM e durata dei blocchi, e dichiara i limiti delle note didattiche. Cache e archivi Windows/Ubuntu di schema 2 sono riletti con i verificatori esistenti. Questa fase è conclusa; non occorre aprire altre letture per arrivare sulla rete di casa. La biblioteca più ampia resta disponibile per lotti futuri autorizzati, con il tutor sospeso.

## Prime letture del lotto PA-033

Il primo lotto comprende cinque documenti di studio e un campione di formato. Le pagine indicate sono quelle del file PDF. MS-404 identifica le edizioni dei tre libri nella sezione seguente; i metadati delle altre due fonti restano da completare prima di citarle in LaTeX.

| Fonte | Copertura consultata | Uso |
|---|---|---|
| Roey Izhaki, *Mixing Audio*, 3ª edizione | PDF pp. 157-159, sezione sul guadagno | Controllare i livelli a monte dei processori e distinguere il trim d’ingresso dal fader. <!-- fonte-j: 87279fed227e8903a10980489277b8ce5919bd5bb55f665a9ec0e4bf25e88587 parziale --> |
| Mike Senior, *Mixing Secrets for the Small Studio*, 2011 | PDF pp. 140-142, costruzione del bilanciamento iniziale | Partire da livelli e panorama. Annotare quando la dinamica rende instabile il bilanciamento. <!-- fonte-j: e6208a0be370fa7b936d44e8af7507c4b52a6fc37ad1cfda8cc0a97d195da977 parziale --> |
| William Moylan, *Understanding and Crafting the Mix* | PDF pp. 168, 187 e 191, dinamica e ascolto critico | Distinguere le valutazioni sull’insieme dalle prove d’ascolto con le tracce isolate. <!-- fonte-j: 5925d3fef9ea9116fa04af274820ca99e5111645e013e010a26b332dd7ef4758 parziale --> |
| Soundcraft, *The Soundcraft Guide to Mixing* | PDF pp. 10-12, microfono, gain ed EQ | Confrontare ingresso e meter pre-fader. Le indicazioni specifiche del mixer analogico valgono per la sua scala. <!-- fonte-j: a326a87b4db8db0f393590835099ec551467a715fd979c1e06ee3cba1f8de55b parziale --> |
| Appunti Music Production Technologies, 27 settembre 2019 | Apertura «DAW and Recording Chain» | Disegnare il percorso ingresso, traccia, processori, bus e ascolto prima di intervenire sul mix. <!-- fonte-j: 4ee4fdd630abe6857564ac2af03340e042c41baa49bc7b44d654f20eec86008d parziale --> |
| Campione XPS del tutorial | Firma XML riconosciuta come preset audio | Censire tra gli esempi pratici. Il campione non fornisce pagine da schedare. |

MS-403 riconcilia questi cinque documenti con il manifesto del lotto autorizzato PA-033-01. La [ricevuta delle letture](../../research-vault/letture-mixing-pa033.json) conserva per ciascuno impronta dell’originale e del testo, copertura già consultata e uso nel progetto. Sono dodici pagine PDF già documentate, più l’apertura degli appunti; il campione XPS resta una sola identificazione di formato. Il controllo offline verifica sei estratti per 1.097.301 byte. La lettura resta parziale e questo giro non apre altre pagine o fonti.

Per il primo esercizio si parte dalla [sessione Ardour a cinque tracce](#sessione-ardour-a24) e si importa materiale audio autorizzato. Si controllano i picchi, poi si costruisce un bilanciamento iniziale senza processori. Si salva una seconda versione con gli interventi motivati. Al confronto si pareggia il livello di ascolto e si annotano i passaggi in cui cambia il giudizio su voce, basso o panorama.

### Edizioni identificate nel lotto PA-033-01

MS-404 riscontra frontespizi e colophon di tre libri già inclusi nel lotto autorizzato. Le pagine sono quelle del file PDF; il testo proviene dal mirror verificato per SHA-256. I metadati sono incrociati con i record MARCXML della Library of Congress. Le letture dei capitoli restano parziali.

| Volume consultato | Edizione e anno del colophon | ISBN del volume riscontrato | Pagine PDF per i metadati | Riscontro esterno |
|---|---|---|---|---|
| Roey Izhaki, *Mixing Audio: Concepts, Practices, and Tools* | 3ª, 2018 | `9781138859784` | 4-5 | [LoC 2016039166](https://lccn.loc.gov/2016039166/marcxml) |
| Mike Senior, *Mixing Secrets for the Small Studio* | 2011; numero di edizione non dichiarato nei passi esaminati | `9780240815800` | 2-3 | [LoC 2010045009](https://lccn.loc.gov/2010045009/marcxml) |
| William Moylan, *Understanding and Crafting the Mix: The Art of Recording* | 2ª nel catalogo, copyright 2007 nel volume | `9780240807553` | 4-5 | [LoC 2006032818](https://lccn.loc.gov/2006032818/marcxml) |

Per Izhaki, colophon e catalogo del volume riportano 2018. L’ebook identificato da ISBN `9781315716947` e DOI `10.4324/9781315716947` ha data online 12 ottobre 2017 nei [metadati Crossref](https://api.crossref.org/works/10.4324/9781315716947). La ricevuta conserva formato ed evento per entrambe le date. La chiave `izhaki2008mixing` del registro generale riguarda il riferimento del 2008 e non identifica questo esemplare. Per Moylan il 2006 presente nella classificazione del colophon non sostituisce il copyright 2007. La [ricevuta](../../research-vault/letture-mixing-pa033.json) lega ogni identificazione all’impronta dell’originale e alle pagine esaminate.

Per ripetere il riscontro dei metadati dalla radice del progetto, conservare le risposte nel livello privato.

```powershell
cd "E:/diy-2way-monitors-home"
New-Item -ItemType Directory -Force -Path "_notes/fonti/pa033-bibliografia-20261211" | Out-Null
curl.exe --fail --location --silent --show-error --connect-timeout 10 --max-time 25 --output "_notes/fonti/pa033-bibliografia-20261211/loc-izhaki.xml" "https://lccn.loc.gov/2016039166/marcxml"
curl.exe --fail --location --silent --show-error --connect-timeout 10 --max-time 25 --output "_notes/fonti/pa033-bibliografia-20261211/loc-senior.xml" "https://lccn.loc.gov/2010045009/marcxml"
curl.exe --fail --location --silent --show-error --connect-timeout 10 --max-time 25 --output "_notes/fonti/pa033-bibliografia-20261211/loc-moylan.xml" "https://lccn.loc.gov/2006032818/marcxml"
curl.exe --fail --location --silent --show-error --connect-timeout 10 --max-time 25 --output "_notes/fonti/pa033-bibliografia-20261211/crossref-izhaki.json" "https://api.crossref.org/works/10.4324/9781315716947"
```

Il controllo del corpo è un passo obbligatorio: nei record MARC riscontrare i campi 020, 100, 245, 250 quando presente, e 260 o 264. La data Crossref viene da `published-online`; per Izhaki sono verificati anche `type=book`, `edition-number=3` e l’ISBN ebook. Le impronte delle quattro risposte consultate sono nella ricevuta. La copia aggregata privata è stata riletta byte per byte e risulta inclusa nel gruppo biblioteca del [piano di copia della ricerca](../../config/backup-ricerca.json); questa verifica controlla la selezione del piano e non crea una nuova copia di backup. Questo riscontro non crea un nuovo file BibTeX e non trasferisce una chiave da un’altra edizione.

| Sintomo osservato l’11 dicembre 2026 | Riscontro | Via usata |
|---|---|---|
| Le pagine commerciali provate per le vecchie edizioni non si aprono | Il client web non recupera le pagine e il percorso Routledge provato con curl restituisce 404. | Leggere i record MARCXML ufficiali e confrontarli con il colophon locale. |
| Una ricerca Crossref per Senior restituisce 429 | Quella richiesta è respinta per limite di frequenza. | Conservare il rifiuto e usare il record LoC per ISBN e anno; nessun DOI ricavato per supposizione. |

## Bounce didattico ripetibile

Il rilascio ufficiale SoundCraft 0.21.0 basta per il primo esercizio offline. Il README descrive l'avvio headless e i comandi sul mixer. Ardour resta la DAW prevista per registrare. [SoundCraft 0.21.0, For agents and scripts](https://github.com/storytold/soundcraft/blob/v0.21.0/README.md#for-agents-and-scripts).

La prova del 3 dicembre usa la demo sintetica del binario Windows x86-64. Il comando `run --demo` esporta con `--start 10 --end 14`, dove Kick e Bass hanno clip attive. Nella variante `mix.volume` porta Kick da -3 a -18 dB e `mix.insert` aggiunge `eq_7band` su Bass ai parametri iniziali. Si esportano la base e due ripetizioni della variante. L'esercizio ricalca la separazione fra bilanciamento e inserimento dei processori descritta nelle letture PA-033, in particolare Izhaki pp. 157-159 e Senior pp. 140-142 del PDF.

Il bounce del 3 dicembre aveva 192.000 frame stereo a 48 kHz. Rispetto alla base cambiavano 199.768 campioni di canale, con differenza assoluta massima 0,29985 in unità di fondo scala. Le due ripetizioni della variante avevano PCM identico e SHA-256 `2f275b1731f92d9108e181080329b70634c16cd7ff62643dd7e8d19113fe9937`. Nella finestra 0-4 s il confronto era identico perché le clip interessate iniziano a 9,230 s. Questa prima prova muoveva due variabili nella stessa esecuzione.

### Esercizio su fader ed EQ

Il [banco su file](../../tools/esercizio_mixing.py) usa SoundCraft CLI 0.21.0 e la stessa finestra di quattro secondi. Prepara base, solo fader, solo EQ e interventi combinati. In tutti i casi inserisce l'EQ nello stesso slot libero del Bass e fissa centro a 110 Hz e Q a 1. Nella variante EQ cambia il guadagno della banda da 0 a -12 dB. Il programma legge lo stato di fader e insert, controlla la risposta a `mix.insert_params` e misura il segnale dai WAV PCM24. [Manuale SoundCraft CLI v0.21.0](https://github.com/storytold/soundcraft/blob/v0.21.0/docs/cli.md).

| Confronto isolato | Risultato osservato |
|---|---|
| Kick con fader da -3 a -18 dB | -15,00 dB RMS |
| Bass con EQ, banda 75-165 Hz | -9,06 dB |
| Bass con EQ, banda di confronto 350-700 Hz | -0,92 dB |
| Base e variante EQ all'ascolto A/B | Master della base abbassato di 2,625 dB, scarto RMS finale inferiore a 0,001 dB |

Il confronto spettrale usa una finestra di Hann. Somma la potenza dei bin di entrambi i canali in ciascuna banda e calcola il rapporto in decibel. Picco e margine si riferiscono ai campioni PCM. Il pareggio RMS serve a ridurre l'influenza del livello nell'esercizio. Per l'ascolto critico importare le tracce allo stesso istante e alternare il solo. Izhaki, Senior e Moylan motivano i passaggi nel lotto di letture sopra. Parametri, impronte, confronto su tracce isolate e due bounce combinati identici sono nella [ricevuta](../../research-vault/esercizio-mixing-20261204.json).

```powershell
cd "E:/diy-2way-monitors-home"
python -B tools/esercizio_mixing.py --out "build/esercizio-mixing-verificabile.zip"
python -B tools/esercizio_mixing.py --verify "build/esercizio-mixing-verificabile.zip"
```

Una nuova esecuzione richiede un nome di destinazione disponibile. Lo schema 2 raccoglie cinque bounce per l'ascolto in `audio/`. In `prove/` contiene i quattro bounce isolati e la seconda esportazione del mix combinato. `--verify` controlla impronte, formato e durata, poi ricalcola picchi, RMS, margini, variazioni rispetto alla base, pareggio A/B e misure isolate. I valori in virgola mobile devono corrispondere al ricalcolo entro una differenza assoluta di 10⁻⁹. I conteggi e le impronte devono coincidere esattamente. Le due copie del mix combinato devono avere lo stesso PCM.

La verifica legge anche gli ZIP storici di schema 1. I cinque bounce pubblici sostengono il ricalcolo delle misure di mix e del pareggio A/B. Il campo `isolated_recomputed_from_wav` indica se le misure isolate sono state ricalcolate dai WAV presenti. Nello schema 1 si leggono i valori isolati conservati nel rapporto del banco originale.

MS-394 ha rigenerato due ZIP di schema 2 identici usando SoundCraft 0.21.0 su Windows. La [ricevuta](../../research-vault/esercizio-mixing-20261204.json) conserva i dieci SHA-256 del PCM, i rapporti lineari, le nove prove automatiche e tre controprove passate per la CLI. Queste ultime modificano il picco dichiarato, una misura isolata o la ripetizione del mix e aggiornano le impronte del manifesto. Il verificatore respinge tutte e tre.

Il guadagno RMS del Kick isolato è -14,9999992 dB, pari a un rapporto di ampiezza `10^(dB/20)` di 0,17782796. Il Bass conserva 0,35246415 dell'ampiezza spettrale nella banda 75-165 Hz e 0,90002204 nella banda 350-700 Hz. La differenza fra gli interventi sulle due bande è 8,14276402 dB. Il residuo del pareggio A/B è 1,4026277 × 10⁻⁷ dB, pari a 0,0000140263 volte il limite di 0,01 dB.

### Verifica incrociata con Ubuntu Studio

Il 4 dicembre 2026 lo stesso banco ha usato il binario Linux x86-64 di SoundCraft 0.21.0 in una cartella temporanea. Prima di aprire il tarball è stato verificato lo SHA-256 pubblicato. Il comando ha esportato la stessa finestra, da 10 a 14 s a 48 kHz, in circa 5,48 s. [Asset del rilascio SoundCraft v0.21.0](https://github.com/storytold/soundcraft/releases/expanded_assets/v0.21.0).

`--compare` rilegge i cinque WAV di ciascun archivio dopo il controllo delle impronte e delle misure. Confronta i canali allineati per indice di campione, con soglie di 0,0001 per il picco del residuo e 0,00001 per l'RMS, espressi in unità di fondo scala. Confronta inoltre le tre misure isolate entro 0,01 dB. Il JSON riporta, per ciascuna misura, valore osservato diviso per la sua soglia. Il valore 1 raggiunge il limite. `isolated_recomputed_from_wav` indica per ciascun archivio l'origine delle tre misure isolate.

I cinque confronti passano. Il picco massimo del residuo è 1,54 × 10⁻⁵ e l'RMS massimo è 2,04 × 10⁻⁶. Lo scarto più alto tra le misure isolate è 9,64 × 10⁻⁶ dB. Le due ripetizioni del mix combinato all'interno del banco Ubuntu hanno PCM identico. Il confronto riguarda il bounce offline. [Risultati e impronte](../../research-vault/esercizio-mixing-20261204.json).

Per il confronto locale fra le due versioni dell'archivio Windows.

```powershell
cd "E:/diy-2way-monitors-home"
python -B tools/esercizio_mixing.py --compare "build/esercizio-mixing.zip" "build/esercizio-mixing-verificabile.zip"
```

Il confronto locale trova zero campioni diversi per ciascuno dei cinque bounce pubblici. I rapporti con le soglie di parità sono zero. Il collaudo di questo giro ha usato il binario Windows già installato.

Per ripetere il confronto, eseguire il banco su Ubuntu indicando il binario della release con `--soundcraft` e usare i due ZIP dalla postazione:

```powershell
cd "E:/diy-2way-monitors-home"
python -B tools/esercizio_mixing.py --compare "build/esercizio-mixing-verificabile.zip" "build/esercizio-mixing-ubuntu.zip"
```

### Schema 2 su entrambe le piattaforme

L'11 dicembre, MS-402, il codice del banco alla revisione `3f73fb5` è stato eseguito in una cartella temporanea su Ubuntu Studio con Python 3.14.4 e NumPy 2.3.5. Il binario portabile è SoundCraft CLI 0.21.0, con asset e programma verificati per SHA-256. Due generazioni hanno prodotto lo stesso ZIP di 8.916.542 byte. L'archivio Linux è stato riletto anche su Windows. La sezione `ms402` della [ricevuta](../../research-vault/esercizio-mixing-20261204.json) conserva parametri, misure, rapporti, comandi, tempi e impronte.

Entrambi gli archivi usano lo schema 2. I quattro WAV isolati consentono il ricalcolo indipendente di guadagno del Kick e confronto in banda del Bass. La ripetizione consente di confrontare direttamente i due PCM del mix combinato. Tutti i dieci WAV Linux hanno zero campioni ai limiti del PCM e margine sul picco di almeno 5,238471596 dB.

| File | Picco del residuo | Picco / limite | RMS del residuo | RMS / limite |
|---|---:|---:|---:|---:|
| base | `3.69548797607e-06` | `0.0369548797607` | `7.86290685024e-07` | `0.0786290685024` |
| solo-fader | `3.69548797607e-06` | `0.0369548797607` | `7.86154370525e-07` | `0.0786154370525` |
| solo-eq | `1.53779983521e-05` | `0.153779983521` | `2.04339926444e-06` | `0.204339926444` |
| fader-eq | `1.53779983521e-05` | `0.153779983521` | `2.04346907102e-06` | `0.204346907102` |
| base-rms | `2.62260437012e-06` | `0.0262260437012` | `5.87583635468e-07` | `0.0587583635468` |

I residui sono espressi in unità di fondo scala. Il rapporto 1 raggiunge la rispettiva soglia del banco. Lo scarto massimo fra le misure isolate è `9.635993535539455e-06` dB, con rapporto sul limite `0.0009635993535539455`. Questi confronti riguardano il bounce digitale della stessa demo e finestra.

Su Linux passano le nove prove automatiche esistenti. Tre controprove sulla CLI alterano il picco dichiarato, una misura isolata o il PCM della ripetizione, aggiornando le impronte del manifesto. Tutte restituiscono 2 con la diagnosi attesa. Nel terzo caso sono aggiornate anche impronta PCM e misure della ripetizione, così la verifica raggiunge il confronto dei due mix.

La rilettura dalla postazione usa i due archivi conservati in `build/`.

```powershell
cd "E:/diy-2way-monitors-home"
python -B tools/esercizio_mixing.py --verify "build/esercizio-mixing-ubuntu.zip"
python -B tools/esercizio_mixing.py --compare "build/esercizio-mixing-verificabile.zip" "build/esercizio-mixing-ubuntu.zip"
```

Il banco temporaneo è stato rimosso. Il clone Studio risulta pulito a `7915d59` prima e dopo la prova.

## Lavoro aperto

| Voce | Criterio di completamento |
|---|---|
| [PA-021 · Qualifica del gain staging](../PENDING-ACTIONS.md#pa-021---studio-della-catena-di-ingresso-e-report-sul-gain-staging-in-latex) | Applicare il metodo del report alle sorgenti scelte e registrare taratura, margine e rumore con la catena reale, dopo PA-012. |
| [PA-033 · Fonti di produzione musicale](../PENDING-ACTIONS.md#pa-033---le-fonti-di-produzione-musicale-per-il-progetto) | Lotto PA-033-01 concluso in MS-414 per il banco su file; ulteriori lotti differiti, da autorizzare per un tema concreto. Resta il [metodo offline](../90-riferimenti/biblioteca-e-vault-fonti.md#lavorare-anche-con-j-scollegato). Conservare sezione o pagine lette, copertura e uso. |
| [PA-043 · Analizzatore con Raspberry Pi Pico](../PENDING-ACTIONS.md#pa-043---analizzatore-di-spettro-con-raspberry-pi-pico) | Decidere se aprire il filone didattico o da banco. Se si apre, verificare prima la licenza e il formato del software. |

[Proposta per il sistema condiviso del 17 novembre](55-proposta-sistema-home-recording.md) · [Fonti della catena di ingresso](20-catena-di-ingresso.md#fonti).
