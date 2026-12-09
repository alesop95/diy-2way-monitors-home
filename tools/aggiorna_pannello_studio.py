#!/usr/bin/env python3
"""Verifica e, su comando manuale, aggiorna il pannello di laboratorio di Studio."""

import argparse
import base64
from datetime import datetime, timezone
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tempfile
import time
import urllib.request
import zipfile


SERVICE = "diy-listening-control.service"
UNIT_MEMBER = f"config/systemd/user/{SERVICE}"
PANEL = "tools/pannello_ascolto.py"
MANIFEST = "manifest.json"


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def cambia_kit(active, candidate, previous, enabled, command, verify):
    command("stop")
    enabling = False
    try:
        active.rename(previous)
        candidate.rename(active)
        command("start")
        verify()
        if not enabled:
            enabling = True
            command("enable")
    except BaseException:
        if previous.exists():
            if active.exists():
                command("stop")
                active.rename(candidate)
            previous.rename(active)
        if enabling:
            command("disable")
        command("start")
        raise


def run(*arguments):
    result = subprocess.run(arguments, text=True, capture_output=True, timeout=30)
    if result.returncode:
        raise ValueError(f"{' '.join(arguments[:3])}: {result.stderr.strip() or result.returncode}")
    return result.stdout


def unit_state():
    fields = ("FragmentPath", "DropInPaths", "ActiveState", "SubState", "UnitFileState", "NRestarts")
    output = run("systemctl", "--user", "show", SERVICE, *[f"--property={field}" for field in fields])
    return dict(line.split("=", 1) for line in output.splitlines())


def mute_state(seconds=3):
    url = "http://127.0.0.1:12342/api/status"
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    expected = {"state": "Inactive", "ready": False, "mute": True,
                "volume": -60, "hardware": False, "error": None}
    until = time.monotonic() + seconds
    while True:
        try:
            with opener.open(url, timeout=2) as reply:
                status = json.load(reply)
            if all(key in status and status[key] == value for key, value in expected.items()):
                return expected
        except (OSError, ValueError):
            pass
        if time.monotonic() >= until:
            raise ValueError("Il pannello di laboratorio non conferma lo stato inattivo e silenziato")
        time.sleep(0.25)


def kit_files(raw):
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        names = archive.namelist()
        if len(set(names)) != len(names):
            raise ValueError("Il kit contiene nomi duplicati")
        for name in names:
            path = PurePosixPath(name)
            if path.is_absolute() or path.as_posix() != name or ".." in path.parts or "\\" in name:
                raise ValueError("Percorso inatteso nel kit")
        manifest = json.loads(archive.read(MANIFEST))
        hashes = manifest["files"]
        if (manifest["schema"] not in {"kit-ascolto-3", "kit-ascolto-4"} or manifest["hardware_qualified"] is not False
                or manifest["auto_deploy"] is not False or set(names) != set(hashes) | {MANIFEST}
                or not {PANEL, UNIT_MEMBER}.issubset(hashes)):
            raise ValueError("Il manifesto non descrive un kit per il laboratorio")
        contents = {name: archive.read(name) for name in names}
    if any(digest(contents[name]) != expected for name, expected in hashes.items()):
        raise ValueError("Impronte del kit diverse dal manifesto")
    return contents, hashes


def verify_tree(active, manifest_sha, files):
    if active.is_symlink() or digest((active / MANIFEST).read_bytes()) != manifest_sha:
        raise ValueError("Il manifesto installato non coincide con la versione attesa")
    current = set()
    for path in active.rglob("*"):
        relative = path.relative_to(active)
        if path.is_symlink():
            raise ValueError("L'installazione contiene un collegamento simbolico")
        if path.is_file() and not ("__pycache__" in relative.parts and path.suffix == ".pyc"):
            current.add(relative.as_posix())
    if current != set(files) | {MANIFEST}:
        raise ValueError("L'installazione contiene file locali diversi dal manifesto")
    for name, expected in files.items():
        if digest((active / name).read_bytes()) != expected:
            raise ValueError(f"File installato diverso dal manifesto: {name}")


def remote_upgrade(raw, baseline, apply, previous_sha=None):
    import fcntl
    import signal

    contents, new_files = kit_files(raw)
    home = Path.home()
    active = home / ".local/opt/diy-listening-control"
    expected_unit = home / f".config/systemd/user/{SERVICE}"
    state = unit_state()
    if (state["FragmentPath"] != str(expected_unit) or state["DropInPaths"]
            or state["UnitFileState"] not in ("enabled", "disabled") or state["ActiveState"] != "active"
            or digest(expected_unit.read_bytes()) != new_files[UNIT_MEMBER]):
        raise ValueError("L'unità in uso è diversa dalla configurazione di laboratorio attesa")
    new_sha = digest(contents[MANIFEST])
    old_sha = digest((active / MANIFEST).read_bytes())
    updated = old_sha == new_sha
    if updated:
        verify_tree(active, new_sha, new_files)
    elif previous_sha or not apply:
        expected_sha = previous_sha or old_sha
        installed_manifest = (active / MANIFEST).read_bytes()
        if digest(installed_manifest) != expected_sha:
            raise ValueError("Il manifesto presente differisce dalla ricevuta del rilascio precedente")
        installed_files = json.loads(installed_manifest)["files"]
        verify_tree(active, expected_sha, installed_files)
    else:
        verify_tree(active, baseline["installed_manifest_sha256"], baseline["installed_files_sha256"])
    status = mute_state()
    enabled = state["UnitFileState"] == "enabled"
    record = {"kit_gia_aggiornato": updated, "applicato": False, "login_abilitato": enabled,
              "pannello_sha256": digest((active / PANEL).read_bytes()), "manifesto_sha256": old_sha, **status}
    if not apply:
        return record

    def interrupt(number, frame):
        raise InterruptedError(f"Aggiornamento interrotto dal segnale {number}")

    for number in (signal.SIGHUP, signal.SIGTERM):
        signal.signal(number, interrupt)
    lock = os.open(active.parent, os.O_RDONLY)
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if unit_state() != state or digest((active / MANIFEST).read_bytes()) != old_sha:
            raise ValueError("Lo stato di Studio è cambiato dopo la verifica")
        mute_state()
        if updated:
            if not enabled:
                run("systemctl", "--user", "enable", SERVICE)
        else:
            previous = active.with_name(active.name + ".prima-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ"))
            if previous.exists():
                raise ValueError("La cartella di ritorno esiste già")
            with tempfile.TemporaryDirectory(prefix=".kit-ascolto-", dir=active.parent) as temp:
                candidate = Path(temp) / "kit"
                for name, data in contents.items():
                    target = candidate / name
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(data)
                verify_tree(candidate, new_sha, new_files)
                cambia_kit(active, candidate, previous, enabled,
                           lambda verb: run("systemctl", "--user", verb, SERVICE), lambda: mute_state(15))
            record["ritorno"] = previous.name
        record.update(applicato=True, pannello_sha256=digest((active / PANEL).read_bytes()),
                      manifesto_sha256=new_sha,
                      login_abilitato=unit_state()["UnitFileState"] == "enabled")
        if not record["login_abilitato"]:
            raise ValueError("systemd non conferma l'abilitazione al login")
        return record
    finally:
        os.close(lock)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--applica", action="store_true",
                        help="Avvio manuale operatore: sostituisce e abilita l'unità di laboratorio")
    parser.add_argument("--sha256-installata",
                        help="Impronta del manifesto ricavata dalla ricevuta del rilascio precedente")
    parser.add_argument("--locale", action="store_true", help="Esegue direttamente su Ubuntu Studio")
    parser.add_argument("--kit", type=Path, help="Kit trasferito per esecuzione locale senza i font installati")
    args = parser.parse_args()
    if args.kit and not args.locale:
        parser.error("--kit richiede --locale")
    if args.sha256_installata and not re.fullmatch(r"[a-fA-F0-9]{64}", args.sha256_installata):
        parser.error("--sha256-installata attende 64 cifre esadecimali")
    previous_sha = args.sha256_installata.lower() if args.sha256_installata else None
    root = Path(__file__).resolve().parents[1]
    archive = root / "build/controllo-ascolto/controllo-ascolto.zip"
    path = root / "research-vault/sistema-autonomo-20261120/risultati-installazione-controllo.json"
    try:
        from consegna_controllo import PROJECT_FILES, bundle
        from font_personali import FONT_FILES

        baseline = json.loads(path.read_text(encoding="utf-8"))
        if args.locale:
            if sys.platform != "linux":
                raise ValueError("--locale va eseguito su Ubuntu Studio")
            installed_fonts = Path.home() / ".local/opt/diy-listening-control/assets"
            fonts = os.environ.get("DIY_STUDIO_FONT_DIR")
            if fonts is None and all((installed_fonts / name).is_file() for name in FONT_FILES):
                fonts = installed_fonts
            if args.kit:
                raw = args.kit.read_bytes()
                _, kit_hashes = kit_files(raw)
                expected = {name: digest((root / name).read_bytes()) for name in PROJECT_FILES}
                if any(kit_hashes.get(name) != sha256 for name, sha256 in expected.items()):
                    raise ValueError("Il kit trasferito non coincide con i sorgenti locali")
            else:
                raw = bundle(fonts)
            print(json.dumps(remote_upgrade(raw, baseline, args.applica, previous_sha)))
            return 0
        raw = archive.read_bytes()
        if raw != bundle():
            raise ValueError("Rigenerare il kit di controllo dai sorgenti correnti")
        code = Path(__file__).read_text(encoding="utf-8")
        data = base64.b64encode(raw).decode("ascii")
        worker = (
            f"exec(compile({code!r}, 'aggiorna_pannello_studio.py', 'exec'))\n"
            f"print(json.dumps(remote_upgrade(base64.b64decode({data!r}), {baseline!r}, "
            f"{args.applica!r}, {previous_sha!r})))\n"
        )
        # L'esecuzione via stdin importa soltanto le funzioni.
        worker = "__name__ = '_studio'\n" + worker
        return subprocess.run(
            ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", "studio", "python3", "-B", "-"],
            input=worker.encode("utf-8"), timeout=130,
        ).returncode
    except (OSError, ValueError, KeyError, TypeError, zipfile.BadZipFile, subprocess.TimeoutExpired) as error:
        parser.exit(2, f"Pannello Studio: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
