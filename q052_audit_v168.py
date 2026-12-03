"""Audit V167 and inventory opacity data for the spacing-transfer task.

Arguments: canonical input directory, raw directory with measured-manifest.json
and measured/{L,R}/{public_table_hex.jsonl,upper_cell69.json}, audit output.
Python 3.12.16 and mpmath 1.3.0 with assertions enabled.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json
import subprocess
import sys


def load(path):
    return json.loads(path.read_bytes())


def digest(data):
    return sha256(data).hexdigest()


def verify(path, ref):
    raw=path.read_bytes()
    assert len(raw)==ref.get('size_bytes',ref.get('size')),path
    assert digest(raw)==ref['sha256'],path


def binary(value):
    return F.from_float(float.fromhex(value))


def audit(inputs,raw):
    handoff=load(inputs/'Q052_RESULTATINDTAG_OPGAVE_V167.json')
    payload=dict(handoff)
    fingerprint=payload.pop('fingerprint_sha256')
    assert digest(json.dumps(payload,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==fingerprint
    assert handoff['current_q']==handoff['target_q']=='Q052'
    assert handoff['source_state_version']=='V167' and handoff['target_state_version']=='V168'
    assert handoff['task_id']=='LOCAL-Q052-V168-INGEST-ETA42'
    for ref in [handoff['engine_ref'],*handoff['output_refs'],*handoff['verified_input_refs']]:
        verify(inputs/ref['path'],ref)
    old=load(inputs/'Q052_EVIDENS_V166.json')
    prior_task=load(inputs/'Q052_MATEMATIKOPGAVE_V166.json')
    assert old['exact_question']==prior_task['exact_question']==handoff['exact_question']
    assert handoff['origin_task_id']==prior_task['next_task']['task_id']
    assert handoff['parent_task_file_sha256']==digest((inputs/'Q052_MATEMATIKOPGAVE_V166.json').read_bytes())
    journal=(inputs/handoff['journal_ref']).read_bytes()
    parent=(inputs/handoff['parent_journal_ref']['path']).read_bytes()
    assert journal.startswith(parent) and handoff['exact_question'].encode() in journal[len(parent):]
    cert_bytes=(inputs/handoff['result_ref']).read_bytes()
    cert=json.loads(cert_bytes)
    key='Q052-V168-INGEST-'+digest(cert_bytes)
    assert key.encode() not in journal
    event=handoff['point_event']
    assert event['parent_total_pts']==old['question_activity_points']['total_pts']==18216
    assert event['total_pts']==event['parent_total_pts']+event['assessed_run_points']==18286
    assert sum(event['assessment_breakdown'].values())==70
    assert event['previous_event_id']==old['question_activity_points']['activity_event_id']
    assert event['activity_event_id'].encode() in journal[len(parent):]
    with ZipFile(inputs/handoff['publication_learning']['package']) as package:
        assert package.testzip() is None
        learning=package.read('LEARNING_DA.txt')
        assert digest(learning)==handoff['publication_learning']['learning_sha256']
        assert learning.strip() in journal[len(parent):]
        manifest=json.loads(package.read('PUBLICATION_MANIFEST.json'))
        assert manifest['snapshot']['sha256']==digest(cert_bytes)
        for ref in manifest['files']:
            assert digest(package.read(ref['path']))==ref['sha256']
    with TemporaryDirectory() as work, ZipFile(inputs/handoff['replay_ref']) as archive:
        manifest=json.loads(archive.read('manifest.json'))
        names=[r['path'] for r in manifest['entries']]+['manifest.json']
        assert len(set(names))==len(names) and sorted(names)==sorted(archive.namelist())
        assert all(Path(n).name==n and n not in {'.','..'} for n in names)
        assert not any((member.external_attr>>16)&0o170000==0o120000 for member in archive.infolist())
        archive.extractall(work)
        for ref in manifest['entries']:
            verify(Path(work)/ref['path'],ref)
        assert manifest['expected_certificate_sha256']==digest(cert_bytes)
        subprocess.run([sys.executable,'-B','verify_delivery.py'],cwd=work,check=True)
        assert (Path(work)/handoff['result_ref']).read_bytes()==cert_bytes
    assert cert['case']=='Q052' and cert['version']=='V167' and cert['unit']=='Mpc'
    assert cert['new_native_runs']==0 and cert['whole_Q_open']
    assert cert['source_commit']==old['source_commit'] and cert['capture_sha256']==old['capture_sha256']
    assert cert['max_absolute_error']==handoff['result']['max_absolute_error']
    time_inventory=old['coverage_audit']['time_inventory']
    reference_nodes={r['i']:r for r in time_inventory['common_nodes']}
    assert len(cert['rows'])==len(reference_nodes)==42
    previous_z=F(810)
    for row in cert['rows']:
        assert F(row['z_upper'])==previous_z and F(row['z'])<previous_z
        assert F(row['z'])==binary(reference_nodes[row['i']]['z'])
        previous_z=F(row['z'])
    receipt=old['archive_provenance']['runner_manifest']
    verify(raw/'measured-manifest.json',receipt)
    refs={r['path']:r for r in load(raw/'measured-manifest.json')}
    selected={}
    verified=[]
    for arm in 'LR':
        public=f'measured/{arm}/public_table_hex.jsonl'
        upper=f'measured/{arm}/upper_cell69.json'
        for name in (public,upper):
            verify(raw/name,refs[name])
            verified.append(refs[name])
        with (raw/public).open() as stream:
            header=json.loads(next(stream))
            rows=[json.loads(line) for line in stream]
        assert header['dkappa_column']==1 and header['eta_curvature_column']==3
        assert len(rows)==4861
        upper_data=load(raw/upper)
        assert upper_data['opacity_column']==1 and upper_data['eta_curvature_column']==3
        assert upper_data['eta810_native']==time_inventory['anchor']['eta']
        assert '45109440243' in upper_data['run_id']
        assert upper_data['lower_i']==4860 and upper_data['upper_i']==4861
        top={r['i']:r for r in upper_data['top_rows']}
        chosen=[]
        for i in range(4819,4862):
            row=rows[i] if i<=4860 else top[i]
            assert row['i']==i
            if i>=4859 and i<=4860:
                assert row==top[i]
            if i<=4860:
                assert {k:row[k] for k in ('i','z','eta')}==reference_nodes[i]
            chosen.append(dict(i=i,z=row['z'],eta=row['eta'],opacity=row['values'][1],opacity_eta_second=row['values'][3]))
        assert all(binary(a['z'])<binary(b['z']) and binary(a['eta'])>binary(b['eta']) for a,b in zip(chosen,chosen[1:]))
        assert binary(chosen[-1]['eta'])<binary(time_inventory['anchor']['eta'])<binary(chosen[-2]['eta'])
        assert all(binary(row['opacity'])>0 for row in chosen)
        selected[arm]=chosen
    assert all(all(l[k]==r[k] for k in ('i','z','eta')) for l,r in zip(selected['L'],selected['R']))
    return dict(ingestion_key=key,origin_fingerprint=fingerprint,replay_byte_identical=True,
        manifest_members=len(manifest['entries']),verified_origin_outputs=len(handoff['output_refs']),
        signed_increment_boxes=42,signed_spacing_boxes=42,all_signed_boxes_include_zero=True,
        max_absolute_error=cert['max_absolute_error'],new_native_runs=0,
        opacity_inventory=dict(anchor=time_inventory['anchor'],arms=selected,verified_raw_files=verified,
            opacity_units='Mpc^-1',opacity_eta_second_units='Mpc^-3',interval_count=42,
            node_indices=[4819,4861],coordinate_units='Mpc',
            top_cell='Use exact archived opacity cubic on [eta(810),eta(row4860)], within the full row4861-to-row4860 cell.',
            warning='Column 3 is post-history eta curvature. The old d2_dz2 for that overwritten column has a different meaning.'))


if __name__=='__main__':
    assert __debug__,'Assertions required'
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('inputs',type=Path)
    parser.add_argument('raw',type=Path)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    result=audit(args.inputs,args.raw)
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print('PASS: V167 replay, 84 boxes, journal, ledger and opacity inventory')
