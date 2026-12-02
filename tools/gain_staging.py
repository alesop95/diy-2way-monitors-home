"""Calcoli di PA-021 per esempi dichiarati e riproducibili."""

import argparse
from dataclasses import dataclass
import json
import math
from pathlib import Path


SINE_CREST_DB = 20 * math.log10(math.sqrt(2))


def load_db(source_ohm, input_ohm):
    """Variazione di tensione dal circuito aperto al carico resistivo."""
    return -20 * math.log10(1 + source_ohm / input_ohm)


def peak_equivalent(rms_dbu, crest_db, loading_db):
    """Livello RMS della sinusoide che avrebbe lo stesso picco."""
    return rms_dbu + loading_db + crest_db - SINE_CREST_DB


def sum_levels(levels_db, divisor):
    """Somma ampiezze con 20 o potenze non correlate con 10."""
    return divisor * math.log10(math.fsum(10 ** (db / divisor) for db in levels_db))


@dataclass(frozen=True)
class Scenario:
    channel: str
    source_ohm: float
    input_ohm: float
    rms_dbu: float
    crest_db: float
    full_scale_sine_dbu: float
    nominal_max_dbu: float

    def calculate(self):
        loading = load_db(self.source_ohm, self.input_ohm)
        peak = peak_equivalent(self.rms_dbu, self.crest_db, loading)
        return {
            "carico_db": loading,
            "picco_equivalente_dbu": peak,
            "margine_nominale_db": self.nominal_max_dbu - peak,
            "picco_adc_ideale_dbfs": peak - self.full_scale_sine_dbu,
        }


# Impedenze di sorgente, livello, crest factor e taratura sono illustrativi.
# Anche il carico della linea è ipotetico. Dati UMC1820 QSG v8: carichi Mic/Inst e max.
SCENARIOS = (
    Scenario("1--2 Batteria L/R", 100, 10_000, 4, 12, 10, 11),
    Scenario("3 Chitarra", 10_000, 1_000_000, -25, 14, -2, 18),
    Scenario("4 Basso", 12_000, 1_000_000, -22, 12, -1, 18),
    Scenario("5 Voce", 150, 3_000, -44, 16, -18, 11),
)


def self_test():
    def check(value, expected):
        if not math.isclose(value, expected, abs_tol=1e-8):
            raise AssertionError(f"{value} != {expected}")

    check(load_db(1000, 1000), -6.020599913279624)
    check(peak_equivalent(4, SINE_CREST_DB, 0), 4)
    check(peak_equivalent(0, 0, 0), -3.010299956639812)
    check(sum_levels([0, 0], 10), 3.010299956639812)
    check(sum_levels([0, 0], 20), 6.020599913279624)
    overloaded = SCENARIOS[0].calculate()
    check(overloaded["margine_nominale_db"], -1.9032725677)
    check(overloaded["picco_adc_ideale_dbfs"], 2.9032725677)
    check(SCENARIOS[-1].calculate()["picco_adc_ideale_dbfs"], -13.434085937)
    check(sum_levels([-18] * 8, 20), 0.06179973984)


def latex_table(rows):
    return "\n".join(" & ".join(row) + r" \\" for row in rows) + "\n"


def latex_output(results, noise, bus):
    input_rows = []
    output_rows = []
    for scenario, values in zip(SCENARIOS, results, strict=True):
        source_ohm = f"{scenario.source_ohm:,}".replace(",", r"\,")
        input_ohm = f"{scenario.input_ohm:,}".replace(",", r"\,")
        input_rows.append([scenario.channel] + [
            f"${number}$" for number in (
                source_ohm, input_ohm, scenario.rms_dbu,
                scenario.crest_db, scenario.full_scale_sine_dbu, scenario.nominal_max_dbu,
            )
        ])
        output_rows.append([scenario.channel] + [
            f"${number:+.2f}$" for number in values.values()
        ])
    return (
        r"\newcommand{\IngressiEsempio}{" + "\n" + latex_table(input_rows) + "}\n"
        + r"\newcommand{\RisultatiEsempio}{" + "\n" + latex_table(output_rows) + "}\n"
        + rf"\newcommand{{\RumoreEsempio}}{{{noise:.2f}}}" + "\n"
        + rf"\newcommand{{\RapportoEsempio}}{{{-44 - noise:.2f}}}" + "\n"
        + rf"\newcommand{{\PiccoCinque}}{{{bus[5]:+.2f}}}" + "\n"
        + rf"\newcommand{{\PiccoOtto}}{{{bus[8]:+.2f}}}" + "\n"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--self-test", action="store_true")
    mode.add_argument("--latex", type=Path)
    args = parser.parse_args()
    if args.self_test:
        self_test()
        print("Carico, scala di picco, sovraccarico e somma verificati.")
        return
    results = [scenario.calculate() for scenario in SCENARIOS]
    noise = sum_levels([-112, -118, -120], 10)
    bus = {count: sum_levels([-18] * count, 20) for count in (5, 8)}
    if args.latex:
        args.latex.write_text(latex_output(results, noise, bus), encoding="utf-8")
    else:
        print(json.dumps({
            "casi": [{"ingressi": scenario.channel, **result}
                     for scenario, result in zip(SCENARIOS, results, strict=True)],
            "rumore_illustrativo_dbu": noise,
            "picco_bus_coerente_dbfs": bus,
        }, indent=2))


if __name__ == "__main__":
    main()
