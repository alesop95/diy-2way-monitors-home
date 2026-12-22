"""Controprove della ricostruzione delle sorgenti in campo vicino."""
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest.mock import patch
import unittest

import numpy as np

from caratterizzazione import Curve

try:
    import campo_vicino as cv
except ModuleNotFoundError as error:
    if error.name != 'campo_vicino':
        raise
    cv = None


class SumTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(cv, 'Modulo campo_vicino non ancora implementato')
        self.f = np.array([20., 40., 80.])
        self.curves = {'woofer': Curve(self.f, [0., 0., 0.], [0., 0., 0.]),
                       'port': Curve(self.f, np.full(3, 20*np.log10(2)), [180., 180., 180.])}
        self.areas = {'woofer': np.pi*.1**2, 'port': np.pi*.05**2}

    def test_equal_opposite_volume_flows_cancel(self):
        result = cv.combine_nearfield(self.curves, self.areas, 'woofer')
        np.testing.assert_allclose(result['sum'], 0., atol=1e-14)
        self.assertFalse(np.any(result['phase_defined']))
        self.assertAlmostEqual(result['weights']['port'], .5)

    def test_in_phase_sources_sum_as_pressures(self):
        self.curves['port'] = Curve(self.f, np.full(3, 20*np.log10(2)), [0., 0., 0.])
        result = cv.combine_nearfield(self.curves, self.areas, 'woofer')
        np.testing.assert_allclose(result['sum'], 2.)
        self.assertTrue(np.all(result['phase_defined']))

    def test_partial_cancellation_keeps_a_per_bin_mask(self):
        self.curves['port'] = Curve(self.f, np.full(3, 20*np.log10(2)), [0., 180., 90.])
        result = cv.combine_nearfield(self.curves, self.areas, 'woofer')
        np.testing.assert_array_equal(result['phase_defined'], [True, False, True])
        np.testing.assert_allclose(result['sum'][[0, 2]], [2., 1.+1.j])

    def test_reference_changes_normalization_not_equivalent_flow(self):
        self.curves['port'] = Curve(self.f, [0., 0., 0.], [0., 0., 0.])
        first = cv.combine_nearfield(self.curves, self.areas, 'woofer')
        second = cv.combine_nearfield(self.curves, self.areas, 'port')
        np.testing.assert_allclose(first['sum']*np.sqrt(self.areas['woofer']),
                                   second['sum']*np.sqrt(self.areas['port']))

    def test_more_than_two_sources_and_order_are_supported(self):
        self.curves['port'] = Curve(self.f, [0., 0., 0.], [0., 0., 0.])
        self.curves['second_port'] = self.curves['port']
        self.areas['second_port'] = self.areas['port']
        result = cv.combine_nearfield(dict(reversed(list(self.curves.items()))), self.areas, 'woofer')
        np.testing.assert_allclose(result['sum'], 2.)

    def test_phase_and_matching_grids_are_required(self):
        for curve in (Curve(self.f, [0., 0., 0.]), Curve(self.f*1.01, [0., 0., 0.], [0., 0., 0.])):
            with self.subTest(curve=curve), self.assertRaises(ValueError):
                cv.combine_nearfield(dict(self.curves, port=curve), self.areas, 'woofer')

    def test_surfaces_and_reference_must_be_valid(self):
        for area in (0., -1., float('nan'), float('inf'), True):
            with self.subTest(area=area), self.assertRaises(ValueError):
                cv.combine_nearfield(self.curves, dict(self.areas, port=area), 'woofer')
        with self.assertRaises(ValueError):
            cv.combine_nearfield(self.curves, self.areas, 'missing')
        with self.assertRaises(ValueError):
            cv.combine_nearfield(self.curves, {'woofer': 1.}, 'woofer')

    def test_inputs_are_preserved(self):
        before = copy.deepcopy(self.curves)
        cv.combine_nearfield(self.curves, self.areas, 'woofer')
        for key in before:
            np.testing.assert_array_equal(self.curves[key].magnitude_db, before[key].magnitude_db)
            np.testing.assert_array_equal(self.curves[key].phase_deg, before[key].phase_deg)

    def test_extreme_numeric_response_is_rejected(self):
        bad = Curve(self.f, [10000., 10000., 10000.], [0., 0., 0.])
        with self.assertRaises(ValueError):
            cv.combine_nearfield(dict(self.curves, port=bad), self.areas, 'woofer')


class ManifestFixture(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(cv)
        self.assertTrue(hasattr(cv, 'analyse_manifest'), 'Lettore del manifesto non ancora implementato')
        self.tmp = tempfile.TemporaryDirectory(prefix='campo-vicino-')
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.path = self.root/'manifest.json'
        self.frequency = np.array([50., 100., 200.])
        self.data = {
            'schema': 'speaker-nearfield-sum-1', 'data_kind': 'synthetic', 'level_unit': 'dB_relative',
            'references': {'level': 'same_excitation_voltage', 'time': 'common_time_origin',
                           'geometry': 'compact_sources_common_reference'},
            'reference_source': 'woofer', 'c_m_s': 343., 'analysis_band_hz': [50., 200.],
            'max_gap_octaves': 1., 'minimum_coherence': .9,
            'sources': [self.row('woofer', .1, .005), self.row('port', .05, .003)],
        }
        self.write_curve('woofer', 0.)
        self.write_curve('port', 20*np.log10(2))
        self.save()

    def row(self, name, radius, distance):
        return {'id': name, 'path': name+'.frd', 'format': 'frd', 'surface_m2': np.pi*radius**2,
                'surface_basis': 'Pistone sintetico circolare', 'microphone_distance_m': distance,
                'position_basis': 'Posizione sintetica assiale', 'valid_range_hz': [20., 2000.]}

    def write_curve(self, name, db, phases=None):
        if phases is None:
            phases = np.zeros(len(self.frequency))
        np.savetxt(self.root/(name+'.frd'), np.column_stack([self.frequency, np.full(len(self.frequency), db), phases]),
                   fmt='%.17g')

    def save(self):
        self.path.write_text(json.dumps(self.data), encoding='utf-8')
        return self.path


class ManifestTests(ManifestFixture):
    def test_valid_sum_exports_phase_originals_and_provenance(self):
        report, files = cv.analyse_manifest(self.path)
        self.assertEqual(report['status'], 'ready_for_splice')
        self.assertEqual(report['input_data_kind'], 'synthetic')
        self.assertEqual(report['data_kind'], 'simulated')
        self.assertFalse(report['hardware_qualified'])
        self.assertEqual(report['output_band_hz'], [50., 200.])
        self.assertEqual(report['reference_source'], 'woofer')
        self.assertEqual(files['inputs/woofer.frd'], (self.root/'woofer.frd').read_bytes())
        self.assertEqual(report['input_sha256']['inputs/woofer.frd'], hashlib.sha256(files['inputs/woofer.frd']).hexdigest())
        values = np.loadtxt(files['near-equivalent.frd'].decode().splitlines())
        np.testing.assert_allclose(values[:, 1], 20*np.log10(2))
        np.testing.assert_allclose(values[:, 2], 0.)

    def test_partial_cancellation_has_no_splice_export(self):
        self.write_curve('port', 20*np.log10(2), [0., 180., 0.])
        report, files = cv.analyse_manifest(self.path)
        self.assertEqual(report['status'], 'undefined_phase')
        self.assertEqual(report['undefined_phase_bins'], 1)
        self.assertFalse(report['exports_for_splice'])
        self.assertNotIn('near-equivalent.frd', files)
        self.assertEqual(files['sum.csv'].decode().splitlines()[2].split(',')[-1], '')

    def test_duplicate_ids_and_duplicate_files_are_rejected(self):
        for field in ('id', 'path'):
            data = copy.deepcopy(self.data)
            data['sources'][1][field] = data['sources'][0][field]
            self.path.write_text(json.dumps(data), encoding='utf-8')
            with self.subTest(field=field), self.assertRaises(ValueError):
                cv.analyse_manifest(self.path)

    def test_duplicate_json_keys_are_rejected(self):
        text = self.path.read_text().replace('"schema":', '"schema": "ignored", "schema":', 1)
        self.path.write_text(text, encoding='utf-8')
        with self.assertRaises(ValueError):
            cv.analyse_manifest(self.path)

    def test_unknown_fields_and_references_are_rejected(self):
        for data in (dict(self.data, unknown=1), dict(self.data, references=dict(self.data['references'], time='aligned_peaks'))):
            self.path.write_text(json.dumps(data), encoding='utf-8')
            with self.assertRaises(ValueError):
                cv.analyse_manifest(self.path)

    def test_outside_input_is_rejected(self):
        self.data['sources'][1]['path'] = '../outside.frd'
        with self.assertRaises(ValueError):
            cv.analyse_manifest(self.save())

    def test_microphone_distance_and_basis_are_required(self):
        for field, value in (('microphone_distance_m', -.1), ('microphone_distance_m', .012),
                             ('surface_basis', ''), ('position_basis', ''), ('surface_m2', True)):
            data = copy.deepcopy(self.data)
            data['sources'][0][field] = value
            self.path.write_text(json.dumps(data), encoding='utf-8')
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                cv.analyse_manifest(self.path)

    def test_requested_band_must_be_valid_for_every_source(self):
        self.data['sources'][1]['valid_range_hz'] = [100., 2000.]
        with self.assertRaises(ValueError):
            cv.analyse_manifest(self.save())

    def test_low_ka_limit_is_enforced_independently_of_grid_and_declared_band(self):
        self.frequency = np.array([50., 100., 200., 600.])
        self.write_curve('woofer', 0.)
        self.write_curve('port', 0.)
        self.data['analysis_band_hz'] = [50., 600.]
        self.data['max_gap_octaves'] = 2.
        with self.assertRaises(ValueError):
            cv.analyse_manifest(self.save())

    def test_frequency_gaps_are_rejected(self):
        self.data['max_gap_octaves'] = .1
        with self.assertRaises(ValueError):
            cv.analyse_manifest(self.save())

    def test_available_coherence_is_checked_before_export(self):
        curve = self.root/'port.frd'
        np.savetxt(curve, np.column_stack([self.frequency, np.zeros(3), np.zeros(3), [.95, .2, .95]]), delimiter=',')
        self.data['sources'][1]['format'] = 'osm_csv'
        with self.assertRaises(ValueError):
            cv.analyse_manifest(self.save())

    def test_coherence_threshold_must_be_finite_and_in_range(self):
        for value in (float('nan'), -1., 1.1, True):
            self.data['minimum_coherence'] = value
            with self.subTest(value=value), self.assertRaises(ValueError):
                cv.analyse_manifest(self.save())

    def test_real_output_range_reports_selected_samples(self):
        self.data['analysis_band_hz'] = [60., 200.]
        report, files = cv.analyse_manifest(self.save())
        self.assertEqual(report['output_band_hz'], [100., 200.])
        self.assertEqual(len(np.loadtxt(files['near-equivalent.frd'].decode().splitlines())), 2)

    def test_output_is_new_and_check_rebuilds_every_file(self):
        output = self.root/'out'
        cv.write_bundle(self.path, output)
        self.assertEqual(cv.check_bundle(self.path, output), [])
        with self.assertRaises(FileExistsError):
            cv.write_bundle(self.path, output)
        (output/'near-equivalent.frd').write_text('alterato')
        (output/'extra').write_text('inatteso')
        self.assertGreaterEqual(len(cv.check_bundle(self.path, output)), 2)

    def test_check_rejects_output_reported_as_a_symbolic_link(self):
        output = self.root/'out'
        cv.write_bundle(self.path, output)
        # Metadata del filesystem simulati: la creazione di link Windows richiede privilegi facoltativi.
        with patch.object(Path, 'is_symlink', return_value=True):
            self.assertTrue(cv.check_bundle(self.path, output))

    def test_cli_separates_computation_integrity_and_exportability(self):
        self.write_curve('port', 20*np.log10(2), np.full(3, 180.))
        output = self.root/'out'
        command = [sys.executable, '-B', '-X', 'utf8', cv.__file__, '--manifest', str(self.path), '--out', str(output)]
        for tail in ([], ['--check']):
            run = subprocess.run(command+tail, capture_output=True)
            self.assertEqual(run.returncode, 0, run.stderr.decode())
            summary = json.loads(run.stdout)
            self.assertEqual(summary['data_status'], 'undefined_phase')
            self.assertFalse(summary['exports_for_splice'])

    def test_invalid_cli_input_leaves_no_output(self):
        self.data['sources'][0]['surface_m2'] = -1
        self.save()
        output = self.root/'out'
        run = subprocess.run([sys.executable, '-B', cv.__file__, '--manifest', str(self.path), '--out', str(output)],
                             capture_output=True)
        self.assertEqual(run.returncode, 2)
        self.assertFalse(output.exists())


class BundleReplayTests(ManifestFixture):
    def setUp(self):
        super().setUp()
        self.assertTrue(hasattr(cv, 'verify_bundle'), 'Verifica autonoma non ancora implementata')
        self.assertTrue(hasattr(cv, 'replay_bundle'), 'Ricalcolo autonomo non ancora implementato')
        self.output = self.root/'bundle'
        cv.write_bundle(self.path, self.output)

    def snapshot(self):
        return {p.relative_to(self.output).as_posix(): p.read_bytes()
                for p in self.output.rglob('*') if p.is_file()}

    def reseal(self, report=None):
        # Oracolo indipendente: aggiorna le impronte senza chiamare il sigillatore di produzione.
        if report is not None:
            blob = (json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)+'\n').encode('utf-8')
            (self.output/'report.json').write_bytes(blob)
        files = self.snapshot()
        manifest = {'schema': 'speaker-nearfield-sum-bundle-1', 'files': {
            name: hashlib.sha256(blob).hexdigest() for name, blob in files.items() if name != 'manifest.json'}}
        (self.output/'manifest.json').write_text(json.dumps(manifest), encoding='utf-8')

    def test_source_manifest_is_explicit_and_archived(self):
        report = cv.verify_bundle(self.output)
        self.assertEqual(report['source_manifest'], 'inputs/manifest.json')
        self.assertIn(report['source_manifest'], report['input_sha256'])

    def test_hash_manifest_formatting_does_not_change_the_derivation(self):
        report = json.loads((self.output/'report.json').read_bytes())
        before = (self.output/'report.json').read_bytes()
        self.reseal(report)
        self.assertEqual((self.output/'report.json').read_bytes(), before)
        self.assertEqual(cv.replay_bundle(self.output), report)

    def test_verify_never_recomputes_or_creates_temporary_files(self):
        with patch.object(cv, 'build_bundle', side_effect=AssertionError('Calcolo durante verifica')), \
                patch.object(cv.tempfile, 'TemporaryDirectory', side_effect=AssertionError('Temporaneo durante verifica')):
            self.assertEqual(cv.verify_bundle(self.output)['status'], 'ready_for_splice')

    def test_named_manifest_and_nested_inputs_replay_without_guessing(self):
        self.path = self.root/'acquisition.json'
        nested = self.root/'curves'
        nested.mkdir()
        for row in self.data['sources']:
            (self.root/row['path']).rename(nested/(row['id']+'.json'))
            row['path'] = 'curves/'+row['id']+'.json'
        output = self.root/'nested-bundle'
        cv.write_bundle(self.save(), output)
        self.assertEqual(cv.replay_bundle(output)['source_manifest'], 'inputs/acquisition.json')

    def test_verify_and_replay_work_without_originals_and_preserve_bundle(self):
        for name in ('manifest.json', 'woofer.frd', 'port.frd'):
            (self.root/name).unlink()  # Soltanto i tre originali fittizi creati dalla fixture.
        before = self.snapshot()
        self.assertEqual(cv.verify_bundle(self.output)['status'], 'ready_for_splice')
        self.assertEqual(cv.replay_bundle(self.output)['status'], 'ready_for_splice')
        self.assertEqual(self.snapshot(), before)

    def test_corrupt_missing_and_extra_members_are_rejected(self):
        original = (self.output/'sum.csv').read_bytes()
        for mode in ('corrupt', 'missing', 'extra'):
            with self.subTest(mode=mode):
                if mode == 'corrupt':
                    (self.output/'sum.csv').write_bytes(original+b'alterato')
                elif mode == 'missing':
                    (self.output/'sum.csv').unlink()
                else:
                    (self.output/'extra.txt').write_text('inatteso')
                with self.assertRaises(ValueError):
                    cv.verify_bundle(self.output)
                (self.output/'sum.csv').write_bytes(original)
                if mode == 'extra':
                    (self.output/'extra.txt').unlink()

    def test_link_metadata_is_rejected_before_reading_members(self):
        # Si simula il metadato, senza affermare di aver creato link Windows reali.
        original = Path.is_symlink
        for name in ('manifest.json', 'report.json', 'inputs'):
            with self.subTest(name=name), patch.object(Path, 'is_symlink',
                    lambda p: p == self.output/name or original(p)):
                with self.assertRaises(ValueError):
                    cv.verify_bundle(self.output)

    def test_unsafe_names_are_rejected_before_external_read_or_temporary_output(self):
        outside = self.root/'outside.txt'
        outside.write_bytes(b'fuori dal bundle')
        original = Path.read_bytes
        for name in ('../outside.txt', '/outside.txt', 'inputs/../outside.txt',
                     'inputs\\outside.txt', 'inputs/a:stream', 'inputs//x', 'inputs/./x'):
            with self.subTest(name=name):
                manifest = json.loads((self.output/'manifest.json').read_bytes())
                manifest['files'][name] = hashlib.sha256(b'fuori dal bundle').hexdigest()
                (self.output/'manifest.json').write_text(json.dumps(manifest), encoding='utf-8')
                def guarded_read(path):
                    if path.resolve() == outside.resolve():
                        raise AssertionError('Letto il file esterno')
                    return original(path)
                with patch.object(Path, 'read_bytes', guarded_read), patch.object(cv.tempfile, 'TemporaryDirectory',
                        side_effect=AssertionError('Temporaneo creato prima della validazione')):
                    with self.assertRaises(ValueError):
                        cv.replay_bundle(self.output)
                self.reseal()

    def test_duplicate_json_names_and_case_collisions_are_rejected(self):
        original = (self.output/'manifest.json').read_bytes()
        (self.output/'manifest.json').write_bytes(original[:-1]+b',"files":{}}')
        with self.assertRaises(ValueError):
            cv.verify_bundle(self.output)
        (self.output/'manifest.json').write_bytes(original)
        manifest = json.loads(original)
        manifest['files']['SUM.csv'] = manifest['files']['sum.csv']
        (self.output/'manifest.json').write_text(json.dumps(manifest), encoding='utf-8')
        with self.assertRaises(ValueError):
            cv.verify_bundle(self.output)
        (self.output/'manifest.json').write_bytes(original)
        report = (self.output/'report.json').read_bytes()
        (self.output/'report.json').write_bytes(report.rstrip()[:-1]+b',"status":"ready_for_splice"}')
        self.reseal()
        with self.assertRaises(ValueError):
            cv.verify_bundle(self.output)

    def test_report_and_manifest_metadata_must_be_consistent(self):
        baseline = json.loads((self.output/'report.json').read_bytes())
        for key, value in (('hardware_qualified', True), ('physical_validity_verified', True),
                           ('undefined_phase_bins', True), ('undefined_phase_bins', -1),
                           ('exports_for_splice', False), ('status', 'undefined_phase'),
                           ('input_sha256', {}), ('source_manifest', 'report.json'),
                           ('source_manifest', 'inputs/missing.json'), ('source_manifest', None)):
            with self.subTest(key=key, value=value):
                self.reseal(dict(baseline, **{key: value}))
                with self.assertRaises(ValueError):
                    cv.verify_bundle(self.output)
        self.reseal(baseline)
        manifest = json.loads((self.output/'manifest.json').read_bytes())
        manifest['schema'] = 'unknown'
        (self.output/'manifest.json').write_text(json.dumps(manifest), encoding='utf-8')
        with self.assertRaises(ValueError):
            cv.verify_bundle(self.output)

    def test_updated_input_hashes_do_not_prove_the_old_derivation(self):
        name = 'inputs/woofer.frd'
        blob = b'50 -6.020599913279624 0\n100 -6.020599913279624 0\n200 -6.020599913279624 0\n'
        (self.output/name).write_bytes(blob)
        report = json.loads((self.output/'report.json').read_bytes())
        report['input_sha256'][name] = hashlib.sha256(blob).hexdigest()
        self.reseal(report)
        before = self.snapshot()
        self.assertEqual(cv.verify_bundle(self.output)['status'], 'ready_for_splice')
        with self.assertRaises(ValueError):
            cv.replay_bundle(self.output)
        self.assertEqual(self.snapshot(), before)

    def test_legacy_bundle_verifies_but_cannot_guess_a_source_manifest(self):
        report = json.loads((self.output/'report.json').read_bytes())
        del report['source_manifest']
        self.reseal(report)
        self.assertNotIn('source_manifest', cv.verify_bundle(self.output))
        with patch.object(cv.tempfile, 'TemporaryDirectory', side_effect=AssertionError('Nessuna identità sorgente')):
            with self.assertRaises(ValueError):
                cv.replay_bundle(self.output)

    def test_cancellation_integrity_and_replay_do_not_claim_exportability(self):
        self.write_curve('port', 20*np.log10(2), [180., 180., 180.])
        output = self.root/'cancelled'
        cv.write_bundle(self.path, output)
        for action in (cv.verify_bundle, cv.replay_bundle):
            report = action(output)
            self.assertEqual(report['status'], 'undefined_phase')
            self.assertFalse(report['exports_for_splice'])

    def test_cli_standalone_modes_and_invalid_combinations(self):
        command = [sys.executable, '-B', '-X', 'utf8', cv.__file__]
        self.path.unlink()
        for mode in ('--verify', '--replay'):
            run = subprocess.run(command+[mode, str(self.output)], capture_output=True)
            self.assertEqual(run.returncode, 0, run.stderr.decode())
            summary = json.loads(run.stdout)
            self.assertTrue(summary['integrity_verified'])
            self.assertTrue(summary['replay_available'])
            self.assertEqual(summary['replayed'], mode == '--replay')
            self.assertFalse(summary['hardware_qualified'])
            for extra in (['--out', str(self.root/'new')], ['--check'], ['--manifest', str(self.path)]):
                with self.subTest(mode=mode, extra=extra):
                    run = subprocess.run(command+[mode, str(self.output)]+extra, capture_output=True)
                    self.assertEqual(run.returncode, 2)
        report = json.loads((self.output/'report.json').read_bytes())
        del report['source_manifest']
        self.reseal(report)
        run = subprocess.run(command+['--verify', str(self.output)], capture_output=True)
        self.assertEqual(run.returncode, 0, run.stderr.decode())
        self.assertFalse(json.loads(run.stdout)['replay_available'])


class ProjectDemoTests(unittest.TestCase):
    def test_versioned_demo_has_the_independently_expected_pressure(self):
        path = Path(__file__).resolve().parents[1]/'data/campo-vicino-demo/manifest.json'
        report, files = cv.analyse_manifest(path)
        self.assertEqual(report['input_data_kind'], 'synthetic')
        self.assertAlmostEqual(report['weights']['port'], .5)
        values = np.loadtxt(files['near-equivalent.frd'].decode().splitlines())
        np.testing.assert_allclose(10**(values[:, 1]/20), 2.)
        self.assertEqual(report['output_band_hz'], [50., 200.])


if __name__ == '__main__':
    unittest.main()
