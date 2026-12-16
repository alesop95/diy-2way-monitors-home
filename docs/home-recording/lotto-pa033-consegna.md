# Dal lotto PA-033 al banco di mixing consegnato

MS-414, 16 dicembre 2026. Questa consegna conclude la fase documentale necessaria al banco su file. Il manifesto autorizzato PA-033-01 contiene **sei elementi**: cinque documenti letti per parti e un preset identificato dal formato. Non contiene sette documenti né due fonti ancora da acquisire. Il confronto usa la selezione, il manifesto della cache e la [ricevuta delle letture](../../research-vault/letture-mixing-pa033.json). L’intera biblioteca PA-033 resta una risorsa da consultare per domande future; leggerla tutta non è un prerequisito per collegare Studio alla rete di casa.

## Che cosa è stato letto e che cosa sostiene

Le dodici pagine PDF e l’apertura degli appunti già registrate rimangono letture parziali. In questa passata sono stati riletti il guadagno della guida Soundcraft, pagina PDF 11, e le sezioni «Main related problems» e «Structure of a DAW» degli appunti del 27 settembre 2019. Questi ultimi riferimenti sono titoli del testo estratto, non numeri di pagina inventati per un DOCX. La cache completa non equivale a una lettura completa.

La guida Soundcraft distingue sensibilità d’ingresso, fader e margine prima della distorsione; richiede di ricontrollare il livello dopo l’equalizzazione. La sua indicazione di portare il meter PFL nella zona gialla appartiene al mixer descritto. Non diventa un obiettivo di +3 o +6 dBFS nella DAW. Il controllo al progetto si trasferisce come distinzione dei punti di misura. <!-- fonte-j: a326a87b4db8db0f393590835099ec551467a715fd979c1e06ee3cba1f8de55b parziale -->

Gli appunti distinguono registratore multitraccia, editor, processori e somma, e richiamano conversione, clock, disco e latenza. Si usa questa struttura per descrivere il percorso del segnale. Alcune frasi generali degli appunti non sono criteri di collaudo: non si assume che il digitale elimini ogni rumore, che un SSD sia insufficiente a cento microfoni o che una soglia di dieci millisecondi valga per ogni musicista e percorso. Per i requisiti si specificano formato, flusso di dati e misura effettiva. <!-- fonte-j: 4ee4fdd630abe6857564ac2af03340e042c41baa49bc7b44d654f20eec86008d parziale -->

Izhaki resta il riferimento letto per il livello prima dei processori, Senior per il primo bilanciamento e Moylan per la distinzione fra ascolto dell’insieme e tracce isolate. Pagine, edizioni e impiego sono nella [tabella delle prime letture](README.md#prime-letture-del-lotto-pa-033); questa passata non attribuisce altri capitoli a quei tre volumi.

## Il percorso che viene effettivamente provato

Il banco `tools/esercizio_mixing.py` usa una sessione sintetica e produce file, senza microfono, convertitore o uscita acustica. Una variante cambia il solo fader, una il solo equalizzatore, una entrambi. I file isolati distinguono la causa dell’intervento dalla variazione del mix. Un confronto a livello pareggiato evita di confondere una diversa ampiezza globale con una preferenza timbrica. Il diagramma descrive il banco; l’ingresso fisico resta un collaudo successivo.

```mermaid
flowchart LR
    S[Sorgenti sintetiche] --> F[Livello e panorama]
    F --> E[Variante EQ]
    E --> M[Somma e margine]
    M --> W[WAV e rapporto]
    W --> V[Rilettura PCM e ricalcolo]
    W --> A[Confronto A/B a RMS pareggiato]
```

Il file `prove/kick-fader.wav` permette di verificare la variazione del Kick senza il contributo degli altri strumenti. Per ampiezze espresse rispetto allo stesso riferimento, la definizione è

\[ \Delta L=20\log_{10}\left(\frac{A_2}{A_1}\right). \]

Dividendo per 20 ed elevando 10 a entrambi i membri si ricava \(A_2/A_1=10^{\Delta L/20}\). Una riduzione di 15 dB richiede quindi un fattore \(10^{-15/20}=0{,}17782794\). Il banco riletto trova -14,9999992 dB sul Kick isolato, compatibile con l’esportazione PCM a 24 bit. Questa derivazione riguarda il rapporto di ampiezza digitale; non misura il livello sonoro nella stanza.

La somma avviene sui campioni, prima di esprimerne il livello: \(y[n]=\sum_i g_i x_i[n]\). Dalla disuguaglianza triangolare segue \(|y[n]|\leq\sum_i |g_i|\max_n|x_i[n]|\). Due segnali identici e allineati con ampiezza di picco 0,5 producono picco 1; ciascuno vale circa -6,0206 dBFS, la somma arriva a 0 dBFS. Fare la media dei loro decibel darebbe un risultato sbagliato. La correlazione reale e i processori cambiano il risultato: il banco rilegge il WAV del mix invece di dedurlo soltanto dai fader.

## Formato e tempo hanno denominatori espliciti

Un campione PCM a 24 bit occupa tre byte quando il file usa quel formato compatto. Con \(C\) canali e frequenza di campionamento \(f_s\), il solo payload richiede \(R=C f_s\cdot3\) byte al secondo. Cento canali a 48 kHz richiedono 14.400.000 byte/s, prima di intestazioni e altri carichi. Questo calcolo non certifica un disco: impedisce di sostituire una misura con una conclusione generale sugli SSD. La registrazione reale deve verificare carico concorrente, buffer e assenza di perdite sul sistema scelto.

Un blocco di \(B\) campioni a frequenza \(f_s\) dura \(T=B/f_s\) secondi: 256 campioni a 48 kHz durano 5,333 ms. È la durata di un blocco, non la latenza completa ingresso-uscita. Convertitori, code, driver e processori possono aggiungere ritardo; il percorso fisico deve essere misurato quando sarà disponibile l’interfaccia. Collegare Studio alla LAN non qualifica quel percorso e non richiede di registrare direttamente sul NAS.

## Riscontro conclusivo e criterio di arresto

Il controllo offline del 16 dicembre rilegge sei estratti per 1.097.301 byte e verifica le impronte del manifesto. Le verifiche degli archivi `build/esercizio-mixing-verificabile.zip` e `build/esercizio-mixing-ubuntu.zip` ricalcolano le misure dai WAV di schema 2: ripetizioni PCM identiche e misure isolate effettivamente ricalcolate su entrambi. Sono archivi già prodotti e qualificati in MS-394/402, non nuove esecuzioni dei dispositivi reali. Comandi e limiti del verificatore restano nella [procedura del banco](README.md#esercizio-su-fader-ed-eq).

Il criterio di questa fase è soddisfatto: selezione identificata, copertura dichiarata, principi collegati a misure ripetibili e file consegnati rileggibili. Non rimane un altro lotto da aprire per implicazione. Registrazione con microfoni, ascolto qualificato, latenza reale, interfaccia e controllo PC/Pi sono ancora sospesi nelle rispettive pendenze. Si riaprono per una prova concreta con l’hardware disponibile, senza richiedere un tutor.
