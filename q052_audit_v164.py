"""Reproduce the V164 numerical intake and the raw-data inventory for V165.

Run with Python 3.12 and mpmath 1.3.0, with assertions enabled.
Arguments: assembled V163 input dir, original archive dir (containing measured/),
prior case-journal path, audit-output path, and optional fresh replay directory.
An optional replay directory is used only after all of its source members and
the reproduced certificate have been compared with the V163 manifest.
"""
from bisect import bisect_right
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction as F
from hashlib import file_digest, sha256
from pathlib import Path
import json
import math
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile


def load(path):
    return json.loads(path.read_bytes())


def digest(path):
    with path.open('rb') as stream:
        return file_digest(stream, 'sha256').hexdigest()


def verify(path, ref):
    assert path.stat().st_size == ref.get('size_bytes', ref.get('size')), path
    assert digest(path) == ref['sha256'], path


def binary(value):
    return F.from_float(float.fromhex(value))


def contains(outer, inner):
    lo, hi = map(F, outer)
    return lo <= F(inner[0]) <= F(inner[1]) <= hi


def overlaps(left, right):
    return max(F(left[0]), F(right[0])) <= min(F(left[1]), F(right[1]))


def hull(boxes):
    bounds = [tuple(map(F, box)) for box in boxes]
    return min(a for a, _ in bounds), max(b for _, b in bounds)


def read_table(path):
    with path.open() as stream:
        header = json.loads(next(stream))
        assert header['index_bg_H'] == 1 and '45109440243' in header['run_id']
        rows = []
        for i, line in enumerate(stream):
            if i > 31723:
                break
            if i >= 31704:
                row = json.loads(line)
                assert i == row['i']
                rows.append(dict(i=i, z=row['z'], loga=row['loga'], H=row['background'][1],
                                 H_d2=row['d2background_dloga2'][1]))
    assert len(rows) == 20
    return rows


def read_trace(path):
    with path.open() as stream:
        for i, line in enumerate(stream, 1):
            row = json.loads(line)
            if 789 <= binary(row['z']) <= 798:
                assert '45109440243' in row['run_id']
                yield dict(line=i, tag=row['tag'], z=row['z'], H=row['pvecback_normal'][1])


def select_inventory(rows, traces, raw_hashes, lo, hi):
    u = [binary(row['loga']) for row in rows]
    assert all(a < b for a, b in zip(u, u[1:]))
    r = F(1, 2**44)
    pad = r / (1 + lo - r) + F(1, 2**51)

    def locate(z):
        with localcontext() as ctx:
            ctx.prec = 95
            value = -Decimal(z+1).ln()
            lower, upper = F(value.next_minus())-pad, F(value.next_plus())+pad
        idx = bisect_right(u, lower) - 1
        assert 0 < idx < len(u) - 2
        assert u[idx] < lower < upper < u[idx+1]
        return idx

    first, last = locate(hi), locate(lo)
    core = [row['i'] for row in rows[first:last+2]]
    halo = [rows[first-1]['i'], rows[last+2]['i']]
    selected = rows[first-1:last+3]
    assert [row['i'] for row in selected] == [halo[0], *core, halo[1]]
    witnesses = {}
    for arm, trace in traces.items():
        records = [row for row in trace if lo <= binary(row['z']) <= hi]
        counts = dict(Counter(row['tag'] for row in records))
        assert set(counts) == {'RHS', 'OUTPUT'}
        witnesses[arm] = {'counts': counts, 'witnesses': records,
                          'distinct_z': len({row['z'] for row in records})}
    return {'domain_z': [str(lo), str(hi)], 'raw_hashes': raw_hashes, 'rows': selected,
            'core_rows': core, 'halo_rows': halo,
            'cubic_pairs': [list(pair) for pair in zip(core, core[1:])],
            'shift_budget': str(pad), 'witnesses': witnesses}


def check_and_route(inputs, raw, case_journal, output, replay, do_replay):
    handoff = load(inputs / 'Q052_RESULTATINDTAG_OPGAVE_V163.json')
    fingerprint = handoff.pop('fingerprint_sha256')
    packed = json.dumps(handoff, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()
    assert sha256(packed).hexdigest() == fingerprint
    assert (handoff['current_q'], handoff['target_q']) == ('Q052', 'Q052')
    assert (handoff['source_state_version'], handoff['target_state_version']) == ('V163', 'V164')
    assert handoff['task_id'] == 'LOCAL-Q052-V164-INGEST-H790-BLOCK'
    for ref in handoff['output_refs']:
        verify(inputs / ref['path'], ref)
    verify(inputs / Path(handoff['engine_ref']['path']).name, handoff['engine_ref'])
    certificate = inputs / handoff['result_ref']
    cert = load(certificate)
    assert (cert['case'], cert['version'], cert['state']) == ('Q052', 'V163', 'PASS_CONDITIONAL_SCOPED')
    original = (inputs / handoff['journal_ref']).read_bytes()
    supplied = case_journal.read_bytes()
    parent = handoff['parent_journal_ref']
    assert sha256(original[:parent['size_bytes']]).hexdigest() == parent['sha256']
    assert supplied.startswith(original) and handoff['exact_question'].encode() in original
    key = 'Q052-V164-INGEST-' + digest(certificate)
    assert key.encode() not in supplied, 'V163 already registered in this journal'
    with ZipFile(inputs / handoff['publication_learning']['package']) as some:
        assert some.testzip() is None
        learning = some.read('LEARNING_DA.txt')
        assert sha256(learning).hexdigest() == handoff['publication_learning']['learning_sha256']
        assert learning.strip() in original
    with ZipFile(inputs / handoff['replay_ref']) as archive:
        manifest = json.loads(archive.read('manifest.json'))
        names = [entry['path'] for entry in manifest['entries']] + ['manifest.json']
        assert len(names) == len(set(names)) and sorted(names) == sorted(archive.namelist())
        assert all(Path(name).name == name and name not in {'.', '..'} for name in names)
        assert not any((member.external_attr >> 16) & 0o170000 == 0o120000 for member in archive.infolist())
        if do_replay:
            archive.extractall(replay)
        for ref in manifest['entries']:
            verify(replay / ref['path'], ref)
        assert digest(certificate) == manifest['expected_certificate_sha256']
    if do_replay:
        subprocess.run([sys.executable, '-B', 'q052_verify_v163.py'], cwd=replay, check=True)
    assert (replay / certificate.name).read_bytes() == certificate.read_bytes()
    previous = load(replay / 'Q052_BLOKCERTIFIKAT_V161.json')
    v162 = load(replay / 'Q052_EVIDENS_V162.json')['coverage_audit']
    assert cert['domain_z'] == ['790', '798'] and previous['domain_z'] == ['798', '799']
    assert cert['relative_denominator'] == previous['relative_denominator'] == 'H_Bstar(z)'
    for name in ('source_commit', 'capture_sha256', 'native_input_extension'):
        assert cert[name] == previous[name]
    fine = cert['bins']
    edges = [tuple(map(F, cell['z'])) for cell in fine]
    assert len(edges) == 4096 and edges[0][0] == 790 and edges[-1][1] == 798
    assert all(lo < hi for lo, hi in edges)
    assert all(left[1] == right[0] for left, right in zip(edges, edges[1:]))
    for idx, field in enumerate(('total', 'relative')):
        assert hull([b[field] for b in fine]) == tuple(map(F, cert[field]['exact']))
        point = cert['endpoints']['798'][idx]
        assert contains(fine[-1][field], point) and contains(previous['bins'][0][field], point)
        assert overlaps(point, previous['endpoints']['798'][idx])
    prev = v162['merged_relative_exact']
    assert prev == previous['combined_relative_798_to_810']['exact']
    merged = hull([cert['relative']['exact'], prev])
    assert merged == tuple(map(F, cert['combined_relative_790_to_810']['exact']))
    assert merged == tuple(map(F, handoff['result']['combined_relative_790_to_810']['exact']))
    assert contains(cert['combined_relative_790_to_810']['outward'], merged)
    ceilings = {'790–810': math.ceil(max(map(abs, merged))*10**6),
                '798–810': math.ceil(max(map(abs, map(F, prev)))*10**6),
                '799–810': v162['prior_bound_799_to_810_ppm']}
    assert ceilings == {'790–810': 239, '798–810': 83, '799–810': 65}
    assert cert['whole_Q_open'] and not handoff['completion_gate']['closed'] and cert['new_native_runs'] == 0

    v152 = load(replay / 'Q052_EVIDENS_V152.json')
    origin = next(s for s in v152['sources'] if s['kind'] == 'native_archive')
    refs = {x['path']: x for x in origin['files']}
    prior_inventory = v162['next_archive_inventory']
    hashes, tables, traces = {}, {}, {}
    for arm in ('L', 'R'):
        tbl = f'measured/{arm}/background_table_hex.jsonl'
        trc = f'measured/{arm}/fullstate_trace.jsonl'
        for name in (tbl, trc):
            verify(raw / name, refs[name])
            hashes[name] = refs[name]['sha256']
        tables[arm] = read_table(raw / tbl)
        traces[arm] = list(read_trace(raw / trc))
    assert hashes == prior_inventory['raw_hashes'] and tables['L'] == tables['R']
    assert select_inventory(tables['L'], traces, hashes, 790, 798) == prior_inventory
    destination = select_inventory(tables['L'], traces, hashes, 789, 790)
    assert destination['core_rows'] == [31718, 31719, 31720, 31721]
    assert destination['halo_rows'] == [31717, 31722]
    assert all(w['counts'] == {'RHS': 4, 'OUTPUT': 2} for w in destination['witnesses'].values())
    # Classify the newly observed archive records with the same coordinate
    # and binary64 spline graph used by the pinned V163 verifier.
    sys.path.insert(0, str(replay))
    from q052_verify_v157 import coordinate, exact_pair, native
    from mpmath import iv
    iv.dps = 95
    knots = [binary(row['loga']) for row in destination['rows']]
    for arm, witness in destination['witnesses'].items():
        for sample in witness['witnesses']:
            u = coordinate(binary(sample['z']))
            used = float(u.l)
            assert used == float(u.h), (arm, sample)
            pair = exact_pair(destination['rows'], knots, F(used))
            assert F(native(used, pair)) == binary(sample['H']), (arm, sample)
    output.write_text(json.dumps({
        'case': 'Q052', 'version': 'V164', 'ingestion_key': key, 'origin_fingerprint': fingerprint,
        'replay_byte_identical': True, 'manifest_members': len(manifest['entries']),
        'verified_origin_output_count': len(handoff['output_refs']),
        'coverage_bins': {**v162['coverage_bins'], 'V163': len(fine)},
        'total_contiguous_bins': sum(v162['coverage_bins'].values()) + len(fine),
        'seam_798_rechecked': True, 'prior_seams_from_V162': v162['seams_verified_z'],
        'certified_domain_z': ['790', '810'], 'signed_relative_exact': list(map(str, merged)),
        'signed_relative_outward': cert['combined_relative_790_to_810']['outward'],
        'absolute_relative_upper_ppm_by_domain': ceilings,
        'V163_raw_inventory_exact_match': True, 'V163_archived_witness_count': sum(cert['witness_counts'].values()),
        'V165_inventory_native_H_replayed': True, 'V165_inventory': destination,
        'new_native_integrations': 0, 'V165_interval_certificate_computed': False,
    }, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(ceilings, 'next core', destination['core_rows'], 'next witnesses', [w['counts'] for w in destination['witnesses'].values()])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    args = [Path(arg).resolve() for arg in sys.argv[1:]]
    if len(args) == 5:
        check_and_route(*args, do_replay=False)
    elif len(args) == 4:
        with TemporaryDirectory() as work:
            check_and_route(*args, Path(work), do_replay=True)
    else:
        raise SystemExit(__doc__)
