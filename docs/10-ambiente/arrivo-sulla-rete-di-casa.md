# Portare Studio sulla rete di casa

MS-415, preparazione del 16 dicembre 2026. **I passi sulla rete domestica sono futuri e non eseguiti in questa passata.** Questa è la sequenza della consegna; durante l’esecuzione riceverai un passo per volta, con l’esito da riportare. Indirizzi, MAC, utente reale e impronte compilate restano nelle note private.

## Il punto raggiunto

Software nominale e banchi su file sono disponibili: controllo PC/Pi, pannello, sessione DAW, banco di mixing, Agenda e strumenti di backup e recupero. Installazione sul PC e avvio al login sono già documentati. Il [lotto di mixing](../home-recording/lotto-pa033-consegna.md) è consegnato con copertura esplicita, il tutor è sospeso e il gate del catalogo consegnato è concluso.

L’ultima ricevuta di rilascio su Studio è MS-397: clone a `7915d5942f79f374042a64ead6d763ecb0a14de6` e modulo Agenda con SHA-256 `7d747fc4f7815d662dc1d2c3124a2e21ee57212513f89c5c76dc10b23abcd41d`. È un’osservazione storica da rileggere sulla macchina. Le modifiche successive sulla postazione non diventano installate su Studio con il solo commit. Il rilascio MS-396 è già applicato e non va ripetuto come primo passo.

| Ordine | Risultato | Dipendenza | Stato alla consegna |
| --- | --- | --- | --- |
| 0 | Lavoro locale chiuso e copie di cautela individuate | Chiusura manuale e prove private | Dopo i controlli finali di questa milestone |
| 1 | Studio avviato sulla LAN con console disponibile | Trasferimento fisico, cavo, router | Sospeso fino al trasferimento |
| 2 | Indirizzo stabile e SSH dal PC effettivo di casa | Lease, identità dell’host, chiave del client | PA-022, da qualificare a casa |
| 3 | Sessione utente, Agenda e pannello riscontrati | Login grafico normale e servizi dell’utente | Da rileggere; banner al nuovo login da osservare |
| 4 | Copia esterna e recupero dal deposito definitivo | TrueNAS preparato nel proprio progetto | Sospeso, distinto dal primo accesso LAN |
| 5 | Ingressi, quattro uscite, clock e ascolto qualificati | Interfaccia, Pi e catena fisica | Sospeso; non richiesto per provare la LAN |

TrueNAS può essere ancora in preparazione quando Studio viene collegato alla LAN. Deve essere pronto prima della qualifica del deposito di backup. Router e NAS non sono il percorso audio locale fra DAW, DSP e interfaccia.

## Raccordo con il progetto di rete

Dal 23 dicembre 2026 la preparazione riguarda anche l'ingresso di **PC-06, Ubuntu Studio**, nella rete di `home-lab-cybersec-networking`. Il progetto di rete governa l'inventario, il collegamento iniziale e la topologia definitiva. Il progetto dei monitor governa ambiente Ubuntu, servizi audio, rilascio, backup e collaudo dalla console. Prima di ogni passo che dipende dalla rete si rileggono il quadro e il piano nel repository di rete, poi si registrano le scelte e i riscontri nei due progetti con una consegna durevole.

Al riferimento di rete `e116eef` i documenti distinguono la zona dei client di casa dalla zona dei servizi e indicano come preferenza il PC OPNsense, soggetto a verifica del BIOS. La vecchia scheda di Studio indicava Wi-Fi USB, mentre la sequenza qui sotto prevede Ethernet. Il primo collegamento e la scelta a regime richiedono un riscontro dal progetto di rete. Il piano descrive la topologia prevista; porta, zona e riserva DHCP effettive si registrano dopo il riscontro sul posto.

Prima di spostare il PC, proseguire in quest'ordine:

1. Completare il banco offline di recupero Ubuntu e della registrazione della coppia VBK/VBM. Verificare anche la disponibilità delle copie di cautela e mantenere aperto il deposito distinto dei backup privati.
2. Raccordare con il progetto di rete il collegamento iniziale e quello definitivo, indirizzo stabile e accesso dal client domestico previsto. Preparare i comandi e il modo di arrestarsi alla prima verifica incoerente. I valori osservati si conservano nel livello privato.
3. Raccogliere le correzioni locali da portare su Studio e preparare un unico rilascio con il riferimento di partenza, verifica e procedura di ritorno. L'ultima ricevuta installata resta MS-397.
4. Preparare la prova dal deposito definitivo e il riscontro dalla console come attività distinte. La rete di casa serve per la prima LAN. Il deposito richiede anche il TrueNAS pronto.

La consegna di coordinamento è nel registro del progetto di rete. Le prove fisiche audio restano successive al trasferimento e alla disponibilità della catena.

## Preparare la catena 3D

Il proprietario indica ArtCraft come riferimento da integrare con Blender e con gli strumenti già presenti su Ubuntu Studio. Per il cabinet i sorgenti parametrici e le tavole nominali restano il riferimento delle quote. SolidCraft è un'altra lettura dei solidi attraverso STEP. Blender serve per la scena della stanza, l'ingombro dei monitor, la presentazione e i materiali. MaterialCraft e TextureCraft possono preparare mappe locali per quella scena.

Il 23 dicembre, sulla postazione Windows, SolidCraft 0.67.1 ha riletto gli STEP sinistro e destro già consegnati. Entrambi restituiscono otto corpi e il primo fianco misura 220 × 18 × 430 mm entro un millesimo di millimetro. La sessione MCP di prova ha risposto su standard input e output, con accesso limitato alla cartella degli assiemi, e ha elencato dieci strumenti. Le ricevute restano nel livello privato. Blender 5.0.1 e FreeCAD 1.1.4 risultano dalle precedenti prove di [Ubuntu Studio](verifica-prima-del-trasferimento.md) e [FreeCAD nativo](freecad-collaudo-native.md).

Il prossimo banco 3D parte da un assieme nominale e una stanza fittizia. Rilegge le quote nel CAD, esporta una mesh con unità e orientamento dichiarati, poi controlla gli ingombri dopo l'importazione in Blender. Le misure reali della stanza arriveranno da PA-020. Su Ubuntu scegliere e verificare la versione Linux della singola applicazione ArtCraft necessaria, partendo dagli strumenti già presenti. Per l'automazione ripetibile partire dalla CLI. Quando serve interazione con la scena, misurare un collegamento agente locale e delimitato sul singolo strumento.

## 0. Prima del trasferimento

Chiudere questa milestone sulla postazione con `chiudi`, dopo il riscontro dei controlli. Tenere disponibili progetto e ripresa privata. I backup Veeam esterni del 19 novembre e del 7 dicembre hanno ricevute distinte: individuare il supporto prima di contarli come disponibili al nuovo posto. Non cancellare i punti precedenti e non avviare un nuovo Full per il solo trasferimento. Sul deposito locale erano presenti cinque punti; prima di una nuova corsa vanno riesaminati conservazione e spazio.

Veeam conserva Studio. Per la postazione, mirror, SQLite, fonti locali e tesi seguono [il piano di ricerca](../90-riferimenti/biblioteca-e-vault-fonti.md#copia-e-recupero-dei-dati-della-ricerca). Pattern, mappa, sostituzioni di anonimizzazione e altre configurazioni nominate sono nella [copia privata separata di MS-419](backup-privati-e-recupero.md), insieme alle quattro fotografie della conversazione e alle rispettive ricevute. Il recupero dei quindici file è stato verificato sullo stesso volume. Il deposito su un supporto distinto e l'audit della storia rimangono in PA-042.

Arrestare normalmente Ubuntu prima di togliere alimentazione. Tenere monitor e tastiera disponibili per il primo avvio: SSH non è ancora una via di recupero finché non è verificato sulla nuova rete.

## 1. Primo avvio locale sulla LAN

Collegare Studio alla LAN, avviarlo e fare il normale login grafico. Dal terminale locale, il **primo comando quando saremo in quella fase** è:

```bash
ip -4 -br address
```

Serve un’interfaccia attiva con un indirizzo della LAN, oltre al loopback. Se manca, fermarsi e verificare cavo, porta e DHCP del router dalla console. Cambiare l’alias sul client non risolve l’assenza del lease.

### Riscontro di indirizzo, MAC e gateway

Se sulla console è già presente `tools/osserva_lan_studio.py` con la correzione MS-426, dal clone di Studio usare il controllo. Indicare il nome dell'interfaccia collegata al router, letto dall'uscita precedente o da `ip -br link`.

```bash
cd "$HOME/diy-2way-monitors-home"
read -r -p "Interfaccia collegata al router: " interfaccia_lan
python3 -B tools/osserva_lan_studio.py --interfaccia "$interfaccia_lan"
```

Il controllo legge la configurazione IPv4 locale con `iproute2`. Per l'interfaccia scelta riporta MAC corrente, indirizzo con prefisso e gateway sulla stessa sottorete. Serve una sola scelta per indirizzo e gateway. Il risultato ha ora UTC e va conservato in privato.

| Uscita | Risultato | Passo |
|---|---|---|
| 0 | `dati_coerenti` | Annotare i valori e confrontarli con il lease sul router. |
| 1 | `dati_incompleti` | Leggere `motivo`: interfaccia o collegamento, IPv4 o gateway assenti, ambigui o incoerenti. |
| 2 | `lettura_non_riuscita` | Controllare il comando `ip` sulla console o usare la lettura manuale. |

`connessione_provata` resta falso. Il riscontro riguarda configurazione e stato locale del collegamento. Il lease stabile richiede una nuova lettura dopo la prenotazione e il rinnovo, e l'accesso remoto si prova dal PC effettivo al passo 2.

Per una copia di Studio precedente a MS-426, usare i comandi di sola lettura già disponibili. `hostname` e l'impronta pubblica servono anche dopo il riscontro automatico.

```bash
ip -4 route
ip -br link
hostname
ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub
```

Annotare in privato indirizzo, prefisso, gateway, MAC dell’interfaccia usata, nome host e impronta pubblica. Il MAC da prenotare è quello dell’interfaccia collegata: passando da Ethernet a Wi-Fi può cambiare. L’indirizzo della rete aziendale e gli indirizzi di esempio nelle pagine storiche non vanno assegnati alla rete di casa.

Sul router configurare una prenotazione DHCP per quel MAC e il lease scelto nella sottorete reale; rileggere l’indirizzo dopo rinnovo o avvio successivo. Il menu preciso si fissa quando il router è identificato. Se il DHCP o la prenotazione non sono disponibili, preparare una configurazione statica usando gateway, DNS e intervallo libero osservati; non improvvisarla in parallelo alla prenotazione.

**Esito:** indirizzo noto e stabile nella scheda privata. **Arresto:** indirizzo assente, duplicato o gateway incoerente. Restare alla console, senza modifiche SSH o firewall.

## 2. Collegamento dal PC effettivo di casa

La postazione Windows attuale è in azienda. Stabilire quale PC sarà il client a casa. Se è già abilitato, conservare la chiave e correggere l’alias `studio`. Se è nuovo, servono OpenSSH, una chiave dedicata e la sua parte pubblica autorizzata sull’account di Studio dalla console locale. Non si copiano automaticamente credenziali, chiavi private o radici degli agenti.

La [procedura SSH già documentata](installazione-pulita-26-04.md#103-chiave-ssh-per-laccesso-senza-password) distingue i client Windows e POSIX. La chiave nuova non si prova riaprendo l’autenticazione con password. Nella configurazione SSH del client la voce ha questa forma, con valori da compilare prima dell’uso:

```text
Host studio
    HostName <indirizzo-LAN-di-Studio>
    User <utente-Studio>
    IdentityFile <percorso-della-chiave-dedicata-sul-client>
    IdentitiesOnly yes
```

In PowerShell leggere la configurazione risolta senza aprire la chiave:

```powershell
Get-Command ssh
ssh -G studio | Select-String '^(hostname|user|identityfile|identitiesonly) '
```

**Esito:** host, utente e chiave coincidono con la scheda privata. **Arresto:** vecchio indirizzo, identità sbagliata o chiave assente. Correggere il client prima della connessione.

La prima connessione verifica l’impronta dell’host contro quella letta alla console:

```powershell
ssh -o PreferredAuthentications=publickey -o PasswordAuthentication=no -o IdentitiesOnly=yes studio "hostname"
```

Attesi nome host corretto, codice zero e autenticazione a chiave. L’eventuale passphrase sblocca la chiave sul client; non è la password dell’account remoto. Accettare una nuova impronta solo dopo il confronto. Un avviso di impronta cambiata richiede una verifica dalla console: non cancellare preventivamente le identità note e non disattivare il controllo dell’host.

Se la porta non risponde, distinguere indirizzo/route da autorizzazione della chiave. Non aprire porte sul router verso Internet per risolvere un collegamento LAN. Un eventuale intervento su SSH o firewall richiede stato reale, console, sessione di riserva e ritorno automatico armato, come prescritto da `progetti-su-vm`; non si applica una regola generica non verificata.

**Esito:** collegamento per nome a chiave dal PC effettivo. Dopo nuova connessione e conferma dell’indirizzo stabile si chiude PA-022 con la ricevuta. **Arresto:** impronta discordante, richiesta della password dell’account, autenticazione fallita o timeout. Riportare l’errore redatto, non credenziali.

## 3. Rileggere Studio senza reinstallare

Aprire `ssh studio` dal client qualificato. Questi controlli riprendono la [manutenzione già documentata](lavoro-remoto-e-tracciabilita.md#piano-di-manutenzione); la loro esecuzione sulla rete di casa è futura:

```bash
cd "$HOME/diy-2way-monitors-home"
git status --short
git rev-parse HEAD
systemctl --user is-active diy-studio-maintenance.timer
systemctl --user is-enabled diy-studio-maintenance.timer
python3 -B tools/interventi_studio.py stato
```

Confrontare il commit col registro dei rilasci, senza pretendere che coincida col progetto più recente sulla postazione. Un albero modificato si conserva prima di aggiornare. Il timer deve essere `active` ed `enabled` nella sessione utente; se manca il gestore dell’utente verificare prima il login grafico, senza reinstallare automaticamente.

Dal desktop aprire **Agenda Studio** e osservare il banner dopo il nuovo login e il successivo controllo previsto. La copia esterna può restare «Da fare» finché TrueNAS non è qualificato. Data e ora della lettura devono essere attuali. La mancata notifica è distinta dalla disponibilità del calendario: il solo JSON non chiude il riscontro visivo.

Aprire il pannello già installato e leggere attesa, mute e livello iniziale. Il banco parte silenziato a -60 dB senza profilo finale. Un servizio attivo non qualifica i jack né autorizza il collegamento diretto degli altoparlanti alle quattro vie. Se lo stato differisce, fermare la procedura di ascolto e riportarlo, senza inviare un segnale di prova.

**Esito:** accesso, sessione utente, calendario e stato del pannello riscontrati; eventuale difetto del banner identificato. È il traguardo della prima connessione domestica. Aggiornamenti APT, riavvii aggiuntivi e nuovi rilasci non sono impliciti: le scadenze dipendono dalle date lette in Agenda.

## 4. TrueNAS: qualifica successiva alla LAN

Nel progetto TrueNAS completare dataset cifrato, conservazione della chiave di recupero, condivisione SMB, account limitato, permessi, spazio e raggiungibilità. Su Studio il punto previsto è `/mnt/studio-backup`. Credenziali e valori compilati restano privati; mount e nome della condivisione si definiscono dopo la preparazione del NAS. Una cartella locale vuota o un mount qualunque non bastano.

Prima di un nuovo Full leggere lavoro, sessioni e spazio:

```bash
veeamconfig job info --name backup-file-sistema
veeamconfig session list
df -h /home
```

Decidere la conservazione dei cinque punti osservati e se usare il Full esistente o produrne uno nuovo; un avvio rimane manuale. Dopo il mount qualificato, per una sessione Full riuscita la CLI esistente è:

```bash
cd "$HOME/diy-2way-monitors-home"
read -r -p "ID della sessione Full Veeam: " sessione
read -r -p "Percorso del deposito esterno montato: " deposito
python3 -B tools/consegna_full_studio.py --sessione "$sessione" --deposito-esterno "$deposito"
```

**Esito:** VBK e VBM pubblicati e riletti integralmente, con nomi, dimensioni e SHA-256 coincidenti col Full sorgente e ricevuta dello stesso punto. **Arresto:** mount non conforme, sessione non riuscita, origine cambiata, spazio insufficiente o impronte discordanti. Conservare le copie precedenti e diagnosticare, senza marcare l’attività come fatta a mano.

La qualifica termina con permessi controllati e [recupero su un sistema separato](backup-finale-setup-2026-11.md#ricostruzione-da-copia-esterna). Il Full è a livello di file: un SSD sostitutivo richiede una base Ubuntu compatibile. QEMU del 7 dicembre non diventa una prova sul nuovo deposito senza recuperare da quella copia. Agenda si aggiorna soltanto sulla prova valida della coppia corrente.

## 5. Residui dopo l’arrivo in LAN

Interfaccia, quattro uscite, clock da CD, Pi reale, volume, cablaggio, hotplug e comportamento sotto carico sono qualifica fisica PA-012/021/041. Costruzione A24, taratura acustica e misure della stanza seguono le proprie dipendenze. Ampli posseduti, EKO, Pico e pedale sono fronti distinti. Prove su file e SSH non li dichiarano conclusi.

La documentazione tecnico-didattica continua a conservare motivi, formule, risultati e limiti. Il tutor resta sospeso. Nuovi lotti di fonti e nuove capacità si aprono per un bisogno preciso con il consenso previsto, senza diventare condizioni indefinite per usare il sistema già sviluppato.
