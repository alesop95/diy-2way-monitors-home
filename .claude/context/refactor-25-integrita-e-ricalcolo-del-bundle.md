---
generated-from-branch: main
generated-date: 2026-12-22
last-verified-commit: 0e6b126c6661b7ebe6eb7e7554dbd38ccd8b1b2d
covers-paths:
  - tools/campo_vicino.py
  - tools/test_campo_vicino.py
  - docs/70-realizzazione/70c-somma-campo-vicino.md
---

# Conservare gli ingressi e poter ripetere la derivazione

MS-422 archiviava gli originali della somma vicina e le loro impronte. Il comando `--check` richiedeva ancora la cartella di acquisizione: dopo una consegna o un recupero, i dati potevano esserci tutti senza un ingresso autonomo per ricostruire il risultato. MS-423 completa quel percorso nel modulo esistente, senza introdurre un altro formato di archivio.

## Due domande con due prove

`verify_bundle` controlla che inventario, impronte e metadati decisivi siano coerenti. Non ricostruisce le curve. La prova dedicata sostituisce sia `build_bundle` sia la creazione dei temporanei con errori: la verifica deve ancora riuscire. Un ingresso alterato con tutte le impronte aggiornate mostra il limite della conclusione. I file possono essere coerenti fra loro pur conservando una somma vecchia.

`replay_bundle` parte dalla verifica e usa soltanto gli ingressi archiviati:

```python
report, files = _verified_bundle(directory)
if 'source_manifest' not in report:
    raise ValueError('Bundle precedente senza identità del manifesto sorgente: solo verifica disponibile')
```

La guardia precede ogni temporaneo. Il campo additivo `source_manifest` identifica il manifesto da ripristinare, anche quando altre curve hanno estensione JSON o stanno in sottocartelle. I bundle precedenti restano verificabili; il programma non deduce quale ingresso avviare.

Il ricalcolo ripristina gli ingressi in una cartella isolata, chiama lo stesso `build_bundle` della creazione e confronta tutti i file risultanti. Esclude soltanto la formattazione del manifesto delle impronte. Le impronte del codice e la versione di NumPy appartengono al rapporto riprodotto: richiedere identità dei byte rende esplicito il limite rispetto a un confronto numerico fra versioni diverse.

## Il percorso viene validato prima di leggerlo

Il lettore valida nomi relativi, collisioni senza distinzione di maiuscole, schema e formato delle impronte prima di leggere i membri. L'inventario non segue collegamenti simbolici o reparse point, controlla anche le directory e rifiuta membri speciali. Solo dopo confronta file presenti e dichiarati e legge i byte. Un nome esterno viene respinto prima di raggiungere il file sentinella o creare temporanei. La verifica del metadato di collegamento è simulata, senza dipendere dai privilegi Windows.

## Una controprova deve isolare la causa

La prova centrale cambia la pressione del woofer, aggiorna impronta dell'ingresso, rapporto e manifesto, conservando il risultato precedente. `verify_bundle` passa, `replay_bundle` fallisce. Il produttore delle impronte della prova usa `hashlib` e la serializzazione esplicita, senza chiamare il sigillatore di produzione. Un controllo separato dimostra che risigillare il rapporto invariato non cambia i suoi byte e consente ancora il ricalcolo: il fallimento dell'ingresso alterato non dipende da una formattazione diversa.

La suite ha 41 prove, con 27 casi precedenti mantenuti una sola volta. Le undici nuove prove iniziali falliscono prima dell'implementazione; tre casi ulteriori coprono indipendenza del verificatore, serializzazione e manifesto nominato. Due mutazioni su copie causano due fallimenti quando il ricalcolo viene omesso e un fallimento quando viene ignorata un'impronta. Il banco CLI rimuove soltanto gli originali fittizi e verifica che la consegna rimanga identica.

La scelta applica la verifica di non vacuità prescritta dalla skill prove-che-misurano e L-012, già recepita nel template. Le ricevute sono in `_notes/ripresa-campo-20261222`. La [guida 70c](../../docs/70-realizzazione/70c-somma-campo-vicino.md) conserva comandi e codici di uscita. Acquisizioni fisiche, tutor e pubblicazione del template mantengono i rispettivi rinvii e responsabili.
