#!/usr/bin/env python3
"""Crea o verifica la sessione Ardour a cinque ingressi del progetto."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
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
    route_ports = set()
    playlists = {playlist.get("id"): playlist for playlist in root.findall("./Playlists/Playlist")}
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


def ardour_run(root, folder, lua, marker):
    env = dict(os.environ, XDG_CONFIG_HOME=str(root / "config"),
               XDG_CACHE_HOME=str(root / "cache"), XDG_DATA_HOME=str(root / "data"),
               XDG_STATE_HOME=str(root / "state"), LV2_PATH=str(root / "no-lv2"),
               LADSPA_PATH=str(root / "no-ladspa"))
    env.pop("DISPLAY", None)
    env.pop("WAYLAND_DISPLAY", None)
    script = root / "session.lua"
    script.write_text(LUA_START + lua, encoding="utf-8")
    result = subprocess.run(
        ["ardour9-lua", str(script), str(folder), NAME], cwd=root, env=env,
        capture_output=True, text=True, errors="replace", timeout=45,
    )
    if result.returncode or marker not in result.stdout.splitlines():
        detail = "\n".join((result.stdout + result.stderr).splitlines()[-8:])
        raise ValueError(f"Ardour si è fermato prima di {marker} (codice {result.returncode})\n{detail}")


def build_state():
    import resource

    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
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


def verify_package(path):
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
    return expected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--build", type=Path, help="Nuovo ZIP da creare su Linux con ardour9-lua")
    mode.add_argument("--verify", type=Path, help="ZIP da verificare su questa postazione")
    args = parser.parse_args()
    try:
        if args.build:
            if os.name != "posix":
                raise ValueError("La generazione usa ardour9-lua su Linux")
            raw = build_state()
            args.build.parent.mkdir(parents=True, exist_ok=True)
            with zipfile.ZipFile(args.build, "x", zipfile.ZIP_DEFLATED) as archive:
                archive.writestr(SESSION, raw)
                archive.writestr(RECEIPT, json.dumps(receipt(raw), indent=2) + "\n")
        print(json.dumps(verify_package(args.build or args.verify), indent=2))
        return 0
    except (OSError, ValueError, ET.ParseError, subprocess.TimeoutExpired, zipfile.BadZipFile) as error:
        parser.exit(2, f"Sessione Ardour A24: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
