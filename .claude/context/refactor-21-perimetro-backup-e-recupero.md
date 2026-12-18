---
generated-from-branch: main
generated-date: 2026-12-18
last-verified-commit: 01feb583eb4c84f10b6a92acb7202670ce65b66f
covers-paths:
  - tools/backup_ricerca.py
  - tools/test_backup_ricerca.py
  - config/backup-privati.json
---

# Il perimetro del backup e la prova del recupero

Il piano della ricerca conosceva sei cartelle e selezionava i file per estensione. Quel contratto funzionava per una biblioteca, ma non rappresentava le configurazioni private: alcune hanno la stessa estensione di molti file estranei, una non ha estensione. Selezionare tutti i JSON e i testi di `_notes` avrebbe ampliato la copia senza una decisione sul suo contenuto. Aggiungere soltanto un archivio alla cartella di destinazione non avrebbe spiegato che cosa era stato salvato.

## Nominare i file e usare lo stesso confine al recupero

Il piano v2 aggiunge due proprietà al modello già esistente. Un gruppo con `file` elenca percorsi esatti, tutti richiesti; `Group.contains` li confronta per nome relativo e `scan` li legge direttamente. Un gruppo ricorsivo può invece dichiarare `minimo_file`: così una cartella rimasta vuota viene distinta da una selezione riuscita. Il piano v1 resta accettato, senza modificare il significato degli archivi precedenti.

Il controllo deve accompagnare il dato. `check_record` chiama lo stesso contratto di appartenenza durante la lettura del manifesto e verifica anche i minimi. La controprova inserisce nello ZIP un file estraneo con dimensione e SHA-256 corretti: il recupero viene comunque rifiutato, perché l’integrità dei byte e l’appartenenza al perimetro sono proprietà distinte. Togliere dal manifesto un intero gruppo deve ugualmente fallire, anche quando ciascun file rimasto è integro.

Il motore mantiene il divieto di scrivere dentro una cartella selezionata ricorsivamente. Per un gruppo di file nominati consente invece una sottocartella non selezionata: è ciò che permette di conservare il lotto sotto `_notes/backup-privati` senza includerlo nella propria sorgente. Una destinazione già presente rimane un errore.

## La prova che lascia gli originali al loro posto

Nei test gli originali fittizi vengono spostati dopo la creazione dell’archivio: il recupero deve riuscire comunque. Sui dati reali il collaudo usa una CLI copiata in una cartella isolata e le passa sorgente e piano esterno inesistenti. Non occorre toccare gli originali per dimostrare l’indipendenza del percorso di recupero.

La copia reale comprende quindici file e 104.084.881 byte. I quindici recuperati coincidono con il manifesto e con gli originali. Le quattro fotografie della conversazione conservate nei gzip sono poi verificate usando le loro ricevute, fino ai byte decompressi e al numero dei record. Le tre mutazioni isolate fanno cadere quattro prove; questo lega il verde alle guardie che dichiara di esercitare.

## Che cosa rimane da ottenere

Una copia e il recupero sullo stesso volume provano il procedimento, ma la perdita di quel volume colpirebbe entrambi. PA-042 conserva il trasferimento su deposito distinto e l’audit storico Git. Il proprietario ha potuto scegliere la destinazione dopo avere saputo il peso: circa 104 MB per lo ZIP e altri 104 MB per i file recuperati, con margine per i temporanei. L-029 porta al template il contratto della selezione; L-030 anticipa la misura del peso alla scelta della cartella.
