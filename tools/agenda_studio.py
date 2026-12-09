#!/usr/bin/env python3
"""Vista locale e collegamento di menu per la manutenzione di Ubuntu Studio."""

import argparse
from datetime import datetime, timedelta, timezone
from html import escape
import json
import os
from pathlib import Path
import re
import subprocess
import sys

from manutenzione_studio import INTERVENTI, leggi_agenda, scrivi_testo


HERE = Path(__file__).resolve().parent
CSS = """
* { box-sizing: border-box }
body { margin: 0; color: var(--ink); background: var(--surface);
       font: 1rem/1.5 var(--body), "Segoe UI", sans-serif }
header { background: var(--navy); color: white; padding: 2rem 1rem }
header p { margin: 0; font-size: .95rem }
h1, h2 { font-family: var(--title), Rockwell, Georgia, serif }
h1 { margin: .25rem 0 0; font-size: clamp(1.7rem, 3.2vw, 2.45rem); line-height: 1.15 }
main, header div { width: min(100%, 62rem); margin: auto }
main { padding: 1.25rem 1rem 2rem }
section { margin-bottom: 1rem; padding: 1.25rem; background: white; border: 1px solid var(--line); border-radius: .55rem }
h2 { color: var(--navy); margin: 0 0 .65rem; font-size: 1.2rem }
.notice { border-left: .3rem solid var(--accent) }
.notice p, .notice ul { margin: .35rem 0 }
.notice ul { padding-left: 1.4rem }
.tasks { padding: 0; list-style: none; margin: 0 }
.tasks li { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: .75rem; align-items: center;
            border-top: 1px solid var(--line); padding: .8rem 0 }
.tasks li:last-child { padding-bottom: 0 }
.tasks strong { display: block }
.tasks small { color: var(--accent) }
.status { padding: .2rem .55rem; background: var(--surface); border-radius: .2rem;
          font-size: .85rem; text-align: center; color: var(--navy) }
.due { background: var(--navy); color: white }
dl { display: flex; flex-wrap: wrap; gap: 1rem 2rem; margin: 0 }
dt { color: var(--accent); font-size: .92rem }
dd { margin: 0; color: var(--navy); font-weight: bold; font-variant-numeric: tabular-nums }
code { overflow-wrap: anywhere }
@media (max-width: 35rem) { .tasks li { grid-template-columns: 1fr; gap: .25rem }
  .status { justify-self: start } section { padding: .9rem } }
"""


def render(report, style, now):
    colors = {key: style[source] for key, source in (
        ("navy", "colore_titoli"), ("ink", "colore_testo"))}
    colors.update(accent=style["colori_slide"]["accent1"].lstrip("#"),
                  line=style["colori_slide"]["accent2"].lstrip("#"),
                  surface=style["colori_slide"]["lt2"].lstrip("#"))
    fonts = (style["font_titoli"], style["font_testo"])
    if not all(re.fullmatch(r"[a-fA-F0-9]{6}", value) for value in colors.values()):
        raise ValueError("Colori del design personale non validi")
    if not all(re.fullmatch(r"[A-Za-z0-9 -]+", value) for value in fonts):
        raise ValueError("Famiglie tipografiche non valide")
    tokens = "".join(f"--{key}:#{value};" for key, value in colors.items())
    tokens += f'--title:"{fonts[0]}";--body:"{fonts[1]}";'
    alerts = list(report.get("avvisi", []))
    checked = datetime.fromisoformat(report["utc"]) if report.get("utc") else None
    if checked is None:
        alerts.append("Avvia il controllo di manutenzione per compilare l’agenda.")
    elif not timedelta() <= now - checked <= timedelta(days=1, minutes=5):
        alerts.append("L’ultimo controllo non è recente. Aggiorna lo stato di Studio.")
    notices = "".join(f"<li>{escape(text)}</li>" for text in alerts)
    if notices:
        notices = ("<section class='notice'><h2>Da verificare</h2><ul>" + notices
                   + "</ul><p><code>systemctl --user start diy-studio-maintenance.service</code></p></section>")

    def rank(row):
        item = row[1]
        return (not item["da_fare"], not bool(item.get("stato")), item.get("scadenza") or "9999")

    tasks = []
    for name, row in sorted(report.get("scadenze", {}).items(), key=rank):
        if name not in INTERVENTI:
            continue
        due = row["da_fare"]
        label = "Da fare" if due else ("Da verificare" if row.get("stato") else "In programma")
        date = escape(row.get("scadenza") or "da stabilire")
        detail = f"Scadenza {date}"
        if row.get("nota"):
            detail += f" · {escape(row['nota'])}"
        tasks.append(f"<li><div><strong>{escape(INTERVENTI[name])}</strong><small>{detail}</small></div>"
                     f"<span class='status{' due' if due else ''}'>{label}</span></li>")
    status = report.get("studio", {})
    summary = []
    for label, key in (("Radice libera", "free_root_bytes"), ("Home libera", "free_home_bytes")):
        if key in status:
            summary.append(f"<div><dt>{label}</dt><dd>{status[key] / 1024**3:.1f} GiB</dd></div>")
    if status.get("latest_full"):
        summary.append(f"<div><dt>Ultimo Full</dt><dd>{escape(status['latest_full'])}</dd></div>")
    if status.get("retention"):
        summary.append(f"<div><dt>Punti Veeam</dt><dd>{int(status['points'])} / {int(status['retention'])}</dd></div>")
    summary_html = f"<section><h2>Stato della macchina</h2><dl>{''.join(summary)}</dl></section>" if summary else ""
    tasks_html = f"<section><h2>Interventi e scadenze</h2><ul class='tasks'>{''.join(tasks)}</ul></section>" if tasks else ""
    updated = (checked.astimezone().strftime("%d.%m.%Y %H:%M") if checked else "Primo controllo da eseguire")
    return ("<!doctype html><html lang='it'><head><meta charset='utf-8'>"
            "<meta name='viewport' content='width=device-width, initial-scale=1'>"
            "<title>Agenda Studio</title>"
            f"<style>:root{{{tokens}}}{CSS}</style></head><body><header><div><p>Ubuntu Studio · {updated}</p>"
            "<h1>Agenda di manutenzione</h1></div></header>"
            f"<main>{notices}{tasks_html}{summary_html}</main></body></html>\n")


def desktop_arg(argument):
    value = str(argument)
    if any(ord(char) < 32 for char in value):
        raise ValueError("Percorso incompatibile con il menu del desktop")
    escaped = "".join("\\" + char if char in '\\"$\x60' else char for char in value)
    return '"' + escaped.replace("\\", "\\\\").replace("%", "%%") + '"'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    state = Path(os.environ.get("XDG_STATE_HOME") or Path.home() / ".local/state")
    parser.add_argument("--stato", type=Path, default=state / "diy-studio-maintenance")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--genera", action="store_true", help="Rigenera la pagina senza aprirla")
    mode.add_argument("--crea-collegamento", action="store_true", help="Aggiunge Agenda Studio al menu utente")
    args = parser.parse_args()
    if args.crea_collegamento:
        data = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local/share")
        entry = data / "applications/diy-studio-agenda.desktop"
        command = f"{desktop_arg(sys.executable)} -B {desktop_arg(Path(__file__).resolve())}"
        scrivi_testo(entry, "[Desktop Entry]\nType=Application\nName=Agenda Studio\n"
                     f"Exec={command}\nIcon=accessories-date\nTerminal=false\nCategories=System;Utility;\n")
        print(entry)
        return
    style_path = HERE / "agenda-stile.json"
    if not style_path.is_file():
        style_path = HERE.parent / "config/documenti/personale-tecnico.json"
    style = json.loads(style_path.read_text(encoding="utf-8"))
    output = args.stato / "agenda.html"
    now = datetime.now(timezone.utc)
    try:
        page = render(leggi_agenda(args.stato, now.astimezone().date()), style, now)
    except (OSError, ValueError, TypeError, KeyError):
        page = render({"avvisi": ["Il rapporto non si riesce a leggere."]}, style, now)
    scrivi_testo(output, page)
    if args.genera:
        print(output)
    else:
        subprocess.run(["xdg-open", str(output.resolve())], check=True)


if __name__ == "__main__":
    main()
