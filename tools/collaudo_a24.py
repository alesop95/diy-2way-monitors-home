"""Confronta le misure degli A24 e consegna le evidenze in un archivio verificabile."""

import argparse
import io
import json
from pathlib import Path, PurePosixPath
import re
import stat
import sys
import tempfile
import zipfile

import numpy as np

import caratterizzazione as misure
import consegna_a24 as fascicolo
import raccordo_acustico as raccordo


SCHEMA = "a24-acoustic-check-1"
REPORT_SCHEMA = "a24-acoustic-report-1"
BUNDLE_SCHEMA = "a24-acoustic-evidence-1"
SIDES = ("left", "right")
DIRECTIONS = (("axial", 0), ("horizontal", -10), ("horizontal", 10), ("vertical", -10), ("vertical", 10))
INPUT_PROBLEMS = {"insufficient_coverage", "low_coherence"}


def overall_status(statuses):
    if "incomplete" in statuses:
        return "incomplete"
    return "within_bounds" if all(status == "within_bounds" for status in statuses) else "outside_bounds"


def store_input(files, name, blob):
    member = f"inputs/{name}"
    if files.setdefault(member, blob) != blob:
        raise ValueError(f"Sorgente cambiata durante l'acquisizione: {name}")
    return member


def read_input(root, name, files):
    path = misure._inside(root, name)
    return path, store_input(files, PurePosixPath(name).as_posix(), path.read_bytes())


def common_direct_reference(reports):
    references = {(report["level_unit"], misure._target(report["target"])["reference_db"]) for report in reports}
    if len(references) != 1:
        raise ValueError("I due A24 devono usare un riferimento di livello comune, con la stessa unità e lo stesso valore")
    unit, value = references.pop()
    if unit not in ("dB_relative", "dB_SPL"):
        raise ValueError("Unità del riferimento di livello comune non supportata")
    return {"level_unit": unit, "reference_db": value}


def check_direct(root, datasets, kind, files):
    raccordo.fields(datasets, set(SIDES), "Risposte dirette")
    paths = [misure._inside(root, datasets[side]) for side in SIDES]
    if paths[0] == paths[1]:
        raise ValueError("I due A24 devono avere manifesti diretti distinti")
    result = {}
    reports = []
    for side, path in zip(SIDES, paths):
        report, exports = misure.analyse_dataset(path)
        if report["data_kind"] != kind:
            raise ValueError(f"{side}: provenienza diversa da quella del collaudo")
        target = report["target"]
        if (target["minimum_hz"], target["maximum_hz"], target["tolerance_db"]) != (60, 20000, 2):
            raise ValueError(f"{side}: il bersaglio del diffusore richiede 60-20000 Hz e 2 dB")
        reports.append(report)
        by_direction = {misure._direction(row): row for row in report["curves"]}
        missing, invalid, statuses = [], [], []
        for plane, angle in DIRECTIONS:
            row = by_direction.get((plane, angle))
            direction = {"plane": plane, "angle_deg": angle}
            if row is None:
                missing.append(direction)
            elif row["status"] in INPUT_PROBLEMS or row["declared_valid_band_hz"] is None:
                invalid.append(direction)
            else:
                statuses.append(row["status"])
        status = "incomplete" if missing or invalid else overall_status(statuses)
        prefix = f"direct/{side}"
        declared = PurePosixPath(datasets[side])
        report["input_sha256"][declared.name] = report["input_sha256"].pop(path.name)
        for name, blob in exports.items():
            if name.startswith("inputs/"):
                name = name.removeprefix("inputs/")
                original = declared if name == path.name else declared.parent / name
                store_input(files, original.as_posix(), blob)
            else:
                files[f"{prefix}/{name}"] = blob
        files[f"{prefix}/report.json"] = misure.json_bytes(report)
        result[side] = {
            "status": status, "missing_directions": missing, "invalid_directions": invalid,
            "report": f"{prefix}/report.json",
        }
    return result, common_direct_reference(reports)


def band_nodes(curves, low, high):
    """Unione dei punti della poligonale in log(f), inclusi gli estremi di banda."""
    nodes = [np.array([low, high])]
    for curve in curves:
        frequency = curve.frequency_hz
        nodes.append(frequency[(frequency > low) & (frequency < high)])
    return np.unique(np.concatenate(nodes))


def levels_at(grid, curves):
    x = np.log(grid)
    return np.array([np.interp(x, np.log(curve.frequency_hz), curve.magnitude_db) for curve in curves])


def peak(grid, values):
    index = np.argmax(values)
    return {"db": float(values[index]), "frequency_hz": float(grid[index])}


def parse_positions(data):
    if not isinstance(data, dict) or len(data) < 3 or "center" not in data:
        raise ValueError("Dichiarare la posizione center e almeno due posizioni vicine")
    canonical = {}
    for label, point in data.items():
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,48}", label):
            raise ValueError("Nome della posizione non valido")
        coordinate = np.asarray(point, dtype=float)
        if coordinate.shape != (3,) or not np.all(np.isfinite(coordinate)):
            raise ValueError(f"{label}: servono tre coordinate finite in metri")
        canonical[label] = tuple(coordinate.tolist())
    if canonical["center"] != (0, 0, 0) or len(set(canonical.values())) != len(canonical):
        raise ValueError("Usare coordinate distinte e centro [0, 0, 0]")
    return canonical


def check_position(rows, root, files, used, quality_target, target_curve, bass, repeat_limit, center):
    if not isinstance(rows, list):
        raise ValueError("Le ripetizioni devono essere una lista")
    curves, sweeps = [], []
    for row in rows:
        raccordo.fields(row, {"path", "format", "valid_range_hz"}, "Misura alla scrivania")
        if row["valid_range_hz"] is None:
            raise ValueError("Dichiarare la banda valida della misura in ambiente")
        source, member = read_input(root, row["path"], files)
        if source in used:
            raise ValueError(f"Misura ripetuta nel manifesto: {row['path']}")
        used.add(source)
        curve = misure._parse_curve(files[member], row["format"])
        quality = misure.analyse_curve(curve, quality_target, row["valid_range_hz"])
        quality_status = quality["status"] if quality["status"] in INPUT_PROBLEMS else "usable"
        sweeps.append({
            "source": member,
            "quality": {**{key: quality[key] for key in ("coverage_issues", "maximum_gap_octaves",
                                                         "minimum_coherence", "declared_valid_band_hz")},
                        "status": quality_status},
        })
        if quality["status"] not in INPUT_PROBLEMS:
            curves.append(curve)
    result = {"status": "missing_repeats", "sweeps": sweeps, "bass_repeatability": None,
              "maximum_target_error": None, "repeatable": None, "target_within_bounds": None}
    if len(curves) != len(rows):
        result["status"] = "input_quality_insufficient"
    if result["status"] == "input_quality_insufficient" or len(rows) < 2:
        return result, []

    low, high = quality_target["minimum_hz"], quality_target["maximum_hz"]
    grid = band_nodes([*curves, target_curve], low, high)
    observed = levels_at(grid, curves)
    reference = levels_at(grid, [target_curve])[0]
    error = observed - reference
    take, index = np.unravel_index(np.argmax(np.abs(error)), error.shape)
    signed_error = float(error[take, index])
    target_error = {"db": abs(signed_error), "signed_db": signed_error,
                    "frequency_hz": float(grid[index]), "source": sweeps[take]["source"]}
    bass_grid = band_nodes(curves, low, bass)
    repeatability = peak(bass_grid, np.ptp(levels_at(bass_grid, curves), axis=0))
    repeatable = repeatability["db"] <= repeat_limit + 1e-12
    in_target = target_error["db"] <= quality_target["tolerance_db"] + 1e-12
    status = "within_bounds" if center else "repeatable"
    if not repeatable:
        status = "repeatability_exceeded"
    elif center and not in_target:
        status = "outside_target"
    result.update(status=status, bass_repeatability=repeatability, maximum_target_error=target_error,
                  repeatable=repeatable, target_within_bounds=in_target)
    return result, curves


def check_room(root, room, files):
    raccordo.fields(room, {"target_curve", "level_unit", "reference_basis", "minimum_hz", "maximum_hz",
                           "bass_maximum_hz", "tolerance_db", "repeatability_db", "max_gap_octaves",
                           "minimum_coherence", "positions_m", "sweeps"}, "Misure alla scrivania")
    if room["level_unit"] not in ("dB_relative", "dB_SPL"):
        raise ValueError("Unità di livello alla scrivania non supportata")
    basis = room["reference_basis"]
    if not isinstance(basis, str) or not basis.strip():
        raise ValueError("Dichiarare il riferimento di livello alla scrivania")
    quality_target = misure._target({**room, "reference_db": 0})
    low, high = quality_target["minimum_hz"], quality_target["maximum_hz"]
    bass, repeat_limit = float(room["bass_maximum_hz"]), float(room["repeatability_db"])
    if not low < bass <= high or not np.isfinite(repeat_limit) or repeat_limit < 0:
        raise ValueError("Banda bassa o tolleranza di ripetibilità non valide")
    target_path, target_member = read_input(root, room["target_curve"], files)
    target_curve = misure._parse_curve(files[target_member], "frd")
    if target_curve.frequency_hz[0] > low or target_curve.frequency_hz[-1] < high:
        raise ValueError("Curva bersaglio senza copertura della banda dichiarata")

    positions = parse_positions(room["positions_m"])
    channels = {}
    used = {target_path}
    raccordo.fields(room["sweeps"], set(SIDES), "Canali alla scrivania")
    for side in SIDES:
        rows = room["sweeps"][side]
        if not isinstance(rows, dict) or rows.keys() - positions.keys():
            raise ValueError(f"{side}: posizione non dichiarata")
        details, sweeps_by_position = {}, {}
        for label in positions:
            details[label], sweeps_by_position[label] = check_position(
                rows.get(label, []), root, files, used, quality_target, target_curve,
                bass, repeat_limit, label == "center",
            )
        spatial_spread = None
        if all(sweeps_by_position.values()):
            all_sweeps = [curve for curves in sweeps_by_position.values() for curve in curves]
            grid = band_nodes(all_sweeps, low, bass)
            mean_levels = np.array([levels_at(grid, curves).mean(axis=0) for curves in sweeps_by_position.values()])
            spatial_spread = peak(grid, np.ptp(mean_levels, axis=0))
        passed = all(point["status"] in ("within_bounds", "repeatable") for point in details.values())
        status = "incomplete"
        if spatial_spread is not None:
            status = "within_bounds" if passed else "outside_bounds"
        channels[side] = {"status": status, "positions": details, "bass_spatial_spread": spatial_spread}
    return {
        "status": overall_status([channel["status"] for channel in channels.values()]),
        "target_curve": target_member, "level_unit": room["level_unit"], "reference_basis": basis,
        "band_hz": [low, high], "bass_band_hz": [low, bass], "tolerance_db": quality_target["tolerance_db"],
        "repeatability_db": repeat_limit, "positions_m": positions, "channels": channels,
    }


def render(report):
    def metric(point):
        if point is None:
            return "dati insufficienti"
        db = f'{point["signed_db"]:+.2f}' if "signed_db" in point else f'{point["db"]:.2f}'
        return f'{db} dB a {point["frequency_hz"]:.2f} Hz'

    reference = report["direct_reference"]
    text = [
        "# Collaudo acustico A24", "",
        f'Profilo **{report["profile"]["id"]}** · Dati **{report["data_kind"]}** · Esito **{report["status"]}**',
        "", "## Diffusori montati", "",
        f'Riferimento di livello comune **{reference["reference_db"]:.2f} {reference["level_unit"]}**.', "",
    ]
    for side in SIDES:
        direct = report["direct"][side]
        text.append(f'- **{side}** {direct["status"]}, [rapporto delle direzioni]({direct["report"]}).')
    text.extend(["", "## Scrivania", "",
                 "| Canale | Posizione | Esito | Scostamento dal bersaglio | Ripetibilità nel basso |",
                 "|---|---|---|---|---|"])
    for side in SIDES:
        for name, point in report["room"]["channels"][side]["positions"].items():
            text.append(f'| {side} | {name} | {point["status"]} | {metric(point["maximum_target_error"])} '
                        f'| {metric(point["bass_repeatability"])} |')
    text.append("")
    for side in SIDES:
        spread = report["room"]["channels"][side]["bass_spatial_spread"]
        text.append(f"- Variazione spaziale nel basso, **{side}** {metric(spread)}.")
    text.extend(["", "Origini, configurazione e allegati sono elencati con SHA-256 nel manifesto.",
                 "Lo stato riguarda i file. La verifica della catena di misura si registra nella scheda fisica.", ""])
    return "\n".join(text).encode("utf-8")


def build_archive(manifest):
    path = manifest.resolve(strict=True)
    raw = path.read_bytes()
    data = raccordo.fields(json.loads(raw.decode("utf-8-sig")),
                           {"schema", "data_kind", "profile", "direct", "room", "evidence"}, "Collaudo A24")
    if data["schema"] != SCHEMA or data["data_kind"] not in ("synthetic", "simulated", "measured"):
        raise ValueError("Schema o provenienza del collaudo non supportati")
    files = {}
    source_manifest = store_input(files, path.name, raw)
    profile = raccordo.fields(data["profile"], {"id", "path"}, "Profilo")
    if not isinstance(profile["id"], str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}", profile["id"]):
        raise ValueError("Identificativo del profilo non valido")
    _, profile_member = read_input(path.parent, profile["path"], files)
    if not isinstance(data["evidence"], list):
        raise ValueError("Gli allegati devono essere una lista")
    for name in data["evidence"]:
        read_input(path.parent, name, files)
    direct, direct_reference = check_direct(path.parent, data["direct"], data["data_kind"], files)
    with np.errstate(over="raise", invalid="raise"):
        room = check_room(path.parent, data["room"], files)
    report = {
        "schema": REPORT_SCHEMA, "data_kind": data["data_kind"], "hardware_qualified": False,
        "profile": {"id": profile["id"], "source": profile_member, "sha256": misure.sha(files[profile_member])},
        "direct": direct, "direct_reference": direct_reference, "room": room,
        "source_manifest": source_manifest,
        "status": overall_status([room["status"], *(item["status"] for item in direct.values())]),
        "generator_sha256": {p.name: misure.sha(p.read_bytes()) for p in map(
            Path, (__file__, misure.__file__, raccordo.__file__, fascicolo.__file__),
        )},
        "numpy_version": np.__version__,
    }
    files["report.md"] = render(report)
    raccordo.seal_bundle(files, report, BUNDLE_SCHEMA)
    output = io.BytesIO()
    with zipfile.ZipFile(output, "w") as archive:
        for name, blob in sorted(files.items()):
            entry = zipfile.ZipInfo(name)
            entry.external_attr = 0o644 << 16
            archive.writestr(entry, blob, compress_type=zipfile.ZIP_DEFLATED)
    return output.getvalue(), report


def portable_path(name):
    if not fascicolo.archive_path(name):
        return False
    for part in PurePosixPath(name).parts:
        stem = part.split(".", 1)[0].rstrip().upper()
        if (part != part.rstrip(" .") or any(ord(char) < 32 or char in '<>"|?*' for char in part)
                or stem in ("CON", "PRN", "AUX", "NUL", "CONIN$", "CONOUT$")
                or re.fullmatch(r"(?:COM|LPT)[1-9¹²³]", stem)):
            return False
    return True


def verify_members(archive):
    names = archive.namelist()
    if (len(names) != len({name.casefold() for name in names}) or any(not portable_path(name) for name in names)
            or any(stat.S_ISLNK(item.external_attr >> 16) for item in archive.infolist())):
        raise ValueError("Percorso o duplicato inatteso nell'archivio")
    manifest = json.loads(archive.read("manifest.json"))
    entries = manifest["files"]
    required = {"report.json", "report.md", *(f"direct/{side}/report.json" for side in SIDES)}
    if (manifest["schema"] != BUNDLE_SCHEMA or not isinstance(entries, dict)
            or set(names) != set(entries) | {"manifest.json"} or not required.issubset(entries)):
        raise ValueError("Manifesto dell'archivio incompleto o incoerente")
    for name, digest in entries.items():
        if misure.sha(archive.read(name)) != digest:
            raise ValueError(f"Impronta non coincidente: {name}")
    report = json.loads(archive.read("report.json"))
    reference = common_direct_reference(json.loads(archive.read(f"direct/{side}/report.json")) for side in SIDES)
    if report.get("direct_reference", reference) != reference:
        raise ValueError("Riferimento di livello comune incoerente con i rapporti delle direzioni")
    profile = report["profile"]
    source = PurePosixPath(report["source_manifest"])
    if (report["schema"] != REPORT_SCHEMA or report["hardware_qualified"] is not False
            or profile["source"] not in entries or entries[profile["source"]] != profile["sha256"]
            or source.parent.as_posix() != "inputs" or source.as_posix() not in entries
            or report["status"] not in ("within_bounds", "outside_bounds", "incomplete")):
        raise ValueError("Rapporto del collaudo incoerente")
    return entries, report


def replay(archive, expected, report):
    with tempfile.TemporaryDirectory(prefix="collaudo-a24-ripresa-") as directory:
        root = Path(directory).resolve(strict=True)
        for name in expected:
            if name.startswith("inputs/"):
                output = root / name
                output.parent.mkdir(exist_ok=True, parents=True)
                with output.open("xb") as handle:
                    handle.write(archive.read(name))
        raw, _ = build_archive(root / report["source_manifest"])
    with zipfile.ZipFile(io.BytesIO(raw)) as regenerated:
        actual = json.loads(regenerated.read("manifest.json"))["files"]
    if expected != actual:
        raise ValueError("Il ricalcolo dall'archivio ha prodotto artefatti diversi")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--out", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--verify", type=Path)
    mode.add_argument("--replay", type=Path)
    args = parser.parse_args()
    standalone = args.verify or args.replay
    if standalone and (args.manifest or args.out):
        parser.error("--verify e --replay leggono soltanto lo ZIP")
    if not standalone and (args.manifest is None or args.out is None):
        parser.error("specificare --manifest e --out")
    try:
        if standalone:
            with zipfile.ZipFile(standalone) as archive:
                entries, report = verify_members(archive)
                if args.replay:
                    replay(archive, entries, report)
        else:
            raw, _ = build_archive(args.manifest)
            with zipfile.ZipFile(io.BytesIO(raw)) as archive:
                entries, report = verify_members(archive)
            if args.check:
                if args.out.read_bytes() != raw:
                    raise ValueError("Archivio diverso dalla rigenerazione")
            else:
                args.out.parent.mkdir(parents=True, exist_ok=True)
                with args.out.open("xb") as output:
                    output.write(raw)
        print(json.dumps({"data_status": report["status"], "data_kind": report["data_kind"],
                          "files_verified": len(entries), "hardware_qualified": False}))
        return 0
    except (OSError, ValueError, TypeError, KeyError, FloatingPointError, OverflowError, zipfile.BadZipFile) as exc:
        print(f"Errore: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
