"""Inventaria, archivia e recupera le sorgenti private del progetto."""

import argparse
from contextlib import closing
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path, PurePosixPath, PureWindowsPath
import re
import sqlite3
import stat
import sys
import tempfile
import zipfile


ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "config/backup-ricerca.json"
PLAN_SCHEMA = "backup-ricerca-piano-1"
PLAN_SCHEMA_V2 = "backup-ricerca-piano-2"
SCHEMA = "backup-ricerca-1"
MANIFEST = "_manifesto-ricerca.json"
RESTORE_PENDING = "_ripristino-in-corso"
SQLITE = {".sqlite", ".sqlite3"}
SQLITE_JOURNALS = ("-wal", "-journal")


def json_bytes(data):
    return (json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8")


def portable_name(name):
    if not isinstance(name, str) or not name:
        raise ValueError("Percorso vuoto o non testuale")
    path = PurePosixPath(name)
    if not path.parts or path.is_absolute() or path.as_posix() != name or ".." in path.parts:
        raise ValueError(f"Percorso non relativo o non canonico: {name}")
    for part in path.parts:
        stem = part.split(".", 1)[0].rstrip().upper()
        if (part != part.rstrip(" .") or any(ord(char) < 32 or char in '\\:<>|?"*' for char in part)
                or stem in ("CON", "PRN", "AUX", "NUL", "CONIN$", "CONOUT$")
                or re.fullmatch(r"(?:COM|LPT)[1-9¹²³]", stem)):
            raise ValueError(f"Percorso non portabile: {name}")
    return path


@dataclass(frozen=True)
class Group:
    id: str
    root: PurePosixPath
    extensions: tuple[str, ...]
    required: tuple[PurePosixPath, ...]
    exact: bool = False
    minimum: int = 0

    def contains(self, path):
        if not path.is_relative_to(self.root):
            return False
        if self.exact:
            return path.relative_to(self.root) in self.required
        return path.suffix.lower() in self.extensions


def groups(plan):
    if (not isinstance(plan, dict) or set(plan) != {"schema", "gruppi"}
            or plan["schema"] not in (PLAN_SCHEMA, PLAN_SCHEMA_V2)):
        raise ValueError("Piano di ricerca non supportato")
    if not isinstance(plan["gruppi"], list) or not plan["gruppi"]:
        raise ValueError("Il piano richiede almeno un gruppo")
    result = {}
    for row in plan["gruppi"]:
        if not isinstance(row, dict) or "id" not in row:
            raise ValueError("Gruppo con campi mancanti o sconosciuti")
        label = row["id"]
        if not isinstance(label, str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", label) or label in result:
            raise ValueError("Identificativo di gruppo non valido o duplicato")
        if plan["schema"] == PLAN_SCHEMA_V2 and set(row) == {"id", "radice", "file"}:
            if not isinstance(row["file"], list) or not row["file"]:
                raise ValueError(f"{label}: elenco dei file vuoto o non valido")
            names = tuple(sorted(portable_name(name) for name in row["file"]))
            if len({name.as_posix().casefold() for name in names}) != len(names):
                raise ValueError(f"{label}: file duplicati")
            result[label] = Group(label, portable_name(row["radice"]), (), names, True, len(names))
            continue
        fields = {"id", "radice", "estensioni", "richiesti"}
        if set(row) != fields and not (plan["schema"] == PLAN_SCHEMA_V2 and set(row) == fields | {"minimo_file"}):
            raise ValueError("Gruppo con campi mancanti o sconosciuti")
        minimum = row.get("minimo_file", 0)
        if type(minimum) is not int or minimum < 0 or ("minimo_file" in row and minimum == 0):
            raise ValueError(f"{label}: minimo_file deve essere un intero positivo")
        extensions, required = row["estensioni"], row["richiesti"]
        if (not isinstance(extensions, list) or not extensions
                or any(not isinstance(ext, str) or not re.fullmatch(r"\.[a-z0-9]+", ext) for ext in extensions)
                or not isinstance(required, list) or (not required and not minimum)):
            raise ValueError(f"{label}: estensioni o file richiesti mancanti")
        result[label] = Group(label, portable_name(row["radice"]), tuple(sorted(set(extensions))),
                              tuple(sorted({portable_name(name) for name in required})), minimum=minimum)
    return result


def checked_stat(path):
    state = path.lstat()
    if stat.S_ISLNK(state.st_mode) or getattr(state, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise ValueError(f"Collegamento nel perimetro di copia: {path.name}")
    return state


def local_path(root, relative):
    path = root
    for part in relative.parts:
        path /= part
        checked_stat(path)
    return path


def identity(state):
    # Su Windows lstat e fstat possono riportare tempi di creazione diversi.
    return state.st_dev, state.st_ino, state.st_mode, state.st_size, state.st_mtime_ns


def require_inputs(entries, selection):
    for group in selection.values():
        if sum(row["gruppo"] == group.id for row in entries.values()) < group.minimum:
            raise ValueError(f"Gruppo sotto il minimo di {group.minimum} file: {group.id}")
        for needed in group.required:
            relative = (group.root / needed).as_posix()
            if relative not in entries or entries[relative]["gruppo"] != group.id:
                raise ValueError(f"File richiesto assente: {relative}")


def scan(root, selection):
    def raise_error(error):
        raise error

    entries, folded = {}, set()

    def add(path, group):
        relative = path.relative_to(root).as_posix()
        portable_name(relative)
        state = checked_stat(path)
        if not stat.S_ISREG(state.st_mode) or relative.casefold() in folded:
            raise ValueError(f"File non regolare o duplicato: {relative}")
        folded.add(relative.casefold())
        entries[relative] = {"gruppo": group.id, "stato": identity(state)}

    for group in selection.values():
        folder = local_path(root, group.root)
        if not folder.is_dir():
            raise ValueError(f"Radice del gruppo non valida: {group.id}")
        if group.exact:
            for name in group.required:
                try:
                    path = local_path(root, group.root / name)
                except FileNotFoundError as error:
                    raise ValueError(f"File richiesto assente: {(group.root / name).as_posix()}") from error
                add(path, group)
            continue
        for directory, subfolders, filenames in os.walk(folder, onerror=raise_error, followlinks=False):
            for name in subfolders:
                checked_stat(Path(directory) / name)
            for name in filenames:
                path = Path(directory) / name
                if path.suffix.lower() not in group.extensions:
                    continue
                add(path, group)
    require_inputs(entries, selection)
    return dict(sorted(entries.items()))


def check_journal(path):
    if path.suffix.lower() not in SQLITE:
        return
    for suffix in SQLITE_JOURNALS:
        journal = path.with_name(path.name + suffix)
        try:
            state = checked_stat(journal)
        except FileNotFoundError:
            continue
        if state.st_size > 0:
            raise ValueError(f"SQLite con journal o WAL attivo: {path.name}")


def digest_stream(source, target=None):
    digest, size = hashlib.sha256(), 0
    for chunk in iter(lambda: source.read(1024 * 1024), b""):
        digest.update(chunk)
        size += len(chunk)
        if target is not None:
            target.write(chunk)
    return size, digest.hexdigest()


def measure(root, plan, archive=None):
    selection = groups(plan)
    entries = scan(root, selection)
    manifest = {"schema": SCHEMA, "piano": plan, "file": {}}
    for name, row in entries.items():
        path = local_path(root, portable_name(name))
        check_journal(path)
        with path.open("rb") as source:
            if identity(os.fstat(source.fileno())) != row["stato"]:
                raise ValueError(f"File cambiato prima della lettura: {name}")
            if archive is None:
                size, digest = digest_stream(source)
            else:
                with archive.open(name, "w", force_zip64=True) as member:
                    size, digest = digest_stream(source, member)
            if identity(os.fstat(source.fileno())) != row["stato"]:
                raise ValueError(f"File cambiato durante la lettura: {name}")
        check_journal(path)
        manifest["file"][name] = {"gruppo": row["gruppo"], "byte": size, "sha256": digest}
    if scan(root, selection) != entries:
        raise ValueError("Il perimetro o i file sono cambiati durante la lettura")
    for name in entries:
        check_journal(root / name)
    return manifest


def check_record(manifest):
    if not isinstance(manifest, dict) or set(manifest) != {"schema", "piano", "file"} or manifest["schema"] != SCHEMA:
        raise ValueError("Manifesto di ricerca non supportato")
    selection = groups(manifest["piano"])
    entries = manifest["file"]
    if not isinstance(entries, dict):
        raise ValueError("Manifesto privo di elenco file")
    for name, row in entries.items():
        path = portable_name(name)
        group = selection.get(row.get("gruppo")) if isinstance(row, dict) else None
        if (group is None or not group.contains(path) or set(row) != {"gruppo", "byte", "sha256"}
                or type(row["byte"]) is not int or row["byte"] < 0
                or not isinstance(row["sha256"], str) or not re.fullmatch(r"[a-f0-9]{64}", row["sha256"])):
            raise ValueError(f"File fuori piano o senza impronta valida: {name}")
    require_inputs(entries, selection)
    return entries


def verify(archive, expected_plan=None):
    for member in archive.infolist():
        portable_name(member.filename)
        if member.orig_filename != member.filename or stat.S_ISLNK(member.external_attr >> 16):
            raise ValueError("Percorso inatteso nell'archivio")
    names = archive.namelist()
    if len(names) != len({name.casefold() for name in names}):
        raise ValueError("Percorsi duplicati nell'archivio")
    manifest = json.loads(archive.read(MANIFEST))
    entries = check_record(manifest)
    if expected_plan is not None and groups(manifest["piano"]) != expected_plan:
        raise ValueError("Il piano nell'archivio è diverso dal piano atteso")
    if set(names) != set(entries) | {MANIFEST}:
        raise ValueError("File mancanti o inattesi rispetto al manifesto")
    for name, row in entries.items():
        with archive.open(name) as source:
            if digest_stream(source) != (row["byte"], row["sha256"]):
                raise ValueError(f"Dimensione o SHA-256 diverso: {name}")
    return manifest


def comparable_path(path):
    """Uniforma la sintassi dei percorsi Windows solo per i confronti."""
    if not isinstance(path, PureWindowsPath):
        return path
    if path.drive.startswith("\\\\?\\"):
        unprefixed = str(path)[4:]
        if unprefixed[:4].casefold() == "unc\\":
            path = PureWindowsPath("\\\\" + unprefixed[4:])
        elif re.match(r"[a-zA-Z]:\\", unprefixed):
            path = PureWindowsPath(unprefixed)
    parts = [part.rstrip(" .") for part in path.parts[1:]]
    if not all(parts):
        raise ValueError(f"Percorso Windows non confrontabile: {path}")
    return PureWindowsPath(path.anchor, *parts)


def relative_destination(path, group_root):
    if path.is_relative_to(group_root):
        return path.relative_to(group_root)
    if isinstance(path, PureWindowsPath) and path.anchor.casefold() != group_root.anchor.casefold():
        # Un GUID di volume e una lettera possono indicare la stessa directory.
        for parent in path.parents:
            try:
                if os.path.samefile(parent, group_root):
                    return path.relative_to(parent)
            except FileNotFoundError:
                continue
    return None


def output_outside_inputs(root, plan, output, *, creates_temporary_tree=False):
    output = output.absolute()
    if output.exists():
        raise FileExistsError(f"Destinazione già presente: {output}")
    try:
        resolved = comparable_path(output.resolve())
    except RuntimeError as error:
        raise ValueError(f"Destinazione non risolvibile: {output}") from error
    for group in groups(plan).values():
        group_root = comparable_path(root / group.root)
        relative = relative_destination(resolved, group_root)
        if relative is None:
            continue
        candidates = [relative]
        filename = relative.name.lower() if isinstance(relative, PureWindowsPath) else relative.name
        for suffix in (*SQLITE_JOURNALS, "-shm"):
            if filename.endswith(suffix):
                sibling = relative.with_name(relative.name[:-len(suffix)])
                if sibling.suffix.lower() in SQLITE:
                    candidates.append(sibling)
        if group.exact:
            conflict = any(type(relative)(name) in candidates for name in group.required)
        else:
            # Lo ZIP usa anche file temporanei accanto alla destinazione.
            conflict = creates_temporary_tree or any(name.suffix.lower() in group.extensions for name in candidates)
        if conflict:
            raise ValueError("Scegliere una destinazione fuori dai percorsi archiviati")
    return output


def write_zip(root, plan, output):
    output = output_outside_inputs(root, plan, output, creates_temporary_tree=True)
    output.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory(prefix=".ricerca-", dir=output.parent) as scratch:
        temporary = Path(scratch) / "ricerca.zip"
        with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            manifest = measure(root, plan, archive)
            archive.writestr(MANIFEST, json_bytes(manifest))
        with zipfile.ZipFile(temporary) as archive:
            verify(archive)
            for name, row in manifest["file"].items():
                if PurePosixPath(name).suffix.lower() in SQLITE:
                    copy_member(archive, name, row, Path(scratch) / "database")
        # Pubblicazione senza rimpiazzare un archivio creato nel frattempo.
        if os.name == "nt":
            temporary.rename(output)
        else:
            os.link(temporary, output)
    return manifest


def sqlite_check(path):
    # La copia appena materializzata è quiescente e priva di journal.
    with path.open("rb") as source:
        if source.read(16) != b"SQLite format 3\0":
            raise ValueError(f"Intestazione SQLite illeggibile: {path.name}")
    try:
        with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro&immutable=1", uri=True)) as db:
            result = db.execute("PRAGMA quick_check").fetchall()
    except sqlite3.Error as error:
        raise ValueError(f"SQLite illeggibile nella copia: {path.name}") from error
    if result != [("ok",)]:
        raise ValueError(f"SQLite incoerente nella copia: {path.name}")


def copy_member(archive, name, row, output):
    path = output / portable_name(name)
    path.parent.mkdir(parents=True, exist_ok=True)
    expected = row["byte"], row["sha256"]
    with archive.open(name) as source, path.open("xb") as target:
        if digest_stream(source, target) != expected:
            raise ValueError(f"File cambiato durante il recupero: {name}")
    with path.open("rb") as recovered:
        if digest_stream(recovered) != expected:
            raise ValueError(f"File riletto diverso dopo il recupero: {name}")
    database = path.suffix.lower() in SQLITE
    if database:
        sqlite_check(path)
    return database


def restore(archive, manifest, output):
    output.mkdir(parents=True, exist_ok=False)
    marker = output / RESTORE_PENDING
    marker.touch(exist_ok=False)
    checked = sum(copy_member(archive, name, row, output) for name, row in manifest["file"].items())
    marker.unlink()
    return checked


def summary(manifest):
    result = {key: {"file": 0, "byte": 0} for key in groups(manifest["piano"])}
    for row in manifest["file"].values():
        item = result[row["gruppo"]]
        item["file"] += 1
        item["byte"] += row["byte"]
    return {"file": len(manifest["file"]), "byte": sum(row["byte"] for row in result.values()), "gruppi": result}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--radice", type=Path, default=ROOT)
    parser.add_argument("--piano", type=Path, help="Piano di copia o piano atteso in verifica e ripristino")
    commands = parser.add_subparsers(dest="command", required=True)
    inventory = commands.add_parser("inventario", help="Legge gli input e misura perimetro e impronte")
    inventory.add_argument("--out", type=Path)
    for command in ("crea", "verifica", "ripristina"):
        parser_command = commands.add_parser(command)
        parser_command.add_argument("archivio", type=Path)
        if command == "ripristina":
            parser_command.add_argument("destinazione", type=Path)
    args = parser.parse_args()
    try:
        if args.command in ("inventario", "crea"):
            root = args.radice.resolve(strict=True)
            plan = json.loads((args.piano or PLAN).read_bytes())
            if args.command == "crea":
                stats = summary(write_zip(root, plan, args.archivio))
            else:
                output = output_outside_inputs(root, plan, args.out) if args.out is not None else None
                manifest = measure(root, plan)
                if output is not None:
                    with output.open("xb") as target:
                        target.write(json_bytes(manifest))
                stats = summary(manifest)
        else:
            expected_plan = None
            if args.piano is not None:
                expected_plan = groups(json.loads(args.piano.read_bytes()))
            with zipfile.ZipFile(args.archivio) as archive:
                manifest = verify(archive, expected_plan)
                stats = summary(manifest)
                if args.command == "ripristina":
                    stats["sqlite_verificati"] = restore(archive, manifest, args.destinazione)
        print(json.dumps({**stats, "operazione": args.command}))
        return 0
    except (OSError, ValueError, TypeError, KeyError, zipfile.BadZipFile, sqlite3.Error) as exc:
        print(f"Errore: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
