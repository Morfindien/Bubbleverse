"""Reproduce the Q052 V161 intake with Python 3.12 and mpmath 1.3.0.

Arguments: input directory, V161 archive directory, V155 certificate,
V152 raw directory (containing measured/), output JSON.
"""
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction as F
from hashlib import file_digest, sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json
from bisect import bisect_right
import subprocess
import sys


def load(path):
    return json.loads(path.read_bytes())


def digest(path):
    with path.open('rb') as stream:
        return file_digest(stream, 'sha256').hexdigest()


def verify(path, ref):
    assert path.stat().st_size == ref['size_bytes'], path
    assert digest(path) == ref['sha256'], path


def inside(inner, outer):
    lo, hi = map(F, inner)
    return F(outer[0]) <= lo <= hi <= F(outer[1])


def overlap(left, right):
    return max(F(left[0]), F(right[0])) <= min(F(left[1]), F(right[1]))


def hull(intervals):
    return [min(F(box[0]) for box in intervals), max(F(box[1]) for box in intervals)]


def validate_bins(cert, totals, count):
    bins = cert['bins']
    edges = [tuple(map(F, cell['z'])) for cell in bins]
    assert len(edges) == count
    assert (edges[0][0], edges[-1][1]) == tuple(map(F, cert['domain_z']))
    assert all(lo < hi for lo, hi in edges)
    assert all(left[1] == right[0] for left, right in zip(edges, edges[1:]))
    for key, bounds in totals.items():
        boxes = [cell[key] for cell in bins]
        assert all(inside(box, bounds) for box in boxes)
        assert hull(boxes) == list(map(F, bounds))


def binary(value):
    return F.from_float(float.fromhex(value))


def table_rows(path):
    with path.open() as stream:
        header = json.loads(next(stream))
        assert header['index_bg_H'] == 1
        assert '45109440243' in header['run_id']
        rows = []
        for index, line in enumerate(stream):
            if index > 31721:
                break
            if index >= 31705:
                item = json.loads(line)
                assert item['i'] == index
                rows.append({**{key: item[key] for key in ('i', 'z', 'loga')},
                             'H': item['background'][1], 'H_d2': item['d2background_dloga2'][1]})
    assert len(rows) == 17
    return rows


def trace_rows(path, lo, hi):
    records = []
    with path.open() as stream:
        for index, line in enumerate(stream, 1):
            row = json.loads(line)
            if lo <= binary(row['z']) <= hi:
                assert '45109440243' in row['run_id']
                records.append({'line': index, 'tag': row['tag'], 'z': row['z'],
                                'H': row['pvecback_normal'][1]})
    return records


def inventory(raw, v160):
    earlier = v160['coverage_audit']['next_archive_inventory']
    next_lo, next_hi = 790, 798
    records_by_arm = {}
    raw_hashes = {}
    for arm in ('L', 'R'):
        table = f'measured/{arm}/background_table_hex.jsonl'
        trace = f'measured/{arm}/fullstate_trace.jsonl'
        for name in (table, trace):
            raw_hashes[name] = digest(raw / name)
            assert raw_hashes[name] == earlier['raw_hashes'][name]
        rows = table_rows(raw / table)
        assert rows[:4] == earlier['rows'][2:]
        if arm == 'L':
            common = rows
        else:
            assert rows == common
        assert trace_rows(raw / trace, 798, 799) == earlier['witnesses'][arm]['witnesses']
        records = trace_rows(raw / trace, next_lo, next_hi)
        counts = dict(Counter(item['tag'] for item in records))
        assert set(counts) == {'RHS', 'OUTPUT'}
        records_by_arm[arm] = {'counts': counts, 'witnesses': records,
                               'distinct_z': len({item['z'] for item in records})}
    knots = [binary(row['loga']) for row in common]
    assert all(a < b for a, b in zip(knots, knots[1:]))
    roundoff = F(1, 2**44)
    padding = roundoff / (1 + next_lo - roundoff) + F(1, 2**51)
    cells = []
    with localcontext() as context:
        context.prec = 90
        for z in (next_hi, next_lo):
            u = -Decimal(z+1).ln()
            lower, upper = F(u.next_minus())-padding, F(u.next_plus())+padding
            assert -8 < lower <= upper < -4
            cell = bisect_right(knots, lower)-1
            assert 0 < cell < len(knots)-2
            assert knots[cell] < lower <= upper < knots[cell+1]
            cells.append(cell)
    first, last = cells
    core = [row['i'] for row in common[first:last+2]]
    halo = [common[first-1]['i'], common[last+2]['i']]
    selected = common[first-1:last+3]
    assert [row['i'] for row in selected] == [halo[0], *core, halo[1]]
    return {'domain_z': [str(next_lo), str(next_hi)], 'raw_hashes': raw_hashes,
            'rows': selected, 'core_rows': core, 'halo_rows': halo,
            'cubic_pairs': [list(pair) for pair in zip(core, core[1:])],
            'shift_budget': str(padding), 'witnesses': records_by_arm}


def check_join(left, right, z, compare_right_point=False):
    for index, key in enumerate(('total', 'relative')):
        point = left['endpoints'][z][index]
        assert inside(point, left['bins'][-1][key])
        assert inside(point, right['bins'][0][key])
        if compare_right_point:
            assert overlap(point, right['endpoints'][z][index])


def main(inputs, artifacts, older_path, raw, output):
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    handoff = load(inputs / 'Q052_RESULTATINDTAG_OPGAVE_V161.json')
    fingerprint = handoff.pop('fingerprint_sha256')
    body = json.dumps(handoff, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
    assert sha256(body).hexdigest() == fingerprint
    assert (handoff['current_q'], handoff['target_q']) == ('Q052', 'Q052')
    assert (handoff['source_state_version'], handoff['target_state_version']) == ('V161', 'V162')
    assert handoff['task_id'] == 'LOCAL-Q052-V162-INGEST-H798-BLOCK'
    for ref in handoff['output_refs']:
        base = inputs if ref['path'] in (handoff['result_ref'], handoff['report_ref'], handoff['journal_ref']) else artifacts
        verify(base / ref['path'], ref)
    cert_path = inputs / handoff['result_ref']
    cert = load(cert_path)
    assert cert['domain_z'] == handoff['result']['domain_z'] == ['798', '799']
    assert cert['total']['exact'] == handoff['result']['signed_uniform']
    assert cert['relative']['exact'] == handoff['result']['signed_relative']
    assert cert['total']['width_outward'] == handoff['result']['signed_width']
    assert cert['assumptions'] == handoff['result']['assumptions']
    assert cert['native_input_extension'] == handoff['result']['native_input_extension']
    assert cert['whole_Q_open'] and not handoff['completion_gate']['closed']
    assert cert['new_native_runs'] == 0
    assert (cert['case'], cert['version'], cert['state']) == ('Q052', 'V161', 'PASS_CONDITIONAL_SCOPED')
    assert handoff['exact_question'] in (inputs / handoff['journal_ref']).read_text()
    with TemporaryDirectory() as work, ZipFile(artifacts / handoff['replay_ref']) as archive:
        work = Path(work)
        manifest = json.loads(archive.read('manifest.json'))
        assert {item['path'] for item in manifest['entries']} | {'manifest.json'} == set(archive.namelist())
        assert len(archive.namelist()) == len(set(archive.namelist()))
        assert all(name == Path(name).name and name not in {'.', '..'} for name in archive.namelist())
        archive.extractall(work)
        for ref in manifest['entries']:
            verify(work / ref['path'], ref)
        assert digest(cert_path) == manifest['expected_certificate_sha256']
        subprocess.run([sys.executable, 'q052_verify_v161.py'], cwd=work, check=True)
        assert (work / cert_path.name).read_bytes() == cert_path.read_bytes()
        v159_path = work / 'Q052_BLOKCERTIFIKAT_V159.json'
        v157_path = work / 'Q052_BLOKCERTIFIKAT_V157.json'
        assert digest(v159_path) == cert['V159_sha256']
        v159 = load(v159_path)
        assert digest(v157_path) == v159['V157_sha256']
        v157 = load(v157_path)
        v160 = load(work / 'Q052_EVIDENS_V160.json')
        assert v160 == load(inputs / 'Q052_EVIDENS_V160.json')
        assert digest(work / 'Q052_MATEMATIKOPGAVE_V160.json') == handoff['parent_task_file_sha256']
    v155 = load(older_path)
    assert digest(older_path) == v157['V155_sha256']
    assert cert['source_commit'] == v159['source_commit'] == v157['source_commit'] == v155['source_commit']
    assert cert['capture_sha256'] == v159['capture_sha256'] == v160['capture_sha256']
    assert cert['native_input_extension'] == v159['native_input_extension'] == v157['native_input_extension'] == v155['native_real_input_extension']
    assert cert['relative_denominator'] == v159['relative_denominator'] == v157['relative_denominator'] == 'H_Bstar(z)'
    assert v160['exact_question'] == handoff['exact_question']
    for block, count in [(cert, 2048), (v159, 2048), (v157, 1024)]:
        validate_bins(block, {k: block[k]['exact'] for k in ('total','relative')}, count)
    validate_bins(v155, {'total': v155['uniform_total_Mpc_inverse'], 'relative': v155['uniform_relative']}, 256)
    pairs = [(cert, v159, '799'), (v159, v157, '800'), (v157, v155, v157['domain_z'][1])]
    for left, right, z in pairs:
        assert left['domain_z'][1] == right['domain_z'][0] == z
        check_join(left, right, z, right is not v155)
    assert v155['domain_z'][1] == '810'
    earlier = hull([v159['relative']['exact'], v157['relative']['exact'], v155['uniform_relative']])
    assert earlier == list(map(F, v160['coverage_audit']['merged_relative_exact']))
    combined = hull([cert['relative']['exact'], earlier])
    assert combined == list(map(F, cert['combined_relative_798_to_810']['exact']))
    assert combined == list(map(F, handoff['result']['combined_relative_798_to_810']['exact']))
    assert inside(combined, [F(-83, 10**6), F(83, 10**6)])
    assert inside(earlier, [F(-65, 10**6), F(65, 10**6)])
    outward = cert['combined_relative_798_to_810']['outward']
    assert inside(combined, outward)
    with ZipFile(artifacts / handoff['publication_learning']['package']) as publication:
        assert publication.testzip() is None
        learning = publication.read('LEARNING_DA.txt')
        assert sha256(learning).hexdigest() == handoff['publication_learning']['learning_sha256']
        assert learning.strip() in (inputs / handoff['journal_ref']).read_bytes()
    result = {'case': 'Q052', 'version': 'V162', 'origin_fingerprint': fingerprint,
              'ingestion_key': 'Q052-V162-INGEST-' + digest(cert_path),
              'V161_replay_byte_identical': True, 'bundle_manifest_members': len(manifest['entries']),
              'verified_output_count': len(handoff['output_refs']),
              'coverage_bins': {block['version']: len(block['bins']) for block in (cert, v159, v157, v155)},
              'seams_verified_z': [z for _,_,z in pairs], 'merged_domain_z': ['798', '810'],
              'merged_relative_exact': list(map(str, combined)), 'merged_relative_outward': outward,
              'merged_relative_abs_upper_ppm': 83, 'prior_bound_799_to_810_ppm': 65,
              'next_archive_inventory': inventory(raw, v160), 'new_native_runs': 0}
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False)+'\n')
    print(result['coverage_bins'], result['next_archive_inventory']['core_rows'],
          {k: x['counts'] for k, x in result['next_archive_inventory']['witnesses'].items()})


if __name__ == '__main__':
    main(*(Path(arg).resolve() for arg in sys.argv[1:]))
