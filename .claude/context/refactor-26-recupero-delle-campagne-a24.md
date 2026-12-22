---
generated-from-branch: main
generated-date: 2026-12-22
last-verified-commit: e1e31b88a6eaaaaac4d6dd1a5f29d32452f02cad
covers-paths:
  - tools/test_collaudo_a24.py
  - tools/collaudo_a24.py
  - tools/campo_vicino.py
  - tools/raccordo_acustico.py
  - docs/70-realizzazione/70c-somma-campo-vicino.md
---

# Ripetere le campagne dalle evidenze del collaudo A24

La prova precedente partiva da una curva vicina già costruita e concatenava al collaudo una campagna diretta. MS-424 aggiunge la prova delle due campagne, dalla misura separata di woofer e condotto fino al recupero del dataset che il collaudo ha effettivamente letto.

## Fissare una risposta diversa per ciascuna cassa

La fixture impone pressioni in rapporto uno a due e raggi nello stesso rapporto. Con peso del condotto pari a un mezzo, i contributi hanno la stessa ampiezza a parità di fase. Il guadagno del raccordo compensa 6 dB fissati dalla fixture. La sinistra ha livello 0 dB e fase 0 gradi, mentre la destra ha 1 dB e 20 gradi. Entrambe soddisfano la tolleranza della risposta diretta sul bersaglio comune. Questa scelta permette al confronto dei dati di scoprire che una cassa è stata sostituita con l'altra anche quando il verdetto generale resta verde.

## Dove inizia il ricalcolo

`collaudo_a24.py` ricostruisce il suo rapporto dai dataset diretti, dagli sweep alla scrivania e dalle dichiarazioni. Gli allegati passano per `read_input` e vengono conservati nello ZIP. Il loro contenuto è disponibile al recupero e ciascun produttore deve ancora ripetere la propria derivazione. Nel test si apre lo ZIP dopo aver spostato la cartella originale e si ripristinano i soli allegati dichiarati dalla fixture. Poi si ricalcolano bundle e raccordo, confrontando ciascuna curva risultante:

```python
blob = (dataset / row["path"]).read_bytes()
self.assertEqual(blob, archive.read(base + row["path"]))
curve = np.loadtxt(io.BytesIO(blob))
np.testing.assert_allclose(curve[[0, -1], 0], [60, 20000])
np.testing.assert_allclose(curve[:, 1], level, atol=1e-10)
np.testing.assert_allclose(curve[:, 2], phase, atol=1e-10)
```

Il confronto dei byte misura la ripetibilità della produzione con lo stesso ambiente. Le attese di frequenza, livello e fase misurano il significato della risposta e i due esemplari. I dataset ricostruiti conservano le cinque direzioni ciascuno, con il riferimento di livello comune dichiarato.

## Controprove e limite del verdetto

Con la copia della campagna sinistra al posto della destra il collaudo e il suo ricalcolo restano validi. Il ricalcolo della campagna destra dai propri allegati produce curve diverse dalle archiviate e fa fallire la prova. Con il file del condotto destro escluso dall'elenco degli allegati il collaudo può ancora ripetere il rapporto. Il lettore autonomo del bundle vicino rifiuta il recupero, perché il suo inventario richiede quell'ingresso. I due guasti sono stati inseriti su copie della fixture, durante la stessa qualifica delle quindici prove A24.

Il caso applica la prova di integrazione prescritta da prove-che-misurano e il recupero dal perimetro esatto di L-029, già recepita nel template. La [procedura di consegna](../../docs/70-realizzazione/70c-somma-campo-vicino.md#consegna-delle-due-casse-e-recupero-dallo-zip-a24) indica quali allegati servono. La qualifica riguarda l'elaborazione sintetica su file. L'acquisizione, la calibrazione e la verifica degli esemplari mantengono le dipendenze in PA-014.
