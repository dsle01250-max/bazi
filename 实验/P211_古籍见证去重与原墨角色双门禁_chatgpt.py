#!/usr/bin/env python3
"""P211 source / hand-copy admission audit for historical Ziwei chart research.

This script NEVER automatically authenticates an edition, dates an imprint,
reads glyphs, or proves historical use of an astrology calculation.
It rejects premature admissions and identifies which evidence is still missing.
Standard library only; full historical access requires actual scan files.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(65536), b''):
            h.update(chunk)
    return h.hexdigest()


def witness_key(row: dict) -> str:
    """A SITE and a FILE are NOT an independent physical book witness."""
    key = row.get('physical_witness_id')
    if not key or key == 'UNKNOWN':
        raise ValueError('PHYSICAL_WITNESS_ID_NOT_ATTESTED')
    return key


def count_physical_witnesses(rows: list[dict]) -> dict:
    groups = defaultdict(list)
    unresolved = []
    for row in rows:
        try:
            groups[witness_key(row)].append(row['source_id'])
        except (ValueError, KeyError):
            unresolved.append(row.get('source_id', '<unnamed>'))
    return {'known_unique_physical_witnesses':len(groups),
            'sites_grouped_by_physical_witness':dict(sorted(groups.items())),
            'physical_identity_not_proven':unresolved}


def image_and_reading_gate(row: dict, allow_synthetic=False) -> dict:
    """Mechanical preflight ONLY. PASS never equals manuscript S1 or historical E4."""
    errors = []
    if row.get('synthetic_test', False) and not allow_synthetic:
        errors.append('SYNTHETIC_NOT_REAL_EVIDENCE')
    if not row.get('physical_witness_id') or row['physical_witness_id']=='UNKNOWN':
        errors.append('PHYSICAL_WITNESS_UNRESOLVED')
    for field in ('source_url', 'canvas_id', 'locus', 'image_file', 'image_sha256'):
        if not row.get(field):
            errors.append('MISSING_'+field.upper())
    path = Path(row['image_file']) if row.get('image_file') else None
    if path is not None:
        if not path.is_file():
            errors.append('ACTUAL_IMAGE_FILE_NOT_PRESENT')
        elif row.get('image_sha256') and sha256_file(path)!=row['image_sha256']:
            errors.append('IMAGE_HASH_MISMATCH')
    reads = row.get('blind_reads', [])
    if not isinstance(reads, list) or len(reads)!=2:
        errors.append('TWO_INDEPENDENT_READS_MISSING')
    else:
        ids=[r.get('reader_id') for r in reads]
        if any(not i for i in ids) or len(set(ids))!=2:
            errors.append('READERS_NOT_INDEPENDENT')
        if any(r.get('unprompted') is not True for r in reads):
            errors.append('READERS_PRIMED_WITH_CANDIDATE')
        if any(not r.get('verbatim') for r in reads):
            errors.append('EMPTY_VERBATIM_READ')
        elif reads[0]['verbatim']!=reads[1]['verbatim']:
            errors.append('RAW_GLYPH_READS_DISAGREE')
    return {'status':'BLOCKED' if errors else 'MECHANICAL_PREFLIGHT_ONLY_NEEDS_HUMAN_ADJUDICATION',
            'errors':errors, 'historical_ink_grade':'NOT_GRANTED_AUTOMATICALLY'}


def observed_chart_gate(row: dict) -> dict:
    """Role-assignment experiment needs visible role tag; star positions alone do not suffice."""
    if row.get('role_label_status') != 'YES':
        return {'eligible_for_role_rule_test':False,
                'reason':'ROLE_LABEL_'+str(row.get('role_label_status','UNREAD'))}
    if not all((row.get('year_ganzhi_attested'),
                row.get('role_star_verbatim'),row.get('role_label_verbatim'),
                row.get('absolute_palace_verbatim'))):
        return {'eligible_for_role_rule_test':False,
                'reason':'ROLE_OR_YEAR_OR_PALACE_GLYPHS_NOT_ALL_READ'}
    if row.get('original_image_gate')!='HUMAN_ADJUDICATED_PRIMARY':
        return {'eligible_for_role_rule_test':False,'reason':'ORIGINAL_IMAGE_DOUBLE_READ_NOT_APPROVED'}
    preflight = image_and_reading_gate(row, allow_synthetic=False)
    if preflight['status']=='BLOCKED':
        return {'eligible_for_role_rule_test':False,
                'reason':'ORIGINAL_PAGE_BYTES_AND_INDEPENDENT_READS_MISSING',
                'preflight_errors':preflight['errors']}
    return {'eligible_for_role_rule_test':True,
            'reason':'MECHANICAL_PRECHECK_ONLY; HUMAN_AND_HISTORICAL_VERIFICATION_STILL_REQUIRED'}


def self_test() -> dict:
    duplicates=count_physical_witnesses([
       {'source_id':'SHUGE_15','physical_witness_id':'JP_NAIKAKU_KO060_0001'},
       {'source_id':'SHUGE_17','physical_witness_id':'JP_NAIKAKU_KO060_0001'},
       {'source_id':'SNDMP','physical_witness_id':'JP_NAIKAKU_KO060_0001'},
       {'source_id':'KOREA','physical_witness_id':'KOR_NL_CNTS_00047996572'},
       {'source_id':'IA_UNVERIFIED','physical_witness_id':'UNKNOWN'}])
    assert duplicates['known_unique_physical_witnesses']==2
    assert len(duplicates['sites_grouped_by_physical_witness']['JP_NAIKAKU_KO060_0001'])==3
    assert duplicates['physical_identity_not_proven']==['IA_UNVERIFIED']
    with TemporaryDirectory() as t:
        file=Path(t)/'FAKE_NOT_ARCHIVE_SCAN.test'
        file.write_bytes(b'SYNTHETIC_PRETEND_IMAGE_NOT_A_HISTORICAL_RECORD')
        good={'synthetic_test':True,
              'physical_witness_id':'TEST_FAKE_OBJECT',
              'source_url':'https://example.test/never-real',
              'canvas_id':'TEST_CANVAS',
              'locus':'TEST_FAKE_LINE_1',
              'image_file':str(file),
              'image_sha256':sha256_file(file),
              'blind_reads':[{'reader_id':'reader_A','unprompted':True,'verbatim':'虚拟字样'},
                             {'reader_id':'reader_B','unprompted':True,'verbatim':'虚拟字样'}]}
        assert image_and_reading_gate(good)['status']=='BLOCKED'
        assert image_and_reading_gate(good,allow_synthetic=True)['status'].startswith('MECHANICAL')
        same=json.loads(json.dumps(good));same['blind_reads'][1]['reader_id']='reader_A'
        assert 'READERS_NOT_INDEPENDENT' in image_and_reading_gate(same,True)['errors']
        altered=json.loads(json.dumps(good));altered['blind_reads'][1]['verbatim']='另一候读'
        assert 'RAW_GLYPH_READS_DISAGREE' in image_and_reading_gate(altered,True)['errors']
        damaged=json.loads(json.dumps(good));damaged['image_sha256']='0'*64
        assert 'IMAGE_HASH_MISMATCH' in image_and_reading_gate(damaged,True)['errors']
        primed=json.loads(json.dumps(good));primed['blind_reads'][0]['unprompted']=False
        assert 'READERS_PRIMED_WITH_CANDIDATE' in image_and_reading_gate(primed,True)['errors']
        missing=json.loads(json.dumps(good));missing['image_file']=str(file)+'.not_found'
        assert 'ACTUAL_IMAGE_FILE_NOT_PRESENT' in image_and_reading_gate(missing,True)['errors']
    assert not observed_chart_gate({'role_label_status':'UNREAD'})['eligible_for_role_rule_test']
    assert not observed_chart_gate({'role_label_status':'NO'})['eligible_for_role_rule_test']
    assert not observed_chart_gate({'role_label_status':'YES','year_ganzhi_attested':'庚戌'})['eligible_for_role_rule_test']
    assert not observed_chart_gate({'role_label_status':'YES','year_ganzhi_attested':'庚戌',
                                   'role_star_verbatim':'天相','role_label_verbatim':'忌',
                                   'absolute_palace_verbatim':'寅'})['eligible_for_role_rule_test']
    assert not observed_chart_gate({'role_label_status':'YES','year_ganzhi_attested':'庚戌',
                                   'role_star_verbatim':'天相','role_label_verbatim':'忌',
                                   'absolute_palace_verbatim':'寅',
                                   'original_image_gate':'HUMAN_ADJUDICATED_PRIMARY'})['eligible_for_role_rule_test']
    return {'test_suite':'PASS_SYNTHETIC_NEGATIVE_GATES','physical_source_dedup_test':duplicates,
            'source_bytes_actual_archival_page':'NOT_RETRIEVED',
            'no_automatic_historical_S1_or_E4':True,
            'synthetic_fixture_is_not_evidence':True}


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--self-test', action='store_true')
    p.add_argument('--ledger',help='JSON list of source rows to mechanically audit')
    a=p.parse_args()
    if a.self_test:
        out=self_test()
    elif a.ledger:
        rows=json.loads(Path(a.ledger).read_text(encoding='utf-8'))
        out={'physical_count':count_physical_witnesses(rows),
             'source_checks':[{r.get('source_id'):image_and_reading_gate(r)} for r in rows],
             'role_checks':[{r.get('source_id'):observed_chart_gate(r)} for r in rows]}
    else:
        p.error('Either --self-test or --ledger FILE is required')
    print(json.dumps(out,ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
