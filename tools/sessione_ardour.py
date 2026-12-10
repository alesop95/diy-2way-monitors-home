#!/usr/bin/env python3
"""Crea o verifica la sessione Ardour a cinque ingressi del progetto."""

import argparse
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import wave
import xml.etree.ElementTree as ET
import zipfile


NAME = "Sessione-A24"
RATE = 48000
TRACKS = ("Batteria L", "Batteria R", "Chitarra DI", "Basso DI", "Voce")
PAN = (0.0, 1.0, 0.5, 0.5, 0.5)
SESSION = f"{NAME}/{NAME}.ardour"
RECEIPT = "verifica.json"
LIMIT = 1024 * 1024
LUA_START = '''AudioEngine:set_backend("None (Dummy)", "", "")
assert(AudioEngine:current_backend_name() == "Dummy")
'''
LUA_CHECK = '''
for _, name in ipairs({%s}) do
    local route = session:route_by_name(name)
    assert(not route:isnil(), name)
end
assert(session:save_state("", false, false, false, false, false) == 0)
close_session()
print("A24_RIAPERTA")
'''
LUA_BUILD = '''
local session = assert(create_session(arg[1], arg[2], 48000))
local tracks = {%s}
local pan = {%s}
for i, name in ipairs(tracks) do
    session:new_audio_track(1, 2, ARDOUR.RouteGroup(), 1, name,
        ARDOUR.PresentationInfo.max_order, ARDOUR.TrackMode.Normal, false, false)
    local route = session:route_by_name(name)
    assert(not route:isnil(), name)
    route:pan_azimuth_control():set_value(pan[i], PBD.GroupControlDisposition.NoGroup)
end
for channel = 0, 1 do
    session:master_out():output():audio(channel):disconnect_all()
end
assert(session:save_state("", false, false, false, false, false) == 0)
close_session()
print("A24_SALVATA")
'''


def expected_ports():
    master_inputs = [f"Master/audio_in {channel}" for channel in (1, 2)]
    track_outputs = {name: [f"{name}/audio_out {channel}" for channel in (1, 2)]
                     for name in TRACKS}
    ports = {"Master": {
        "Input": {port: {outputs[i] for outputs in track_outputs.values()}
                  for i, port in enumerate(master_inputs)},
        "Output": {f"Master/audio_out {channel}": set() for channel in (1, 2)},
    }}
    for name in TRACKS:
        ports[name] = {
            "Input": {f"{name}/audio_in 1": set()},
            "Output": {output: {master} for output, master in zip(track_outputs[name], master_inputs)},
        }
    return ports


def validate_state(raw, allow_dummy_monitor=False):
    root = ET.fromstring(raw)
    if root.tag != "Session" or root.get("name") != NAME or root.get("sample-rate") != str(RATE):
        raise ValueError(f"Attesa una sessione Ardour a {RATE} Hz")
    if root.findall("./Sources/Source") or root.findall(".//Region"):
        raise ValueError("La sessione di partenza deve avere playlist vuote")
    expected = expected_ports()
    if allow_dummy_monitor:
        engine = root.find("./EngineState/PortEngine")
        if engine is None or engine.get("backend") != "Dummy":
            raise ValueError("Il nuovo salvataggio deve usare il backend virtuale Dummy")
        for channel in (1, 2):
            expected["Master"]["Output"][f"Master/audio_out {channel}"].add(f"system:playback_{channel}")
    routes = root.findall("./Routes/Route")
    if sorted(route.get("name", "") for route in routes) != sorted(expected):
        raise ValueError("Attesi cinque ingressi distinti e il master")
    route_ids = {route.get("id") for route in routes}
    if not all(route_ids) or len(route_ids) != len(routes):
        raise ValueError("ID di traccia assenti o duplicati")
    route_ports = set()
    playlist_nodes = root.findall("./Playlists/Playlist")
    playlists = {playlist.get("id"): playlist for playlist in playlist_nodes}
    if not all(playlists) or len(playlists) != len(playlist_nodes):
        raise ValueError("ID di playlist assenti o duplicati")
    for route in routes:
        name = route.get("name")
        presentation = route.find("PresentationInfo")
        flags = presentation.get("flags", "").split(",") if presentation is not None else []
        if name == "Master":
            if "MasterOut" not in flags or route.get("audio-playlist") is not None:
                raise ValueError("Il master deve essere un bus stereo")
        else:
            playlist = playlists.get(route.get("audio-playlist"))
            if ("AudioTrack" not in flags or playlist is None
                    or playlist.get("type") != "audio" or playlist.get("orig-track-id") != route.get("id")):
                raise ValueError(f"{name} deve essere una traccia con playlist audio dedicata")
            if presentation.get("order") != str(TRACKS.index(name) + 1):
                raise ValueError(f"Ordine imprevisto per {name}")
        for direction, ports in expected[name].items():
            nodes = route.findall(f"./IO[@direction='{direction}']/Port")
            if sorted(node.get("name", "") for node in nodes) != sorted(ports):
                raise ValueError(f"Porte {direction} di {name} diverse da quelle attese")
            for node in nodes:
                route_ports.add(node)
                links = [child.get("other", "") for child in node if child.tag == "Connection"]
                if (node.get("type") != "audio" or node.get("direction") != direction
                        or set(links) != ports[node.get("name")] or len(links) != len(set(links))):
                    raise ValueError(f"Routing imprevisto per {node.get('name')}")
        if name != "Master":
            pan = route.findall(".//Controllable[@name='pan-azimuth']")
            if len(pan) != 1 or float(pan[0].get("value", "nan")) != PAN[TRACKS.index(name)]:
                raise ValueError(f"Panorama imprevisto per {name}")
    if allow_dummy_monitor:
        for channel in (1, 2):
            ports = root.findall(f"./Click/IO[@direction='Output']/Port[@name='Click/audio_out {channel}']")
            if len(ports) != 1:
                continue
            port = ports[0]
            links = port.findall("Connection")
            if (port.get("type") == "audio" and port.get("direction") == "Output"
                    and len(links) == 1 and links[0].get("other") == f"system:playback_{channel}"):
                route_ports.add(port)
    if root.findall(".//ExtConnection") or any(
        port.find("Connection") is not None and port not in route_ports
        for port in root.findall(".//Port")
    ):
        raise ValueError("La sessione contiene collegamenti fuori dal routing previsto")


def isolate_ports(path):
    root = ET.parse(path).getroot()
    for tag in ("EngineHints", "EngineState"):
        state = root.find(tag)
        if state is not None:
            root.remove(state)
    names = {name for routes in expected_ports().values() for ports in routes.values() for name in ports}
    for parent in root.iter():
        for link in list(parent):
            if link.tag == "ExtConnection" or (
                parent.tag == "Port" and link.tag == "Connection"
                and (parent.get("name") not in names or link.get("other") not in names)
            ):
                parent.remove(link)
    raw = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    validate_state(raw)
    path.write_bytes(raw)
    return raw


def isolated_environment(root):
    env = dict(os.environ, XDG_CONFIG_HOME=str(root / "config"),
               XDG_CACHE_HOME=str(root / "cache"), XDG_DATA_HOME=str(root / "data"),
               XDG_STATE_HOME=str(root / "state"), LV2_PATH=str(root / "no-lv2"),
               LADSPA_PATH=str(root / "no-ladspa"))
    env.pop("DISPLAY", None)
    env.pop("WAYLAND_DISPLAY", None)
    return env


def ardour_run(root, folder, lua, marker):
    script = root / "session.lua"
    script.write_text(LUA_START + lua, encoding="utf-8")
    result = subprocess.run(
        ["ardour9-lua", str(script), str(folder), NAME], cwd=root, env=isolated_environment(root),
        capture_output=True, text=True, errors="replace", timeout=45,
    )
    if result.returncode or marker not in result.stdout.splitlines():
        detail = "\n".join((result.stdout + result.stderr).splitlines()[-8:])
        raise ValueError(f"Ardour si è fermato prima di {marker} (codice {result.returncode})\n{detail}")


def build_state():
    lua_names = ", ".join(json.dumps(name) for name in TRACKS)
    lua_pan = ", ".join(str(value) for value in PAN)
    with tempfile.TemporaryDirectory(prefix="ardour-a24-") as directory:
        root = Path(directory)
        folder = root / NAME
        ardour_run(root, folder, LUA_BUILD % (lua_names, lua_pan), "A24_SALVATA")
        raw = isolate_ports(folder / f"{NAME}.ardour")
        with tempfile.TemporaryDirectory(prefix="ardour-a24-riapertura-") as clean:
            clean_root = Path(clean)
            clean_folder = clean_root / NAME
            clean_folder.mkdir()
            state = clean_folder / f"{NAME}.ardour"
            state.write_bytes(raw)
            lua = "local session = assert(load_session(arg[1], arg[2]))\n"
            ardour_run(clean_root, clean_folder, lua + LUA_CHECK % lua_names, "A24_RIAPERTA")
            validate_state(state.read_bytes(), allow_dummy_monitor=True)
    return raw


def receipt(raw):
    return {"sample_rate_hz": RATE, "mono_tracks": list(TRACKS), "pan": list(PAN),
            "master_channels": 2, "external_connections": 0,
            "sha256": hashlib.sha256(raw).hexdigest()}


def read_member(archive, name):
    with archive.open(name) as stream:
        data = stream.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError(f"File troppo grande nel pacchetto: {name}")
    return data


def read_package(path):
    with zipfile.ZipFile(path) as archive:
        if sorted(archive.namelist()) != sorted((SESSION, RECEIPT)):
            raise ValueError("Il pacchetto deve contenere una sessione e una ricevuta")
        raw = read_member(archive, SESSION)
        validate_state(raw)
        root = ET.fromstring(raw)
        if any(root.find(tag) is not None for tag in ("EngineHints", "EngineState")):
            raise ValueError("Il pacchetto contiene la configurazione del backend di generazione")
        expected = receipt(raw)
        if json.loads(read_member(archive, RECEIPT)) != expected:
            raise ValueError("Ricevuta e sessione non corrispondono")
    return raw, expected


def verify_package(path):
    return read_package(path)[1]


def read_references(path):
    filenames = [track.lower().replace(" ", "-") + ".wav" for track in TRACKS]
    with zipfile.ZipFile(path) as archive:
        if sorted(archive.namelist()) != sorted(filenames + ["protocollo.json"]):
            raise ValueError("Il banco richiede i cinque WAV di riferimento e il loro protocollo")
        protocol = json.loads(read_member(archive, "protocollo.json"))
        declared = protocol.get("sha256") if isinstance(protocol, dict) else None
        references = {}
        for name in filenames:
            data = read_member(archive, name)
            if not isinstance(declared, dict) or hashlib.sha256(data).hexdigest() != declared.get(name):
                raise ValueError(f"Impronta errata per {name}")
            with wave.open(io.BytesIO(data), "rb") as source:
                if (source.getframerate(), source.getnchannels(),
                        source.getsampwidth(), source.getnframes()) != (RATE, 1, 3, RATE):
                    raise ValueError(f"Atteso un secondo di PCM24 mono a {RATE} Hz in {name}")
                if len(source.readframes(RATE)) != RATE * 3:
                    raise ValueError(f"WAV troncato: {name}")
            references[name] = data
    return references


def render_state(raw, references, folder):
    document = ET.fromstring(raw)
    audio = folder / "interchange" / NAME / "audiofiles"
    audio.mkdir(parents=True)
    playlists = {playlist.get("id"): playlist for playlist in document.findall("./Playlists/Playlist")}
    active_playlists = {route.get("name"): route.get("audio-playlist")
                        for route in document.findall("./Routes/Route")}
    sources = document.find("Sources")
    regions = document.find("Regions")
    locations = document.find("Locations")
    tempo_map = document.find("TempoMap")
    if any(node is None for node in (sources, regions, locations, tempo_map)):
        raise ValueError("La sessione non contiene le sezioni Ardour necessarie al banco")
    base_id = int(document.get("id-counter", "0")) + 1
    duration = int(tempo_map.get("superclocks-per-second", "0"))
    if base_id <= 1 or duration <= 0 or len(locations):
        raise ValueError("La sessione del banco deve avere un contatore valido e nessun intervallo")
    end = f"a{duration}"
    ET.SubElement(locations, "Location", id=str(base_id), name="session",
                  start="a0", end=end, flags="IsSessionRange", locked="0")
    for index, name in enumerate(TRACKS):
        filename = name.lower().replace(" ", "-") + ".wav"
        (audio / filename).write_bytes(references[filename])
        source_id = base_id + 1 + 3 * index
        ET.SubElement(sources, "Source", name=filename, id=str(source_id), type="audio", flags="", channel="0")
        attrs = {"name": Path(filename).stem, "source-0": str(source_id), "master-source-0": str(source_id),
                 "channels": "1", "type": "audio", "start": "a0", "length": f"{end}@a0",
                 "position": "a0", "scale-amplitude": "1"}
        ET.SubElement(regions, "Region", attrs, id=str(source_id + 1), **{"whole-file": "1"})
        ET.SubElement(playlists[active_playlists[name]], "Region", attrs, id=str(source_id + 2),
                      **{"whole-file": "0"})
    document.set("id-counter", str(base_id + 1 + 3 * len(TRACKS)))
    ET.ElementTree(document).write(folder / f"{NAME}.ardour", encoding="utf-8", xml_declaration=True)


def export_master(raw, references):
    with tempfile.TemporaryDirectory(prefix="ardour-master-a24-") as directory:
        root = Path(directory)
        folder = root / NAME
        render_state(raw, references, folder)
        output = root / "master.wav"
        result = subprocess.run(
            ["ardour9-export", "-b", "24", "-o", str(output), str(folder), NAME],
            cwd=root, env=isolated_environment(root), capture_output=True, text=True, errors="replace", timeout=45,
        )
        if result.returncode or not output.is_file():
            lines = (result.stdout + result.stderr).splitlines()
            detail = "\n".join(lines[-8:])
            raise ValueError(f"Esportazione Ardour fallita (codice {result.returncode})\n{detail}")
        with output.open("rb") as stream:
            audio = stream.read(LIMIT + 1)
        if len(audio) > LIMIT:
            raise ValueError("Master WAV oltre il limite di un secondo più intestazione")
        return audio


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--build", type=Path, help="Nuovo ZIP da creare su Linux con ardour9-lua")
    mode.add_argument("--verify", type=Path, help="ZIP da verificare su questa postazione")
    mode.add_argument("--render", type=Path, help="ZIP della sessione da esportare con ardour9-export su Linux")
    parser.add_argument("--references", type=Path, help="ZIP dei cinque WAV richiesto da --render")
    parser.add_argument("--out", type=Path, help="Nuovo WAV stereo richiesto da --render")
    parser.add_argument("--require-pass", action="store_true", help="Scrive il WAV solo se passa il collaudo")
    args = parser.parse_args()
    if args.render and (args.references is None or args.out is None):
        parser.error("--render richiede --references e --out")
    if not args.render and (args.references is not None or args.out is not None or args.require_pass):
        parser.error("--references, --out e --require-pass si usano con --render")
    try:
        if args.build or args.render:
            if os.name != "posix":
                raise ValueError("Generazione ed esportazione usano le utility Ardour su Linux")
            import resource

            resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
        if args.build:
            raw = build_state()
            args.build.parent.mkdir(parents=True, exist_ok=True)
            with zipfile.ZipFile(args.build, "x", zipfile.ZIP_DEFLATED) as archive:
                archive.writestr(SESSION, raw)
                archive.writestr(RECEIPT, json.dumps(receipt(raw), indent=2) + "\n")
        if args.render:
            from collaudo_ingressi_daw import check_stereo_master

            raw, session = read_package(args.render)
            references = read_references(args.references)
            audio = export_master(raw, references)
            master = check_stereo_master(audio)
            result = {
                "sha256": master["sha256"], "session_sha256": session["sha256"],
                "references_sha256": {name: hashlib.sha256(wav).hexdigest() for name, wav in references.items()},
                "master": master,
            }
            if args.require_pass and not master["passed"]:
                print(json.dumps(result, indent=2, allow_nan=False))
                return 1
            args.out.parent.mkdir(parents=True, exist_ok=True)
            with args.out.open("xb") as target:
                target.write(audio)
        else:
            result = verify_package(args.build or args.verify)
        print(json.dumps(result, indent=2, allow_nan=False))
        return 0
    except (OSError, EOFError, ValueError, ET.ParseError, subprocess.TimeoutExpired, wave.Error, zipfile.BadZipFile) as error:
        parser.exit(2, f"Sessione Ardour A24: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
