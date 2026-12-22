# Scheda di montaggio e collaudo A24

Modello da compilare nel livello privato dopo la riapertura delle verifiche fisiche. La [sequenza di montaggio e collaudo](70-realizzazione-e-verifica.md) definisce i passi e i criteri. Lasciare «non eseguita» fino a una prova con data, condizioni, criterio ed evidenza. Nella copia privata si possono annotare identificativi degli esemplari e dei dispositivi.

| Fase | Esito | Revisione o evidenza | Responsabile e data |
|---|---|---|---|
| A. Scelta e preventivo | Non eseguita | | |
| B. Prova a secco e montaggio | Non eseguita | | |
| C. Cablaggio scollegato | Non eseguita | | |
| D. Banco elettrico | Non eseguita | | |
| E. Acquisizione e taratura | Non eseguita | | |
| F. Verifica finale | Non eseguita | | |

## A-B. Dalla distinta al mobile

Per la prima prova sulla Stagecaptain, segnare due posizioni simmetriche a partire dai bordi del ripiano. Usare la spina e il cavo effettivi nei circa 11 cm già riscontrati per lato. Registrare per ogni fianco se innesto, sgancio e curva del cavo restano liberi con il ripiano a filo parete. Rilevare una quota nuova dove compare un'interferenza. [Tavola e quote nominali](69a-discesa-cavi-st120.md#discesa-dai-due-fianchi-esterni-a-filo-parete).

| Campo | Dato o prova |
|---|---|
| Posizione della presa, spazio laterale al ripiano e discesa del cavo L/R | |
| Innesto e sgancio a secco con spina e cavo in posizione, L/R | |
| Spazio di appoggio reale, sagoma del ripiano, larghezza disponibile per lo schermo | |
| Sigle effettive di driver, connettori, finali e alimentatori | |
| Tavola approvata, revisione, data, tolleranze e autorizzazione | |
| Sezione, guaina e lunghezza dei cavi, percorso e ansa di servizio | |
| Misure a secco: diagonali, profondità, incassi e punti di appoggio | |
| Fissaggi, tenuta, giunzioni, estrazione della piastra e corridoio HF | |

## C. Continuità delle coppie indipendenti

| Via | Uscita UMC1820 | Ingresso finale | Coppia e poli | Continuità e polarità |
|---|---|---|---|---|
| Woofer L | L05 | V3 LF L | P05 → cassa L 1+/1- | |
| Tweeter L | L06 | V3 HF L | P06 → cassa L 2+/2- | |
| Woofer R | L07 | V3 LF R | P07 → cassa R 1+/1- | |
| Tweeter R | L08 | V3 HF R | P08 → cassa R 2+/2- | |

Registrare prova dei sei abbinamenti fra contatti distinti per cassa e verifica dal telaio. Allegare lettura a puntali corti, fondo a puntali aperti e stato dei due capi. Per le linee TRS-RCA indicare D/I, terminazione, esito dei tre contatti e riferimenti ai file di prova.

## D. Banco elettrico

Compilare una copia della tabella per ogni combinazione di host, ingresso e frequenza di campionamento. Allegare matrice quattro per quattro delle tensioni sulle quattro uscite a ogni stimolo. Annotare stimolo, banda, impostazioni dello strumento, portate differenziale e di modo comune, risoluzione, limiti termici, durata e rumore di fondo.

| Coppia | Carico e potenza ammessa | Livello rilevato e guadagno | Limite operativo concordato e relativo fondamento | Traccia |
|---|---|---|---|---|
| P05 | | | | |
| P06 | | | | |
| P07 | | | | |
| P08 | | | | |

| Prova | Evidenza e criterio di passaggio | Esito |
|---|---|---|
| C-01 D/I | Risposta a pari livello ricevuto, rumore, eventuale ronzio e margine prima del clip | |
| Identità e clock | Host USB attivo, linea selezionata, rate e rilettura della mappa | |
| Cuffie 3/4 | Percorso a banda intera indipendente e livello annotato | |
| Protezioni | Passa-alto HF, margine elettrico e protezione locali coerenti con la catena | |
| Mute e arresto | Transitorio, livello a regime, volume iniziale e segnali sulle quattro coppie | |
| Guasti | Perdita clock, sorgente o servizio e nuova preparazione esplicita | |

## E-F. Acquisizione e consegna

Per ogni direzione o posizione riportare due curve acquisite con riferimenti comuni. Duplicare la riga per gli esemplari e le direzioni effettive. Allegare `.mdat`, calibrazione, curve e impostazioni REW. Indicare quali elementi e filtri fossero già inseriti nella catena. Una curva simulata va riconoscibile dal relativo rapporto.

Collegare lo [ZIP di collaudo del profilo](70-realizzazione-e-verifica.md#rapporto-acustico-e-archivio-di-un-profilo) con il rapporto dei diffusori e gli sweep alla scrivania. Annotare l'esito di `--verify` e, alla consegna definitiva, di `--replay`.

| Esemplare e direzione | Distanza e finestra | Eccitazione e riferimento di tempo | Banda e qualità valide | File e impronte |
|---|---|---|---|---|
| Woofer e tweeter a pari posizione | | | | |
| Misura diretta combinata | | | | |
| Estensione nel basso, se necessaria | Banda comune e frequenza di raccordo | Livello e ritardo applicati | Banda coperta dopo il raccordo | Sorgenti e curva composta |
| Punto di ascolto, canale e posizione del microfono | | | | |

### Campo vicino e raccordo nel basso

Preparazione documentale MS-420 del 21 dicembre 2026; acquisizioni non eseguite. Il [lotto sulle fonti](../../research-vault/nearfield-raccordo/brief.md) deriva il peso per raggio e ne dichiara i limiti. Per ogni woofer e condotto conservare una riga separata e le risposte complesse originali. Nel modello a basso ka di AN 38 il peso è la radice del rapporto delle superfici efficaci; sommare i soli livelli o riallineare indipendentemente i picchi degli impulsi perde la fase necessaria alla ricostruzione.

| Dato da conservare | Valore ed evidenza |
|---|---|
| Radiatore, superficie efficace e fonte del valore; raggio equivalente e unità | |
| Microfono: asse, distanza dalla superficie, escursione e margine meccanico verificati | |
| Eccitazione e guadagni comuni, filtri presenti, riferimento temporale preservato | |
| Risposta complessa di ciascuna sorgente, cammini fino al punto comune e correzioni applicate | |
| Banda valida per ciascuna misura: ka, rumore, flusso al condotto e ripetibilità | |
| Geometria e convenzione di radiazione; distanza della risposta lontana | |
| Finestra prima delle riflessioni e banda valida della misura lontana | |
| Sovrapposizione valida, livello e ritardo del raccordo, residuo fra le curve | |
| File grezzi, somma, curva composta e impronte; esito del confronto indipendente | |

Il limite ideale $ka=1$ è un controllo preliminare, non certifica la banda reale. Se non esiste una sovrapposizione valida fra le due acquisizioni, fermare il raccordo e rivedere la misura. Il valore predefinito 400-500 Hz di AN 39 non fissa quello di A24. Sorgenti lontane fra loro o su facce diverse richiedono un modello geometrico appropriato; la conversione ideale semispazio/spazio intero non sostituisce la diffrazione del mobile. [Fonti e pagine verificate](../../research-vault/nearfield-raccordo/sources.md).

### Consegna finale

Dal 21 dicembre, MS-422, la [somma in campo vicino su file](70c-somma-campo-vicino.md) prepara la curva equivalente da sorgenti separate. Conservare il suo bundle prima di usarne l'esportazione nel raccordo e riportare esito, banda effettiva, pesi e riferimento. La disponibilità del programma non cambia gli esiti delle acquisizioni non eseguite.

| Voce finale | Dato o prova |
|---|---|
| File di calibrazione individuale EMM-6, corrispondenza con lo strumento e caricamento verificato | |
| Profilo approvato, hash, frequenza, latenza e margine per via | |
| Destinazione dei due preset, limiti e protezione HF | |
| Autonomia con PC spento e stati di arresto/ripartenza | |
| Risposta diretta: bersaglio, riferimento comune, asse e ±10° nei due piani, scostamento e banda coperta | |
| Risposta in ambiente: bersaglio dichiarato, posizione centrale e posizioni vicine, ripetibilità e scostamento per canale | |
| Esiti fuori specifica, interventi e prova da ripetere | |
| Cartella della consegna con disegni, distinta, misure, profili e rapporti | |
