# Dati identificanti nei file pubblicabili

Regola sempre attiva, adottata esplicitamente il 14 dicembre 2026. Si applica ai file tracciati e ai nuovi file non ignorati, compresa la memoria. Le istruzioni di macchina vietano identificativi reali anche quando coincidono con l'autore dei commit.

Indirizzi delle macchine, MAC, account, caselle personali, nominativi privati e dati amministrativi riservati vivono nel livello privato ignorato. Nei documenti usare segnaposto tra parentesi angolari; per le procedure operative preferire alias SSH e variabili. I valori necessari all'esecuzione si compilano privatamente. Non pubblicare la corrispondenza tra un dato e il suo segnaposto, neppure per spiegare una correzione.

Restano citabili gli autori delle fonti pubbliche e i nomi pubblici dei prodotti. Listini pubblici e stime della distinta restano parte del progetto, con fonte, data e limiti; prezzi negoziati, fatture e dati bancari restano privati. Questa distinzione governa la revisione dei riscontri automatici.

`python tools/Test-Anonymization.py --quiet` controlla tutto il perimetro pubblicabile. La chiusura esegue questo comando, `--autotest` e le prove locali delle eccezioni. Il file `_notes/.anonymization-patterns.json` contiene i pattern effettivi ed è ignorato; se manca il controllo si ferma. La copertura dei nominativi dipende dall'elenco privato, non da un riconoscimento universale. Restano attivi anche `check-privato.py` e gli hook delle identità e dei segreti.

Le eccezioni locali in `riscontri_ammessi` richiedono file esatto, categoria, SHA-256 della riga intera e motivo verificato. Il digest riguarda categoria, percorso e contenuto completo separati da NUL. Cambiare testo o file richiede una nuova lettura. Non escludere cartelle del progetto per eliminare falsi positivi. I casi storici del pacchetto sono in `.claude/norme/anonymization.md`; i riscontri locali e la loro revisione stanno nel livello privato.

Se emerge un dato già pubblicato, correggere il contenuto corrente, conservarne privatamente mappa e sostituzione e registrare una pendenza separata per la storia. Non riscrivere la storia, modificare accessi remoti o pubblicare automaticamente. La scansione dei testi non certifica PDF, immagini, archivi o altri binari esclusi dal riconoscitore.
