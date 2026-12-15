# Adozione locale di verifica-link

Obiettivo approvato il 14 dicembre 2026: confrontare gli indirizzi citati nei file tracciati del progetto con i registri delle fonti, senza rete nella chiusura. Nessuna installazione di librerie o servizi. L'autorizzazione comprende adozione e collaudo; non attribuisce letture nuove ai riferimenti censiti.

## Perimetro e responsabilità

`tools/verifica-link-progetto.py` è una copia del consumatore del pacchetto, mantenuta identica alla fonte locale del template. `tools/verifica-link-progetto.json` dichiara registri, copie generate escluse e percorso del livello privato. Il registro privato delle non fonti usa indirizzi esatti, motivo e file ammessi; non ammette eccezioni per dominio. Le fonti effettive conservano identità e stato nei registri esistenti.

`tools/test_verifica_link_progetto.py` interroga il consumatore con la configurazione reale e fixture isolate, impedendo ogni chiamata di rete. La chiusura ha già il richiamo condizionale al verificatore quando trova la configurazione; le controprove locali entrano nei controlli del progetto. La guida operativa conserva uso e limiti. Memoria, registro operativo, catalogo e mappa delle fonti descrivono l'esito osservato.

## Sequenza verificabile

1. Misurare la bozza sul repository e ricostruire i registri già presenti; non confondere indirizzo noto con fonte letta.
2. Scrivere e far fallire le controprove sulla bozza: una skill autoriale nuova deve essere scandita; una non fonte tecnica deve essere ammessa solo nel file previsto.
3. Collegare i registri effettivi, classificare ogni residuo e istanziare il consumatore senza modificarne l'algoritmo.
4. Eseguire le prove interne del pacchetto e le controprove sulla configurazione reale; verificare anche la CLI in esercizio.
5. Reintrodurre su una copia la soppressione indiscriminata dei documenti o delle skill: le controprove pertinenti devono tornare rosse. Verificare che gli originali non cambino.
6. Aggiornare stato e consegna, eseguire i controlli previsti e lasciare commit, push e deploy all'utente.

## Limiti da conservare

Il consumatore ordinario scandisce i file già tracciati da Git, non tutti i file privati o non tracciati. Le fixture delle controprove usano veri repository Git isolati e conservano ignorato il registro privato delle non fonti. La prima fixture con scansione indiscriminata dei file leggeva anche quel registro come documento e produceva falsi riscontri: il collaudo mantiene la selezione effettiva del consumatore. Il controllo classifica indirizzi: non verifica disponibilità web, contenuto, citazioni o copertura della lettura. I registri bibliografici includono anche candidati e riferimenti da riconciliare, che mantengono il proprio stato.
