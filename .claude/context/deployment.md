---
generated-from-commit: 850f2187ad02f8f5acfbc63cbc65f3102e2ed83b
generated-from-branch: main
generated-date: 2026-09-30
covers-paths:
  - .claude/context/deployment.md
  - docs/10-ambiente/veeam-agent-linux.md
last-verified-commit: 4f99da9e4e2429428a251a39b05c952215837f35
---

# Deployment

## Consegna Full Veeam, MS-428

La revisione locale della coppia VBK/VBM è provata su file fittizi. Il banco Linux senza rete verifica la consegna, incluso il riuso di una copia già pubblicata. L'ultima ricevuta di rilascio su Studio rimane MS-397, clone 7915d59. La copia e il recupero sul TrueNAS seguono la preparazione del server e l'accesso sulla rete di casa.

## Correzione del riscontro da console, MS-426

Per la prima LAN usare la CLI allineata dopo MS-426 o i comandi manuali. Verificata la lettura effettiva di MAC, IPv4 e gateway su iproute2 6.1.0 in container. La verifica del lease e dell'accesso SSH reale a Studio resta da svolgere durante PA-022.

## Riscontro locale della prima LAN, MS-425

La [procedura da console](../../docs/10-ambiente/arrivo-sulla-rete-di-casa.md#riscontro-di-indirizzo-mac-e-gateway) riporta il comando di sola lettura per l'interfaccia collegata. La CLI è qualificata su dati fittizi, con comandi manuali disponibili per la copia già installata su Studio. PA-022 richiede ancora il riscontro reale a casa, compresi identità dell'host e PC client. Il recupero del backup privato della postazione è verificato in MS-419 sullo stesso volume, il deposito distinto resta PA-042.

## Consegna della prima LAN, MS-415

La procedura è in docs/10-ambiente/arrivo-sulla-rete-di-casa.md: console, indirizzo stabile, identità dell’host, client effettivo e stato utente. Nessun rilascio o intervento remoto eseguito in questa passata. Ultima ricevuta installata MS-397, clone 7915d59; le modifiche locali successive richiedono un rilascio esplicito solo quando pertinente. TrueNAS è una dipendenza del deposito definitivo, non del primo accesso LAN.

## Ultimi riscontri su Studio e stato documentale al 14 dicembre 2026

Il pannello di laboratorio e Agenda Studio partono nella sessione utente. In MS-383 il proprietario ha applicato il kit v4 e conservato la versione precedente per il ritorno. Il clone coincide con il bundle offline. Verificati i 29 file installati, il timer attivo e il pannello in mute a -60 dB. MS-384 ha riavviato l'unità della sola shell Plasma e verificato l'esito della notifica durante il controllo ordinario nella sessione Wayland. [Procedura di rilascio e manutenzione](../../docs/10-ambiente/lavoro-remoto-e-tracciabilita.md#piano-di-manutenzione).

La prova del 7 dicembre ha ricostruito e avviato in QEMU un sistema separato, con 35 file riletti e i servizi audio attivi. Il Full Veeam è una copia a livello di file. Un SSD sostitutivo richiede una base Ubuntu compatibile. La destinazione esterna definitiva deve essere collaudata quando scelta. [Prova di recupero](../../docs/10-ambiente/backup-finale-setup-2026-11.md#ricostruzione-da-copia-esterna).

MS-385 corregge il calcolo delle scadenze alla riapertura di Agenda Studio. Il 10 dicembre MS-386 allinea il clone a `f066389` con bundle offline e verifica le impronte delle copie installate di `manutenzione_studio.py` e `agenda_studio.py`. La pagina generata e il terminale mostrano soltanto la copia esterna Veeam fra le scadenze aperte. Timer attivo e abilitato, prossima corsa rilevata l'11 dicembre alle 00:00 CET. [Verifica del rilascio](../../docs/OPERATIONS-LOG.md#ms-386---2026-12-10---rilascio-e-verifica-di-agenda-studio).

MS-388 aggiorna il clone e il bundle offline a `0225995` per i controlli Veeam. Riscontrati albero pulito, corrispondenza dei due script col commit e avvio della CLI. La prima verifica del Full sul deposito definitivo resta aperta in Agenda. [Riscontro MS-388](../../docs/OPERATIONS-LOG.md#ms-388---2026-12-10---strumenti-di-verifica-del-full-rilasciati-su-studio).

MS-395 introduce il blocco condiviso per le scadenze. Prove verdi su Windows e su Linux isolato. Il bundle MS-396 porta `interventi_studio.py` e `manutenzione_studio.py` nel clone e aggiorna la copia installata del secondo modulo nella libreria di Agenda. TrueNAS deve ancora essere preparato prima del futuro collaudo sulla rete domestica; nessuna operazione fisica richiesta adesso.

MS-396 prepara il bundle offline `build/rilascio-studio-ms396/` da `0225995` a `7915d59`. Ricognizione su Studio coerente con la base e timer attivo. Passati 11 casi in clone Linux isolato, compresi ritorno del modulo in esercizio e riapplicazione. MS-397 acquisisce la ricevuta dell'operatore e verifica commit, impronta e lettura del calendario. Restano il banner al login e la prima verifica del Full su TrueNAS. [Procedura](../../docs/10-ambiente/lavoro-remoto-e-tracciabilita.md#rilascio-offline-di-agenda-studio).

## Stato applicativo corrente

Il progetto sviluppa runtime Python, pannello e Agenda Studio. Lo sviluppo e le prove su file avvengono sulla postazione; i rilasci su Studio sono manuali con bundle, verifiche e ritorno documentati. MS-405 modifica soltanto il repository locale: pacchetti, guardie e anonimizzazione non sono stati rilasciati su Studio. Gli identificativi operativi vivono nel livello privato; i trasferimenti usano l'alias studio. Il recupero isolato QEMU e il Full su file restano prove distinte, con limiti dichiarati.

## Riscontri storici

Il 2026-11-23, ADR-057 e MS-317, il proprietario ha installato e avviato il pannello. La verifica SSH ha rilevato 24 file integri, unità coincidente, servizio attivo da 103,4 s senza riavvii e HTTP 200 su pagina, API e font. Il DSP era in attesa silenziata a -60 dB. L'avvio al login era ancora disabilitato. Il rapporto anonimizzato è nel vault del sistema.

Aggiornamento 2026-11-18, MS-241 e MS-242: il pieno precedente all'ottimizzazione CPU è copiato e verificato anche sul disco esterno, in una cartella datata nuova. Dopo autorizzazione sui tre nomi esatti sono stati rimossi soltanto i vecchi file esterni di settembre; i tre punti locali restano su Ubuntu. La correzione CPU è riuscita nella sessione corrente; la persistenza dopo riavvio e il ripristino completo restano non provati. Dettagli e limiti nelle procedure del backup e del lavoro remoto del blocco ambiente.

> Fotografia storica del settembre 2026, superata per i fronti applicativi. Allora il progetto non aveva codice applicativo né un rilascio: la scheda esiste dal 2026-09-30 per la sola sezione del modello di separazione, chiesta dal gate dell'inizializzazione. Fino a quella data era dichiarata non creata per scelta, e il suo equivalente per il trasferimento dei materiali resta `docs/TRANSFER-MANIFEST.md`. Commit e push restano operazioni manuali dell'utente.

## Modello di separazione adottato a settembre 2026, fotografia storica

> Scelto al gate del 2026-09-30 fra i modelli del catalogo `.claude/skills/separazione-ambienti/RIFERIMENTO.md`, registrato come ADR-024 in `memory/decisions.md`. La spiegazione di ciascuna forma sta in `docs/separazione-ambienti/GUIDA.md`, con le fonti in `docs/separazione-ambienti/FONTI.md`.

- Modello: R0, P1 senza richiesta di modifica, D non applicabile, L1.
- Stato: in esercizio. L'unico ambiente è la macchina Ubuntu Studio raggiungibile come `ssh studio`, con i programmi di terzi sotto Wine; non esiste un ambiente di prova, né previsto né creato.
- Scelto il: 2026-09-30, ADR: ADR-024.
- Perché questo e non gli altri: non c'è codice proprio da provare. Sulla macchina si installano soltanto programmi di terzi, e il solo cambiamento è la loro installazione o l'aggiornamento del sistema, che si copre con un punto di ripristino preso prima. Nel repository ci sono soltanto documentazione, memoria e script di manutenzione, e i commit dell'utente vanno direttamente su `main`: è P1 con tutti i percorsi dichiarati diretti sulla branch principale.
- Rischi da presidiare. Il primo è il backup che resta un proposito, cioè il modo in cui R0 fallisce secondo la guida [C8]: qui i punti di ripristino sono presi a mano e non pianificati, e l'utente ha dichiarato il 2026-09-30 che basta così, con un punto preso prima di ogni cambio rischioso alla macchina. La dichiarazione sta fra le asserzioni umane di `data/scadenze.json`, che la ripropone come domanda alla scadenza della sua validità. Il secondo è provare dentro la produzione. È accaduto il 2026-09-17 con il passaggio ai pacchetti di WineHQ, eseguito sulla macchina vera e riportato indietro da un archivio dei prefix preso prima (MS-137 a MS-142). Il presidio è la stessa regola: prima di un cambio all'ambiente Wine o al sistema si prende un archivio o un punto Veeam, con i limiti di ripristino dichiarati nella sezione dei comandi qui sotto. Il terzo è la destinazione provvisoria dei punti di ripristino, che è una voce di `data/scadenze.json`.

## Livelli

Un solo livello, la macchina di lavoro. Non c'è hosting, dominio né rilascio.

## Comandi

Il punto di ripristino si prende e si rilegge con la sequenza di `docs/10-ambiente/veeam-agent-linux.md`, che è la pagina prescrittiva con i soli comandi eseguiti davvero e il troubleshooting: la fase 6 rilegge l'archivio montandolo e confrontando impronte e conteggi. La pagina non documenta il ritorno della macchina a un punto, perché non è mai stato eseguito, e un backup a livello di file non dà un'immagine avviabile. Il solo ritorno eseguito davvero è quello dei tre prefix Wine da un archivio, il 2026-09-17 in MS-142. Per un modello R0, dove la rete di sicurezza è il ripristino, è la lacuna principale, ed è dichiarata qui invece di essere data per coperta.

## Variabili d'ambiente e segreti

Nessuna variabile d'ambiente di progetto e nessun `.env`. I dati di licenza di Akabak stanno fuori dal repository per ADR-017.

MS-416 prepara soltanto la chiusura e la nuova sessione. Nessun rilascio o accesso remoto: l’ultimo Agenda osservato resta 7915d594. La verifica locale delle prove di vulnerabilità restituisce rapporto assente e non qualifica gli host. Procedura di conservazione prima della pulizia in docs/10-ambiente/chiusura-e-ripresa-sessione.md.
