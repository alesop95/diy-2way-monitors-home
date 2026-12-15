# Controllare i collegamenti citati nel progetto

Il controllo confronta gli indirizzi nei file tracciati con i registri delle fonti e segnala quelli non classificati. La chiusura lo esegue senza rete quando trova `tools/verifica-link-progetto.json`. Il consumatore viene dal pacchetto `verifica-link`; non richiede librerie o server aggiuntivi.

```powershell
python -B tools/verifica-link-progetto.py --check --senza-rete
python -B tools/test_verifica_link_progetto.py
```

La prima riga legge gli indirizzi in esercizio. La seconda esegue controprove sulla configurazione reale con repository Git isolati e accesso alla rete impedito. Il riepilogo dichiara quanti file percorre e quanti indirizzi conosce dai registri. La configurazione conserva la lista delle fonti canoniche, dei registri bibliografici e degli elenchi di candidati già esistenti: un candidato noto mantiene il proprio stato di lettura e verifica.

## Che cosa misura

Un indirizzo classificato può essere una fonte letta, una fonte da verificare o un riferimento storico già censito. Il controllo non ne dimostra raggiungibilità, correttezza o lettura del contenuto. I metadati e la copertura rimangono nei registri delle fonti. La [mappa dei riferimenti](../90-riferimenti/fonti-progetto.md) conserva il proprio perimetro documentale; questo controllo comprende anche codice e istruzioni tracciate.

Il cammino ordinario usa l'indice Git: i file ignorati e quelli nuovi non ancora tracciati restano fuori dalla misura dichiarata. I modelli del template, i wrapper generati e il documento di riferimento importato hanno esclusioni esplicite nella configurazione. Le skill autoriali rimangono nel perimetro, comprese quelle aggiunte in futuro.

## Classificare un riscontro

Una fonte effettiva si censisce nel registro pertinente, conservando lo stato osservato. Un riferimento già presente in una scheda storica può essere registrato da riconciliare senza attribuirgli una nuova lettura. Un namespace XML, un endpoint locale, un indirizzo di scaricamento o un dato fittizio di prova può essere una non fonte: la decisione richiede motivo e file d'uso esatti.

Il registro delle non fonti vive in `_notes/fonti/link-non-fonti.json`, ignorato da Git. Ogni voce dichiara l'indirizzo, `motivo` e `solo_in`; non sono ammessi prefissi di dominio nella configurazione di questo progetto. Lo stesso indirizzo scritto in un documento diverso riemerge, così come un indirizzo nuovo nel file già ammesso. La conservazione del registro privato accompagna quella delle altre configurazioni locali; una copia del solo repository non lo contiene. Se manca, le controprove falliscono e i riferimenti tecnici tornano da classificare.

## Riscontri del 14 dicembre 2026

La prima configurazione analizzava 482 file, conosceva 397 indirizzi da tre registri e ne segnalava 137 in 36 file. Collegando gli otto registri già presenti e includendo anche le skill, il perimetro cresce a 545 file: 502 indirizzi noti e 34 da classificare. Quattordici riferimenti già dichiarati nelle schede sono censiti da riconciliare, senza nuovi download o letture. Gli altri casi sono indirizzi tecnici o fittizi, con decisioni puntuali; una voce aggiuntiva riguarda il dato costruito dalla controprova stessa. Il controllo reale restituisce zero indirizzi non classificati e zero brevi irrisolti, con 516 indirizzi noti. Questi conteggi riguardano i file tracciati prima del commit di questa lavorazione.

La prima prova sulla bozza rileva che il prefisso di tutte le skill nasconde anche un file autoriale nuovo. Una fixture successiva che attraversava tutti i file leggeva anche il registro privato come documento: viene sostituita da veri repository Git isolati, mantenendo ignorato `_notes/`. Le sette controprove passano sul consumatore e sulla configurazione effettivi. Le 37 prove interne del pacchetto passano separatamente; non sostituiscono il collaudo della configurazione locale.

Il progetto mantiene nel livello privato configurazioni provate, rapporti, classificazioni e ricevute del gate. Le lezioni generali sono riportate nel template canonico; le ricevute distinguono modifiche preparate e pubblicazione manuale.
