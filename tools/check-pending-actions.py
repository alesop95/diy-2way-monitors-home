#!/usr/bin/env python3
"""Verifica quali azioni differite di docs/PENDING-ACTIONS.md sono diventate eseguibili.

Un promemoria che vive solo in una conversazione e' perduto. Questo strumento legge le
condizioni verificabili in automatico e dice quali azioni sono sbloccate, cosi' che il
controllo sia un comando invece di un ricordo. Le condizioni non verificabili da qui,
per esempio l'esito di un trasferimento su una macchina remota, restano dichiarate come
da confermare a mano.

Non cancella e non modifica nulla: e' uno strumento di sola lettura e di segnalazione.

Uso:
    python tools/check-pending-actions.py              stato delle azioni differite
    python tools/check-pending-actions.py --confronta  confronta le due copie del corredo
    python tools/check-pending-actions.py --ricevuta-backup PERCORSO --sha256
"""

from __future__ import annotations

import argparse
import json
import hashlib
import os
import re
import sys
from pathlib import Path

# I due luoghi in cui vive il corredo software del progetto stanza.
COPIA_LAVORO = Path(r"C:\Users\Utente\Desktop\Progetto stanza (software)")
COPIA_SSD = Path(r"J:\Progetto stanza (software)")

# Quarta posizione, emersa leggendo il collegamento presente in entrambe le copie:
# il materiale EASE Focus 3.1.10 del workshop K-array. Vedi PA-004.
COPIA_G = Path(r"G:\LIBRARY\LOUDSPEAKERS & ELECTROACOUSTIC\K-ARRAY WORKSHOP\EASE Focus (k-array)")

# Copia di sicurezza di /home, condizione di sblocco di PA-007. Si cercano piu' posizioni
# invece di una sola perche' l'archivio e' un file che l'utente puo' spostare: la prima
# versione di questo controllo inchiodava il percorso su E: e lo spostamento sul Desktop
# lo avrebbe fatto dichiarare assente, riportando PA-007 a bloccata per un motivo falso.
# Il nome del file e' l'invariante, non la cartella che lo contiene.
# Il nome reale resta nel livello privato; senza configurazione non si cerca un falso nome.
try:
    _macchina = json.loads((Path(__file__).resolve().parents[1] / "_notes" / "studio-macchina.json").read_text(encoding="utf-8"))
except FileNotFoundError:
    _macchina = {}
BACKUP_HOME_NOME = _macchina.get("backup_home_nome")
BACKUP_HOME_CANDIDATI = [
    Path(r"C:\Users\Utente\Desktop\_backup-ubuntu-studio") / BACKUP_HOME_NOME,
    Path(r"E:\_backup-ubuntu-studio") / BACKUP_HOME_NOME,
] if BACKUP_HOME_NOME else []
BACKUP_HOME_BYTE = 4_662_927_360


def esito_documentato(nome: str, *campi: str) -> bool:
    percorso = Path(__file__).resolve().parents[1] / "research-vault" / nome
    try:
        dato = json.loads(percorso.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return False
    for campo in campi:
        if not isinstance(dato, dict):
            return False
        dato = dato.get(campo)
    return dato is True


def verifica_copia_veeam(ricevuta: Path, *, impronte: bool = False,
                        attesi: dict[str, tuple[int, str]] | None = None) -> list[str]:
    """Verifica i due file accanto alla ricevuta, senza aprire Veeam."""
    righe = json.loads(ricevuta.read_text(encoding='utf-8-sig'))
    if not isinstance(righe, list) or len(righe) != 2 or not all(isinstance(r, dict) for r in righe):
        raise ValueError('La ricevuta deve contenere un archivio e un descrittore')

    cartella = ricevuta.absolute().parent.resolve()
    file_attesi = {}
    for riga in righe:
        nome = riga.get('file')
        if not isinstance(nome, str) or not nome or nome != nome.strip() or any(c in nome for c in '/\\:\0'):
            raise ValueError('Nome di file non valido nella ricevuta')
        percorso = cartella / nome
        if percorso.resolve().parent != cartella:
            raise ValueError('Nome di file fuori cartella nella ricevuta')
        dimensione, impronta = riga.get('byte'), riga.get('sha256')
        if type(dimensione) is not int or dimensione <= 0:
            raise ValueError('Dimensione non valida nella ricevuta: ' + nome)
        if not isinstance(impronta, str) or not re.fullmatch('[a-fA-F0-9]{64}', impronta):
            raise ValueError('SHA-256 non valido nella ricevuta: ' + nome)
        file_attesi[percorso] = (dimensione, impronta.lower())
    if sorted(p.suffix.lower() for p in file_attesi) != ['.vbk', '.vbm']:
        raise ValueError('La ricevuta deve contenere un archivio e un descrittore')
    if attesi is not None and {percorso.name: dati for percorso, dati in file_attesi.items()} != attesi:
        raise ValueError('La ricevuta non coincide con i file del Full sorgente')

    for percorso, (dimensione, impronta) in file_attesi.items():
        if not percorso.is_file():
            raise ValueError('File assente: ' + percorso.name)
        stato = percorso.stat()
        if stato.st_size != dimensione:
            raise ValueError('Dimensione diversa dalla ricevuta: ' + percorso.name)
        if impronte:
            def stesso_file(attuale):
                return (os.path.samestat(stato, attuale) and attuale.st_size == stato.st_size
                        and attuale.st_mtime_ns == stato.st_mtime_ns)

            with percorso.open('rb') as handle:
                if not stesso_file(os.fstat(handle.fileno())):
                    raise ValueError('File cambiato prima della lettura: ' + percorso.name)
                ottenuta = hashlib.file_digest(handle, 'sha256').hexdigest()
                if not stesso_file(percorso.stat()):
                    raise ValueError('File cambiato durante la lettura: ' + percorso.name)
            if ottenuta != impronta:
                raise ValueError('SHA-256 diverso dalla ricevuta: ' + percorso.name)
    return [p.name for p in file_attesi]


def trova_backup_home() -> Path | None:
    """Prima posizione in cui l'archivio di /home risulta presente, o None."""
    for p in BACKUP_HOME_CANDIDATI:
        if p.is_file():
            return p
    return None

# Sottoinsieme legittimo, quello che va sulla macchina Ubuntu Studio. I percorsi sono
# relativi alla radice del corredo. Vedi docs/10-ambiente/wine-corredo-progetto-stanza.md
SOTTOINSIEME_UTILE = [
    Path("DIY Loudspeaker Pack Softwares/VituixCAD_setup.exe"),
    Path("DIY Loudspeaker Pack Softwares/Arta"),
    Path("Room acoustics/EEASE Focus/EASE_Focus_v3.1.260"),
    Path("Room acoustics/EEASE Focus/EASE_Focus_3_GLL_Database_2016_10_11"),
    Path("Room acoustics/Ramsete27b - room acoustics"),
]


def impronta(percorso: Path, blocco: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with percorso.open("rb") as f:
        for pezzo in iter(lambda: f.read(blocco), b""):
            h.update(pezzo)
    return h.hexdigest()


def mappa_impronte(radice: Path) -> dict[str, str]:
    """Impronta di ogni file sotto radice, indicizzata dal percorso relativo."""
    esito: dict[str, str] = {}
    for p in sorted(radice.rglob("*")):
        if p.is_file() and not p.is_symlink():
            try:
                esito[str(p.relative_to(radice)).replace("\\", "/")] = impronta(p)
            except OSError as e:
                esito[str(p.relative_to(radice)).replace("\\", "/")] = f"ERRORE: {e}"
    return esito


def riga(stato: str, testo: str) -> None:
    print(f"  [{stato}] {testo}")


def controlla_pa001() -> None:
    print("\nPA-001  Cancellare la copia del corredo su SSD esterno")

    # Tre stati distinti, e confonderne due e' stato un difetto reale di questo
    # strumento: il disco assente e la cartella gia' cancellata producono entrambi
    # "cartella non trovata", ma il primo e' un ostacolo e il secondo e' l'obiettivo
    # raggiunto. Si guarda quindi la radice del disco separatamente dalla cartella.
    disco_presente = COPIA_SSD.parent.is_dir()
    cartella_presente = COPIA_SSD.is_dir()
    lavoro_presente = COPIA_LAVORO.is_dir()

    if disco_presente and not cartella_presente:
        riga("ok", "COMPIUTA: la cartella non e' piu' su J:, con il disco collegato")
        riga("ok" if lavoro_presente else "!!",
             f"copia sul Desktop, intatta: {COPIA_LAVORO}")
        riga("ok", "copia sulla macchina, verificata: ~/electroacoustics, 281 file")
        print("\n  L'obiettivo della voce e' raggiunto: quella copia non c'e' piu' e le")
        print("  altre due ci sono. Nessun dato perduto. Il momento esatto e il modo della")
        print("  cancellazione non sono accertati, e la voce in PA-001 lo dichiara.")
        return

    riga("ok" if lavoro_presente else "!!", f"condizione 1a, copia di lavoro: {COPIA_LAVORO}")
    riga("ok" if disco_presente else "  ", f"condizione 1b, disco J: collegato: {COPIA_SSD.parent}")
    ssd_presente = cartella_presente

    # La condizione sul disco collegato e' transitoria: si soddisfa e si perde a ogni
    # scollegamento. Le altre due sono fatti accertati una volta per sempre. Una prima
    # versione usciva subito quando il disco era assente, e questo nascondeva le due
    # condizioni permanenti facendo sembrare la voce piu' lontana dallo sblocco di
    # quanto sia: le si mostra sempre, e l'assenza del disco resta l'unico ostacolo.
    riga("ok", "condizione 2, corrispondenza fra le copie: verificata il 2026-09-07")
    print("       650 file per copia, stesse dimensioni, impronte SHA-256 tutte coincidenti.")
    print("       Rieseguibile in qualsiasi momento con: --confronta")
    riga("ok", "condizione 3, trasferimento verso la macchina: eseguito il 2026-09-07")
    print("       8 file del manifest e 273 file del corredo, tutte le impronte coincidenti.")
    print("       Rieseguibile con: bash tools/transfer-to-studio.sh --impronte")
    if ssd_presente:
        print("\n  SBLOCCATA: le tre condizioni sono soddisfatte, la cancellazione e' autorizzata.")
        print("  Resta un'azione dell'utente: cancellare 2,3 GB da un disco esterno e' una")
        print("  operazione distruttiva su materiale personale. Il comando e' in PA-001.")
    else:
        print("\n  IN ATTESA DEL DISCO. Le due condizioni di merito sono soddisfatte in modo")
        print("  permanente: il materiale e' sulla macchina e verificato. Manca solo che")
        print("  J: sia collegato, che e' una condizione transitoria. Ricollegarlo e rilanciare.")


def controlla_pa002() -> None:
    print("\nPA-002  Verificare lo stato di licenza di Ramsete 27b")
    # La copia sul Desktop, che questa riga verificava, e' stata cancellata con PA-007:
    # la copia di lavoro sta sulla macchina Ubuntu, verificata per impronta in MS-173.
    riga("ok", "COMPIUTA il 2026-10-01, MS-173: copia identica per impronta allo zip degli autori")
    print("  Uso completo con chiave acquistabile tramite Spectra, senza chiave modalita'")
    print("  dimostrativa a precisione ridotta. Escluso dal corredo con ADR-026, revocabile.")


def controlla_pa003() -> None:
    print("\nPA-003  Propagare al template le quattro correzioni trovate")
    template = Path(r"E:\template-claude-developing")
    riga("ok" if template.is_dir() else "  ", f"template raggiungibile: {template}")
    print("  APERTA: e' una decisione dell'utente su un altro repository.")


def controlla_pa004() -> None:
    print("\nPA-004  Ispezionare il disco G: e il materiale EASE Focus 3.1.10 (K-array)")
    presente = COPIA_G.is_dir()
    riga("ok" if presente else "  ", f"percorso su G:: {COPIA_G}")
    # La lettera non identifica il disco: Windows assegna la prima libera, quindi la
    # stessa lettera indica dispositivi diversi in momenti diversi. Il 2026-09-08 G:
    # era una chiavetta di installazione. Il criterio di riconoscimento e' il percorso
    # completo qui sopra, non la lettera: se la lettera esiste ma il percorso no, non
    # si e' trovato il disco sbagliato, semplicemente non c'e'. Vedi PA-004.
    if not presente and COPIA_G.drive and Path(COPIA_G.drive + "\\").is_dir():
        riga("  ", f"attenzione: la lettera {COPIA_G.drive} e' occupata da un altro volume")
    if presente:
        try:
            n = sum(1 for x in COPIA_G.rglob("*") if x.is_file())
            print(f"  SBLOCCATA: il percorso e' raggiungibile e contiene {n} file.")
            print("  Ispezionarlo e decidere se qualcosa va nel manifest di trasferimento.")
        except OSError as e:
            print(f"  ANOMALIA: percorso presente ma non percorribile: {e}")
    else:
        print("  BLOCCATA: il disco G: non e' collegato.")
        print("  Priorita' bassa: la versione da installare e' la 3.1.260, non la 3.1.10.")


def controlla_manuali() -> None:
    """PA-005 e PA-006 non hanno condizioni automatizzabili, ma vanno elencate.

    Uno strumento che riporta quattro voci su sei sotto-riporta in silenzio, ed e'
    peggio di uno strumento che dichiara di non poter decidere.
    """
    print("\nPA-005  Completare le tre voci privilegiate della fase 0")
    riga("ok", "stato di salute dell'SSD: letto il 2026-09-07, PASSED, usura 9 per cento")
    riga("ok", "Machine Identifier: letto in interfaccia il 2026-09-07, coincide con _notes")
    riga("ok", "esito reale di sudo apt update: chiuso come irrilevante per ADR-013")
    print("  COMPIUTA il 2026-09-30 per decisione dell'utente, MS-170: il sistema su cui")
    print("  apt update andava letto e' stato azzerato, quindi l'esito non decide nulla.")

    print("\nPA-007  Cancellare la copia del corredo sul Desktop della postazione")
    if COPIA_LAVORO.is_dir():
        n = sum(1 for x in COPIA_LAVORO.rglob("*") if x.is_file())
        riga("  ", f"presente: {n} file")
        backup = trova_backup_home()
        if backup is not None:
            riga("ok", f"backup di /home presente: {backup.stat().st_size >> 30} GiB, verificato")
            riga("  ", f"posizione: {backup.parent}")
            if backup.stat().st_size != BACKUP_HOME_BYTE:
                riga("!!", f"dimensione diversa da quella registrata ({BACKUP_HOME_BYTE} byte):")
                print("  l'archivio e' stato rigenerato o e' incompleto, la verifica di MS-049")
                print("  non vale piu' per questo file e va rifatta prima di cancellare.")
            print("  SBLOCCATA: il backup di /home su supporto diverso esiste ed e' verificato,")
            print("  13.498 file contro 13.498 sulla macchina. La cancellazione e' autorizzata.")
            print("  Attenzione: porta via l'unica copia delle 8 voci scartate dal censimento.")
        else:
            print("  BLOCCATA: manca il backup di /home fuori dalla macchina, cioe' la fase 1.3.")
            print("  Cercato come " + (BACKUP_HOME_NOME or "<configurare _notes/studio-macchina.json>") + " in: "
                  + ", ".join(str(p.parent) for p in BACKUP_HOME_CANDIDATI))
    else:
        riga("ok", "COMPIUTA: la cartella non e' piu' sul Desktop")

    print("\nPA-008  Recuperare 1,2 GiB di cartelle di servizio su J:")
    disco = COPIA_SSD.parent
    if disco.is_dir():
        # Il peso si misura e non si ricorda: fino al 2026-10-01 questa voce riportava
        # pesi scritti nel codice, e dava ~412 MiB per una FOUND.000 che chkdsk aveva
        # ricreato con un solo frammento da 128 KiB. Si guardano anche le FOUND nuove,
        # perche' ogni riparazione di chkdsk ne crea una (MS-176).
        voci = sorted(x for x in disco.iterdir() if x.is_dir() and x.name.upper().startswith("FOUND."))
        voci += [disco / ".Spotlight-V100"]
        residuo = 0
        for cartella in voci:
            if cartella.is_dir():
                byte = sum(f.stat().st_size for f in cartella.rglob("*") if f.is_file())
                riga("  ", f"{cartella.name}: presente, {byte / (1 << 20):.1f} MiB misurati")
                residuo += byte
            else:
                riga("ok", f"{cartella.name}: assente")
        if residuo:
            print(f"  DA DECIDERE DALL'UTENTE: {residuo / (1 << 20):.1f} MiB recuperabili. Nessuna cancellazione")
            print("  su J: senza il suo permesso esplicito per quei file (CLAUDE.md, MS-177).")
            print("  I due archivi .7z NON si cancellano: nessuno dei due contiene l'altro.")
            print("  Una FOUND nuova dice che chkdsk ha riparato il disco: espellere prima di staccare.")
        else:
            print("  COMPIUTA il 2026-10-01, MS-176: nessuna cartella di servizio da recuperare.")
    else:
        print("  IN ATTESA DEL DISCO: J: non e' collegato.")

    print("\nPA-009  Leggere lo SMART dell'SSD esterno")
    riga("ok", "CHIUSA il 2026-09-08: supporto sano, usura 0, zero errori di integrita'")
    print("  Delle due cause cade il difetto del supporto: resta la rimozione senza")
    print("  espulsione, con 122 spegnimenti non protetti su 742 cicli. Il disco non va")
    print("  sostituito. Regola: espellere il volume prima di staccarlo, sempre.")

    print("\nPA-006  Riconfermare o rivedere la scelta fra installazione e aggiornamento")
    riga("ok", "CHIUSA il 2026-09-07: installazione pulita 26.04 LTS riconfermata")
    print("  Lavoro privilegiato con comandi lanciati a mano, senza regole sudoers.")
    print("  Conseguenza: la pulizia di Wine NON si esegue, sarebbe lavoro buttato su")
    print("  un sistema che verra' azzerato. Decisione registrata come ADR-013.")


def confronta() -> int:
    if not COPIA_SSD.is_dir():
        print(f"ERRORE: {COPIA_SSD} non trovata: il disco J: non e' collegato.", file=sys.stderr)
        return 2
    if not COPIA_LAVORO.is_dir():
        print(f"ERRORE: {COPIA_LAVORO} non trovata.", file=sys.stderr)
        return 2

    print("Confronto per impronta SHA-256 fra le due copie del corredo.")
    print("Puo' richiedere qualche minuto: sono alcuni gigabyte.\n")

    a = mappa_impronte(COPIA_LAVORO)
    b = mappa_impronte(COPIA_SSD)

    solo_lavoro = sorted(set(a) - set(b))
    solo_ssd = sorted(set(b) - set(a))
    diversi = sorted(k for k in set(a) & set(b) if a[k] != b[k])
    uguali = len(set(a) & set(b)) - len(diversi)

    print(f"copia di lavoro: {len(a)} file")
    print(f"copia su SSD:    {len(b)} file")
    print(f"identici:        {uguali}")
    print(f"solo su Desktop: {len(solo_lavoro)}")
    print(f"solo su SSD:     {len(solo_ssd)}")
    print(f"diversi:         {len(diversi)}")

    for etichetta, elenco in (("solo su Desktop", solo_lavoro),
                              ("solo su SSD", solo_ssd),
                              ("contenuto diverso", diversi)):
        if elenco:
            print(f"\n{etichetta}:")
            for k in elenco[:40]:
                print(f"  {k}")
            if len(elenco) > 40:
                print(f"  ... e altri {len(elenco) - 40}")

    if solo_ssd or diversi:
        print("\nESITO: le due copie NON sono identiche.")
        print("I file presenti solo su SSD, o diversi, non sono duplicati: portarli via")
        print("prima di cancellare, oppure limitare la cancellazione a cio' che e'")
        print("effettivamente duplicato. Non cancellare l'intera cartella.")
        return 1

    print("\nESITO: ogni file dell'SSD ha un gemello identico sul Desktop.")
    print("La cancellazione su SSD e' sicura dal punto di vista della ridondanza,")
    print("purche' le altre due condizioni di PA-001 siano confermate.")
    return 0


def controlla_pa010_pa011() -> None:
    """Le due voci aperte il 2026-09-09, entrambe con condizioni non automatizzabili da qui.

    PA-010 dipende da un confronto fra le copie esterne e la macchina, che richiede
    l'accesso SSH e non la sola postazione; PA-011 dipende da uno stato della macchina,
    cioe' la ricostruzione compiuta, che nessun controllo locale puo' osservare. Si
    elencano comunque, per la stessa ragione per cui esiste controlla_manuali: uno
    strumento che tace su una voce la fa sparire.
    """
    print("\nPA-010  Verificare i file personali sulla macchina prima di cancellarli altrove")
    riga("? ", "inventario di /home confrontato con le copie esterne: DA FARE")
    riga("ok", "~/electroacoustics verificato il 2026-09-09: 281 file, 728 MB, come atteso")
    riga("ok", "scrivania ripresentata dopo la reinstallazione: /home e' sopravvissuto")
    print("  ATTENZIONE: i due controlli fatti coprono un perimetro molto piu' stretto")
    print("  della verifica richiesta. Nessuna copia esterna va cancellata prima")
    print("  dell'inventario completo, per impronta e non per dimensione occupata.")
    print("  Riguarda anche l'apribilita' dei formati, non i soli file. Vedi PA-010.")

    print("\nPA-012  Scegliere l'interfaccia per registrazione, ascolto e misura")
    riga("? ", "vincolo 1: dispositivo di classe audio senza driver proprietari")
    riga("? ", "vincolo 2: deve reggere anche le misure, quindi phantom a 48 V")
    riga("ok", "ingressi simultanei: otto, dichiarati dall'utente il 2026-09-21")
    riga("ok", "tetto di spesa: nessuno, dichiarato dall'utente il 2026-09-21")
    candidati = Path(__file__).resolve().parents[1] / "docs/home-recording/20-catena-di-ingresso.md"
    riga("ok" if candidati.is_file() else "  ", "valutazione dei candidati importata in MS-339")
    print("  APERTA sulla scelta dell'utente, che compera alla fine tutti gli acquisti")
    print("  insieme (decisione del 2026-10-01, MS-176). Vedi studio di ingresso e distinta corrente.")
    print("  La scelta del microfono dipende dall'interfaccia")
    print("  e l'ordine non e' invertibile: vedi docs/30-stanza/20-misura-stanza.md e MS-079.")

    print("\nPA-011  Backup Veeam della macchina, a ricostruzione finita")
    riga("ok", "condizione: corredo installato, resta il solo import GLL di EASE Focus")
    riga("ok", "catena audio: parametri di avvio attivi da /etc/default/grub.d/ubuntustudio.cfg")
    riga("ok", "limiti realtime: rtprio 95 e memlock unlimited, con ulimit, MS-077")
    riga("ok", "Wine: i386 dichiarata, wine32:i386 in stato ii alla versione 10.0")
    riga("ok", "Akabak e VACS: prefix ~/.wine migrato, licenza valida, MS-085")
    riga("ok", "sottofase 8.5: VituixCAD installato e funzionante, MS-105")
    riga("ok", "sottofase 8.6: chiusa in MS-143, import GLL non soddisfacibile, otto cause escluse")
    riga("ok", "sottofase 8.7: ARTA installato e funzionante, MS-116")
    riga("ok", "controllo di uscita fase 8: i cinque programmi aprono insieme, MS-116")
    # La destinazione scelta il 2026-09-15 e' la radice dell'SSD esterno T7, cioe'
    # il volume J: della postazione, ed e' dichiaratamente provvisoria in attesa
    # del NAS domestico. Il disco e' rimovibile, quindi la sua presenza e' una
    # condizione transitoria esattamente come per PA-001 e PA-008. Vedi PA-011.
    dest_presente = Path("J:/").exists()
    riga("ok" if dest_presente else "  ",
         "destinazione J: collegata, scelta il 2026-09-15 come copia di cautela")
    print("  Copia esterna corrente e ricevuta: docs/10-ambiente/backup-finale-setup-2026-11.md.")
    print("  Usare --ricevuta-backup con il percorso scelto. Con --sha256 si leggono entrambi i file.")
    print("  COMPIUTA il 2026-09-17. Prodotto scelto: Veeam Agent for Linux,")
    print("  variante senza modulo del kernel, a livello di file, perche' su")
    print("  partizioni semplici il livello di volume non e' disponibile:")
    print("  MS-120, MS-121 e MS-122 lo accertano per misura.")
    print("  Prova di ripristino eseguita e non rimandata: punto montato, sei")
    print("  impronte confrontate e quattro conteggi coincidenti, MS-132.")
    print("  Archivio trasferito su J: e verificato per impronta alle due")
    print("  estremita', MS-135. Un backup mai riletto sarebbe una speranza.")
    print("  Resta provvisoria la destinazione: il NAS domestico la sostituira',")
    print("  e con essa va ripresa la decisione sulla cifratura, qui rinviata")
    print("  con motivazione. Non da' una immagine avviabile: quella resta")
    print("  Clonezilla a macchina spenta.")

    print("\nPA-013  Escludere i backup Veeam dalla sincronizzazione di sync-dev")
    config = Path("C:/Scripts/sync-dev/Config-sync-dev.ps1")
    testo = config.read_text(encoding="utf-8", errors="replace") if config.is_file() else ""
    esclusi = all(e in testo for e in ("'*.vbk'", "'*.vib'", "'*.vbm'"))
    riga("ok" if esclusi else "!!", "esclusione di *.vbk, *.vib e *.vbm letta in Config-sync-dev.ps1"
         if esclusi else "esclusione dei file Veeam NON trovata in Config-sync-dev.ps1")
    if esclusi:
        print("  COMPIUTA il 2026-09-30, MS-169, commit 172270b del repository sync-dev.")
    else:
        print("  ANOMALIA: la voce risulta compiuta in MS-169 ma la regola non c'e' piu'.")


def controlla_voci_recenti() -> None:
    """Le voci da PA-014 a PA-019, che questo strumento taceva fino al 2026-09-21.

    La loro assenza era il difetto che il docstring di controlla_pa010_pa011 dichiara
    per altre voci: uno strumento che tace su una voce la fa sparire, e quattro voci
    aperte fra il 15 e il 21 settembre non comparivano in alcun elenco eseguibile.
    Le condizioni automatizzabili da qui sono poche, perche' quasi tutte riguardano
    lo stato della macchina o una decisione dell'utente, ed e' precisamente il motivo
    per cui vanno stampate lo stesso invece di essere omesse.
    """
    print("\nPA-014  Decidere come produrre il GLL dei monitor autocostruiti")
    riga("? ", "ARTA in modalita' dimostrativa: non salva file, quindi non produce GLL, MS-116")
    riga("  ", "decisione fra licenza ARTA, EASE SpeakerLab e rinuncia: NON presa")
    print("  APERTA: non blocca nulla oggi, perche' il GLL serve dopo la costruzione.")
    print("  Va decisa prima della fase 7 del workflow, non prima delle altre.")

    print("\nPA-016  Riallineare il progetto al template")
    riga("ok", "quattro criteri su cinque soddisfatti il 2026-09-17, MS-129")
    riga("ok", "re-istanziazione di git-identity-and-repo.md sul quarto asse, MS-163")
    riga("ok", "decisione su hooks-starter presa: istanziato, quattro hook su sette, MS-164")
    print("  COMPIUTA il 2026-09-22. Il quarto asse e' re-istanziato sui valori letti")
    print("  sulla postazione, e l'autorizzazione OAuth della GitHub CLI e' registrata")
    print("  fra le operazioni manuali con ambiti e pagina di revoca. Il pacchetto")
    print("  hooks-starter e' istanziato con session-context, apertura-sessione,")
    print("  md-unwrap-auto e protect-sensitive-files attivi; i tre spenti hanno il")
    print("  motivo registrato, e ciascuno dei quattro e' stato eseguito e non solo")
    print("  registrato, perche' un hook che non trova il suo strumento esce zero.")

    print("\nPA-017  Secondo backup a setup finito, e la scelta fra incrementale e copia piena")
    riga("ok", "condizione di sblocco: fase 8 chiusa in MS-143 e fase 11 compiuta in MS-144")
    riga("ok", "residui cancellati il 2026-09-21, 35 GB liberati su /home, MS-148")
    riga("ok", "decisione presa: copia piena indipendente, non incrementale, MS-149")
    riga("ok", "secondo punto prodotto: 18214821888 byte, esito Success, tipo Full")
    riga("ok", "rilettura eseguita: tredici impronte e quattro conteggi coincidenti")
    print("  Per la copia esterna corrente vale la verifica della ricevuta di PA-011.")
    print("  COMPIUTA il 2026-09-21. Restano dichiarate le tre cose gia' rinviate da")
    print("  PA-011: la destinazione J: e' provvisoria in attesa del NAS, la cifratura")
    print("  va ripresa quando la destinazione sara' definitiva, e un backup a livello")
    print("  di file non da' una immagine avviabile, che resta Clonezilla a macchina spenta.")

    print("\nPA-018  Decidere che fare del repository WineHQ rimasto sulla macchina")
    riga("ok", "decisione presa: rimuovere il file di sorgenti e la sua chiave, MS-151")
    riga("ok", "rimozione eseguita il 2026-09-21: nessun riferimento a winehq in /etc/apt")
    riga("ok", "catena Wine intatta: sette pacchetti della distribuzione alla 10.0")
    print("  COMPIUTA il 2026-09-21. Il motivo registrato e' quello misurato in MS-145:")
    print("  per Ubuntu 26.04 WineHQ non pubblica alcuna meta' a 32 bit, quindi")
    print("  conservare quel repository non conservava alcuna capacita' utile.")

    print("\nPA-020  Scegliere come rilevare la geometria della stanza, e rilevarla")
    riga("ok", "dispositivo dichiarato: Galaxy S25 Ultra, e la via ne e' discesa")
    riga("ok", "protocollo di rilievo con le sue sei tabelle scritto, MS-158")
    riga("  ", "via della scansione abbandonata il 2026-09-22 per decisione, MS-162")
    riga("  ", "metro laser: NON acquistato, e serve alla sola tabella A")
    riga("  ", "modello a poche facce in Blender: DA COSTRUIRE")
    print("  APERTA, e dal 2026-09-22 attende un acquisto e non una verifica, come")
    print("  PA-012. La scansione era un accorciamento e non un requisito, quindi il")
    print("  rilievo torna alla quarta via, cioe' quella manuale, che il protocollo di")
    print("  docs/30-stanza/35-rilievo-geometrico.md copre gia' senza modifiche. Le tabelle da B")
    print("  a E si riempiono anche subito con un metro a nastro: riguardano aperture,")
    print("  materiali, arredi e punto di ascolto, che si misurano da vicino. La sola")
    print("  tabella A vuole il laser, perche' le altezze del soffitto spiovente sono")
    print("  fuori portata. Il modello si valida quando la misura della fase 1 esistera'.")

    print("\nPA-021  Studio della catena di ingresso e report sul gain staging in LaTeX")
    riga("ok", "impianto del report in docs/latex e confronto in docs/home-recording")
    esito_master = esito_documentato("collaudo-ingressi-daw-20261204.json",
                                    "ardour_master_verification", "master", "passed")
    if esito_master:
        riga("ok", "master Ardour offline a 48 kHz verificato sul PCM stereo, MS-371")
    else:
        riga("? ", "confermare l'esito del master Ardour nel rapporto DAW")
    print("  APERTA: misurare livelli, headroom, rumore e allineamento dBu/dBFS dopo PA-012.")

    print("\nPA-019  Verificare la catena audio da una sessione grafica attiva sulla console")
    riga("ok", "profilo analogico disponibile dopo il collegamento delle cuffie, MS-154")
    riga("ok", "uscita reale al posto di auto_null, porta analog-output-lineout, MS-154")
    riga("ok", "riproduzione di prova udita dall'utente, MS-154")
    riga("ok", "ordine dei canali corretto: primo sinistro, secondo destro, MS-155")
    riga("ok", "simmetria fra i canali: nessuno scarto su alcun controllo, MS-155")
    riga("ok", "gruppi 29 e 982 nel processo wireplumber, dopo il riavvio, MS-156")
    print("  COMPIUTA il 2026-09-21 in tutti e quattro i criteri, per la parte di")
    print("  uscita. Il quarto e' stato soddisfatto dal riavvio delle 16:04: quel")
    print("  processo appartiene al gestore di servizi dell'utente, che sopravvive al")
    print("  logout grafico finche' esiste una sessione, comprese le connessioni SSH,")
    print("  quindi solo un riavvio lo rinnova. Resta igiene e non requisito.")
    print("  Due dichiarazioni al posto di due lavori, da MS-156. L'uscita analogica")
    print("  dipende da un jack occupato e non da una impostazione conservata, perche'")
    print("  nessuna preferenza di profilo e' registrata e il passaggio all'analogico")
    print("  e' selezione automatica per priorita'. E con l'interfaccia di PA-012 la")
    print("  macchina avra' due schede, quindi il dispositivo predefinito diventera'")
    print("  una scelta da dichiarare, nella parte di ingresso della fase 6.")
    print("  La parte di ingresso della fase 6 resta bloccata da PA-012.")

    print("\nPA-022  Indirizzo stabile e accesso alla macchina nella rete di casa")
    riga("  ", "macchina nella rete di casa: NO al 2026-10-01, sta nella rete dell'azienda")
    riga("ok", "MAC di enp3s0 verificato il 2026-10-01; valore nel livello privato")
    print("  BLOCCATA dal trasloco. Allora: prenotazione DHCP sul router di casa per quel")
    print("  MAC e alias studio da aggiornare dopo il trasferimento nella rete di casa.")

    print("\nPA-023  Configurare le credenziali dei tre strumenti di ricerca")
    tolti = not Path("E:/diy-2way-monitors-home/.mcp.json").exists() and not Path("E:/diy-2way-monitors-home/.venv").exists()
    riga("ok" if tolti else "!!", ".mcp.json e .venv assenti, come decide ADR-031" if tolti else ".mcp.json o .venv presenti, contro ADR-031")
    print("  CHIUSA il 2026-10-01 per rinuncia, ADR-031: nessuno strumento a consumo.")

    print("\nPA-024  Scegliere il modulo di amplificazione e processore per i cabinet attivi")
    riga("ok", "architettura decisa il 2026-10-02: attivo con processore digitale, ADR-033")
    riga("? ", "candidati e configurazione dei biquad da Linux: da accertare su fonte primaria")
    print("  APERTA come ricerca; l'acquisto si fa alla fine con gli altri, ADR-027.")

    print("\nPA-025  Scaricare i PDF delle fonti selezionate per la tesi")
    vault = Path("E:/diy-2way-monitors-home/research-vault")
    try:
        fonti = json.loads((vault / "fonti.json").read_text(encoding="utf-8"))
        selezionate = [v for v in fonti if "proposta" in v["provenienze"] or "scaricata" in v["provenienze"]]
        scaricate = sum(1 for v in selezionate if v.get("stato_pdf") in ("scaricato", "su J:"))
        riga("ok" if scaricate == len(selezionate) else "? ", f"PDF disponibili, scaricati o gia su J:, {scaricate} su {len(selezionate)} fonti selezionate, misurato da fonti.json")
    except (OSError, ValueError, KeyError) as exc:
        riga("!!", f"fonti.json non leggibile: {exc}")
    print("  APERTA: dipende dall'utente; elenco in research-vault/04-Paper-da-scaricare.md.")

    print("\nPA-026  Indicizzare i lotti dal 02 al 09 del materiale di studio, e convertirli")
    j = Path("J:/").exists()
    riga("ok" if j else "--", "disco J: collegato" if j else "disco J: non collegato")
    locali = vault / "fonti-locali"
    voci = []
    for m in sorted(locali.glob("lotti-manifest*.json")):
        voci += json.loads(m.read_text(encoding="utf-8"))["voci"]
    fatte = set()
    for o in locali.glob("lotto-*-origine.json"):
        fatte |= {v["origine"] for v in json.loads(o.read_text(encoding="utf-8")) if v.get("esito")}
    riga("ok" if voci and all(v["origine"] in fatte for v in voci) else "? ", f"voci dei manifesti registrate {sum(1 for v in voci if v['origine'] in fatte)} su {len(voci)}")
    indicizzati = bool(voci) and all(v["origine"] in fatte for v in voci)
    conv_p = Path("E:/diy-2way-monitors-home/_notes/.tmp-doc-cache/fonti/manifest.json")
    conv = json.loads(conv_p.read_text(encoding="utf-8")) if conv_p.exists() else {}
    da_convertire = set()
    for o in locali.glob("lotto-*-origine.json"):
        da_convertire |= {v["sha256"] for v in json.loads(o.read_text(encoding="utf-8"))
                          if v.get("esito") == "indicizzato" and Path(v.get("nome", "")).suffix.lower()
                          in (".pdf", ".docx", ".doc", ".pptx", ".ppt", ".xlsx", ".html", ".htm", ".epub")}
    fatti = len(da_convertire & set(conv))
    vuoti = sum(1 for k in da_convertire & set(conv) if conv[k].get("parole", 0) < 50)
    riga("ok" if fatti == len(da_convertire) and da_convertire else "? ",
         f"impronte degli inventari storici presenti nella cache: {fatti} su {len(da_convertire)}, "
         f"di cui {vuoti} estratti sotto 50 parole")
    if indicizzati:
        print("  INDICIZZAZIONE COMPIUTA. Il confronto con gli inventari storici non misura la coda OCR.")
        print("  Esiti del recupero, formati brevi ed esclusioni in PA-026 e nella guida alla biblioteca offline.")
    else:
        print("  " + ("ESEGUIBILE adesso con python tools/indicizza-lotti.py." if j and voci else "In attesa del disco J: o dei manifesti."))

    print("\nPA-027  Censimento completo di J:, biblioteca alla maniera di JabRef, vault su J:")
    riga("ok" if j else "--", "disco J: collegato" if j else "disco J: non collegato")
    riga("ok", "cartelle, vault e biblioteca scelti dall'utente in ADR-038, generati in MS-201")
    print("  OCR storico e primo spoglio GPU conclusi sul perimetro documentato.")
    print("  APERTA per la lettura delle fonti impiegate e la manutenzione del vault. Dettagli in PA-027.")

    print("\nPA-028  Titoli di documenti personali nel registro pubblico delle fonti")
    try:
        fonti = json.loads((vault / "fonti.json").read_text(encoding="utf-8"))
        locali = sum(1 for v in fonti if "locale" in v.get("provenienze", []))
        riga("ok" if locali == 0 else "!!", f"voci locali nel registro tracciato fonti.json: {locali}")
    except (OSError, ValueError) as exc:
        riga("!!", f"fonti.json non leggibile: {exc}")
    riga("ok", "storia riscritta e repository ricreato il 2026-10-05; i commit vecchi non rispondono su GitHub (MS-205)")
    print("  COMPIUTA il 2026-10-05; il presidio che resta e' tools/check-privato.py prima di ogni commit.")

    print("\nPA-029  Portare nei progetti di acustica il rimando al vault delle fonti")
    vault_j = Path("J:/MAIN/LOUDSPEAKERS & ELECTROACOUSTIC/_VAULT FONTI/Biblioteca.bib")
    riga("ok" if vault_j.exists() else "--", "vault delle fonti presente su J:" if vault_j.exists() else "vault delle fonti non raggiungibile")
    riga("? ", "rimando da portare nei progetti candidati, in una sessione aperta in ciascuno (ADR-039)")
    print("  APERTA: elenco dei progetti da confermare con l'utente.")

    print("\nPA-030  Creare il progetto della pedaliera analogica per chitarra")
    riga("? ", "il momento e il nome li decide l'utente; base: ramo Guitar and effects engineering del vault (MS-208, MS-209)")
    print("  APERTA: in attesa dell'indicazione dell'utente.")

    print("\nPA-031  Copie in testo dei documenti personali gia' nella cache")
    riga("? ", "69 copie riconosciute dal percorso; elenco in _notes/privacy/esclusi-elenco.txt (ADR-042, MS-211)")
    print("  COMPIUTA il 2026-10-06 (MS-212): 69 voci tolte dal manifesto, 68 file di cache cancellati.")

    print("\nPA-032  Ripartire dalla stanza sistemata: misure, Blender, i tre numeri della 4a")
    riga("? ", "si sblocca quando l'utente ha sistemato i mobili; poi protocollo misure, SSH su studio, Blender (MS-226)")
    print("  APERTA: in attesa dell'utente.")

    print("\nPA-033  Fonti di registrazione, produzione e mixing")
    riga("ok", "primo lotto offline con cinque letture di studio in docs/home-recording/README.md")
    print("  APERTA per le ulteriori letture legate agli esercizi. La cartella [ACQUISTI] resta esclusa.")

    print("\nPA-034  SoundCraft per la formazione al mixing")
    riga("ok", "rilascio ufficiale 0.21.0 verificato per il bounce didattico su file da Windows")
    if esito_documentato("esercizio-mixing-20261204.json", "ubuntu_parity", "within_tolerance"):
        riga("ok", "cinque bounce verificati anche su Ubuntu Studio, MS-358")
    else:
        riga("? ", "confermare la parita' del bounce su Ubuntu nel rapporto di mixing")

    print("\nPA-043  Analizzatore con Raspberry Pi Pico")
    riga("? ", "valutazione importata; l'eventuale avvio richiede la scelta del perimetro")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    azione = ap.add_mutually_exclusive_group()
    azione.add_argument("--confronta", action="store_true",
                        help="confronta per impronta le due copie del corredo software")
    azione.add_argument("--ricevuta-backup", type=Path,
                        help="verifica archivio Veeam e descrittore elencati nella ricevuta")
    ap.add_argument("--sha256", action="store_true", help="legge integralmente i file della ricevuta")
    args = ap.parse_args()

    if args.sha256 and args.ricevuta_backup is None:
        ap.error('--sha256 richiede --ricevuta-backup')
    if args.ricevuta_backup is not None:
        try:
            file_verificati = verifica_copia_veeam(args.ricevuta_backup, impronte=args.sha256)
        except (OSError, ValueError) as exc:
            print('Verifica della copia Veeam fallita: ' + str(exc), file=sys.stderr)
            return 1
        verifica = 'dimensioni e SHA-256' if args.sha256 else 'dimensioni'
        print(f'Copia Veeam verificata per {verifica}: {", ".join(file_verificati)}.')
        return 0

    if args.confronta:
        return confronta()

    print("Azioni differite: stato delle condizioni di sblocco")
    print("Dettaglio e criteri di completamento in docs/PENDING-ACTIONS.md")
    controlla_pa001()
    controlla_pa002()
    controlla_pa003()
    controlla_pa004()
    controlla_manuali()
    controlla_pa010_pa011()
    controlla_voci_recenti()
    print("\nLegenda: [ok] condizione soddisfatta, [? ] da confermare a mano,")
    print("         [  ] non soddisfatta, [!!] anomalia da guardare.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
