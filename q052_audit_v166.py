"""Verify Q052 V165 and recover the fixed time knots for the next task.

Run with Python 3.12.16 and mpmath 1.3.0, with assertions enabled.
Arguments: canonical input directory, raw receipt directory containing
measured-manifest.json and measured/{L,R} files, and output JSON path.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
from itertools import islice
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json
import math
import subprocess
import sys


def load(path):
    return json.loads(path.read_bytes())


def digest(data):
    return sha256(data).hexdigest()


def verify(path, ref):
    data = path.read_bytes()
    assert len(data) == ref.get('size_bytes', ref.get('size')), path
    assert digest(data) == ref['sha256'], path


def ends(box):
    return tuple(map(F, box))


def contains(outer, inner):
    a, b = ends(outer)
    lo, hi = ends(inner)
    return a <= lo <= hi <= b


def hull(boxes):
    bounds = [ends(box) for box in boxes]
    return min(a for a, _ in bounds), max(b for _, b in bounds)


def overlap(a, b):
    lo, hi = ends(a)
    x, y = ends(b)
    return max(lo, x) <= min(hi, y)


def binary(h):
    return F.from_float(float.fromhex(h))


def read_time_inventory(raw, receipt):
    verify(raw / 'measured-manifest.json', receipt)
    refs = {item['path']: item for item in load(raw / 'measured-manifest.json')}
    selected, tables, verified_refs = {}, {}, []
    for arm in 'LR':
        path = f'measured/{arm}/public_table_hex.jsonl'
        upper = f'measured/{arm}/upper_cell69.json'
        background = f"measured/{arm}/background_table_hex.jsonl"
        for name in (path, upper, background):
            verify(raw / name, refs[name])
            verified_refs.append(refs[name])
        with (raw / path).open() as stream:
            assert json.loads(next(stream))['schema'] == 'Q052_PUBLIC_TABLE_V60'
            rows = [json.loads(line) for line in stream]
        assert len(rows) == 4861
        assert [row['i'] for row in rows] == list(range(len(rows)))
        nodes = [
            {key: row[key] for key in ('i', 'z', 'eta')}
            for row in rows if 789 <= binary(row['z']) <= 810
        ]
        for a, b in zip(nodes, nodes[1:]):
            assert binary(a['z']) < binary(b['z']) and binary(a['eta']) > binary(b['eta'])
        assert len(nodes) == 42
        anchor = load(raw / upper)
        assert anchor['arm'] == arm and '45109440243' in anchor['run_id']
        assert anchor['eta810_native'] == '0x1.57c96c3235bd9p+8'
        assert binary(anchor['eta810_native']) < binary(nodes[-1]['eta'])
        assert any(all(nodes[-1][k] == row[k] for k in nodes[-1]) for row in anchor['top_rows'])
        selected[arm] = nodes
        with (raw / background).open() as stream:
            header = json.loads(next(stream))
            assert header['run_id'] == anchor['run_id'] and header['index_bg_H'] == 1
            bracket = [json.loads(line) for line in islice(stream, 31686, 31723)]
        assert [row['i'] for row in bracket] == list(range(31686, 31723))
        assert binary(bracket[0]['z']) > 810 > binary(bracket[2]['z'])
        assert binary(bracket[-1]['z']) < 789 < binary(bracket[-3]['z'])
        tables[arm] = [
            dict(i=row['i'], z=row['z'], loga=row['loga'], H=row['background'][1],
                 H_d2=row['d2background_dloga2'][1]) for row in bracket
        ]
        assert all(binary(a['loga']) < binary(b['loga']) for a, b in zip(tables[arm], tables[arm][1:]))

    assert selected['L'] == selected['R'] and tables['L'] == tables['R']
    return {
        'domain_z': ['789', '810'],
        'anchor': {'z': '810', 'eta': '0x1.57c96c3235bd9p+8'},
        'verified_raw_files': verified_refs, 'common_nodes': selected['L'],
        'count_per_arm': len(selected['L']), 'units_eta': 'Mpc',
        'H_spline_rows': tables['L'], 'H_units': 'Mpc^-1',
    }


def audit(inputs, raw):
    handoff_name = 'Q052_RESULTATINDTAG_OPGAVE_V165.json'
    handoff = load(inputs / handoff_name)
    payload = dict(handoff)
    fingerprint = payload.pop('fingerprint_sha256')
    packed = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
    assert digest(packed) == fingerprint
    assert (handoff['current_q'], handoff['target_q']) == ('Q052', 'Q052')
    assert (handoff['source_state_version'], handoff['target_state_version']) == ('V165', 'V166')
    assert handoff['task_id'] == 'LOCAL-Q052-V166-INGEST-H789-BLOCK'
    for ref in [handoff['engine_ref'], *handoff['output_refs'], *handoff['verified_input_refs']]:
        verify(inputs / ref['path'], ref)
    old = load(inputs / 'Q052_EVIDENS_V164.json')
    predecessor = load(inputs / 'Q052_MATEMATIKOPGAVE_V164.json')
    assert predecessor['next_task']['task_id'] == handoff['origin_task_id']
    assert digest((inputs / 'Q052_MATEMATIKOPGAVE_V164.json').read_bytes()) == handoff['parent_task_file_sha256']
    for obj in (old, predecessor):
        assert obj['exact_question'] == handoff['exact_question']
    parent = handoff['parent_journal_ref']
    journal = (inputs / handoff['journal_ref']).read_bytes()
    prefix = (inputs / parent['path']).read_bytes()
    assert journal.startswith(prefix) and len(journal) > len(prefix)
    assert handoff['exact_question'].encode() in prefix and handoff['exact_question'].encode() in journal[len(prefix):]
    cert_path = inputs / handoff['result_ref']
    cert_bytes = cert_path.read_bytes()
    key = 'Q052-V166-INGEST-' + digest(cert_bytes)
    assert key.encode() not in journal
    event = handoff['point_event']
    assert event['parent_total_pts'] == old['question_activity_points']['total_pts'] == 18120
    assert event['previous_event_id'] == old['question_activity_points']['activity_event_id']
    assert sum(event['assessment_breakdown'].values()) == event['assessed_run_points'] == 54
    assert event['total_pts'] == event['parent_total_pts'] + 54 == 18174
    assert event['activity_event_id'].encode() in journal[len(prefix):]
    with ZipFile(inputs / handoff['publication_learning']['package']) as package:
        assert package.testzip() is None
        learning = package.read('LEARNING_DA.txt')
        assert digest(learning) == handoff['publication_learning']['learning_sha256']
        assert learning.strip() in journal[len(prefix):]
        public_manifest = json.loads(package.read('PUBLICATION_MANIFEST.json'))
        assert public_manifest['snapshot']['sha256'] == digest(cert_bytes)
        for ref in public_manifest['entries']:
            assert digest(package.read(ref['path'])) == ref['sha256']
    with TemporaryDirectory() as work, ZipFile(inputs / handoff['replay_ref']) as archive:
        manifest = json.loads(archive.read('manifest.json'))
        names = [entry['path'] for entry in manifest['entries']] + ['manifest.json']
        assert sorted(names) == sorted(archive.namelist()) and len(set(names)) == len(names)
        assert all(Path(name).name == name and name not in {'.', '..'} for name in names)
        assert not any((member.external_attr >> 16) & 0o170000 == 0o120000 for member in archive.infolist())
        archive.extractall(work)
        for ref in manifest['entries']:
            verify(Path(work) / ref['path'], ref)
        assert manifest['expected_certificate_sha256'] == digest(cert_bytes)
        subprocess.run([sys.executable, '-B', 'verify_delivery.py', '--coarse'], cwd=work, check=True)
        assert (Path(work) / cert_path.name).read_bytes() == cert_bytes

    cert = json.loads(cert_bytes)
    prior = load(inputs / 'Q052_BLOKCERTIFIKAT_V163.json')
    assert cert['V163_sha256'] == digest((inputs / 'Q052_BLOKCERTIFIKAT_V163.json').read_bytes())
    for name in ('source_commit', 'capture_sha256', 'relative_denominator', 'native_input_extension', 'signed_orientation'):
        assert cert[name] == prior[name]
    assert cert['relative_denominator'] == 'H_Bstar(z)'
    assert (cert['case'], cert['version'], cert['state']) == ('Q052', 'V165', 'PASS_CONDITIONAL_SCOPED')
    assert cert['domain_z'] == ['789', '790'] and prior['domain_z'] == ['790', '798']
    assert cert['witness_counts'] == {'L_RHS': 4, 'L_OUTPUT': 2, 'R_RHS': 4, 'R_OUTPUT': 2}
    assert cert['checked_knot_rows_both_branches'] == [31719, 31720]
    assert cert['new_native_runs'] == 0 and cert['whole_Q_open']
    bins = cert['bins']
    edges = [ends(item['z']) for item in bins]
    assert len(edges) == 1024 and edges[0][0] == 789 and edges[-1][1] == 790
    assert all(lo < hi for lo, hi in edges)
    assert all(a[1] == b[0] for a, b in zip(edges, edges[1:]))
    assert F(prior['bins'][0]['z'][0]) == 790
    for i, field in enumerate(('total', 'relative')):
        assert hull(row[field] for row in bins) == ends(cert[field]['exact'])
        point = cert['endpoints']['790'][i]
        assert contains(prior['bins'][0][field], point) and contains(bins[-1][field], point)
        assert overlap(point, prior['endpoints']['790'][i])
        assert contains(cert[field]['outward'], cert[field]['exact'])
    inherited = old['coverage_audit']['signed_relative_exact']
    assert inherited == prior['combined_relative_790_to_810']['exact']
    merged = hull([cert['relative']['exact'], inherited])
    assert merged == ends(cert['combined_relative_789_to_810']['exact'])
    assert contains(cert['combined_relative_789_to_810']['outward'], merged)
    assert cert['combined_relative_789_to_810'] == handoff['result']['combined_relative_789_to_810']
    assert math.ceil(max(map(abs, merged)) * 10**6) == 256
    times = read_time_inventory(raw, old['archive_provenance']['runner_manifest'])
    return {
        'ingestion_key': key, 'origin_fingerprint': fingerprint,
        'verified_origin_output_count': len(handoff['output_refs']),
        'replay_manifest_members': len(manifest['entries']),
        'replay_byte_identical': True, 'coarse_and_fine_verified': True,
        'coverage_bins': 1024, 'total_contiguous_bins': 1024 + old['coverage_audit']['total_contiguous_bins'],
        'seam_790_rechecked': True, 'certified_domain_z': ['789', '810'],
        'signed_relative_exact': list(map(str, merged)),
        'signed_relative_outward': cert['combined_relative_789_to_810']['outward'],
        'absolute_relative_upper_ppm_by_domain': {'789–810': 256, **old['coverage_audit']['absolute_relative_upper_ppm_by_domain']},
        'archived_H_witness_count': sum(cert['witness_counts'].values()),
        'time_inventory': times, 'new_native_integrations': 0,
    }


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('inputs', type=Path)
    parser.add_argument('raw', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    result = audit(args.inputs, args.raw)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print('PASS: origin, replay, seam, range and fixed time inputs')
