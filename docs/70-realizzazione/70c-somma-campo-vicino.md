# Sommare woofer e condotto prima del raccordo

MS-422, 21 dicembre 2026. Lo strumento [campo_vicino.py](../../tools/campo_vicino.py) costruisce una risposta vicina equivalente dalle curve separate delle sorgenti. Il [metodo verificato in MS-420](../../research-vault/nearfield-raccordo/brief.md) ne deriva pesi e ipotesi. Le misure fisiche rimangono non eseguite.

## Ingressi e quantità ricostruita

Le sorgenti condividono eccitazione, origine temporale e riferimento geometrico del modello compatto. La fase resta quella delle acquisizioni: il programma non riallinea i picchi e non interpola griglie diverse. Il riferimento della normalizzazione è una sorgente nominata, così cambiare l'ordine dell'elenco non cambia il significato dei pesi.

Per il pistone ideale a basso ka la portata è proporzionale al prodotto fra raggio e pressione vicina. La somma equivalente usa quindi il rapporto dei raggi, cioè la radice del rapporto delle superfici. Le superfici sono espresse in metri quadrati. Il risultato è riferito al campionamento vicino della sorgente scelta; non è il livello assoluto a un metro. Il successivo raccordo conserva allineamento e banda condivisa con la misura lontana, senza dedurre una correzione della diffrazione.

Il [manifesto sintetico](../../data/campo-vicino-demo/manifest.json) è un esempio completo dello schema `speaker-nearfield-sum-1`.

| Campo | Significato |
|---|---|
| `data_kind`, `level_unit`, `references` | Origine degli ingressi, unità e dichiarazioni sui riferimenti comuni |
| `reference_source` | Identificatore della sorgente che normalizza la risposta equivalente |
| `c_m_s`, `analysis_band_hz` | Velocità del suono dichiarata e banda richiesta |
| `max_gap_octaves`, `minimum_coherence` | Risoluzione massima ammessa e soglia della coerenza, quando presente |
| `sources[].id`, `path`, `format` | Identificatore univoco, file relativo alla cartella del manifesto, formato già gestito dal parser del progetto |
| `surface_m2`, `surface_basis` | Superficie efficace e provenienza del valore |
| `microphone_distance_m`, `position_basis` | Distanza dalla superficie e motivazione del posizionamento |
| `valid_range_hz` | Banda dichiarata valida per quella sorgente |

La banda richiesta deve essere coperta dagli ingressi e dalle rispettive dichiarazioni di validità. Deve rispettare il limite ideale ka=1 di ogni sorgente; la distanza relativa non supera 0,11 raggi equivalenti. Il peso deriva dal limite alla superficie: il programma non corregge la distanza finita né stima l'errore del cono reale. Questi controlli rendono esplicite le ipotesi, senza certificare l'accuratezza fisica. Il file esportato contiene solo campioni nella banda richiesta; `output_band_hz` ne riporta gli estremi effettivi. Una richiesta che comincia fra due frequenze può quindi produrre una banda più stretta.

I formati con coerenza vengono confrontati con la soglia dichiarata; nei file senza quel dato il rapporto conserva `null`. L'assenza non viene trasformata in una coerenza misurata. La griglia di tre punti e la soglia 0,9 dell'esempio appartengono al banco sintetico e non fissano una procedura di acquisizione A24.

## Creazione e verifica

Da un PowerShell nella copia del progetto, scegliere una cartella nuova per il rapporto. L'esempio usa soltanto dati sintetici versionati:

```powershell
cd (git rev-parse --show-toplevel)
$uscita = Read-Host 'Cartella nuova per il rapporto sintetico'
python -B -X utf8 tools/campo_vicino.py --manifest data/campo-vicino-demo/manifest.json --out $uscita
if ($LASTEXITCODE -ne 0) { throw 'Elaborazione non completata: leggere il motivo' }
python -B -X utf8 tools/campo_vicino.py --manifest data/campo-vicino-demo/manifest.json --out $uscita --check
```

Una destinazione esistente viene rifiutata. I percorsi di ingresso rimangono nella cartella del manifesto; identificatori, file e chiavi JSON duplicati sono respinti prima di sovrascrivere una mappa. Il controllo ricostruisce i file dagli originali e dal codice corrente: rileva modifiche, assenze, file inattesi e output segnalati come collegamenti simbolici.

Il bundle conserva manifesto e curve originali sotto `inputs/`, pesi e geometria nel rapporto, impronte degli ingressi e del codice e versione di NumPy. `sum.csv` contiene contributi complessi, somma, modulo e fase. Il rapporto distingue l'origine degli ingressi dalla ricostruzione numerica, marcata `simulated`; `hardware_qualified` e `physical_validity_verified` restano falsi.

## Verifica e ricalcolo dal solo bundle

Dal 22 dicembre 2026, MS-423, il rapporto identifica il manifesto sorgente nel campo `source_manifest`, relativo a `inputs/`. Lo schema resta `speaker-nearfield-sum-bundle-1`; il campo è additivo. Dopo aver copiato la cartella completa del bundle, questi comandi funzionano anche senza la cartella di acquisizione:

```powershell
cd (git rev-parse --show-toplevel)
$bundle = Read-Host 'Cartella del bundle da controllare'
python -B -X utf8 tools/campo_vicino.py --verify $bundle
if ($LASTEXITCODE -ne 0) { throw 'Integrità non verificata: leggere il motivo' }
python -B -X utf8 tools/campo_vicino.py --replay $bundle
```

`--verify` controlla schema, inventario completo, impronte degli ingressi e degli output e coerenza dei metadati che determinano stato ed esportazione. Rifiuta nomi esterni o ambigui, duplicati JSON, collegamenti simbolici e reparse point. Legge soltanto il bundle e non crea temporanei. `integrity_verified` descrive questi controlli; lo stato `data_status` rimane quello conservato nel rapporto.

`--replay` esegue prima la stessa verifica, ripristina in una cartella temporanea soltanto gli ingressi archiviati e ripete il calcolo dal manifesto nominato. Confronta esattamente ogni file rigenerato; del manifesto delle impronte ignora solo la formattazione. Il bundle rimane invariato. Il confronto esatto richiede lo stesso codice e la stessa versione di NumPy, registrati nel rapporto: un cambiamento può causare un rifiuto anche senza una differenza numerica. `replayed: true` conferma che il ricalcolo ha riprodotto i file.

I bundle precedenti, privi di `source_manifest`, conservano la verifica di integrità con `replay_available: false`. Il programma rifiuta il ricalcolo prima di creare temporanei e non sceglie un manifesto per nome o posizione. I nuovi modi non accettano `--out` o `--check`; entrambi restituiscono 2 in caso di rifiuto e 0 se il proprio controllo passa. Il precedente `--manifest ... --out ... --check` continua a ricostruire dagli originali, con codice 1 in caso di differenze.

La controprova modifica una curva archiviata e aggiorna tutte le impronte, lasciando vecchia la somma. L'integrità passa, il ricalcolo fallisce. Le impronte interne attestano coerenza dei byte; riferimenti fisici, origine dichiarata e qualifica hardware mantengono i limiti precedenti.

## Cancellazioni e raccordo

Se il modulo della somma non supera 1e-12 della somma dei moduli dei contributi, la fase di quel campione è indefinita. Il CSV lascia vuota la cella della fase; il limite di visualizzazione del modulo è -300 dB. La soglia è numerica e non rappresenta il rumore del microfono o l'incertezza della misura.

`near-equivalent.frd` viene esportato solo se la fase è definita in tutti i campioni usati. L'esito `undefined_phase` conserva il rapporto e i contributi, senza fornire al raccordo una fase inventata. Un'elaborazione o verifica integra può terminare con codice zero anche quando `exports_for_splice` è falso: il riepilogo distingue integrità ed esportabilità. Errori di ingresso o scrittura restituiscono 2; il precedente `--check` con differenze restituisce 1.

Per il [raccordo esistente](../../tools/raccordo_acustico.py), usare il file esportato nel campo `near.path` e la banda effettiva in `near.valid_range_hz`. Livello, ritardo e motivazione di `near_alignment` rimangono espliciti. La misura lontana deve condividere una banda valida, come richiesto dalla [scheda di acquisizione](70a-scheda-collaudo-a24.md#campo-vicino-e-raccordo-nel-basso).

## Riscontro del banco su file

Il [demo](../../data/campo-vicino-demo/README.md) usa raggi 0,10 e 0,05 m e pressioni vicine 1 e 2 in fase: peso 0,5 e somma 2, circa 6,0206 dB. Il caso indipendente con pressioni 1 e -2 verifica la cancellazione. Le copie alterate con peso per area o fase rimossa fanno fallire rispettivamente cinque e due prove del nucleo; l'originale resta invariato.

Il banco CLI concatenato al raccordo usa una curva lontana sintetica coerente, una normalizzazione nota e due campioni di sovrapposizione. Registra scarti massimi di 0 dB e 0 gradi e produce il dataset del raccordo. È un riscontro sul caso sintetico, senza estensione alla stanza o al prototipo. Le ricevute e il banco ripetibile sono nel livello privato del lotto MS-422.

MS-423 porta le prove a 41, mantenendo le 27 precedenti senza duplicarle. Il banco CLI verifica e ricalcola un bundle dopo aver rimosso i soli originali fittizi, confrontando le impronte prima e dopo. Due mutazioni su copie, ricalcolo omesso e impronta ignorata, producono rispettivamente due e un fallimento attesi. Il controllo dei collegamenti usa metadati simulati; nessuna creazione di link Windows è dedotta dalle prove. Ricevute e produttore in `_notes/ripresa-campo-20261222`.

## Consegna delle due casse e recupero dallo ZIP A24

Per poter ripetere il trattamento dopo aver archiviato la campagna, tenere sotto la cartella di `collaudo.json` un ramo per esemplare. In `direct.left` e `direct.right` indicare i due `dataset.json` prodotti dalle campagne. In `evidence` elencare, con percorsi relativi, tutti i file dei bundle del campo vicino e tutti i manifesti di campagna, i manifesti dei singoli raccordi e le curve lontane che questi usano. Ogni manifesto di raccordo punta al `near-equivalent.frd` del bundle relativo alla propria acquisizione. Conservare anche i riferimenti di livello e le correzioni impiegate.

Il [ricalcolo A24](70-realizzazione-e-verifica.md#rapporto-acustico-e-archivio-di-un-profilo) ripete il collaudo a partire dai dataset diretti e dalle misure alla scrivania. Gli allegati sono conservati come evidenze. Per verificare anche la produzione delle curve dirette, ripristinare i file di `inputs/` in una cartella separata, ricalcolare i bundle vicini con `--replay` e ripetere i raccordi in destinazioni nuove. Confrontare i dataset e le curve rigenerate con quelli archiviati nello ZIP.

MS-424 esercita entrambe le campagne con cinque direzioni per cassa. La fixture usa 0 dB e 0 gradi a sinistra, 1 dB e 20 gradi a destra, con riferimento comune di 0 dB relativo. Parte da pressioni separate di woofer e condotto, applica il raccordo fra 250 e 400 Hz e confronta i file rigenerati dallo ZIP, oltre ai livelli e alle fasi attese. Il banco usa dati sintetici per verificare la procedura di consegna.

Per ripetere soltanto il banco, dalla radice del progetto:

```powershell
cd (git rev-parse --show-toplevel)
python -B tools/test_collaudo_a24.py CollaudoA24Tests.test_recovers_both_complete_measurement_chains_from_the_a24_archive -v
```

Il test usa una cartella temporanea e la rimuove al termine. Nelle controprove la sostituzione del dataset destro con quello sinistro viene rilevata confrontando le curve dopo il recupero. L'assenza del file grezzo di un condotto viene rilevata nel ricalcolo del bundle vicino. I due casi conservavano un esito valido nel ricalcolo finale A24.
