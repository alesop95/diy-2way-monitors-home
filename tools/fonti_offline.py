"""Congela le fonti di un lotto autorizzato in una cache verificabile senza il disco."""

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
import zipfile

from craft_apps_comune import sistema, versione_installata


ROOT = Path(__file__).resolve().parents[1]
SUFFIXES = {".pdf", ".docx", ".pptx", ".xlsx", ".html", ".htm", ".xps", ".oxps", ".txt"}


def load_tool(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


storage = load_tool("storage", ".claude/templates/doc-ingest/cache-storage.py")
ingest = load_tool("ingest", "tools/doc-ingest.py")


def local_path(root, name):
    relative = PurePosixPath(name)
    if relative.is_absolute() or ".." in relative.parts or "\\" in name or ":" in name:
        raise ValueError(f"Percorso non relativo: {name}")
    path = root.joinpath(*relative.parts)
    if path.resolve() != path or any(
        p.is_symlink() or getattr(p, "is_junction", lambda: False)()
        for p in (path, *path.parents) if p != root
    ):
        raise ValueError(f"Percorso con collegamenti: {name}")
    return path


def pdf_pages(path):
    version, cli = versione_installata("pdfcraft", sistema())
    if cli is None:
        raise RuntimeError("PdfCraft non disponibile")

    def run(*args):
        return subprocess.check_output(
            [str(cli), *args], encoding="utf-8", timeout=180, stderr=subprocess.PIPE
        )

    count = json.loads(run("info", str(path)))["pages"]
    pages = run("text", str(path)).split("\f")
    if len(pages) == count + 1 and not pages[-1].strip():
        pages.pop()
    if len(pages) != count:
        raise ValueError(f"Confini di pagina non verificati: {path.name}")
    return pages, f"PdfCraft {version}"


def extract(path):
    ext = path.suffix.casefold()
    if ext == ".pdf":
        pages, engine = pdf_pages(path)
    elif ext in {".xps", ".oxps"}:
        if not zipfile.is_zipfile(path):
            with path.open("rb") as stream:
                marker = stream.read(4096).lstrip()
            if marker.startswith(b"<PresetXMLTree"):
                return ("Preset audio XML (elemento PresetXMLTree). "
                        "Esempio di configurazione di un plugin.", "identificazione XML", None, None)
            raise ValueError(f"Formato XPS non riconosciuto: {path.name}")
        import pymupdf

        with pymupdf.open(path) as document:
            pages = [page.get_text() for page in document]
        engine = f"PyMuPDF {pymupdf.VersionBind}"
    else:
        if ext == ".txt":
            text = path.read_text(encoding="utf-8-sig")
            return text, "UTF-8", None, None
        text, _ = ingest.convert_file(path, "markitdown", False)
        return text, "MarkItDown", None, None
    empty = [i for i, page in enumerate(pages, 1) if not page.strip()]
    text = "\n\n".join(f"## Pagina {i}\n\n{page.strip()}" for i, page in enumerate(pages, 1))
    return text, engine, len(pages), empty


def text_hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def verified_mirror(cache, record):
    path = local_path(cache, record["cache"])
    with storage.open_text(path) as stream:
        text = stream.read()
    if text_hash(text) != record["sha256_testo"]:
        raise ValueError(f"Impronta del testo diversa: {record['id']}")
    return path


def capture(source, cache, manifest, selected):
    patterns = ingest.carica_esclusi(ROOT / "_notes/privacy/esclusi-personali.txt")
    if (not patterns or not isinstance(selected, list) or not selected
            or not all(isinstance(name, str) and name for name in selected)
            or len(selected) != len(set(selected))):
        raise ValueError("Servono schemi privati e una selezione esplicita senza duplicati")
    sources = []
    for name in selected:
        path = local_path(source, name)
        if path.suffix.casefold() not in SUFFIXES or any(p.search(str(path)) for p in patterns):
            raise ValueError(f"Fonte esclusa o formato inatteso: {name}")
        if not path.is_file():
            raise FileNotFoundError(path)
        sources.append((name, path))
    previous = json.loads(manifest.read_text(encoding="utf-8")) if manifest.exists() else {}
    if previous.get("radice_origini", str(source)) != str(source):
        raise ValueError("Radice delle fonti diversa da quella del lotto esistente")
    if previous.get("selezione", selected) != selected:
        raise ValueError("La selezione esistente è diversa, usare un altro nome di lotto")
    documents = {entry["id"]: entry for entry in previous.get("fonti", [])}
    reused = 0
    for name, path in sources:
        original_hash = storage.sha256(path)
        old = documents.get(name, {})
        if old.get("sha256_originale") == original_hash:
            try:
                verified_mirror(cache, old)
            except (OSError, ValueError, EOFError):
                print(f"Estratto da ricostruire: {name}")
            else:
                reused += 1
                continue
        text, engine, pages, empty = extract(path)
        if storage.sha256(path) != original_hash:
            raise ValueError(f"Fonte cambiata durante l'estrazione: {name}")
        digest = text_hash(text)
        mirror = storage.write_cached_text(cache / (digest + ".md"), text, "gzip")
        documents[name] = {
            "id": name, "sha256_originale": original_hash, "byte_originale": path.stat().st_size,
            "cache": mirror.name, "sha256_testo": digest, "motore": engine,
            "pagine": pages, "pagine_senza_testo": empty, "parole_estratte": len(text.split()),
        }
        receipt = {"schema": "fonti-offline-1", "radice_origini": str(source),
                   "selezione": selected, "fonti": list(documents.values())}
        storage.atomic_write(manifest, (json.dumps(receipt, ensure_ascii=False, indent=2) + "\n").encode())
    print(f"Fonti acquisite: {len(documents) - reused}, riutilizzate: {reused}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifesto", type=Path)
    parser.add_argument("--origine", type=Path)
    parser.add_argument("--selezione", type=Path, help="File JSON con percorsi relativi ammessi")
    parser.add_argument("--check", action="store_true", help="Verifica usando solo la cache")
    args = parser.parse_args()
    _, cache = storage.confined_cache(ROOT, args.manifesto.parent)
    manifest = local_path(cache, args.manifesto.name)
    if args.check:
        if args.origine or args.selezione:
            parser.error("--check usa soltanto il manifesto locale")
    else:
        if not args.origine or not args.selezione:
            parser.error("specificare --origine e --selezione")
        selection = json.loads(args.selezione.read_text(encoding="utf-8"))
        capture(args.origine.resolve(strict=True), cache, manifest, selection)

    receipt = json.loads(manifest.read_text(encoding="utf-8"))
    if receipt["schema"] != "fonti-offline-1" or not receipt["fonti"]:
        raise ValueError("Manifesto assente o vuoto")
    mirrors = {verified_mirror(cache, entry) for entry in receipt["fonti"]}
    print(f"Offline: {len(receipt['fonti'])} fonti, {len(mirrors)} estratti, "
          f"{sum(p.stat().st_size for p in mirrors)} byte verificati")
    if {r["id"] for r in receipt["fonti"]} != set(receipt["selezione"]):
        sys.exit("Lotto parziale. Le fonti verificate sono disponibili.")


if __name__ == "__main__":
    sys.exit(main())
