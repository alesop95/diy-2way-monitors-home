"""Raccorda campo vicino e misura finestrata a partire da risposte con fase."""

import argparse
import io
import json
from pathlib import Path, PurePosixPath
import sys

import numpy as np

import caratterizzazione as misure


SCHEMA = "speaker-response-splice-1"
CAMPAIGN_SCHEMA = "speaker-response-splice-campaign-1"


def fields(value, expected, label):
    if not isinstance(value, dict) or set(value) != expected:
        raise ValueError(f"{label}: campi mancanti o sconosciuti")
    return value


def sample(curve, frequency, gain_db=0.0, delay_ms=0.0):
    """Interpola il modulo in dB e la fase svolta dopo la correzione del ritardo."""
    level = np.interp(np.log(frequency), np.log(curve.frequency_hz), curve.magnitude_db) + gain_db
    phase = np.deg2rad(curve.phase_deg) - 2 * np.pi * curve.frequency_hz * (delay_ms / 1000)
    if not np.all(np.isfinite(phase)):
        raise ValueError("Correzione di fase fuori dal campo numerico")
    unwrapped = np.unwrap((phase + np.pi) % (2 * np.pi) - np.pi)
    return level, np.interp(frequency, curve.frequency_hz, unwrapped)


def peak_phase_difference(frequency, delta):
    """Include le opposizioni di fase all'interno dei tratti interpolati."""
    low = np.minimum(delta[:-1], delta[1:])
    high = np.maximum(delta[:-1], delta[1:])
    period = 2 * np.pi
    opposition = np.pi + period * np.ceil((low - np.pi) / period)
    crossings = np.flatnonzero((opposition >= low) & (opposition <= high) & (low < high))
    if len(crossings):
        i = crossings[0]
        fraction = (opposition[i] - delta[i]) / (delta[i + 1] - delta[i])
        return 180.0, float(frequency[i] + fraction * (frequency[i + 1] - frequency[i]))

    error = np.abs(np.rad2deg(np.angle(np.exp(1j * delta))))
    i = np.argmax(error)
    return float(error[i]), float(frequency[i])


def blend(near, gated, target, transition, alignment, agreement):
    """Genera la curva solo quando il disaccordo resta entro le tolleranze."""
    start, stop = transition
    low, high = target["minimum_hz"], target["maximum_hz"]
    near_hz = near.frequency_hz
    gated_hz = gated.frequency_hz
    below = np.unique(np.r_[low, near_hz[(near_hz > low) & (near_hz < start)]])
    above = np.unique(np.r_[gated_hz[(gated_hz > stop) & (gated_hz < high)], high])
    below = below[below < start]
    above = above[above > stop]
    common = np.unique(np.r_[start, stop,
                             near_hz[(near_hz > start) & (near_hz < stop)],
                             gated_hz[(gated_hz > start) & (gated_hz < stop)]])

    near_db, near_phase = sample(near, np.r_[below, common], alignment["gain_db"], alignment["delay_ms"])
    gated_db, gated_phase = sample(gated, np.r_[common, above])
    below_count = len(below)
    common_count = len(common)
    level_error = np.abs(near_db[below_count:] - gated_db[:common_count])
    phase_delta = near_phase[below_count:] - gated_phase[:common_count]
    phase_error, phase_error_hz = peak_phase_difference(common, phase_delta)
    peak_level = np.argmax(level_error)
    metrics = {
        "samples": common_count,
        "maximum_level_difference_db": float(level_error[peak_level]),
        "level_error_frequency_hz": float(common[peak_level]),
        "maximum_phase_difference_deg": phase_error,
        "phase_error_frequency_hz": phase_error_hz,
    }
    if (metrics["maximum_level_difference_db"] > agreement["maximum_level_difference_db"] + 1e-10
            or metrics["maximum_phase_difference_deg"] > agreement["maximum_phase_difference_deg"] + 1e-10):
        return None, metrics

    weight = (1 - np.cos(np.pi * np.log(common / start) / np.log(stop / start))) / 2
    low_response = np.power(10.0, near_db[below_count:] / 20) * np.exp(1j * near_phase[below_count:])
    high_response = np.power(10.0, gated_db[:common_count] / 20) * np.exp(1j * gated_phase[:common_count])
    mixed = (1 - weight) * low_response + weight * high_response
    phase = np.rad2deg(np.r_[near_phase[:below_count], np.angle(mixed), gated_phase[common_count:]])
    curve = misure.Curve(
        np.r_[below, common, above],
        np.r_[near_db[:below_count], 20 * np.log10(np.abs(mixed)), gated_db[common_count:]],
        (phase + 180) % 360 - 180,
    )
    return curve, metrics


def build_splice(path, raw, data):
    fields(data, {"schema", "data_kind", "level_unit", "direction", "target", "transition_hz",
                  "near_alignment", "agreement", "near", "gated"}, "Manifesto")
    if data["schema"] != SCHEMA or data["data_kind"] not in ("synthetic", "simulated", "measured"):
        raise ValueError("Schema o provenienza non supportati")
    if data["level_unit"] not in ("dB_relative", "dB_SPL"):
        raise ValueError("Unità di livello non supportata")
    plane, angle = misure._direction(data["direction"])
    direction = {"plane": plane, "angle_deg": angle}
    target = misure._target(data["target"])
    start, stop = map(float, data["transition_hz"])
    if not target["minimum_hz"] <= start < stop <= target["maximum_hz"]:
        raise ValueError("La transizione deve avere ampiezza positiva e stare nel bersaglio")
    alignment = fields(data["near_alignment"], {"gain_db", "delay_ms", "basis"}, "Allineamento")
    basis = alignment["basis"]
    gain, delay = float(alignment["gain_db"]), float(alignment["delay_ms"])
    if not isinstance(basis, str) or not basis.strip() or not np.all(np.isfinite([gain, delay])):
        raise ValueError("Servono guadagno, ritardo finiti e motivazione dell'allineamento")
    alignment = {"gain_db": gain, "delay_ms": delay, "basis": basis}
    agreement = fields(data["agreement"], {"maximum_level_difference_db", "maximum_phase_difference_deg"},
                       "Tolleranze")
    level_limit = float(agreement["maximum_level_difference_db"])
    phase_limit = float(agreement["maximum_phase_difference_deg"])
    if not np.isfinite(level_limit) or level_limit < 0 or not 0 <= phase_limit < 180:
        raise ValueError("Tolleranze non valide: scarto di fase inferiore a 180 gradi richiesto")
    agreement = {"maximum_level_difference_db": level_limit, "maximum_phase_difference_deg": phase_limit}

    files = {"inputs/" + path.name: raw}
    seen = {path}
    curves, quality = {}, {}
    used_bands = {"near": (target["minimum_hz"], stop), "gated": (start, target["maximum_hz"])}
    for role, (low, high) in used_bands.items():
        row = fields(data[role], {"path", "format", "valid_range_hz"}, role)
        if row["valid_range_hz"] is None:
            raise ValueError(f"{role}: dichiarare la banda valida")
        input_path = misure._inside(path.parent, row["path"])
        if input_path in seen:
            raise ValueError("Le due misure devono provenire da file distinti")
        seen.add(input_path)
        contents = input_path.read_bytes()
        files["inputs/" + PurePosixPath(row["path"]).as_posix()] = contents
        curve = misure._parse_curve(contents, row["format"])
        if curve.phase_deg is None:
            raise ValueError(f"{role}: fase obbligatoria")
        curves[role] = curve
        quality[role] = misure.analyse_curve(
            curve, dict(target, minimum_hz=low, maximum_hz=high), row["valid_range_hz"],
        )

    report = {
        "schema": "speaker-response-splice-report-1",
        "data_kind": data["data_kind"],
        "level_unit": data["level_unit"],
        "direction": direction,
        "target": target,
        "transition_hz": [start, stop],
        "near_alignment": alignment,
        "agreement": agreement,
        "input_quality": quality,
        "input_sha256": {name: misure.sha(blob) for name, blob in sorted(files.items())},
        "generator_sha256": {p.name: misure.sha(p.read_bytes()) for p in (Path(__file__), Path(misure.__file__))},
        "numpy_version": np.__version__,
        "status": "input_quality_insufficient",
        "overlap": None,
        "analysis": None,
        "hardware_qualified": False,
    }
    if all(r["status"] not in ("insufficient_coverage", "low_coherence") for r in quality.values()):
        with np.errstate(over="raise", divide="raise", invalid="raise", under="raise"):
            curve, report["overlap"] = blend(curves["near"], curves["gated"], target, (start, stop),
                                               alignment, agreement)
        report["status"] = "overlap_mismatch"
        if curve is not None:
            valid_band = [target["minimum_hz"], target["maximum_hz"]]
            analysis = misure.analyse_curve(curve, target, valid_band)
            report.update(status=analysis["status"], analysis=analysis)
            frd = io.StringIO()
            np.savetxt(frd, np.column_stack([curve.frequency_hz, curve.magnitude_db, curve.phase_deg]),
                       delimiter="\t", fmt="%.17g")
            files["curves/combined.frd"] = frd.getvalue().encode("utf-8")
            files["dataset.json"] = misure.json_bytes({
                "schema": "speaker-response-dataset-1",
                "data_kind": data["data_kind"],
                "level_unit": data["level_unit"],
                "target": target,
                "required_directions": [direction],
                "curves": [{"id": "combined", "path": "curves/combined.frd", "format": "frd",
                            "valid_range_hz": valid_band, **direction}],
                "derivation": SCHEMA,
            })

    seal_bundle(files, report, "speaker-response-splice-bundle-1")
    return files


def seal_bundle(files, report, schema):
    files["report.json"] = misure.json_bytes(report)
    files["manifest.json"] = misure.json_bytes({
        "schema": schema,
        "files": {name: misure.sha(blob) for name, blob in sorted(files.items())},
    })


def build_campaign(path, raw, data):
    fields(data, {"schema", "data_kind", "level_unit", "target", "reference_basis",
                  "required_directions", "splices"}, "Campagna")
    if data["data_kind"] not in ("synthetic", "simulated", "measured"):
        raise ValueError("Provenienza della campagna obbligatoria")
    if data["level_unit"] not in ("dB_relative", "dB_SPL"):
        raise ValueError("Unità di livello della campagna non supportata")
    basis = data["reference_basis"]
    if not isinstance(basis, str) or not basis.strip():
        raise ValueError("Dichiarare il riferimento comune della campagna")
    if not isinstance(data["required_directions"], list) or not isinstance(data["splices"], list):
        raise ValueError("Direzioni richieste e raccordi devono essere liste")
    required = [misure._direction(row) for row in data["required_directions"]]
    required_set = set(required)
    if not required or len(required) != len(required_set):
        raise ValueError("Direzioni richieste mancanti o duplicate")
    required_rows = [{"plane": plane, "angle_deg": angle} for plane, angle in required]
    shared = {
        "data_kind": data["data_kind"],
        "level_unit": data["level_unit"],
        "target": misure._target(data["target"]),
    }

    files = {"inputs/" + path.name: raw}
    seen = set()
    directions, rejected, curves = [], [], []
    for index, name in enumerate(data["splices"], 1):
        child = misure._inside(path.parent, name)
        child_raw = child.read_bytes()
        try:
            bundle = build_splice(child, child_raw, json.loads(child_raw.decode("utf-8-sig")))
        except (ValueError, OSError, FloatingPointError, TypeError) as exc:
            raise ValueError(f"{name}: {exc}") from exc
        info = json.loads(bundle["report.json"])
        if any(info[key] != value for key, value in shared.items()):
            raise ValueError(f"{name}: provenienza, unità o bersaglio difformi dalla campagna")
        direction = misure._direction(info["direction"])
        if direction not in required_set or direction in seen:
            raise ValueError(f"{name}: direzione inattesa o duplicata")
        seen.add(direction)

        curve_id = f"direction-{index:02d}"
        prefix = f"directions/{curve_id}"
        files.update({f"{prefix}/{entry}": blob for entry, blob in bundle.items()})
        analysis = info["analysis"] or {}
        directions.append({
            **info["direction"],
            "source": name,
            "status": info["status"],
            "maximum_deviation_db": analysis.get("maximum_deviation_db"),
            "worst_frequency_hz": analysis.get("worst_frequency_hz"),
            "report": f"{prefix}/report.json",
        })
        if "dataset.json" not in bundle:
            rejected.append(info["direction"])
            continue
        curve = json.loads(bundle["dataset.json"])["curves"][0]
        curves.append(dict(curve, id=curve_id, path=f"{prefix}/{curve['path']}"))

    missing = [row for direction, row in zip(required, required_rows) if direction not in seen]
    report = {
        "schema": "speaker-response-splice-campaign-report-1",
        **shared,
        "reference_basis": basis,
        "required_directions": required_rows,
        "missing_directions": missing,
        "rejected_directions": rejected,
        "directions": directions,
        "status": "incomplete",
        "hardware_qualified": False,
    }
    if not missing and not rejected:
        report["status"] = ("within_bounds" if all(row["status"] == "within_bounds" for row in directions)
                            else "outside_bounds")
        files["dataset.json"] = misure.json_bytes({
            "schema": "speaker-response-dataset-1",
            **shared,
            "reference_basis": basis,
            "required_directions": required_rows,
            "curves": curves,
            "derivation": CAMPAIGN_SCHEMA,
        })
    seal_bundle(files, report, "speaker-response-splice-campaign-bundle-1")
    return files


def build_bundle(manifest_path):
    path = Path(manifest_path).resolve(strict=True)
    raw = path.read_bytes()
    data = json.loads(raw.decode("utf-8-sig"))
    if isinstance(data, dict) and data.get("schema") == CAMPAIGN_SCHEMA:
        return build_campaign(path, raw, data)
    return build_splice(path, raw, data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        files = build_bundle(args.manifest)
        if args.check:
            actual = {p.relative_to(args.out).as_posix(): p for p in args.out.rglob("*") if p.is_file()}
            errors = sorted(
                [f"File inatteso: {name}" for name in actual.keys() - files.keys()]
                + [f"File assente o diverso: {name}" for name, blob in files.items()
                   if name not in actual or actual[name].is_symlink() or actual[name].read_bytes() != blob]
            )
        else:
            args.out.mkdir(parents=True, exist_ok=False)
            for name, blob in files.items():
                destination = args.out / name
                destination.parent.mkdir(exist_ok=True, parents=True)
                with destination.open("xb") as handle:
                    handle.write(blob)
            errors = []
        status = None if errors else json.loads(files["report.json"])["status"]
        print(json.dumps({"errors": errors, "data_status": status,
                          "dataset_available": not errors and "dataset.json" in files,
                          "hardware_qualified": False}))
        return int(bool(errors))
    except (OSError, ValueError, TypeError, KeyError, OverflowError, FloatingPointError) as exc:
        print(f"Errore: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
