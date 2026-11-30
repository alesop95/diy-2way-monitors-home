"""Aggiorna il nativo A24 verificato con foro e piastra sul fianco esterno."""
import hashlib
import itertools
import json
import math
import os
from pathlib import Path
import sys

import FreeCAD as App
import Part

sys.path.insert(0, str(Path(__file__).resolve().parent))
from progetto_cabinet import ROOT, analyse_variant, load_project


def read_json(path):
    return json.loads(path.read_bytes())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_number(actual, expected, label):
    if not math.isclose(actual, expected, abs_tol=0.001, rel_tol=1e-9):
        raise ValueError(f'{label}: {actual} invece di {expected}')


def bore(x, y, z, radius, length):
    return Part.makeCylinder(radius, length, App.Vector(x, y, z), App.Vector(1, 0, 0))


def check_flanks(shapes, side, dims, q, z, diameter):
    w, _, h, t = dims
    selected_x = 0 if side == 'L' else w - t
    other_x = w - t - selected_x
    for x, must_be_open in ((selected_x, True), (other_x, False)):
        flank = [shape for shape in shapes if math.isclose(shape.BoundBox.XMin, x, abs_tol=0.001)
                 and math.isclose(shape.BoundBox.XLength, t, abs_tol=0.001)
                 and math.isclose(shape.BoundBox.ZLength, h, abs_tol=0.001)]
        if len(flank) != 1:
            raise ValueError('Fianco del modello non identificato')
        probe = bore(x, q, z, diameter / 2 - 0.1, t)
        check_number(flank[0].common(probe).Volume, 0 if must_be_open else probe.Volume,
                     'Foro sul fianco previsto')


def check_shapes(shapes, side, geometry, plate, q, z, metal_holes):
    w, d, h = geometry['external_dimensions_mm']
    t = geometry['thickness_mm']
    length, height, thickness = plate['width_height_thickness_mm']
    if len(shapes) != 8 or any(not s.isValid() or len(s.Solids) != 1 for s in shapes):
        raise ValueError('Previsti sette solidi in legno e una piastra separata')
    diameter = plate['mdf_access_diameter_mm']
    check_flanks(shapes, side, (w, d, h, t), q, z, diameter)
    plate_x = -thickness if side == 'L' else w
    metal = [s for s in shapes if math.isclose(s.BoundBox.XMin, plate_x, abs_tol=0.001)
             and math.isclose(s.BoundBox.XLength, thickness, abs_tol=0.001)]
    if len(metal) != 1:
        raise ValueError('Piastra sul fianco previsto non trovata')
    for dy, dz, dia in metal_holes:
        check_number(metal[0].common(bore(plate_x, q + dy, z + dz, dia / 2 - 0.1, thickness)).Volume,
                     0, 'Asse del foro nella piastra')
    expected_metal = thickness * (length * height - sum(math.pi * (dia / 2) ** 2 for _, _, dia in metal_holes))
    check_number(metal[0].Volume, expected_metal, 'Volume piastra forata')
    expected_wood = geometry['wood_volume_per_cabinet_l'] * 1e6 - math.pi * (diameter / 2) ** 2 * t
    check_number(sum(s.Volume for s in shapes), expected_wood + expected_metal, 'Volume assieme')
    for a, b in itertools.combinations(shapes, 2):
        check_number(a.common(b).Volume, 0, 'Sovrapposizione fra i solidi')
    return {'legno_mm3': round(expected_wood, 3), 'piastra_mm3': round(expected_metal, 3), 'solidi': 8}


def build_model(baseline, out, side, geometry, spec, hardware, style):
    plate = hardware['plate_design']
    bulkhead = hardware['bulkhead']
    q, z = spec['centro_dal_frontale_mm'], plate['centre_uv_mm'][1]
    w, d, h = geometry['external_dimensions_mm']
    t = geometry['thickness_mm']
    length, height, thickness = plate['width_height_thickness_mm']
    left = side == 'L'
    direction = -1 if left else 1
    if min(q - length / 2, d - q - length / 2, z - height / 2, h - z - height / 2) <= t:
        raise ValueError('Piastra sopra una giunzione del fianco')
    metal_holes = [(0, 0, plate['metal_connector_cutout_diameter_mm'])]
    metal_holes += [(direction * dy, dz, plate['metal_m3_clearance_diameter_mm'])
                    for dy, dz in bulkhead['coupling_side_hole_centres_relative_mm']]
    metal_holes += [(dy, dz, plate['metal_m4_clearance_diameter_mm'])
                    for dy, dz in plate['plate_to_wood_centres_relative_mm']]
    doc = App.openDocument(str(baseline))
    doc.Label = f'A24 {side} - piastra sul fianco esterno'
    sheet = doc.getObject('Quote')
    shape_names = ['Frontale_IncassoT', 'Posteriore', 'FiancoSinistro', 'FiancoDestro', 'Fondo', 'Cielo', 'Rinforzo']
    wood = [doc.getObject(name) for name in shape_names]
    wood_left = 2 if left else 3
    for row, (name, value) in enumerate((('PresaY', q), ('PresaZ', z),
                                         ('PresaDiametro', plate['mdf_access_diameter_mm']),
                                         ('PiastraLarghezza', length), ('PiastraAltezza', height),
                                         ('PiastraSpessore', thickness)), 21):
        sheet.set(f'A{row}', name)
        sheet.set(f'B{row}', f'{value:g} mm')
        sheet.setAlias(f'B{row}', 'Dim' + name)

    def cylinder(name, x_expr, dy, dz, radius, height_expr):
        obj = doc.addObject('Part::Cylinder', name)
        obj.Placement.Rotation = App.Rotation(App.Vector(0, 1, 0), 90)
        obj.setExpression('Placement.Base.x', x_expr)
        obj.setExpression('Placement.Base.y', f'Quote.DimPresaY + ({dy} mm)')
        obj.setExpression('Placement.Base.z', f'Quote.DimPresaZ + ({dz} mm)')
        obj.setExpression('Height', height_expr)
        obj.setExpression('Radius', radius)
        return obj

    def cut(name, base, opening):
        feature = doc.addObject('Part::Cut', name)
        feature.Base = base
        feature.Tool = opening
        return feature

    opening = cylinder('ForoMDFPresa', '-1 mm' if left else 'Quote.DimW - Quote.DimT - 1 mm',
                       0, 0, 'Quote.DimPresaDiametro / 2', 'Quote.DimT + 2 mm')
    wood[wood_left] = cut('FiancoConPresa', wood[wood_left], opening)
    metal = doc.addObject('Part::Box', 'PiastraPiena')
    plate_origin = '-Quote.DimPiastraSpessore' if left else 'Quote.DimW'
    for property_name, expression in (
        ('Length', 'Quote.DimPiastraSpessore'), ('Width', 'Quote.DimPiastraLarghezza'),
        ('Height', 'Quote.DimPiastraAltezza'), ('Placement.Base.x', plate_origin),
        ('Placement.Base.y', 'Quote.DimPresaY - Quote.DimPiastraLarghezza / 2'),
        ('Placement.Base.z', 'Quote.DimPresaZ - Quote.DimPiastraAltezza / 2'),
    ):
        metal.setExpression(property_name, expression)
    for number, (dy, dz, dia) in enumerate(metal_holes, 1):
        hole = cylinder(f'ForoPiastra{number}', f'{plate_origin} - 1 mm', dy, dz,
                        f'{dia / 2} mm', 'Quote.DimPiastraSpessore + 2 mm')
        metal = cut(f'PiastraForata{number}', metal, hole)
    metal.Label = 'Piastra speakON nominale con fori flangia e M4'
    doc.recompute()
    exported = wood + [metal]
    outcome = check_shapes([o.Shape for o in exported], side, geometry, plate, q, z, metal_holes)

    width, normal, vertical = plate['nominal_internal_service_envelope_from_outer_plate_mm']
    service_x = -thickness if left else w + thickness - normal
    service = Part.makeBox(normal, width, vertical, App.Vector(service_x, q - width / 2, z - vertical / 2))
    search_gap = math.inf
    for driver in geometry['openings']:
        envelope = Part.makeCylinder(driver['cut_diameter_mm'] / 2, driver['driver_depth_envelope_mm'],
                                     App.Vector(w / 2, 0, driver['z_mm']), App.Vector(0, 1, 0))
        check_number(service.common(envelope).Volume, 0, 'Ingombro presa contro il driver')
        search_gap = min(search_gap, q - width / 2 - driver['driver_depth_envelope_mm'])
    hf_x = spec['finestra_hf_dal_fianco_esterno_mm']
    hf_y = spec['finestra_hf_dal_frontale_mm']
    brace_z = geometry['brace']['position_mm'][2]
    corridor = Part.makeCylinder(hardware['internal_route']['through_brace_reserved_radius_mm'], t,
                                 App.Vector(hf_x if left else w - hf_x, hf_y, brace_z))
    check_number(corridor.common(wood[-1].Shape).Volume, 0, 'Corridoio HF e finestra del rinforzo')
    check_number(service.common(wood[-1].Shape).Volume, 0, 'Ingombro presa contro il rinforzo')

    try:
        check_flanks([o.Shape for o in wood], 'R' if left else 'L', (w, d, h, t), q, z,
                     plate['mdf_access_diameter_mm'])
    except ValueError as error:
        if not str(error).startswith('Foro sul fianco previsto:'):
            raise
    else:
        raise ValueError('Il controllo ha accettato la cassa sul lato sbagliato')

    # Spostare il centro di 5 mm deve spostare il foro nella geometria ricalcolata.
    sheet.set('B21', f'{q + 5:g} mm')
    doc.recompute()
    check_flanks([o.Shape for o in wood], side, (w, d, h, t), q + 5, z, plate['mdf_access_diameter_mm'])
    sheet.set('B21', f'{q:g} mm')
    doc.recompute()
    saved_names = [o.Name for o in exported]
    from FreeCADGui import activeDocument

    def rgb(value):
        return tuple(int(value[channel:channel + 2], 16) / 255 for channel in (0, 2, 4))

    for obj in doc.Objects:
        if obj.ViewObject:
            obj.ViewObject.Visibility = obj in exported
            if obj in exported:
                obj.ViewObject.ShapeColor = rgb(style['colore_titoli'] if obj is metal else 'F2F4F7')
                obj.ViewObject.LineColor = rgb(style['colore_testo'])
    view = activeDocument().activeView()
    view.setCameraType('Orthographic')
    (view.viewLeft if left else view.viewRight)()
    view.fitAll()
    native = out / f'A24-{side}-fianco.FCStd'
    step = out / f'A24-{side}-fianco.step'
    doc.saveAs(str(native))
    App.closeDocument(doc.Name)
    doc = App.openDocument(str(native))
    doc.recompute()
    restored = [doc.getObject(name) for name in saved_names]
    if {obj.Name for obj in doc.Objects if obj.ViewObject and obj.ViewObject.Visibility and hasattr(obj, 'Shape')} != set(saved_names):
        raise ValueError('Vista nativa con una visibilità diversa dagli otto solidi')
    check_shapes([o.Shape for o in restored], side, geometry, plate, q, z, metal_holes)
    Part.export(restored, str(step))
    imported = Part.read(str(step))
    check_shapes(imported.Solids, side, geometry, plate, q, z, metal_holes)
    App.closeDocument(doc.Name)
    return dict(outcome, lato=side, lato_invertito_respinto=True, spostamento_parametrico_mm=5,
                distanza_lungo_y_dai_driver_mm=round(search_gap, 3), corridoio_hf_libero=True,
                nativo_riaperto=True, vista_salvata=True, step_reimportato=True,
                sha256={path.name: sha(path) for path in (native, step)})


def main():
    baseline = Path(os.environ['DIY_A24_BASE'])
    out = Path(os.environ['DIY_A24_OUT'])
    out.mkdir(exist_ok=False)
    spec = read_json(ROOT / 'config/cabinet/fianchi-a24.json')
    hardware = read_json(ROOT / spec['riferimento_piastra'])
    style = read_json(ROOT / 'config/documenti/personale-tecnico.json')
    config, drivers = load_project()
    variant = next(variant for variant in config['variants'] if variant['id'] == spec['variante'])
    geometry = analyse_variant(variant, drivers)
    report = {'stato': 'in corso', 'freecad': App.Version()[:3], 'base_sha256': sha(baseline),
              'rilascio_costruttivo': False, 'hardware_qualificato': False}
    try:
        report['casse'] = [build_model(baseline, out, side, geometry, spec, hardware, style) for side in ('L', 'R')]
        report['stato'] = 'verificato'
    except Exception as error:
        report.update(stato='fallito', errore=str(error))
        raise
    finally:
        (out / 'riscontro-3d.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
