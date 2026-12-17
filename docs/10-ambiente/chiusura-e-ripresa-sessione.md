# Chiusura e ripresa dopo la pulizia della sessione

Il 17 dicembre 2026 il proprietario ha chiesto di chiudere questa conversazione, pulire gli store secondo il template e ripartire conservando integralmente documentazione e stato. La chiusura del 16 dicembre è riscontrata nel commit `4f99da9`: 51 file, albero pulito e riferimento locale in pari con origin al controllo successivo. Lo sviluppo locale del piano fino alla rete di casa è consegnato; il tutor e le verifiche fisiche restano sospesi.

## Che cosa conserva ogni livello

La memoria versionata descrive il risultato e il prossimo passo. Il registro operativo e la timeline conservano decisioni, prove e ritiri. Il livello privato del progetto conserva le evidenze e, su questa richiesta esplicita, la copia integrale della conversazione disponibile. Questi file restano nel progetto e non vengono cancellati dal wipe degli store degli agenti. Un clone Git, da solo, non contiene il livello privato: la sua conservazione esterna rimane in PA-042.

La copia JSONL compressa è confrontata byte per byte dopo la decompressione. La ricevuta distingue una fotografia preliminare dalla copia effettuata dopo il messaggio finale di consegna. L'archivio conserva anche gli output e le correzioni presenti nel log disponibile; non ricostruisce eventuali dati che non vi siano mai stati scritti. Il caso del vecchio thread indisponibile resta documentato in MS-400, senza una causa accertata per il passaggio in sola lettura.

## Sequenza qualificata e chiusura da eseguire

Sono stati eseguiti il controllo di ripresa, il confronto con il template, l'audit delle adozioni e le prove dell'archiviazione. La prima fotografia conserva 54.495.001 byte e 8.873 record JSONL validi. Undici prove coprono le condizioni di successo e di rifiuto. Il comando senza modalità preliminare rifiuta il log reale mentre manca ancora il messaggio finale. La verifica della copia può essere ripetuta anche dopo la rimozione della sorgente.

Il comando privato di accompagnamento è consegnato nella cartella di chiusura indicata dal file di ripresa. La sua anteprima non effettua commit, push o wipe. Con applicazione esplicita, il proprietario lo avvia in un secondo terminale dopo la risposta finale: prima salva e verifica la conversazione, poi attende che il proprietario chiuda la sessione e rientri dal launcher. L'uscita consente la pulizia ordinaria. Il comando prosegue con la chiusura canonica dell'allineamento limitata a questo progetto, poi con la normale chiusura del progetto e le sue conferme. Nessuna cancellazione forzata dello store attivo.

Commit, push e pulizia finale restano operazioni del proprietario. La loro riuscita va riscontrata dall'albero pulito e dai riferimenti, senza dedurla dal messaggio preparato. La registrazione dell'impronta avviene dopo i commit attraverso la chiusura ordinaria. La nuova sessione si apre dal launcher di macchina; il primo messaggio è `/riprendi` per Claude oppure `$riprendi` per Codex. La skill verifica l'impronta prima di leggere il prompt privato.

## Allineamento e limiti del controllo

La consegna dei modelli usa il commit pubblicato `db8c4ce` del template. I lavori non pubblicati nella sua cartella restano separati. Le nuove voci della matrice di parità sono integrate conservando la voce normativa del progetto; profilo sospeso del tutor, registro operativo e configurazione effettiva dei link sono mantenuti. I conflitti originali sono archiviati con impronte prima della risoluzione. La chiusura dell'allineamento precede quella dei file propri del progetto, per rispettare il presidio del perimetro.

Le lezioni L-023-L-027 e la correzione dell'importazione inutilizzata nel registro delle consegne sono riportate alla fonte canonica. La loro pubblicazione resta una chiusura manuale del template, con un perimetro dedicato che conserva i lavori concorrenti. L'audit delle vulnerabilità all'apertura restituisce rapporto assente: questo è un limite esplicito, non un esito di sicurezza favorevole. Non sono stati verificati nuovamente host, immagini o macchina remota.

## Problemi incontrati

Il 17 dicembre il confronto ha prodotto quattro conflitti. La causa era la presenza di contenuti specifici del progetto e della nuova matrice pubblicata. Sono state conservate le tre istanze locali e fuse le voci comuni e nuove della matrice, poi registrate le firme con lo strumento canonico. Le copie di conflitto restano nel livello privato, senza entrare nel commit.

Lo stesso giorno il controllo del template ha rilevato un'importazione `sys` inutilizzata in `consegne-progetto.py`. Il file coincideva con il contenuto pubblicato e l'albero sintattico non usava quel nome. Rimossa soltanto l'importazione nelle due copie, il controllo statico mirato passa. Le altre modifiche non pubblicate del template sono conservate.

Il 17 dicembre il proprietario pubblica l’allineamento in ae0197a, ma la successiva chiusura del progetto si ferma su due Markdown privati. Sintomo: md-unwrap vuole unire la frase introduttiva alla riga di comando. Causa: il produttore aveva scritto quella riga come prosa dopo il preflight verde. Rimedio: blocco di codice nel produttore e nei due artefatti, controllo dei testi effettivi e ripetizione del preflight dopo l’ultima scrittura. Il commit riuscito e la copia finale precedente sono conservati. La nuova copia della conversazione deve comprendere anche il guasto e la correzione prima della nuova uscita.
