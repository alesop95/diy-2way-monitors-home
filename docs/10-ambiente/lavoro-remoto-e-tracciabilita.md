# Sviluppo dalla postazione e modifiche tracciate

Direttiva dell'utente del 2026-11-18: sviluppare dalla postazione attuale tutto ciò che può essere sviluppato qui e usare SSH per preparare e collaudare Ubuntu Studio finché è raggiungibile. Ogni ottimizzazione e sviluppo deve conservare il motivo della scelta e le prove. È una modalità di lavoro, non una dichiarazione che la macchina sia già pronta.

## Consegna per il trasferimento a casa

La sequenza corrente è in [arrivo sulla rete di casa](arrivo-sulla-rete-di-casa.md), MS-415: console e DHCP, client effettivo e identità SSH, stato utente e Agenda. Il primo accesso LAN precede la qualifica del deposito TrueNAS. Nessuna prova domestica eseguita. La documentazione sotto conserva procedure e riscontri delle fasi precedenti.

## Dove vive il lavoro

Codice, configurazioni, modelli parametrici, simulazioni, distinta e documentazione tecnica nascono nel repository di progetto sulla postazione. Ubuntu è la macchina sulla quale verificare il comportamento Linux, l'integrazione audio e le applicazioni installate. Ogni trasferimento deve indicare quali file e versione sono stati usati: la sola copia presente sul sistema remoto non diventa la fonte del progetto. Il blocco ambiente viene propagato al progetto gemello con `tools/sync-ambiente.py`.

Lo sviluppo teorico, geometrico e documentale continua dalla postazione anche quando Ubuntu non è in rete. Il collaudo che richiede quella macchina rimane aperto finché non viene eseguito. Le operazioni con password sudo si eseguono nel terminale SSH interattivo dell'utente; l'agente prepara i comandi e acquisisce poi le prove. Commit e push restano manuali.

## Che cosa registrare per ogni intervento

| Campo | Contenuto richiesto |
|---|---|
| Problema e motivo | Quale comportamento va migliorato e perché serve a registrazione, ascolto, simulazione o costruzione |
| Stato precedente | Versioni e configurazioni pertinenti; quando si cerca una prestazione, misura iniziale sul carico reale |
| Modifica | File e comandi esatti, versioni degli artefatti, eventuali privilegi |
| Risultato atteso | Un criterio osservabile che distingua successo e fallimento |
| Prova effettiva | Output, confronto prima/dopo ed eventuale persistenza dopo riavvio |
| Ripristino | Punto disponibile e configurazione precedente, senza promettere un ripristino mai provato |
| Costo e limiti | Spazio, tempo macchina, energia, dipendenze e ciò che il collaudo non copre |

Il registro pubblico è `docs/OPERATIONS-LOG.md`; procedure e motivazioni operative stanno in questo blocco. Le decisioni che cambiano l'architettura passano anche per il registro delle decisioni del progetto. Le prove grezze, i percorsi con nomi reali e i dati della macchina restano sotto `_notes/`, ignorata da Git; nei documenti pubblici si usano parametri. Un comando preparato è dichiarato preparato, non eseguito. Un intervento non si chiude per il solo fatto che il comando sia terminato senza errori.

## Gestione CPU: aggiornamento eseguito

Il problema misurato era il servizio `cpupower-gui.service` fallito con il pacchetto 1.0.0-6: l'unità invocava la configurazione grafica senza applicare il profilo. L'utente ha eseguito dalla postazione il seguente comando SSH interattivo il 2026-11-18:

```powershell
ssh -t studio "sudo apt update && sudo apt-get --no-remove install --only-upgrade cpupower-gui"
```

`apt update` aggiorna l'elenco dei pacchetti disponibili; il secondo comando aggiorna il componente nominato e impedisce rimozioni di pacchetti. Il piano osservato ha aggiornato soltanto cpupower-gui da 1.0.0-6 a 1.0.0-6ubuntu0.26.04.3, senza nuove installazioni o rimozioni. Gli avvisi Python comparsi durante l'installazione non l'hanno interrotta; la prova funzionale successiva è il servizio riuscito, non l'assenza di avvisi.

La verifica dell'agente via SSH rileva unità con `ExecStart=/usr/bin/cpupower-gui config -a`, servizio abilitato, `Result=success`, `ExecMainStatus=0` e applicazione ai processori logici da 0 a 7. Il servizio è di tipo oneshot: dopo il lavoro termina e lo stato inattivo va letto insieme a risultato e codice d'uscita. Il profilo applicato è powersave con limiti configurati da 800 a 4000 MHz; questo non misura consumo, rumore o stabilità audio. Non è ancora stato provato un nuovo avvio del sistema.

Versione, unità, journal, parametri e cronologia APT sono conservati nel rapporto privato `_notes/cpu-dopo-aggiornamento-20261118.log`. Le prossime verifiche sono la persistenza dopo riavvio e il collaudo degli strumenti CAD. L'utente non deve impartire di nuovo il comando già riuscito.

Ottimizzare non significa imporre sempre il profilo di massima prestazione. Per questo progetto si confrontano un uso ordinario adattivo e un profilo audio sotto carico, misurando interruzioni, latenza e, quando misurabili, consumo e rumore. Le modifiche a kernel, affinità CPU, priorità o quantum richiedono un problema e una prova pertinenti; i parametri realtime già presenti non vengono duplicati per abitudine. La politica finale dipende dai risultati.

## Backup e continuità

Il pieno del 18 novembre è stato verificato nel deposito locale `/home/veeam-repo`, che si trova sullo stesso SSD della macchina. Il solo elenco del deposito non prova che esista una copia sulla postazione. Prima del trasferimento fisico va completata la copia fuori macchina di archivio e descrittore, confrontando entrambe le impronte. Nome della cartella, nomi esatti dei file e comandi compilati sono nelle prove private. Lo stato resta quello della [procedura del backup](backup-ottimizzazione-2026-11.md).

Dal 7 dicembre ci sono cinque Full sul deposito locale. Sul supporto usato dalla postazione Windows sono verificati i Full del 19 novembre e del 7 dicembre. Il deposito esterno definitivo scelto è TrueNAS domestico, da configurare e collaudare sulla rete di casa. Prima di una nuova corsa si rivalutano conservazione, spazio e destinazione. Il nuovo indirizzo di casa e i futuri collaudi hardware si verificano quando diventano disponibili.

## Piano di manutenzione

Ubuntu Studio esegue il proprio controllo attraverso il gestore systemd dell'utente, due minuti dopo il suo avvio e poi a calendario giornaliero. Il timer recupera le corse saltate durante spegnimento o sospensione. Ogni esecuzione ricalcola le date a partire dall'ultimo intervento verificato. Aprire **Agenda Studio** dal menu delle applicazioni per rivedere scadenze e avvisi. L'agenda mostra l'ora dell'ultima lettura e segnala uno stato vecchio. Durante l'ascolto il livello può essere diverso da -60 dB. Quando il pannello è in attesa, il controllo richiede il mute. [Manuale systemd.timer](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html).

Timer e collegamento del menu installati il 7 dicembre 2026. Il 9 dicembre il timer ha eseguito il controllo automatico alle 00:00:54 CET. Dopo la sincronizzazione del rapporto, la prossima revisione è fissata all'8 gennaio 2027. Alle 15:56 CET il controllo ordinario ha notificato la scadenza della copia esterna, dopo il ripristino della shell Plasma. La comparsa del banner a un nuovo accesso grafico si osserva dalla postazione. [Riscontro della notifica](../OPERATIONS-LOG.md#ms-384---2026-12-09---ripristino-delle-notifiche-di-agenda-studio).

| Quando | Controllo o intervento | Criterio di completamento |
|---|---|---|
| Dopo il login e ogni giorno | Consultare il controllo locale di Studio. Il servizio tenta la notifica nel desktop quando c'è un errore o una scadenza. | Servizi attivi e abilitati, pannello allineato, stato leggibile, almeno 10 GiB liberi sulla radice e 60 GB su home. Un guasto Veeam lascia consultabili le scadenze indipendenti. |
| Dopo un aggiornamento sostanziale, oppure entro 30 giorni | Avviare un Full Veeam dopo aver verificato spazio, conservazione e assenza di corse attive. | Esito Success e punto rileggibile nel catalogo locale. |
| A ogni nuovo Full | Verificare la coppia VBK/VBM sul deposito esterno scelto. | Due SHA-256 coincidenti e ricevuta associata al punto corrente. L'agenda conserva la data dell'ultima verifica e segnala quando occorre la prima prova sul deposito definitivo. |
| Ogni 30 giorni e a ogni rilascio del pannello, DSP o flusso DAW | Eseguire il banco su file e registrare `banco_audio`. | Identità dei file confrontata, procedura di ritorno disponibile, DSP all'avvio silenziato, prova DAW su file. |
| Ogni 90 giorni e dopo un cambio del metodo di backup | Ripetere da una copia esterna la prova su un sistema separato e registrare `prova_recupero`. | File ed eseguibili recuperati e riletti, configurazioni riapplicate, avvio del sistema di prova. |
| Dopo modifiche a libreria, OCR, fonti o tesi | Eseguire il piano di copia sul sistema che ospita i dati della ricerca. | Mirror e SQLite leggibili, ricevute per impronta e campione ricompilato senza il supporto di origine. [Procedura](../90-riferimenti/biblioteca-e-vault-fonti.md#copia-e-recupero-dei-dati-della-ricerca). |
| Ogni 30 giorni e prima di aggiornare sistema o applicazioni | Esaminare gli aggiornamenti di kernel realtime, Wine i386, Veeam, FreeCAD e Ardour. Registrare `revisione_software`. | Salvare uno stato di ritorno prima delle modifiche. Ripetere avvio, MIDI, apertura CAD e prova DSP/DAW dopo la modifica pertinente. |

### Attivazione su Ubuntu Studio

Dal terminale di Studio, aprire la copia locale dei sorgenti. Le unità si installano nell'account che esegue le sessioni audio. L'impronta è quella del pannello nel rilascio corrente.

```bash
cd "$HOME/diy-2way-monitors-home"
(
  set -eu
  libreria="$HOME/.local/lib/diy-studio-maintenance"
  unita="$HOME/.config/systemd/user"
  install -d "$libreria" "$unita"
  install -m 0644 tools/manutenzione_studio.py tools/agenda_studio.py "$libreria/"
  install -m 0644 config/documenti/personale-tecnico.json "$libreria/agenda-stile.json"
  install -m 0644 config/systemd/user/diy-studio-maintenance.{service,timer} "$unita/"
  impronta=$(sha256sum tools/pannello_ascolto.py | cut -d ' ' -f1)
  configurazione=$(mktemp "$libreria/.rilascio.XXXXXX")
  trap 'rm -f -- "$configurazione"' EXIT
  printf 'DIY_STUDIO_PANEL_SHA256=%s\n' "$impronta" > "$configurazione"
  mv -f -- "$configurazione" "$libreria/rilascio.env"
  python3 -B "$libreria/agenda_studio.py" --crea-collegamento
  python3 -B tools/interventi_studio.py sincronizza
  systemctl --user daemon-reload
  systemctl --user enable --now diy-studio-maintenance.timer
)
systemctl --user start diy-studio-maintenance.service
systemctl --user list-timers diy-studio-maintenance.timer
python3 -B "$HOME/.local/lib/diy-studio-maintenance/manutenzione_studio.py" --agenda
```

I codici del controllo sono 0 per esito regolare, 1 per problemi rilevati e 2 per lettura fallita. **Agenda Studio** apre una vista locale nel browser. `--agenda` mostra le scadenze dal terminale. Entrambe le viste ricalcolano le date all'apertura usando i riscontri locali appena registrati. La data e gli avvisi del rilevamento della macchina provengono da `${XDG_STATE_HOME:-$HOME/.local/state}/diy-studio-maintenance/ultimo.json`. Il catalogo Veeam si aggiorna durante il prossimo controllo del servizio. La regressione MS-385 si verifica riaprendo l'agenda dopo una registrazione verificata e leggendo la nuova scadenza prima di rilanciare il servizio. Il rilascio del 10 dicembre ha aggiornato i due moduli su Studio e confrontato HTML e terminale con le scadenze esistenti. [Prova di regressione](../OPERATIONS-LOG.md#ms-385---2026-12-09---scadenze-di-agenda-aggiornate-alla-riapertura) e [verifica del rilascio](../OPERATIONS-LOG.md#ms-386---2026-12-10---rilascio-e-verifica-di-agenda-studio).

Gli interventi si registrano dopo averli eseguiti. Per esempio, il riscontro già archiviato del 7 dicembre si può importare direttamente nel rapporto del progetto:

```bash
cd "$HOME/diy-2way-monitors-home"
python3 -B tools/interventi_studio.py registra prova_recupero --ricevuta "_notes/ripristino-studio-20261207-prove.zip" --data 2026-12-07
systemctl --user start diy-studio-maintenance.service
```

Il timer si disattiva con `systemctl --user disable --now diy-studio-maintenance.timer`. I log si leggono con `journalctl --user -u diy-studio-maintenance.service`. Prima del prossimo rilascio del pannello, trasferire il kit v4 e leggere `manifesto_sha256` con `python3 -B tools/aggiorna_pannello_studio.py --locale --kit PERCORSO`. Il comando confronta il kit con i sorgenti del clone e verifica le impronte del manifesto. Per installare il kit usare anche `--applica --sha256-installata` con l'impronta rilevata, poi aggiornare `rilascio.env` con l'impronta del nuovo pannello verificato. Un cambio dell'unità audio richiede la prova della sua migrazione.

### Full e copia esterna dalla stessa macchina

Il Full locale e il recupero del campione del 7 dicembre sono già stati provati. Il clone Studio contiene gli strumenti aggiornati a `0225995` dal 10 dicembre. Per la consegna periodica è scelto il TrueNAS domestico, con dataset cifrato, condivisione SMB dedicata e account con accesso limitato alla condivisione. Il punto di mount previsto su Studio è `/mnt/studio-backup`. La ricognizione del 10 dicembre ha trovato il Full locale e il deposito di rete ancora da predisporre. La copia verificata dalla postazione Windows resta la copia di cautela. [Riscontro del rilascio](../OPERATIONS-LOG.md#ms-388---2026-12-10---strumenti-di-verifica-del-full-rilasciati-su-studio), [scelta e prova del blocco MS-389](../OPERATIONS-LOG.md#ms-389---2026-12-10---scelta-del-deposito-truenas-e-blocco-locale-della-consegna) e [condivisioni TrueNAS](https://www.truenas.com/docs/scale/25.10/gettingstarted/configure/setupsharing/).

Il proprietario sospende in MS-390 la predisposizione e le prove sul deposito reale fino a quando Studio e TrueNAS saranno sulla rete di casa. Riprendere allora la configurazione della condivisione, il mount, la copia del Full corrente e il recupero da quel deposito.

Veeam conserva il lavoro e il repository su Studio. Dopo spazio, conservazione e assenza di corse concorrenti si può avviare il Full. Il limite corrente è cinque punti. Con cinque punti già presenti, prima del prossimo avvio si decide quali preservare. [Procedura Veeam](veeam-agent-linux.md).

```bash
veeamconfig job info --name backup-file-sistema
veeamconfig session list
df -h /home
```

Dopo aver verificato i risultati e deciso la conservazione, l'operatore avvia il lavoro:

```bash
veeamconfig job start --name backup-file-sistema --activeFull
```

Dopo Success, rendere disponibile il deposito scelto in `/media` o `/mnt` su un filesystem distinto da radice e home. Indicare il percorso del deposito e l'ID restituito dal comando di avvio. Lo strumento controlla lavoro, intervallo orario e identità del punto. Pubblica VBK e VBM con la ricevuta dopo aver verificato le impronte. Una ripetizione rilegge la coppia già pubblicata e confronta nomi, dimensioni e SHA-256 con quelli del Full sorgente. Studio ricontrolla lo stesso mount prima di iniziare la copia e prima di aggiornare la ricevuta di Agenda. [Prove MS-387](../OPERATIONS-LOG.md#ms-387---2026-12-10---vincolo-della-copia-esterna-al-full-sorgente-e-al-deposito).

Da MS-428 anche il flusso dalla postazione usa data e orario del punto. Ogni nuovo Full nella giornata ha la propria cartella. Una vecchia cartella con la sola data può essere riutilizzata se presenta la stessa provenienza. Se si trova anche la cartella con l'orario, la consegna già pubblicata viene verificata prima di riprendere una parziale. Una provenienza illeggibile interrompe il tentativo. Il banco con coppie fittizie è stato eseguito su Windows e Linux isolato. [Prove e revisione MS-428](../OPERATIONS-LOG.md#ms-428---2026-12-23---consegna-del-full-veeam).

```bash
cd "$HOME/diy-2way-monitors-home"
read -r -p "ID della sessione Full Veeam: " sessione
read -r -p "Percorso del deposito esterno montato: " deposito
python3 -B tools/consegna_full_studio.py --sessione "$sessione" --deposito-esterno "$deposito"
```

Se il deposito risulta cambiato, verificare che sia rimontato il volume previsto e ripetere il comando. Se la ricevuta della cartella pubblicata diverge dal Full sorgente, conservare la cartella e controllare ID e provenienza della coppia prima di ripetere la verifica. Entrambi i casi sono stati riprodotti in MS-387.

MS-389 serializza le consegne avviate da Studio tramite un file di blocco nella cartella locale dello stato di Agenda. Il blocco si libera quando il processo chiude il descrittore. La prova della condivisione SMB comprende la pubblicazione dei due file, la rilettura delle impronte, il controllo dei permessi di accesso e una prova di recupero su sistema separato. [Manuale Linux flock(2)](https://man7.org/linux/man-pages/man2/flock.2.html).

### Dalla sessione Claude o Codex su Studio

Aprire la sessione nella copia locale del progetto. Entrambi gli agenti usano lo stesso comando, con risposte JSON e sottocomandi predefiniti. `contratto` elenca gli input e le prove ammesse. `stato` legge il calendario e gli interventi già documentati. `sincronizza` trasferisce le date verificate dal Markdown al calendario locale. Si può ripetere dopo avere aggiornato la copia del progetto.

```bash
cd "$HOME/diy-2way-monitors-home"
python3 -B tools/interventi_studio.py contratto
python3 -B tools/interventi_studio.py stato
```

| Intervento | Azione ammessa | Riscontro scritto nel rapporto |
|---|---|---|
| Banco audio | `esegui banco_audio` | CamillaDSP su file a 44,1 e 48 kHz, controlli automatici su campioni e routing. |
| Revisione software | `esegui revisione_software` | Simulazione APT con indici presenti e ultimo aggiornamento locale registrato entro 30 giorni. |
| Full Veeam | `esegui full_veeam` per leggere i prerequisiti. L'operatore avvia il lavoro. `registra full_veeam --sessione ID` verifica il risultato. | Sessione Success e punto Full nel catalogo. |
| Copia esterna | `esegui copia_esterna --sessione ID --deposito-esterno PERCORSO` | Archivio e descrittore riletti integralmente sul deposito montato. |
| Ripristino | `esegui prova_recupero` per vedere il passo richiesto. `registra prova_recupero --ricevuta ZIP --data AAAA-MM-GG` valida la prova. | Secondo avvio autonomo, rilettura per impronta e API in attesa silenziata. |

Il [rapporto degli interventi](rapporto-interventi-studio.md) è generato soltanto a fronte di una prova riuscita e si aggiorna in modo atomico. La stessa prova registrata da Claude o Codex conserva una sola voce. Le verifiche ripetute della stessa coppia sul disco possono rileggere i byte. Il blocco impedisce due scritture concorrenti nello stesso albero di lavoro. I file grezzi, i percorsi privati e gli identificativi della macchina restano nel livello locale. Gli esiti 0, 1 e 2 indicano rispettivamente disponibilità o successo, intervento in attesa, errore. L'operatore usa la procedura di chiusura del progetto per versionare il rapporto.

MS-395 aggiunge un secondo blocco per `scadenze.json`. Lo usano entrambi i comandi che scrivono le date, compreso `manutenzione_studio.py --registra`. Se più copie del progetto usano la stessa cartella di stato, condividono il file `.scadenze.lock` e le scritture si susseguono. Il file di blocco resta nella cartella locale e il descrittore si chiude a fine operazione. La data più recente resta valida. Una ripetizione con le stesse date conserva contenuto e data di modifica.

| Sintomo riprodotto | Causa | Azione |
|---|---|---|
| Una data registrata scompare dopo due aggiornamenti sovrapposti | Le due operazioni partivano dalla stessa fotografia di `scadenze.json`. La seconda sostituzione poteva perdere una data della prima. | Usare le versioni MS-395 di entrambi gli strumenti. Per la copia installata, seguire il rilascio manuale di Agenda. |
| `Aggiornamento del calendario locale già in corso`, codice 2 dopo la registrazione | Il blocco condiviso è rimasto occupato oltre 5 secondi. Il rapporto può contenere già la prova conclusa. | Dopo che l'altra operazione è terminata, ripetere la registrazione della stessa prova oppure eseguire `python3 -B tools/interventi_studio.py sincronizza` dalla radice. |

La revisione usa `apt-get --simulate --no-remove upgrade` e legge il marcatore `/var/lib/apt/periodic/update-success-stamp` di Ubuntu. La data dei singoli file Release può coincidere con quella di pubblicazione della distribuzione. Con un marcatore assente o scaduto, il piano resta nella ricevuta locale e l'intervento resta aperto. Su errore APT, la ricevuta locale indica anche fase, codice di uscita e diagnostica. Per rinnovare gli indici l'operatore può eseguire `sudo apt-get update -o APT::Update::Error-Mode=any` con rete disponibile e ripetere la revisione. Installazione e riavvio hanno una propria finestra di manutenzione. [Manuale apt-get](https://manpages.debian.org/trixie/apt/apt-get.8.en.html).

### Rilascio offline di Agenda Studio

MS-396 prepara `build/rilascio-studio-ms396/` per il passaggio da `0225995` a `7915d59`. La cartella contiene `studio-agenda.bundle`, `rilascio.txt`, `SHA256SUMS` e una copia di `tools/rilascia-agenda-studio.sh`. Il bundle offre la storia completa di `main`. I metadati indicano nell'ordine il commit di partenza del clone, il commit da installare, il commit del modulo precedente, lo SHA-256 del nuovo modulo e il percorso relativo dell'origine precedente sotto la home di Studio.

Da PowerShell sulla postazione, trasferire la cartella e aprire il terminale Ubuntu.

```powershell
cd "E:/diy-2way-monitors-home"
scp -r "build/rilascio-studio-ms396" "studio:"
if ($LASTEXITCODE -eq 0) { ssh studio }
```

Nel terminale Ubuntu, verificare base, impronte, clone pulito e timer. Applicare dopo l'esito positivo.

```bash
rilascio_agenda="$HOME/rilascio-studio-ms396/rilascia-agenda-studio.sh"
bash "$rilascio_agenda" --verifica && bash "$rilascio_agenda" --applica
```

Attesi `7915d5942f79f374042a64ead6d763ecb0a14de6` e impronta del modulo `7d747fc4f7815d662dc1d2c3124a2e21ee57212513f89c5c76dc10b23abcd41d`. L'operazione fa avanzare il clone via bundle, aggiorna l'origine locale, pubblica il modulo installato con sostituzione atomica e legge sia il calendario sia il rapporto. Una ripetizione con le stesse versioni lascia invariato il modulo. Al prossimo controllo già previsto il timer legge il modulo installato.

La ricevuta dell'operatore, acquisita l'11 dicembre in MS-397, conferma le tre impronte del manifesto, il fast-forward da `0225995` a `7915d59`, l'impronta prevista del modulo e il calendario leggibile. Il calendario riporta controllo `2026-12-10T23:00:54.749708+00:00`, zero avvisi e la sola verifica della copia Veeam sul deposito definitivo da fare. Questo timestamp appartiene al rapporto letto dopo il rilascio. Il banner al login attende il riscontro visivo. [Ricevuta operativa](../OPERATIONS-LOG.md#ms-397---2026-12-11---rilascio-offline-di-agenda-confermato-su-studio).

Per tornare al modulo precedente dalla stessa cartella di rilascio.

```bash
bash "$HOME/rilascio-studio-ms396/rilascia-agenda-studio.sh" --ripristina
```

Il ritorno ristabilisce l'impronta `0e049f104a512937c6bdc40577a05f5daee5e0d0607048d6c8e28d900a6f4f70`. Il clone e l'origine conservano il commit nuovo, dal quale si può riapplicare il rilascio. Il collaudo del bundle in Linux isolato ha verificato che `ultimo.json`, `scadenze.json` e il rapporto Markdown conservino byte e tempo di modifica in tutte e due le direzioni. [Esiti del collaudo MS-396](../OPERATIONS-LOG.md#ms-396---2026-12-10---bundle-offline-e-ritorno-del-modulo-agenda).

| Segnale osservato nel banco | Causa | Azione |
|---|---|---|
| `Il clone contiene lavoro locale` | Il controllo ha trovato modifiche nel clone. | Verificare e conservare il lavoro locale prima di ripetere. |
| `Il modulo installato di Agenda contiene modifiche locali` | L'impronta installata è diversa dalle due versioni attese. | Rileggere la modifica locale e decidere se conservarla prima del rilascio. |
| `rilascio.txt: FAILED` | I metadati ricevuti differiscono dalla copia verificata. | Ripetere il trasferimento della cartella dalla postazione. |
| `inactive` o `Un altro aggiornamento di Agenda è in corso` | Il timer è inattivo oppure un'altra applicazione detiene il blocco della libreria. | Controllare il timer o attendere l'altro rilascio e ripetere la verifica. |


### Chiusura locale dopo un allineamento

Il caso dell'11 dicembre, MS-400, ha restituito controlli verdi con `SoloControlli` e ha fermato la chiusura sul marcatore di consegna dei file allineati. La verifica del perimetro si esegue dalla radice anche prima di proporre il commit.

```powershell
cd "E:/diy-2way-monitors-home"
python -B -X utf8 .claude/templates/tools/verifica-milestone.py --radice . --json
```

In MS-400 la passata era stata richiesta ed eseguita nella stessa sessione del progetto. Dopo il confronto con la ricevuta sono stati conservati nel livello privato marcatore, impronta e inventario, e la consegna è stata presa in carico nella milestone locale. Il perimetro esatto vive in `_notes/COMMIT-SCOPE.json`. Prima di proporre nuovamente `chiudi` si ripetono il controllo del perimetro e la suite prescritta. Per una consegna proveniente da un'altra sessione, verificare chi la deve chiudere prima di cambiarne la presa in carico.

| Sintomo osservato | Causa riscontrata | Azione |
|---|---|---|
| `SoloControlli` verde e chiusura fermata su `allineamento-in-sospeso.json` | L'uscita anticipata precede la guardia del perimetro nel ramo di commit. | Eseguire anche `verifica-milestone.py` e risolvere la presa in carico della consegna prima di riproporre la chiusura. |


### Falsi positivi negli esempi dello scanner

Il caso dell'11 dicembre, MS-401, ha fermato il commit su cinque impronte nel sorgente distribuito di `presidio-segreti.py`. Il programma documenta il formato delle eccezioni nella propria docstring e nel README degli strumenti. Dopo il riscontro della riga, della regola e del valore, registrare l'impronta con la motivazione in `_notes/sicurezza/segreti-eccezioni.txt`. Il file appartiene al livello privato del progetto.

La verifica di MS-401 ha usato una copia temporanea dello stesso HEAD, con il diff dei 73 file proposti. In quella copia lo scanner è stato eseguito prima senza eccezioni e poi con le cinque impronte. La prova ha ritirato ogni eccezione e introdotto un valore diverso, rilevando entrambi. Il ripristino è seguito dall'esecuzione dell'hook effettivo. La ricevuta `_notes/sicurezza/prova-hook-ms401.json` conserva le impronte dei file e gli esiti. La stessa prova va ripetuta sull'ultima versione dei file prima di proporre la chiusura.

| Sintomo osservato | Causa riscontrata | Azione |
|---|---|---|
| Il pre-commit segnala cinque impronte nel sorgente dello scanner appena consegnato | Le regole per forma riconoscono gli esempi dei propri commenti e una stringa dell'autotest. | Riscontrare ciascuna occorrenza, registrare le impronte motivate nel livello privato e provare il diff attraverso l'hook, con il ritiro delle eccezioni e un valore diverso come controprove. |
