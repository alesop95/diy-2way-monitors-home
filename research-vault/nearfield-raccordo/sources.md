# Fonti del lotto MS-420

Controllo al 21 dicembre 2026. Identità bibliografica, esemplare e lettura rimangono distinti. PDF locali ignorati da Git; [manifesto dei byte](../papers/manifest.json).

| Fonte primaria | Riscontro e copertura effettiva | Uso |
|---|---|---|
| D. B. Keele Jr., *Low-Frequency Loudspeaker Assessment by Nearfield Sound-Pressure Measurement*, JAES 22(3), 154-162, aprile 1974. [Editore](https://aes.org/publications/elibrary-page/?id=2774), [autore](https://dbkeele.com/assessing-low-frequency-loudspeakers-nearfield-measurements/) | Metadati incrociati con [OpenAlex W1523515104](https://openalex.org/W1523515104); DOI non presente nel record, retrazione non segnalata al controllo. Lettura parziale del facsimile: pp. 154-156 e 160-161; immagini controllate per formule, geometria e rapporto dei radiatori. | Portata, pressione, distanza e peso per raggio. [Scheda](../paper/keele1974low.md). |
| Klippel, AN 38, *Near Field Measurement of Systems with Multiple Drivers and Ports*, rev. 1.1, aggiornamento 30 novembre 2012. [PDF del produttore](https://www.klippel.de/wp-content/uploads/2012/12/AN_38_Nearfield_Measurement_with_Multiple_Drivers_-and_Ports2.pdf) | Testo delle tre pagine e controllo visivo della formula a p. 2. | Somma complessa, fase totale e limiti. |
| Klippel, AN 39, *Merging Near and Far Field Measurements*, rev. 1.0; ultimo aggiornamento dichiarato 19 dicembre 2022. [PDF del produttore](https://www.klippel.de/wp-content/uploads/2014/01/AN_39_Merging_Near_and_Farfield_Measurements.pdf) | Lettura mirata: pp. 1-4, §4 a p. 6 e dati editoriali a p. 7; immagini controllate pp. 2 e 7. Procedura opzionale LPM di p. 5 non adottata né qualificata. Il 2014 nel percorso URL non viene assunto come data dell'esemplare. | Raccordo e limiti; punto di cancellazione distinto dalle misure separate. |
| C. J. Struck e S. F. Temme, *Simulated Free Field Measurements*, JAES 42(6), 467-482, 1994. [Editore](https://aes.org/publications/elibrary-page/?id=6937) | Lettura parziale precedente del 3 dicembre: §6, pp. 474-476. Copertura invariata in questo lotto. | Banda condivisa, livello, ritardo e dati originali. [Scheda precedente](../paper/struck1994freefield.md). |

## Esemplari distinti di Keele

Il [facsimile acquisito dall'archivio pubblico Pearl-Hifi](https://pearl-hifi.com/06_Lit_Archive/14_Books_Tech_Papers/Keele_D_B/LF_Near-field_Measurement.pdf) contiene nove pagine, 833.892 byte; SHA-256 `0f1c8ecc3c5aeb08343dd9111ad679fcba1b46671e2ff00157e13b2324e31f36`. Intestazioni, impaginazione e dati bibliografici corrispondono all'articolo pubblicato. Il corpo è una fonte primaria riprodotta da un archivio terzo; le sintesi del sito non sono usate come prova.

L'esemplare inventariato su J conta invece 1.498.241 byte, SHA-256 `51693fb2cd899f46b4f1f42f2f63370bc5c5b670c0fa9baa8f6a8dba198015c4`. Non è disponibile per il confronto: il nuovo facsimile non ne certifica i byte o la copertura di lettura. Il preprint del 1973, SHA-256 `748b2a1549149dd3e2eb1afdb636f79a6d58177d98fe85a84a0ccc160fbf782d`, rimane distinto dall'articolo del 1974. Mirror e scheda preliminare storica guidano la ricerca senza diventare lettura integrale.

Il vecchio host xlrtechs non ha risposto entro il limite di connessione. HTML pubblico dell'autore e pagina AES consultati per i metadati; nessuna credenziale usata. Le copie Klippel provengono dal produttore. Ricevute HTTP, risposta OpenAlex e calcolo ripetibile restano nel livello privato del lotto.
