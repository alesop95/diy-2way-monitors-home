#!/usr/bin/env python3
"""Esegue e registra gli interventi locali del calendario Ubuntu Studio."""

import argparse
from contextlib import contextmanager
from datetime import date
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys
from tempfile import NamedTemporaryFile
import time
from uuid import UUID
from zipfile import BadZipFile, ZipFile

from manutenzione_studio import CADENZE, INTERVENTI, calendario, command, leggi_stato, scrivi_json, stato_veeam


RADICE = Path(__file__).resolve().parents[1]
RAPPORTO = Path("docs/10-ambiente/rapporto-interventi-studio.md")
NOME_STATO = "diy-studio-maintenance"
SCHEMA = "diy-studio-interventi-1"
BLOCCO = f"<!-- {SCHEMA}\n"
SHA256 = re.compile(r"[a-f0-9]{64}")
PACCHETTI = ("linux-lowlatency", "linux-realtime", "wine32:i386", "veeam", "freecad", "ardour",
             "pipewire", "wireplumber", "fluidsynth")
SERVIZI_RIPRISTINO = {"diy-listening-control.service", "diy-monitor-dsp.service", "pipewire.service"}
MOTORE_BANCO = Path(".local/opt/camilladsp-4.1.3-pipewire/camilladsp")
PROVE_DAW = ("collaudo_ingressi_daw", "sessione_ardour")


class Problema(ValueError):
    pass


class InAttesa(Problema):
    pass


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Problema(message)


def contratto():
    return {
        "esito": "disponibile", "rapporto": RAPPORTO.as_posix(),
        "sincronizza": "Riporta nel calendario locale le date periodiche verificate nel rapporto",
        "codici_uscita": {"0": "esito disponibile o completato", "1": "intervento in attesa", "2": "errore"},
        "interventi": {
            "banco_audio": {"esegui": [], "prova": "CamillaDSP su FIFO e file, test automatici PCM e routing DAW"},
            "revisione_software": {"esegui": [], "prova": "Piano APT in simulazione sulla cache locale"},
            "copia_esterna": {"esegui": ["--sessione", "--deposito-esterno"], "prova": "VBK e VBM verificati"},
            "full_veeam": {"esegui": [], "registra": ["--sessione"], "prova": "Success e nuovo Full integro"},
            "prova_recupero": {"esegui": [], "registra": ["--ricevuta", "--data"],
                               "prova": "ZIP QEMU con esito.json, restored-console.log e restored-image-info.json"},
        },
    }


def parser_cli():
    parser = Parser(description=__doc__)
    base = Path(os.environ.get("XDG_STATE_HOME") or Path.home() / ".local/state")
    parser.add_argument("--stato", type=Path, default=base / NOME_STATO, help="Cartella dello stato di manutenzione")
    comandi = parser.add_subparsers(dest="comando", required=True)
    comandi.add_parser("contratto", help="Descrive azioni e prove ammesse")
    comandi.add_parser("stato", help="Legge calendario e operazioni registrate")
    comandi.add_parser("sincronizza", help="Riporta nel calendario locale le date dal rapporto")
    esegui = comandi.add_parser("esegui", help="Esegue il controllo o indica i passi dell'operatore")
    esegui.add_argument("intervento", choices=INTERVENTI)
    esegui.add_argument("--sessione")
    esegui.add_argument("--deposito-esterno", type=Path)
    registra = comandi.add_parser("registra", help="Verifica una prova conclusa e la registra")
    registra.add_argument("intervento", choices=("full_veeam", "prova_recupero"))
    registra.add_argument("--sessione")
    registra.add_argument("--ricevuta", type=Path)
    registra.add_argument("--data", type=date.fromisoformat)
    return parser


@contextmanager
def blocco(radice):
    if os.name == "nt":
        import msvcrt
        path = radice / "_notes/.interventi-studio.lock"
        path.parent.mkdir(parents=True, exist_ok=True)
        handle = os.open(path, os.O_CREAT | os.O_RDWR | os.O_BINARY | os.O_TEMPORARY)

        def acquisisci():
            msvcrt.locking(handle, msvcrt.LK_NBLCK, 1)
    else:
        import fcntl
        handle = os.open(radice, os.O_RDONLY | os.O_DIRECTORY)

        def acquisisci():
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)

    try:
        termine = time.monotonic() + 5
        while True:
            try:
                acquisisci()
                break
            except OSError:
                if time.monotonic() >= termine:
                    raise Problema("Un altro intervento è in corso in questa copia del progetto") from None
                time.sleep(0.05)
        yield
    finally:
        os.close(handle)


def leggi_rapporto(path):
    try:
        raw = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return {}
    _, marker, tail = raw.partition(BLOCCO)
    payload, end, _ = tail.partition("\n-->\n")
    if not marker or not end:
        raise Problema("Il rapporto esistente non contiene un registro leggibile")
    rows = json.loads(payload)
    if not isinstance(rows, dict):
        raise Problema("Il registro degli interventi non è valido")
    for key, row in rows.items():
        nome, _, identita = key.partition(":")
        if (nome not in INTERVENTI or not isinstance(row, dict) or set(row) != {"data", "prova"}
                or not isinstance(row["prova"], str) or re.search(r"[|<>\r\n]", row["prova"])
                or "--" in row["prova"] or date.fromisoformat(row["data"]).isoformat() != row["data"]
                or not (SHA256.fullmatch(identita) or identita == row["data"])):
            raise Problema("Una riga del rapporto non è valida")
    return rows


def ordina(rows):
    return sorted(rows, key=lambda key: (rows[key]["data"], key), reverse=True)


def scrivi_rapporto(path, rows):
    lines = ["# Rapporto degli interventi su Ubuntu Studio", "",
             "Il comando `tools/interventi_studio.py` genera il rapporto dalle prove concluse.", "",
             "| Data | Intervento | Riscontro |", "|---|---|---|"]
    for key in ordina(rows):
        row = rows[key]
        lines.append(f"| {row['data']} | {INTERVENTI[key.partition(':')[0]]} | {row['prova']} |")
    lines.extend(("", BLOCCO.rstrip("\n"), json.dumps(rows, ensure_ascii=False, sort_keys=True, indent=2), "-->", ""))
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as handle:
        temporary = Path(handle.name)
        try:
            handle.write("\n".join(lines).encode("utf-8"))
            handle.close()
            temporary.replace(path)
        finally:
            handle.close()
            temporary.unlink(missing_ok=True)


def date_periodiche(recorded, rows):
    recorded = recorded.copy()
    for key, row in rows.items():
        nome = key.partition(":")[0]
        if nome in CADENZE and row["data"] > recorded.get(nome, ""):
            recorded[nome] = row["data"]
    return recorded


def aggiorna_scadenze(state, rows):
    path = state / "scadenze.json"
    precedenti = leggi_stato(path)
    recorded = date_periodiche(precedenti, rows)
    changed = recorded != precedenti
    if changed:
        scrivi_json(path, recorded)
    return changed


def stato(state, rows, oggi):
    ultimo = leggi_stato(state / "ultimo.json")
    v = ultimo.get("studio", {})
    tasks = calendario(oggi, v.get("latest_full"), date_periodiche(leggi_stato(state / "scadenze.json"), rows),
                      leggi_stato(state / "copia-esterna.json"), punto=v.get("latest_full_id"),
                      catalogo_disponibile="latest_full" in v)
    if tasks["full_veeam"]["da_fare"] and v.get("retention") and v["points"] >= v["retention"]:
        tasks["full_veeam"]["nota"] = "Conservazione al limite. Decidere prima come preservare i Full esistenti."
    return {"esito": "disponibile", "ultimo_controllo_utc": ultimo.get("utc"),
            "avvisi": len(ultimo.get("avvisi", [])), "scadenze": tasks,
            "registrazioni": [{"intervento": k.partition(":")[0], **rows[k]} for k in ordina(rows)]}


def su_studio():
    if sys.platform != "linux":
        raise Problema("Eseguire l'intervento nel terminale locale di Ubuntu Studio")


def fonti_banco(radice):
    script = radice / "tools/collauda-controllo-ascolto.py"
    worker = runpy.run_path(str(script))
    hashes = {p: hashlib.sha256((radice / p).read_bytes()).hexdigest() for p in worker["SOURCES"]}
    return script, worker, hashes


def identita_banco(radice, giorno):
    _, _, hashes = fonti_banco(radice)
    for name in PROVE_DAW:
        for module in (name, f"test_{name}"):
            path = f"tools/{module}.py"
            hashes[path] = hashlib.sha256((radice / path).read_bytes()).hexdigest()
    hashes["motore"] = hashlib.sha256((Path.home() / MOTORE_BANCO).read_bytes()).hexdigest()
    return hashlib.sha256(json.dumps([giorno, hashes], sort_keys=True).encode()).hexdigest()


def banco_audio(radice):
    script, worker, hashes = fonti_banco(radice)
    raw = subprocess.check_output([sys.executable, "-B", str(script), "--worker", "--binary",
                                   str(Path.home() / MOTORE_BANCO)],
                                  cwd=radice, timeout=90, stderr=subprocess.PIPE)
    report = json.loads(raw)
    report["source_sha256"] = hashes
    if not worker["valid_report"](report, hashes):
        raise Problema("Il banco CamillaDSP non conferma due frequenze, mute, livelli e servizio stabile")
    subprocess.run([sys.executable, "-B", "-m", "unittest", *(f"test_{name}" for name in PROVE_DAW)],
                   cwd=radice / "tools", check=True, capture_output=True, timeout=90)
    return "CamillaDSP su file a 44,1 e 48 kHz, test automatici PCM e routing DAW riusciti."


def freschezza_indici_apt(apt_dir=Path("/var/lib/apt")):
    lists = apt_dir / "lists"
    marker = apt_dir / "periodic/update-success-stamp"
    if not lists.is_dir() or not marker.is_file():
        return False
    # La data di un Release può risalire alla pubblicazione della distribuzione.
    # Su Ubuntu è il marcatore APT a datare l'ultimo aggiornamento locale riuscito.
    try:
        eta = time.time() - marker.stat().st_mtime
        indici_presenti = any(p.is_file() for p in lists.iterdir() if p.name.endswith(("_InRelease", "_Release")))
    except FileNotFoundError:
        return False
    limite = CADENZE["revisione_software"] * 86400
    return indici_presenti and 0 <= eta <= limite


def revisione_software(state, giorno):
    su_studio()
    env = dict(os.environ, LC_ALL="C")
    ricevuta = state / "revisione-software-ultima.json"
    opzioni = dict(env=env, text=True, stderr=subprocess.PIPE, errors="replace")
    fase = "lettura versioni"
    try:
        policy = subprocess.check_output(["apt-cache", "policy", *PACCHETTI], timeout=20, **opzioni)
        fase = "simulazione"
        # --simulate basta per una prova in sola lettura. --no-download
        # può farla fallire se nella cache mancano gli archivi .deb.
        piano = subprocess.check_output(["apt-get", "--simulate", "--no-remove", "upgrade"], timeout=60, **opzioni)
    except subprocess.CalledProcessError as error:
        scrivi_json(ricevuta, {"data": giorno, "fase": fase, "uscita": error.returncode,
                              "stderr": (error.stderr or "")[-4000:]})
        raise Problema(f"APT, {fase} fallita (uscita {error.returncode}). "
                       f"Dettagli locali in {ricevuta.name}.") from None
    riepilogo = re.search(r"^(\d+) upgraded, (\d+) newly installed, (\d+) to remove and (\d+) not upgraded\.$", piano, re.M)
    indici_recenti = freschezza_indici_apt()
    scrivi_json(ricevuta,
                {"data": giorno, "indici_locali_recenti": indici_recenti, "policy": policy, "simulazione": piano})
    if not indici_recenti:
        raise InAttesa("Ricognizione salvata nello stato locale. Gli indici APT non attestano una cache recente.")
    if not riepilogo or not policy.strip():
        raise Problema("Simulazione APT o lettura delle versioni locali incompleta")
    aggiornati, nuovi, rimossi, trattenuti = map(int, riepilogo.groups())
    return (f"Simulazione APT su cache locale, {aggiornati} aggiornabili, {nuovi} nuovi, "
            f"{rimossi} rimozioni, {trattenuti} trattenuti. Nessun aggiornamento applicato.")


def prepara_full():
    su_studio()
    v = stato_veeam()
    retention, points = v["retention"], v["points"]
    if not retention:
        return "Verificare la conservazione nel catalogo prima di avviare un Full."
    if points >= retention:
        return f"Conservazione al limite ({points}/{retention}). Decidere come preservare i Full prima di avviare una corsa."
    if v["points_marked_corrupt"] or shutil.disk_usage("/home").free < 60 * 10**9:
        return "Prima di un Full, verificare gli avvisi del catalogo e almeno 60 GB liberi su /home."
    sessions = command("veeamconfig", "session", "list")
    if re.search(r"\b(Running|Starting|Stopping|Pending|Working|InProgress|Waiting)\b", sessions, re.I):
        return "Rilevata una sessione Veeam in corso. Consultare lo stato prima di un nuovo Full."
    return ("Per avviare il Full, l'operatore verifica spazio, conservazione e assenza di altre corse, "
            "poi usa veeamconfig job start --name backup-file-sistema --activeFull.")


def sessione_valida(value):
    try:
        return "{" + str(UUID(str(value or ""))) + "}"
    except ValueError:
        raise Problema("Indicare l'ID della sessione Full Veeam") from None


def consegna(radice, state, sessione, deposito=None):
    su_studio()
    argv = [sys.executable, "-B", str(radice / "tools/consegna_full_studio.py"), "--sessione", sessione]
    env = os.environ.copy()
    if deposito is not None:
        state = state.resolve()
        if state.name != NOME_STATO:
            raise Problema(f"Per la copia esterna, la cartella di stato deve chiamarsi {NOME_STATO}")
        env["XDG_STATE_HOME"] = str(state.parent)
        argv.extend(("--deposito-esterno", str(deposito)))
    result = subprocess.run(argv, capture_output=True, timeout=7200 if deposito is not None else 240,
                            cwd=radice, env=env)
    if result.returncode:
        raise Problema("Full o deposito non verificabile con consegna_full_studio.py")
    return json.loads(result.stdout)


def copia_esterna(radice, state, sessione, deposito):
    published = consegna(radice, state, sessione, deposito)
    folder = published.get("published", "")
    if published.get("verified_files") != 2 or not re.fullmatch(r"\d{4}-\d\d-\d\d(T\d{6})?", folder):
        raise Problema("Copia esterna priva della ricevuta dei due file verificati")
    receipt = leggi_stato(deposito / folder / "provenienza.json")
    if sessione_valida(receipt.get("session_id")) != sessione:
        raise Problema("La provenienza della copia appartiene a un'altra sessione")
    data_full = date.fromisoformat(receipt["date"]).isoformat()
    return f"Archivio e descrittore del Full del {data_full} verificati per dimensione e SHA-256 sul disco esterno."


def osservazione_recupero(path):
    def leggi(archive, name, limit):
        info = archive.getinfo(name)
        if info.file_size > limit or archive.namelist().count(name) != 1:
            raise Problema("Ricevuta di recupero con dimensioni o membri inattesi")
        return archive.read(info).decode("utf-8", errors="replace")

    with ZipFile(path) as archive:
        report = json.loads(leggi(archive, "esito.json", 64 * 1024))
        console = leggi(archive, "restored-console.log", 4 * 1024**2)
        image = json.loads(leggi(archive, "restored-image-info.json", 64 * 1024))
    dati = report["dati"]
    counts = [dati[k] for k in ("verified_files", "verified_bytes")]
    boot = [UUID(str(dati[k])) for k in ("pre_restore_boot_id", "rebuilt_boot_id")]
    api = dati["api"]
    full = report["full"]
    if (boot[0] == boot[1] or any(type(n) is not int or n <= 0 for n in counts)
            or report["sorgente_staccata_al_secondo_avvio"] is not True or report["rete"] is not False
            or not SERVIZI_RIPRISTINO.issubset(report["servizi_attivi"])
            or image.get("format") != "qcow2" or image.get("backing-filename") or image.get("full-backing-filename")
            or api["state"] != "Inactive" or api["volume"] != -60
            or api["ready"] is not False or api["mute"] is not True or api["hardware"] is not False
            or len(full) != 2 or {Path(f["file"]).suffix.lower() for f in full} != {".vbk", ".vbm"}
            or any(not SHA256.fullmatch(f["sha256"]) or type(f["byte"]) is not int or f["byte"] <= 0 for f in full)):
        raise Problema("La ricevuta non attesta un secondo avvio autonomo e la prova dei file recuperati")
    for line in console.splitlines():
        if "verified_files" not in line or "{" not in line:
            continue
        try:
            observed, _ = json.JSONDecoder().raw_decode(line[line.index("{"):])
        except ValueError:
            continue
        if observed == dati:
            return (hashlib.sha256(boot[1].bytes).hexdigest(),
                    f"Secondo avvio QEMU senza sorgente e rete, {counts[0]} file e {counts[1]} byte riletti, "
                    "servizi attivi e pannello silenziato a -60 dB.")
    raise Problema("Esito del disco ricostruito assente o diverso nella console del secondo avvio")


def opera(args, radice, oggi):
    nome = args.intervento
    state = args.stato
    path = radice / RAPPORTO
    giorno = oggi.isoformat()
    sessione = None
    prova = None
    if args.comando == "registra" and nome == "prova_recupero":
        if not args.ricevuta or not args.data or args.sessione or args.data > oggi:
            raise Problema("Indicare la ricevuta ZIP e la data della prova già eseguita")
        giorno = args.data.isoformat()
        identita, prova = osservazione_recupero(args.ricevuta)
    elif nome == "copia_esterna" or args.comando == "registra":
        if nome == "copia_esterna" and not args.deposito_esterno:
            raise Problema("Indicare il deposito esterno già montato")
        if nome == "full_veeam" and (args.ricevuta or args.data):
            raise Problema("Per il Full indicare soltanto la sessione Veeam conclusa")
        sessione = sessione_valida(args.sessione)
        identita = hashlib.sha256(sessione.encode()).hexdigest()
    else:
        if args.sessione or args.deposito_esterno:
            raise Problema("Sessione e deposito in esecuzione valgono per la sola copia esterna")
        identita = giorno
    with blocco(radice):
        rows = leggi_rapporto(path)
        if nome == "prova_recupero" and args.comando == "esegui":
            return 1, {"esito": "in_attesa", "intervento": nome,
                       "motivo": "Eseguire la ricostruzione da copia esterna e registrare la ricevuta del secondo avvio."}
        if nome == "full_veeam" and args.comando == "esegui":
            return 1, {"esito": "in_attesa", "intervento": nome, "motivo": prepara_full()}
        if nome == "banco_audio":
            su_studio()
            identita = identita_banco(radice, giorno)
        key = f"{nome}:{identita}"
        precedente = rows.get(key)
        if nome == "copia_esterna":
            prova = copia_esterna(radice, state, sessione, args.deposito_esterno.resolve(strict=True))
        if precedente is None:
            if nome == "banco_audio":
                prova = banco_audio(radice)
                if identita_banco(radice, giorno) != identita:
                    raise Problema("Sorgenti o motore cambiati durante il banco audio")
            elif nome == "revisione_software":
                prova = revisione_software(state, giorno)
            elif nome == "full_veeam":
                v = consegna(radice, state, sessione)
                giorno = date.fromisoformat(v["date"]).isoformat()
                if v["state"] != "Success" or type(v["full_points"]) is not int or v["full_points"] < 1:
                    raise Problema("Sessione Full non riuscita o punto assente dal catalogo")
                prova = f"Sessione Success e punto Full integro nel catalogo, {v['full_points']} Full presenti."
            rows[key] = {"data": giorno, "prova": prova}
            scrivi_rapporto(path, rows)
        aggiorna_scadenze(state, rows)
        return 0, {"esito": "completato", "intervento": nome, **rows[key],
                   "gia_registrato": precedente is not None, "rapporto": RAPPORTO.as_posix()}


def main(argv=None, *, radice=RADICE):
    args = None
    try:
        args = parser_cli().parse_args(argv)
        oggi = date.today()
        if args.comando == "contratto":
            code, result = 0, contratto()
        elif args.comando == "stato":
            code, result = 0, stato(args.stato, leggi_rapporto(radice / RAPPORTO), oggi)
        elif args.comando == "sincronizza":
            with blocco(radice):
                changed = aggiorna_scadenze(args.stato, leggi_rapporto(radice / RAPPORTO))
            code, result = 0, {"esito": "sincronizzato", "modificato": changed, "rapporto": RAPPORTO.as_posix()}
        else:
            code, result = opera(args, radice, oggi)
    except InAttesa as error:
        code, result = 1, {"esito": "in_attesa", "intervento": args.intervento, "motivo": str(error)}
    except Problema as error:
        code, result = 2, {"esito": "errore", "motivo": str(error)}
    except (OSError, ValueError, TypeError, KeyError, AttributeError, BadZipFile, subprocess.SubprocessError) as error:
        code, result = 2, {"esito": "errore", "motivo": f"Intervento o lettura incompleta ({type(error).__name__})"}
    if code == 2 and getattr(args, "intervento", None):
        result["intervento"] = args.intervento
    print(json.dumps({"schema": SCHEMA, **result}))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
