"""TX001-003: read three frozen Git trees without checkout or executing their code."""
import argparse
from datetime import datetime
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / '研究整理' / '三线交叉_codex'
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
POLICIES = ('strict', 'inclusive', 'rank')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_sources(repo, pins):
    # A missing object must not silently fall back to the local branch tip.
    keys, specs = [], []
    for line, pin in pins.items():
        require(re.fullmatch('[0-9a-f]{40}', pin['commit']), line)
        for key, path in pin['files'].items():
            require(key not in keys and '\n' not in path, path)
            keys.append(key)
            specs.append(pin['commit'] + ':' + path)
    data = subprocess.check_output(
        ['git', '-C', str(repo), 'cat-file', '--batch'],
        input=(''.join(s + '\n' for s in specs)).encode())
    sources, blobs = {}, {}
    offset = 0
    for key, spec in zip(keys, specs, strict=True):
        end = data.index(b'\n', offset)
        info = data[offset:end].split()
        require(len(info) == 3 and info[1] == b'blob', '缺少固定对象，请取回三线历史：' + spec)
        oid, _, n = info
        raw = data[end+1:end+1+int(n)]
        offset = end+2+int(n)
        require(raw and data[offset-1:offset] == b'\n', spec)
        blobs[key] = oid.decode()
        if spec.endswith('.json'):
            sources[key] = json.loads(raw)
        elif spec.endswith('.md'):
            sources[key] = raw.decode('utf-8-sig')
    require(offset == len(data), 'bad batch')
    return sources, blobs


def index(rows, key):
    result = {}
    for row in rows:
        k = key(row)
        require(k not in result, f'重复输入 {k}')
        result[k] = row
    return result


def court(s, cases):
    # GZ609.a and .z encode different endpoint conventions. Do not join by row number.
    gz = index(s['GZ609']['rows'], lambda r: (r['day'], r['k']))
    ir = index(s['IR089']['compactRows'], lambda r: tuple(r[:2]))
    require(len(ir) == 720 and len(gz) == 76, 'grid size')
    require(set(gz) == {k for k, row in ir.items() if '涉害' in row[5]}, 'ordinary keys')
    ocr, conflicts, splits, informative = [], [], [], []
    for key, r in gz.items():
        cols = ir[key][2:5]
        require([r['a']['winner'], r['z']['winner']] == [x[0] for x in cols[:2]],
                f'GZ609/IR089 初传分歧 {key}')
        if len(set(cols)) > 1:
            splits.append([*key, *cols])
        if r['status'] == 'OCR':
            ocr.append([*key, r['table']])
            continue
        if len(set(cols)) > 1:
            informative.append([*key, r['table'], *cols])
        if r['table'] != cols[2]:
            conflicts.append([*key, r['table'], cols[2]])

    def local(r):
        return [[x[k] for k in ('g', 'u', 'ex', 'inc', 'rank')] for x in r['c']]

    pair = [gz[day, 10] for day in ('乙卯', '丁卯')]
    require(local(pair[0]) == local(pair[1]), 'local candidates not identical')
    require(pair[0]['table'][0] != pair[1]['table'][0], 'no table separation')
    held = index(s['IR089']['held'], lambda r: (r['day'], r['upper']))
    printed = index(s['GZ608']['results'], lambda r: (r['day'], r['k']))
    examples = []
    for source, page, title, day, general, hour, first, date_text, use_text in cases:
        require(date_text in s[source] and use_text in s[source], title + ' 校录缺定位')
        step = (BRANCHES.index(general) - BRANCHES.index(hour)) % 12
        key = day, step
        cols = ir[key][2:5]
        witness = printed.get(key)
        if witness:
            require(witness['expect'] == held[day, witness['up']]['printed'], '探原版本不一致')
        examples.append(dict(page=page, title=title, day=day, shift=step, recorded=first,
                             printed=witness['expect'] if witness else None,
                             predictions=dict(zip(POLICIES, cols, strict=True)),
                             initial_matches=[k for k, v in zip(POLICIES, cols) if v[0] == first]))
    return dict(ordinary=len(gz), endpoint_agreements=2*len(gz),
                split_columns=['day','shift',*POLICIES], splits=splits, excluded_OCR=ocr,
                discriminating_columns=['day','shift','table',*POLICIES], discriminating=informative,
                matches={k:sum(x[2]==x[i] for x in informative) for i,k in enumerate(POLICIES,3)},
                exceptions_day_shift_table_rank=conflicts, pair_local_g_u_ex_inc_rank=local(pair[0]),
                pair_table={r['day']:r['table'] for r in pair}, cases=examples)


def season(s):
    require('四節之前各立一十八日，總七十二日，合為三百六十之日' in s['v04-i'], 'p135')
    models = index(s['GZ952']['models'], lambda x: x['name'])
    months = models['三命首表']['months']
    require(''.join(r['m'] for r in months) == '寅卯辰巳午未申酉戌亥子丑', 'month order')
    quarters = []
    for i, q in enumerate(s['IR099']['quarters']):
        group = months[i*3:i*3+3]
        elements = '木火土金水'
        require(all(set(m['counts']) == set(elements) for m in group), 'missing element field')
        counts = {el: sum(m['counts'][el] for m in group) for el in elements}
        earth = [m['counts']['土'] for m in group]
        require(counts == q['counts'] and sum(counts.values()) == 90, 'quarter mismatch')
        require(earth[-1] == 18 and q['overlapLast18'] and q['matches'] == counts[q['host']] + 18,
                'IR099 末段或主气不合')
        quarters.append(dict(host=q['host'], earth_by_month=earth,
                             extra_earth=sum(earth[:2]), other_mismatch=90-counts['土']-counts[q['host']]))
    require(len(quarters) == 4, 'quarter count')
    extra = sum(q['extra_earth'] for q in quarters)
    other = sum(q['other_mismatch'] for q in quarters)
    require(extra + other == 360-s['IR099']['hostGuestExact'], 'mismatch decomposition')
    # GZ uses the modern column; the IR prediction is compared to the printed column.
    modern = index(s['GZ762']['rows'], lambda x:x['season'])
    times = []
    for r in s['IR102']['rows']:
        angle = datetime.fromisoformat(r['angle_time'])
        ref = datetime.fromisoformat(modern[r['season']]['angle'])
        old = datetime.fromisoformat(r['soil'])
        require((ref-old).total_seconds() == 60*r['NAOJ_modern_error_minutes'], 'column mismatch')
        times.append([r['season'], int((angle-ref).total_seconds()), int((angle-old).total_seconds())])
    return dict(quarters=quarters, ideal_soil=4*18, extra_soil=extra, mismatch_other=other,
                seconds_angle_minus_modern_then_printed=times,
                uniform_year=s['GZ762']['uniform']['Y'], uniform_soil=s['GZ762']['uniform']['soil'])


def epoch(s):
    require('GZ1256' in s['handoff1256'], 'missing GZ1256')
    counts = index(s['GZ1256']['rows'], lambda r:r['N'])
    origin = index(s['IR104']['tests'], lambda r:r['name'])
    record = s['IR104']['p4071']
    days = {k: Decimal(record['birth'])-Decimal(v['epochLocalDay']) for k,v in origin.items()}
    hits = {}
    for k in ('counterZero','nominalRain'):
        n = days[k]
        require(n == int(n) and n in counts, 'GZ1256 missing integer address')
        hits[k] = counts[n]
    residuals = {k:str(n-record['reportedCount']) for k,n in days.items()}
    return dict(integer_rows=hits, local_day_differences={k:str(v) for k,v in days.items()},
                minus_reported_22073=residuals, SJ='NO_SAME_INPUT', physical_epoch='OPEN')


def run(repo, manifest):
    s, blobs = read_sources(repo, manifest['pins'])
    signature = hashlib.sha256(json.dumps(manifest, sort_keys=True).encode()).hexdigest()
    return dict(manifest_sha256=signature, commits={k:v['commit'] for k,v in manifest['pins'].items()}, blobs=blobs,
                TX001=court(s,manifest['cases']), TX002=season(s), TX003=epoch(s))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=ROOT)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = run(args.repo, json.loads((HERE/'sources.json').read_bytes()))
    if args.check:
        require(result == json.loads((HERE/'actual.json').read_bytes()), '快照改变，需分版审查')
        print('PASS TX001 TX002 TX003:', len(result['blobs']), 'source blobs')
    else:
        print(json.dumps(result, ensure_ascii=False, indent=2))
