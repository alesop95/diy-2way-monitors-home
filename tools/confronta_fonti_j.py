"""Riconcilia le evidenze private su J per impronta, anche con il disco scollegato."""

import argparse
from collections import Counter
import json
from pathlib import Path, PureWindowsPath
import re
import sys

from fonti_offline import ROOT, SUFFIXES, ingest, load_tool, storage


VAULT = ROOT / "research-vault"
CACHE = ROOT / "_notes/.tmp-doc-cache/fonti"
OUT = ROOT / "_notes/biblioteca/fonti-j-monitor-e-armonia.json"
SHA = re.compile(r"[0-9a-f]{64}")
DOCUMENT_TYPES = SUFFIXES | load_tool("registro_fonti", "tools/registro-fonti.py").DOCUMENTI


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def is_j(path):
    return PureWindowsPath(path or "").drive.casefold() == "j:"


def monitor_origins():
    exclusions = ingest.carica_esclusi(ROOT / "_notes/privacy/esclusi-personali.txt")
    if not exclusions:
        raise ValueError("Mancano gli schemi privati")
    records = {}
    for path in sorted((VAULT / "fonti-locali").glob("lotto-*-origine.json")):
        for item in load(path):
            origin = item.get("posizione") or item.get("origine", "")
            digest = item.get("sha256", "")
            if (item.get("esito") != "indicizzato" or not is_j(origin)
                    or not SHA.fullmatch(digest) or PureWindowsPath(origin).suffix.lower() not in DOCUMENT_TYPES
                    or any(rule.search(origin) for rule in exclusions)):
                continue
            records[digest] = {"provenienza": "inventario-storico",
                               "registro": path.relative_to(ROOT).as_posix()}
    for path in sorted((CACHE / "pa-033").glob("lotto-*.json")):
        batch = load(path)
        if not is_j(batch["radice_origini"]):
            continue
        for item in batch["fonti"]:
            storage_path = CACHE / "pa-033" / item["cache"]
            records.setdefault(item["sha256_originale"], {}).update(
                provenienza="PA-033", estratto_disponibile=storage_path.is_file(),
                registro=path.relative_to(ROOT).as_posix(), formato=item["motore"],
                parole_estratte=item["parole_estratte"],
                mirror=storage_path.relative_to(ROOT).as_posix(),
            )
    return records


def monitor_evidence(records):
    references = load(CACHE / "manifest.json")
    by_prefix = {}
    for digest, row in records.items():
        evidence = references.get(digest)
        if evidence:
            mirror = CACHE / evidence["cache"]
            row["estratto_disponibile"] = mirror.is_file() and not evidence.get("errore")
            row["parole_estratte"] = evidence.get("parole", 0)
            row["mirror"] = mirror.relative_to(ROOT).as_posix()
        by_prefix.setdefault(digest[:12], []).append(digest)
    for path in sorted((ROOT / "knowledge/wiki/schede").glob("*.md")):
        match = re.search(r"Impronta:\s*([0-9a-f]{12,64})\b", path.read_text(encoding="utf-8"))
        if not match:
            continue
        matches = [d for d in by_prefix.get(match[1][:12], []) if d.startswith(match[1])]
        if len(matches) == 1:
            records[matches[0]].setdefault("schede_preliminari", []).append(path.relative_to(ROOT).as_posix())
    for source in load(VAULT / "usi-fonti-progetto.json")["fonti"]:
        digest = source.get("sha256")
        if digest in records and source.get("usi"):
            records[digest].setdefault("usi_attestati", []).append({
                "id": source["id"], "lettura": source["lettura"]["stato"],
                "documenti": sorted({u["file"] for u in source["usi"]}),
            })
    for path in sorted((ROOT / "docs").rglob("*.md")):
        body = path.read_text(encoding="utf-8")
        for digest, level in re.findall(r"<!-- fonte-j: ([0-9a-f]{64}) (parziale|integrale) -->", body):
            if digest in records:
                document = path.relative_to(ROOT).as_posix()
                records[digest].setdefault("usi_attestati", []).append({
                    "id": document, "lettura": level, "documenti": [document],
                })


def compare(harmony):
    origins = monitor_origins()
    monitor_evidence(origins)
    rows = {digest: {"monitors": record} for digest, record in origins.items()}
    registered = load(harmony / "_notes/book-bib-registry.json")
    reading = load(harmony / "_notes/10-biblioteca/letture.json")["records"]
    unresolved = []
    for identity, record in registered.items():
        origin_is_j = any(is_j(record.get(key)) for key in
                          ("original_source_path", "source_path", "source_path_duplicate"))
        evidence = reading.get(identity, {})
        current_hash = evidence.get("source_sha256_at_reading")
        if not origin_is_j and identity not in origins and current_hash not in origins:
            continue
        via_original = bool(SHA.fullmatch(identity)) and (origin_is_j or identity in origins)
        hashes = {identity: "originale"} if via_original else {}
        if current_hash in origins:
            hashes.setdefault(current_hash, "esemplare_letto")
        link = {
            "id_registro": identity,
            "citekey": record.get("citekey"),
            "lettura": evidence.get("stato"),
            "mappa_editoriale": bool(record.get("editorial_usage_map") or record.get("editorial_usage_maps")),
        }
        if not hashes:
            unresolved.append(link)
        for digest, proof in hashes.items():
            rows.setdefault(digest, {}).setdefault("harmony", []).append(dict(link, corrispondenza=proof))
    stats = Counter()
    for info in rows.values():
        if "monitors" in info and "harmony" in info:
            proof = info["harmony"]
            stats["entrambi_originale" if any(p["corrispondenza"] == "originale" for p in proof)
                  else "entrambi_esemplare_letto"] += 1
            if info["monitors"].get("usi_attestati") and any(p["mappa_editoriale"] for p in proof):
                stats["uso_in_entrambi"] += 1
        else:
            stats[next(iter(info)) + "_solo"] += 1
    stats["harmony_da_riconciliare"] = len(unresolved)
    stats["monitor_con_uso_attestato"] = sum(bool(r.get("usi_attestati")) for r in origins.values())
    stats["precedenza_primo_spoglio"] = sum(
        r.get("estratto_disponibile", False) and r.get("parole_estratte", 0) >= 50
        and not r.get("schede_preliminari") and not r.get("usi_attestati") for r in origins.values()
    )
    stats["harmony_con_mappa_editoriale"] = sum(
        any(link["mappa_editoriale"] for link in row.get("harmony", [])) for row in rows.values()
    )
    stats.setdefault("uso_in_entrambi", 0)
    return {"schema": "fonti-j-due-progetti-1", "totali": dict(sorted(stats.items())),
            "per_impronta": rows, "harmony_senza_impronta": unresolved}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--harmony", type=Path, default=Path("E:/harmony-book"))
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = compare(args.harmony)
    payload = (json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()
    if args.check:
        if OUT.read_bytes() != payload:
            raise SystemExit("Registro da rigenerare")
    else:
        storage.atomic_write(OUT, payload)
    print(json.dumps(result["totali"], ensure_ascii=False))


if __name__ == "__main__":
    sys.exit(main())
