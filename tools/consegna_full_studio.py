#!/usr/bin/env python3
"""Pubblica e verifica un Full Veeam concluso su un disco distinto dal sistema."""

import argparse
from contextlib import contextmanager
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import runpy
import shutil
from stat import S_ISDIR, S_ISREG
import subprocess
import sys

from manutenzione_studio import leggi_stato, scrivi_json


NOTES = Path(__file__).resolve().parents[1] / "_notes"
RECEIPT = "verifica-copia.json"
ORIGIN = "provenienza.json"
REMOTE = r"""
import hashlib, json, pathlib, re, subprocess
from datetime import datetime

def command(*args):
    p = subprocess.run(args,capture_output=True,text=True,timeout=20,check=True)
    return p.stdout

state = command("veeamconfig","session","info","--id",session_id)
status_match = re.search(r"^[ \t]*State:[ \t]*(\w+)",state,re.M)
start_match = re.search(r"^[ \t]*Start time:[ \t]*(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)",state,re.M)
if not re.search(r"^[ \t]*Job name:[ \t]*backup-file-sistema[ \t]*$", state, re.M):
    raise SystemExit("La sessione non appartiene al lavoro backup-file-sistema")
if status_match is None or start_match is None:
    raise SystemExit("Formato di stato Veeam non riconosciuto")
status = status_match.group(1)
start = datetime.fromisoformat(start_match.group(1))
date = start.date().isoformat()
if status != "Success":
    print(json.dumps({"state":status,"date":date}))
    raise SystemExit(0)
points = command("veeamconfig","point","list","--backupId",backup_id)
dates = re.findall(r"20\d\d-\d\d-\d\d",points)
if (expected_points is not None and len(dates)!=expected_points) or len(re.findall(r"\bFull\b",points))!=len(dates):
    raise SystemExit("Numero o data dei punti Full inattesi")
if len(re.findall(r"\bfalse\b",points,re.I))<len(dates):
    raise SystemExit("Integrita dei punti Full da confermare nel catalogo")
repo = pathlib.Path("/home/veeam-repo").resolve()
end_match = re.search(r"^[ \t]*End time:[ \t]*(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)",state,re.M)
if end_match is None:
    raise SystemExit("Orario di conclusione del Full assente")
end = datetime.fromisoformat(end_match.group(1))
archive = []
for file in repo.rglob("backup-file-sistema_*.vbk"):
    stamp = file.stem.removeprefix("backup-file-sistema_")
    if re.fullmatch(r"\d{4}-\d\d-\d\dT\d{6}", stamp):
        created = datetime.strptime(stamp, "%Y-%m-%dT%H%M%S")
        if start <= created <= end:
            archive.append((file, created))
if len(archive)!=1:
    raise SystemExit("Atteso un solo VBK nell'intervallo della sessione richiesta")
archive, created = archive[0]
first_minute = start.replace(second=0)
last_minute = created.replace(second=0)
rows = re.findall(r"(\{[a-fA-F0-9-]{36}\})\s+Full\s+(\d{4}-\d\d-\d\d \d\d:\d\d)\S*\s+false\b", points, re.I)
candidates = [identifier.lower() for identifier, moment in rows
              if first_minute <= datetime.fromisoformat(moment) <= last_minute]
if len(candidates) != 1:
    raise SystemExit("Il catalogo non identifica un solo punto Full per questa sessione")
files = []
for original in (archive,archive.with_name("backup-file-sistema.vbm")):
    path = original.resolve(strict=True)
    if not path.is_file() or not path.is_relative_to(repo):
        raise SystemExit("File Veeam fuori dal deposito")
    before=path.stat()
    with path.open("rb") as handle:
        sha=hashlib.file_digest(handle,"sha256").hexdigest()
    after=path.stat()
    if (before.st_size,before.st_mtime_ns)!=(after.st_size,after.st_mtime_ns):
        raise SystemExit("File modificato durante la lettura")
    files.append({"file":path.name,"path":str(path),"byte":after.st_size,"sha256":sha})
print(json.dumps({"state":status,"date":created.date().isoformat(),"stamp":created.strftime("%Y-%m-%dT%H%M%S"),
                  "point_id":candidates[0],"points":len(dates),"files":files}))
"""


def inspect(source, session_id):
    local = session_id is not None
    if local:
        catalog = subprocess.check_output(["veeamconfig", "backup", "list"], text=True, timeout=16)
        matching = [line for line in catalog.splitlines() if "backup-file-sistema" in line]
        if len(matching) != 1 or not (identifier := re.search(r"\{[a-fA-F0-9-]{36}\}", matching[0])):
            raise ValueError("Atteso un solo catalogo locale del lavoro backup-file-sistema")
        backup_id, total = identifier.group(), None
    else:
        rows = json.loads(source.read_text(encoding="utf-8-sig"))
        session_id, backup_id = rows[-1]["session_id"], rows[0]["backup_id"]
        total = int(rows[0]["retention_after"])
    for identifier in (session_id, backup_id):
        if not re.fullmatch(r"\{[a-fA-F0-9-]{36}\}", identifier):
            raise ValueError("ID di sessione o backup non valido")
    inputs = f"session_id={session_id!r}\nbackup_id={backup_id!r}\nexpected_points={total!r}\n"
    command = [sys.executable, "-B", "-"] if local else [
        "ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", "studio", "python3", "-B", "-",
    ]
    result = subprocess.run(
        command,
        input=(inputs + REMOTE).encode(), capture_output=True, timeout=160,
    )
    if result.returncode:
        raise ValueError(result.stderr.decode("utf-8", "replace").strip())
    return json.loads(result.stdout), session_id


def file_hash(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


@contextmanager
def blocco_consegna(stato_locale=None):
    if stato_locale is None:
        import msvcrt
        flags = os.O_CREAT | os.O_RDWR | os.O_BINARY | os.O_TEMPORARY
        lock = os.open(NOTES / ".consegna-full-studio.lock", flags)
    else:
        import fcntl
        stato_locale.mkdir(parents=True, exist_ok=True, mode=0o700)
        lock = os.open(stato_locale / ".consegna-full-studio.lock", os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW, 0o600)
    try:
        try:
            if stato_locale is None:
                msvcrt.locking(lock, msvcrt.LK_NBLCK, 1)
            else:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as error:
            raise ValueError("Un'altra consegna Full è in corso dalla postazione") from error
        yield
    finally:
        os.close(lock)


def matches_file(target, row):
    return target.is_file() and target.stat().st_size == row["byte"] and file_hash(target) == row["sha256"]


def copy_file(row, folder, local):
    relative = PurePosixPath(row["path"])
    if (relative.parts[:3] != ("/","home","veeam-repo") or ".." in relative.parts
            or relative.name != row["file"] or any(c in row["file"] for c in "/\\:\0")):
        raise ValueError("Percorso remoto del Full inatteso")
    target = folder / relative.name
    if matches_file(target, row):
        return
    temporary = target.with_name(target.name + ".part")
    if temporary.is_symlink() or target.exists():
        raise ValueError("File di destinazione già presente con contenuto inatteso")
    if local:
        shutil.copyfile(relative, temporary)
    else:
        subprocess.run(["scp", "-B", "-o", "ConnectTimeout=8", f"studio:{relative}", str(temporary)],
                       timeout=3600, check=True)
    if temporary.stat().st_size != row["byte"] or file_hash(temporary) != row["sha256"]:
        raise ValueError(f"Trasferimento o impronta non validi per {target.name}")
    temporary.rename(target)


def staging_path(target):
    return target.with_name(f".{target.name}.in-corso")


def matches_origin(folder, proof):
    origin = folder / ORIGIN
    if folder.is_symlink():
        return False
    try:
        if not S_ISREG(origin.stat(follow_symlinks=False).st_mode):
            return False
        return json.loads(origin.read_text(encoding="utf-8")) == proof
    except (FileNotFoundError, NotADirectoryError, UnicodeDecodeError, json.JSONDecodeError):
        return False


def reusable_bytes(staged, rows):
    """Conta i byte riusabili; un file incompatibile rende il parziale inservibile."""
    total = 0
    for row in rows:
        name = row["file"]
        if name in {"", ".", ".."} or any(char in name for char in "/\\:\0"):
            raise ValueError("Nome del file Veeam inatteso")
        target = staged / name
        if target.is_symlink():
            return -1
        if target.exists():
            if not matches_file(target, row):
                return -1
            total += row["byte"]
        elif target.with_name(name + ".part").is_symlink():
            return -1
    return total


def publish_target(daily, timed, proof):
    if matches_origin(daily, proof):
        return daily
    if matches_origin(timed, proof):
        return timed
    daily_stage, timed_stage = staging_path(daily), staging_path(timed)
    if not os.path.lexists(daily) and matches_origin(daily_stage, proof):
        daily_bytes = reusable_bytes(daily_stage, proof["files"])
        if daily_bytes >= 0:
            if os.path.lexists(timed) or not matches_origin(timed_stage, proof):
                return daily
            if daily_bytes > reusable_bytes(timed_stage, proof["files"]):
                return daily
    return timed


def publish(record, session, deposit, local=False):
    deposit = deposit.resolve(strict=True)
    date = datetime.strptime(record["date"], "%Y-%m-%d").date().isoformat()
    target = deposit / date
    proof = {"date":date, "session_id":session, "files":[{k:r[k] for k in ("file","byte","sha256")}
                                                       for r in record["files"]]}
    expected = {row["file"]: (row["byte"], row["sha256"].lower()) for row in proof["files"]}
    if record.get("stamp"):
        stamp = datetime.strptime(record["stamp"], "%Y-%m-%dT%H%M%S")
        if stamp.date().isoformat() != date:
            raise ValueError("Data e orario del Full incoerenti")
        # La modalità di trasferimento non decide l'identità della consegna.
        timed = deposit / stamp.strftime("%Y-%m-%dT%H%M%S")
        target = publish_target(target, timed, proof)
    staged = staging_path(target)
    verify = runpy.run_path(str(Path(__file__).with_name("check-pending-actions.py")))["verifica_copia_veeam"]
    if os.path.lexists(target):
        if not matches_origin(target, proof):
            raise ValueError("Cartella finale già presente per un'altra copia")
        verify(target / RECEIPT, impronte=True, attesi=expected)
        return target
    if staged.exists():
        if not matches_origin(staged, proof):
            raise ValueError("Copia parziale di una sessione diversa")
    else:
        if shutil.disk_usage(deposit).free < sum(row["byte"] for row in proof["files"]):
            raise ValueError("Spazio esterno insufficiente per i due file del Full")
        staged.mkdir()
        (staged / ORIGIN).write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8")
    for row in record["files"]:
        copy_file(row, staged, local)
    (staged / RECEIPT).write_text(json.dumps(proof["files"], indent=2) + "\n", encoding="utf-8")
    verify(staged / RECEIPT, impronte=True, attesi=expected)
    staged.rename(target)
    return target


def identita_deposito(deposit):
    mounted = subprocess.check_output(["findmnt", "-n", "-o", "TARGET", "--target", str(deposit)],
                                      text=True, timeout=8).strip()
    directory = deposit.stat()
    if (not mounted.startswith(("/media/", "/mnt/")) or not S_ISDIR(directory.st_mode)
            or directory.st_dev in {Path("/").stat().st_dev, Path("/home").stat().st_dev}):
        raise ValueError("Indicare un deposito esterno montato in /media o /mnt, distinto da radice e home")
    return mounted, directory.st_dev, directory.st_ino


def conferma_deposito(deposit, expected):
    if identita_deposito(deposit) != expected:
        raise ValueError("Il deposito esterno è cambiato durante la consegna")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    origine = parser.add_mutually_exclusive_group(required=True)
    origine.add_argument("--avvio", type=Path, help="Ricevuta del precedente flusso da postazione SSH")
    origine.add_argument("--sessione", help="ID del Full avviato sulla stessa macchina Ubuntu")
    parser.add_argument("--deposito-esterno", type=Path, help="Radice esistente della copia di Studio")
    args = parser.parse_args()
    try:
        local = args.sessione is not None
        if local and sys.platform != "linux":
            raise ValueError("--sessione va eseguito su Ubuntu Studio")
        deposit = args.deposito_esterno.resolve(strict=True) if args.deposito_esterno else None
        expected_deposit = identita_deposito(deposit) if local and deposit is not None else None
        record, session = inspect(args.avvio, args.sessione)
        if record["state"] != "Success":
            print(json.dumps(record))
            return 1
        if deposit is not None:
            stato_locale = None
            if local:
                state_base = Path(os.environ.get("XDG_STATE_HOME") or Path.home() / ".local/state")
                stato_locale = state_base / "diy-studio-maintenance"
            with blocco_consegna(stato_locale):
                if local:
                    conferma_deposito(deposit, expected_deposit)
                target = publish(record, session, deposit, local)
                if local:
                    subprocess.run(["sync", "-f", str(target)], check=True, timeout=120)
                    conferma_deposito(deposit, expected_deposit)
                    receipt = stato_locale / "copia-esterna.json"
                    previous = leggi_stato(receipt)
                    if record["stamp"] >= previous.get("timestamp_full", previous.get("data_full", "")):
                        scrivi_json(receipt, {"data_full": record["date"], "timestamp_full": record["stamp"],
                                              "punto": record["point_id"], "file_verificati": 2})
            print(json.dumps({"published": target.name, "full_points": record["points"], "verified_files": 2}))
        else:
            print(json.dumps({"state":record["state"],"date":record["date"],"full_points":record["points"],
                              "bytes":[row["byte"] for row in record["files"]]}))
        return 0
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as error:
        parser.exit(2, f"Consegna Full Studio: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
