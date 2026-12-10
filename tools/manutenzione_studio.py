#!/usr/bin/env python3
"""Controlli ricorrenti di sola lettura per l'ambiente Ubuntu Studio."""

import argparse
from contextlib import contextmanager
from datetime import date, datetime, timedelta, timezone
import errno
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import NamedTemporaryFile
import time
from urllib.request import build_opener, ProxyHandler


SERVICES = ("diy-monitor-dsp.service", "diy-listening-control.service",
            "pipewire.service", "wireplumber.service", "fluidsynth.service")
CADENZE = {"revisione_software": 30, "banco_audio": 30, "prova_recupero": 90}
INTERVENTI = {
    "full_veeam": "Preparare un Full Veeam",
    "copia_esterna": "Verificare la copia esterna Veeam",
    "revisione_software": "Rivedere aggiornamenti e compatibilità",
    "banco_audio": "Ripetere il banco audio su file",
    "prova_recupero": "Provare il recupero su un sistema separato",
}


class ScadenzeOccupate(TimeoutError):
    pass


def command(*args):
    p = subprocess.run(args, capture_output=True, text=True, timeout=16, check=True)
    return p.stdout


def stato_audio():
    services = {}
    for service in SERVICES:
        properties = command("systemctl", "--user", "show", service,
                             "-p", "ActiveState", "-p", "UnitFileState")
        values = dict(line.split("=", 1) for line in properties.splitlines() if "=" in line)
        services[service] = [values.get("ActiveState"), values.get("UnitFileState")]

    panel = Path.home() / ".local/opt/diy-listening-control/tools/pannello_ascolto.py"
    panel_sha = hashlib.sha256(panel.read_bytes()).hexdigest() if panel.is_file() else None
    try:
        endpoint = build_opener(ProxyHandler({}))
        with endpoint.open("http://127.0.0.1:12342/api/status", timeout=3) as reply:
            audio = json.load(reply)
        if not isinstance(audio, dict):
            audio = {}
    except (OSError, ValueError):
        audio = {}

    return {"services": services, "panel_sha256": panel_sha,
            "audio": {"state": audio.get("state"), "ready": audio.get("ready"), "mute": audio.get("mute"),
                      "volume": audio.get("volume"), "error": "error" not in audio or audio["error"] is not None}}


def stato_veeam():
    job = command("veeamconfig", "job", "info", "--name", "backup-file-sistema")
    retention = re.search(r"Max points:[ \t]*(\d+)", job)
    line = next((line for line in command("veeamconfig", "backup", "list").splitlines()
                 if "backup-file-sistema" in line), "")
    identifier = re.search(r"\{[a-fA-F0-9-]{36}\}", line)
    points = command("veeamconfig", "point", "list", "--backupId", identifier.group()) if identifier else ""
    date_pattern = re.compile(r"20\d\d-\d\d-\d\d")
    point_rows = [(match.group(), line) for line in points.splitlines() if (match := date_pattern.search(line))]
    full_rows = [(value, found.group(1).lower(), found.group(2)) for value, line in point_rows
                 if (found := re.search(r"(\{[a-fA-F0-9-]{36}\})\s+Full\s+\d{4}-\d\d-\d\d\s+(\d\d:\d\d)\S*\s+false\b", line, re.I))]
    latest = max(full_rows, key=lambda row: (row[0], row[2]), default=(None, None, None))
    return {"latest_full": latest[0], "latest_full_id": latest[1], "points": len(point_rows),
            "points_marked_corrupt": len(re.findall(r"\btrue\b", points, re.I)),
            "retention": int(retention.group(1)) if retention else None}


def valuta(stato, versione):
    avvisi = []
    if "services" in stato:
        for service in SERVICES:
            if stato["services"].get(service) != ["active", "enabled"]:
                avvisi.append(f"Verificare servizio e abilitazione di {service}")
        if stato.get("panel_sha256") != versione:
            avvisi.append("Verificare la versione del pannello installata")
        audio = stato["audio"]
        volume = audio.get("volume")
        audio_leggibile = (not audio.get("error") and audio.get("state") not in (None, "Non disponibile")
                          and type(audio.get("ready")) is bool and type(audio.get("mute")) is bool
                          and type(volume) in (float, int) and math.isfinite(volume))
        if not audio_leggibile or (not audio["ready"] and (not audio["mute"] or volume != -60)):
            avvisi.append("Verificare API e mute del pannello")
    if stato.get("free_home_bytes", float("inf")) < 60 * 10**9:
        avvisi.append("Spazio su /home sotto il minimo operativo per un nuovo Full")
    if stato.get("free_root_bytes", float("inf")) < 10 * 1024**3:
        avvisi.append("Meno di 10 GiB liberi sulla radice di Ubuntu Studio")
    if "retention" in stato and (not stato["retention"] or stato["points"] > stato["retention"]):
        avvisi.append("Controllare numero di punti e conservazione Veeam")
    if stato.get("points_marked_corrupt"):
        avvisi.append("Veeam segnala un punto corrotto o ancora in costruzione")
    return avvisi


def leggi_stato(path):
    if not path.exists():
        return {}
    state = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(state, dict):
        raise ValueError(f"Stato corrente non valido in {path.name}")
    return state


def calendario(oggi, ultimo_full, registro, copia, *, punto=None, catalogo_disponibile=True):
    dates = {"full_veeam": ultimo_full, **{nome: registro.get(nome) for nome in CADENZE}}
    tasks = {}
    for name, days in {"full_veeam": 30, **CADENZE}.items():
        latest = date.fromisoformat(dates[name]) if dates[name] else None
        due = latest + timedelta(days=days) if latest else oggi
        tasks[name] = {"ultima": latest.isoformat() if latest else None,
                       "scadenza": due.isoformat(), "da_fare": not latest or latest > oggi or oggi >= due}
    external = copia.get("data_full") if copia.get("file_verificati") == 2 else None
    verified = date.fromisoformat(external) if external else None
    latest = date.fromisoformat(ultimo_full) if ultimo_full else None
    tasks["copia_esterna"] = {"ultima": external, "scadenza": ultimo_full, "da_fare": bool(
        latest and (not verified or verified != latest or verified > oggi or (punto and copia.get("punto") != punto))
    )}
    if latest and not verified:
        tasks["copia_esterna"]["nota"] = "Prima verifica della coppia VBK/VBM sul deposito definitivo."
    if not catalogo_disponibile:
        for name in ("full_veeam", "copia_esterna"):
            tasks[name].update(scadenza=None, da_fare=False, stato="da_verificare")
    return tasks


def scadenze_studio(oggi, studio, registro, copia):
    if not isinstance(studio, dict):
        raise ValueError("Stato della macchina non valido")
    tasks = calendario(oggi, studio.get("latest_full"), registro, copia,
                       punto=studio.get("latest_full_id"), catalogo_disponibile="latest_full" in studio)
    retention = studio.get("retention")
    if tasks["full_veeam"]["da_fare"] and retention and studio["points"] >= retention:
        tasks["full_veeam"]["nota"] = "Prima del Full decidere quali punti Veeam conservare"
    return tasks


def leggi_agenda(stato_dir, oggi):
    report = leggi_stato(stato_dir / "ultimo.json")
    if report:
        report["scadenze"] = scadenze_studio(oggi, report.get("studio", {}),
                                             leggi_stato(stato_dir / "scadenze.json"),
                                             leggi_stato(stato_dir / "copia-esterna.json"))
    return report


def scrivi_testo(destination, text):
    destination.parent.mkdir(parents=True, exist_ok=True, mode=0o777 if os.name == "nt" else 0o700)
    with NamedTemporaryFile(dir=destination.parent, delete=False, mode="w", encoding="utf-8", newline="\n") as handle:
        temp = Path(handle.name)
        try:
            handle.write(text)
            handle.close()
            temp.replace(destination)
        finally:
            handle.close()
            temp.unlink(missing_ok=True)


def scrivi_json(destination, data):
    scrivi_testo(destination, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


@contextmanager
def blocco_scadenze(stato_dir):
    stato_dir.mkdir(parents=True, exist_ok=True, mode=0o777 if os.name == "nt" else 0o700)
    flags = os.O_CREAT | os.O_RDWR | getattr(os, "O_BINARY", 0) | getattr(os, "O_NOFOLLOW", 0)
    handle = os.open(stato_dir / ".scadenze.lock", flags, 0o600)
    if os.name == "nt":
        import msvcrt

        def acquisisci():
            msvcrt.locking(handle, msvcrt.LK_NBLCK, 1)
    else:
        import fcntl

        def acquisisci():
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)

    try:
        termine = time.monotonic() + 5
        while True:
            try:
                acquisisci()
                break
            except OSError as error:
                if error.errno not in (errno.EACCES, errno.EAGAIN):
                    raise
                if time.monotonic() >= termine:
                    raise ScadenzeOccupate("Aggiornamento del calendario locale già in corso") from None
                time.sleep(0.05)
        yield
    finally:
        os.close(handle)


def aggiorna_registro_scadenze(stato_dir, date_verificate, *, rifiuta_arretramenti=False):
    path = stato_dir / "scadenze.json"
    if not date_verificate:
        leggi_stato(path)
        return False
    with blocco_scadenze(stato_dir):
        precedenti = leggi_stato(path)
        aggiornamenti = {}
        for nome, data in date_verificate.items():
            precedente = precedenti.get(nome, "")
            if rifiuta_arretramenti and data < precedente:
                raise ValueError("Esiste una prova già registrata con data più recente")
            if data > precedente:
                aggiornamenti[nome] = data
        if aggiornamenti:
            scrivi_json(path, {**precedenti, **aggiornamenti})
    return bool(aggiornamenti)


def controlla(stato_dir, sha256, oggi):
    report = {"utc": datetime.now(timezone.utc).isoformat(), "copertura": "studio_locale",
              "avvisi": [], "studio": {}}
    stato = report["studio"]
    errori = report["avvisi"]
    for label, probe in (("Audio", stato_audio), ("Veeam", stato_veeam),
                         ("Spazio", lambda: {"free_root_bytes": shutil.disk_usage("/").free,
                                              "free_home_bytes": shutil.disk_usage("/home").free})):
        try:
            stato.update(probe())
        except (OSError, ValueError, subprocess.SubprocessError) as error:
            errori.append(f"{label} indisponibile ({error})")
    try:
        report["scadenze"] = scadenze_studio(oggi, stato, leggi_stato(stato_dir / "scadenze.json"),
                                             leggi_stato(stato_dir / "copia-esterna.json"))
    except (OSError, ValueError, TypeError, KeyError) as error:
        errori.append(f"Agenda indisponibile ({error})")
    if not re.fullmatch(r"[a-fA-F0-9]{64}", sha256 or ""):
        errori.append("Impostare lo SHA-256 atteso dal kit del pannello")
    report["esito"] = 2 if errori else 0
    errori.extend(valuta(stato, (sha256 or "").lower()))
    if report["esito"] == 0 and errori:
        report["esito"] = 1
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default_state = Path(os.environ.get("XDG_STATE_HOME") or Path.home() / ".local/state")
    parser.add_argument("--stato", type=Path, default=default_state / "diy-studio-maintenance")
    parser.add_argument("--sha256-pannello")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--registra", choices=CADENZE, help="Registra un intervento appena verificato")
    action.add_argument("--agenda", action="store_true", help="Mostra le scadenze correnti e l'ultimo controllo")
    parser.add_argument("--data", type=date.fromisoformat, help="Data della prova o revisione già conclusa")
    parser.add_argument("--notifica", action="store_true", help="Mostra le scadenze nella sessione grafica")
    args = parser.parse_args()
    oggi = date.today()
    if args.data and (not args.registra or args.data > oggi):
        parser.error("--data richiede un intervento già concluso")
    if args.agenda:
        try:
            report = leggi_agenda(args.stato, oggi)
        except (OSError, ValueError, TypeError, KeyError) as error:
            print(f"Agenda indisponibile ({error})")
            return 2
        if not report:
            print("Nessuna corsa di manutenzione registrata.")
            return 1
        print(f"Ultimo controllo {report['utc']}")
        for warning in report["avvisi"]:
            print(f"Avviso - {warning}")
        for name, row in report.get("scadenze", {}).items():
            status = "Da verificare" if row.get("stato") else ("Da fare" if row["da_fare"] else "Previsto")
            deadline = row["scadenza"] or "da stabilire"
            print(f"{status} - {INTERVENTI[name]} - {deadline}")
            if row.get("nota"):
                print(f"  {row['nota']}")
        return report["esito"]
    if args.registra:
        recorded = (args.data or oggi).isoformat()
        try:
            aggiorna_registro_scadenze(args.stato, {args.registra: recorded}, rifiuta_arretramenti=True)
        except (OSError, ValueError, TypeError) as error:
            parser.exit(2, f"Calendario: {error}\n")
        print(f"{args.registra}: {recorded}")
        return 0

    report = controlla(args.stato, args.sha256_pannello, oggi)
    scrivi_json(args.stato / "ultimo.json", report)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    due = [f"{INTERVENTI[name]} (scadenza {entry['scadenza']}){'. ' + entry['nota'] if entry.get('nota') else ''}"
           for name, entry in report.get("scadenze", {}).items() if entry["da_fare"]]
    lines = report["avvisi"] + due
    if args.notifica and lines:
        try:
            subprocess.run(
                ["busctl", "--user", "--timeout=4s", "call", "org.freedesktop.Notifications",
                 "/org/freedesktop/Notifications", "org.freedesktop.Notifications", "Notify",
                 "susssasa{sv}i", "Manutenzione Ubuntu Studio", "0", "",
                 "Manutenzione Ubuntu Studio", "\n".join(lines), "0", "0", "15000"],
                check=True, stdout=subprocess.DEVNULL, timeout=5,
            )
        except (OSError, subprocess.SubprocessError):
            print("Notifica desktop indisponibile. Consultare ultimo.json.")
    return report["esito"]


if __name__ == "__main__":
    raise SystemExit(main())
