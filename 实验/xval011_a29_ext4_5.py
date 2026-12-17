"""4.5. Separate the widths a source writes from the differences of its endpoints."""
from __future__ import annotations

import argparse
from bisect import bisect_right
import csv
import hashlib
import json
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import accumulate, product
from math import gcd, comb
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parent
DATA = ROOT/'xval011_a29_ext4_5'
CFG = json.loads((DATA/'exhaustive_search_config.json').read_text(encoding='utf-8'))
S = 3240
U = S//60
FULL = CFG['circle']*S
WEIGHTS = CFG['halfUnits']
MODES = CFG['modes']
OPS = [('I', 0)] + list(product(MODES[1:], CFG['grids60']))


def quant(x, mode, grid):
    if mode == 'I':
        return x
    unit = U*grid
    k, r = divmod(x, unit)
    up = {'D': False, 'U': bool(r), 'N': 2*r >= unit,
          'E': 2*r > unit or (2*r == unit and k % 2 == 1)}[mode]
    return (k+int(up))*unit


def generate():
    for base, step, timing, out in product(CFG['means60'], OPS, CFG['timing'], OPS):
        m = base*U
        raw = tuple(m*h//2 for h in CFG['weight'])
        a = tuple(quant(w, *step) for w in raw)
        r = FULL-(27*m if timing == 'before' else 6*a[0]+15*a[1]+6*a[2])
        yield (base, *step, timing, *out), a+(quant(r, *out),)


def inverse_grid():
    for i in range(3241):
        m = 2846040*U + i*(U//27)
        raw = (m//2, m, m*3//2, FULL-27*m)
        for mode in MODES:
            yield (i, mode), tuple(quant(w, mode, 1) for w in raw)


def digest(rows):
    sha = hashlib.sha256()
    for row in rows:
        sha.update((json.dumps(row, separators=(',', ':'))+'\n').encode())
    return sha.hexdigest()


def freeze():
    return [digest([CFG]), digest(generate()), digest(inverse_grid())]


FROZEN = ["da4422374f1f6ecb86d03f3584af857edad393ccead72b6dfe38113a71c0d477","4e5b02f00c5b5ad50cdfde7b4d4a0be981ea22381f11849b1c93042c5dd959dc","352704e0ae3f7a8781e121aa6dbbd72818d26487457c55439afe68b4695d2697"]
ARC = 1296000
SIGN = ARC//12
OLD = ROOT/'xval011_a29_ext4_4'
Q = Fraction


def sex(parts):
    return sum(Q(a*60, 60**i) for i, a in enumerate(parts))


def tick_data(meta, old):
    rows = {k: tuple(n*U for n in v['thirds']) for k, v in old['widths'].items()}
    for k in ['D', 'V']:
        row = tuple(sex(meta[k][f])*S if meta[k][f] is not None else None
                    for f in ['short', 'ordinary', 'long', 'extra'])
        assert all(v is None or v.denominator == 1 for v in row)
        rows[k] = tuple(None if v is None else int(v) for v in row)
    return rows


def score(observed, entries, family, export):
    out = {}
    for k, t in observed.items():
        best, winners = None, []
        for i, (params, v) in enumerate(entries):
            dif = [abs(x-y) for x, y in zip(v, t) if y is not None]
            loss = (len(dif)-dif.count(0), sum(dif))
            export.append((k, family, i, *loss, (len(entries)-1).bit_length()+len(dif)+33*loss[0]))
            if best is None or loss < best:
                best, winners = loss, []
            if loss == best:
                winners.append((i, v))
        out[k] = dict(miss=best[0], L1_ticks=best[1], ties=len(winners),
                      distinct=len(set(v for i, v in winners)),
                      example=entries[winners[0][0]][0],
                      example_values=winners[0][1],
                      ids_digest=digest([i for i, _ in winners]))
        if k in ('D', 'V') and len(winners) <= 16:
            out[k]['solutions'] = [entries[i][0] for i, v in winners]
    return out


def nearest_interval(row):
    # Mean as a number of thirds. All observations use nearest half up.
    lo, hi = Q(2846040), Q(2846160)
    for t, a in zip(row[:3], [Q(1, 2), Q(1), Q(3, 2)]):
        lo = max(lo, (Q(t, U)-Q(1, 2))/a)
        hi = min(hi, (Q(t, U)+Q(1, 2))/a)
    r = row[3]//U
    lower, upper = (60*ARC-r-Q(1, 2))/27, (60*ARC-r+Q(1, 2))/27
    assert lo < lower < upper < hi
    # Positive outputs [n-.5, n+.5); complement reverses the inequalities.
    return lower, upper


def rt(a, mode):
    y, z = divmod(a, 1)
    return {'D': y, 'U': y+int(bool(z)), 'N': y+int(z >= Q(1, 2)),
            'E': y+int(z > Q(1, 2) or (z == Q(1, 2) and y % 2))}[mode]


def mean_tests(d, row, export):
    ref = [v//U for v in row]
    lo, hi = nearest_interval(row)
    m0 = sex(d['ordinary'])
    total = sex(d['sum'])
    extra = sex(d['extra'])
    assert total + extra == ARC and extra*60 % 3 == 2
    assert 2*sex(d['short']) == m0 and 2*sex(d['long']) == 3*m0
    assert (total-27*m0)*60 == 1
    assert sum(w*m for w, m in zip([6,15,6,1], ref)) == ARC*60-1
    assert total*60 % 3 != 0  # all 6a+15b+6c are 0 mod 3
    out = dict(allowed_mean_thirds_open_closed=[str(lo), str(hi)],
               total_mod3=int(total*60 % 3), deficit_60=1,
               implied_mean=str((ARC-extra)/27), prefixes={})
    for name in ('primary_mean', 'prose_mean'):
        series = d[name]
        for n in range(2, len(series)+1):
            m = sex(series[:n])*60
            vals = [m/2, m, 3*m/2, ARC*60-27*m]
            for policy in 'DNUE':
                a = [rt(v, policy) for v in vals]
                subtotal = rt(27*m, policy)
                for step in ['direct', 'via_total', 'sum_displayed']:
                    r = {'direct': a[-1], 'via_total': ARC*60-subtotal,
                         'sum_displayed': ARC*60-6*a[0]-15*a[1]-6*a[2]}[step]
                    got = a[:3]+[r]
                    ok = got == ref and ARC*60-r == int(total*60)
                    export.append((name, n, str(m), policy, step, *got, int(ok)))
                    if ok:
                        out['prefixes'].setdefault(name+'_'+policy+'_'+step, []).append(n)
        delta = sex(series)*60-ref[1]
        out[name] = {'offset_thirds': str(delta), 'offset_decimal': round(float(delta), 10),
                     'nearest_possible': lo < m <= hi,
                     'unrounded_extra_tail': round(float(vals[-1]-915480), 9)}
    assert not out['primary_mean']['nearest_possible']
    assert out['prose_mean']['nearest_possible']
    return out


def vatesvara(v):
    R, D = v['lunar'], v['risings']-v['solar']
    m, period = Q(ARC*R, D), Q(D, R)
    x = ARC-27*m
    assert x == (period-27)*m == Q(D-27*R, R)*m == ARC % m
    s, med, large = [sex(v[f]) for f in ('short','ordinary','long')]
    assert s == med/2 and large+Q(1,2) == 3*med/2
    literal = ARC-6*s-15*med-6*large
    # A fractional overlap on equal 27, not an insertion into the unequal table.
    eq = Q(ARC,27)
    overlay = (21*eq-eq/4, 21*eq+eq/15)
    assert overlay[1]-overlay[0] == 15200
    return dict(days=D, lunar=R, mean_arcsec=str(m), mean_approx=round(float(m),9),
                excess_days=str(period-27), excess_ghati=str(60*(period-27)),
                exact_extra=str(x), exact_extra_seconds=round(float(x),9),
                ratio_extra=int(ARC-27*med), literal_extra=int(literal),
                time_formula_with_displayed_mean=str((period-27)*med),
                overlay_on_equal_arcsec=[int(z) for z in overlay],
                four_ghati_at_mean=str(m/15))


def ambiguity(m, observed):
    # Label permutations preserving totals (6,15,6), ignoring names; X is after 21.
    ways = Counter()
    for a, b in product(range(7), repeat=2):
        c = 9-a-b
        if c < 0:
            continue
        count = comb(9, a)*comb(9-a, b)*comb(18,6-a)*comb(18-(6-a),6-b)
        arc = 120*3600 - (18-a+b)*m/2
        if rt(arc/3600, 'N') == observed:
            ways[(a, b)] += count
    total = comb(27,6)*comb(21,6)
    assert ways and all(a-b == 1 for a,b in ways)
    return dict(orders=total, surviving=sum(ways.values()),
                short_long=[[a,b,n] for (a,b), n in sorted(ways.items())])


def build_widths(m):
    widths = [Q(m)*h/2 for h in WEIGHTS]
    extra = ARC-27*m
    if extra > 0:
        widths.insert(21, extra)
    assert sum(widths) == ARC
    return widths


def old_widths():
    with (OLD/'starts.csv').open(encoding='utf-8', newline='') as h:
        data = list(csv.DictReader(h))
    a = [sum(int(val)*base for val, base in zip(r['J28_start'].split(':'),[3600,60,1]))
         for r in data]+[ARC]
    return [Q(b-a) for a,b in zip(a,a[1:])]


def quarters(widths):
    return list(accumulate((a/4 for a in widths for _ in range(4)), initial=Q(0)))


def fragments(key, w, cuts):
    b = quarters(w)
    assert b[-1] == ARC
    n = len(w)*4
    # Cell is [left, right); sign and quarter index both change at a shared endpoint.
    t = sorted(set(b) | set(range(0, ARC+1, SIGN)))
    segs, hist, partial = [], Counter(), defaultdict(dict)
    for left, right in zip(t,t[1:]):
        i = bisect_right(b, left)-1
        j = left//SIGN
        assert b[i] <= left < right <= b[i+1] and right <= (j+1)*SIGN
        assert j not in partial[i]
        partial[i][j] = right-left
        hist[j] += 1
        segs.append((i, j, left, right))
        tag = 'X' if n == 112 and i//4 == 21 else str(i//4+1-(n == 112 and i//4 > 21))
        cuts.append([key, i, tag, i%4+1, j, str(left), str(right), str(right-left)])
    assert sum(r-l for i,j,l,r in segs) == ARC
    assert all(sum(r-l for _,k,l,r in segs if k == j) == SIGN for j in range(12))
    loss = sum(sum(v.values())-max(v.values()) for v in partial.values())
    # The standard 9 padas rule applies to original numbering; do not give X a false sign.
    bad = sum(r-l for i,j,l,r in segs if not (n == 112 and 84 <= i < 88)
              and (i - 4*(n == 112 and i >= 88))//9 != j)
    split = [i for i,v in partial.items() if len(v) > 1]
    counts = Counter(a//SIGN for a in b[:-1])
    cross = [i for i in range(n) if b[i+1] > (b[i]//SIGN+1)*SIGN]
    assert split == cross
    return dict(padas=n, spans=len(segs), split_index0=split,
                padas_starting_in_sign=[counts[i] for i in range(12)],
                fragments_in_sign=[hist[i] for i in range(12)],
                best_single_sign_error=str(loss), best_loss_degrees=round(float(loss/3600),8),
                nine_rule_error_outside_X=str(bad), nine_error_deg=round(float(bad/3600),8),
                right_of_nine=str(b[36]), magha_lead=str(120*3600-b[36]),
                magha_lead_degrees=round(float(120-b[36]/3600),8),
                signs_per_pada=dict(Counter(map(len,partial.values())))), partial


def affine(key, w, partial, export):
    n = len(w)*4
    obs = [p//SIGN for p in quarters(w)[:-1]]
    # C_n to C_12 only well-defined slopes, then all residues.
    best = [-1, []]
    for a, b in product(range(12), repeat=2):
        if n*a % 12:
            continue
        f = [(i*a+b) % 12 for i in range(n)]
        hit = sum(a1 == b1 for a1,b1 in zip(obs,f))
        if hit > best[0]:
            best = [hit, []]
        if hit == best[0]:
            best[1].append([a,b])
        export.append((key, 'sign', n, a, b, n//len(set(f)), hit))
    # sign prediction via relabelled 108 ordinary quarter starts then integer division by 9
    keep = [i for i in range(n) if not(n == 112 and 84 <= i < 88)]
    ord_sign = [obs[i] for i in keep]
    assert len(keep) == 108
    mx, opt = -1, []
    for a,b in product(range(108), repeat=2):
        hit = sum((a*i+b) % 108//9 == j for i,j in enumerate(ord_sign))
        if hit > mx:
            mx, opt = hit, []
        if hit == mx:
            opt.append([a,b])
        export.append((key, 'ordinary9', 108, a, b, gcd(a,108), hit))
    sym = []
    m = len(w)
    for a,b in product(range(m), repeat=2):
        hit = sum(w[(a*i+b)%m] == z for i,z in enumerate(w))
        if hit == m:
            sym.append((a,b))
        export.append((key,'width',m,a,b,gcd(a,m),hit))
    return dict(sign_starts_best=best, ordinary9_best=[mx,opt],
                width_symmetry_count=len(sym), width_symmetry_sha=digest(sym),
                one_bit_extra_sufficient=max(map(len,partial.values())) == 2)


def minimal_points(left, right, idxs):
    # Exact coverage of all nuisance-mode pairs by their disagreement indices.
    pairs = list(product(left, right))
    full = (1 << len(pairs))-1
    best = {0: (0, 1, ())}
    cover = 0
    for i in idxs:
        mask = sum(1 << j for j,(a,b) in enumerate(pairs) if a[i] != b[i])
        cover |= mask
        for old,(cost,count,row) in list(best.items()):
            k = old | mask
            new = row+(i,)
            if k not in best or best[k][0] > cost+1:
                best[k] = (cost+1, count, new)
            elif best[k][0] == cost+1:
                best[k] = (cost+1, count+best[k][1], min(new,best[k][2]))
    return dict(pairs=len(pairs), inseparable=(full ^ cover).bit_count(),
                minimum=best.get(full), static_alone=[i for i in idxs
                                                     if all(a[i] != b[i] for a,b in pairs)])


def distinguish(out):
    # Predictions defined *only* as extensions of two models yielding the same integer table.
    A = quarters(build_widths(Q(47435)))
    B = quarters(old_widths())
    assert len(A) == len(B) == 113
    assert all(a//1 == b for a,b in zip(A[::4],B[::4]))
    # Requiring A and B unrounded to agree at whole stations would erase the hypothesis.
    by_grid = {}
    internal = [i for i in range(1,112) if i % 4]
    for g in [Q(1), Q(1,2), Q(1,60)]:
        modes_a = []
        modes_b = []
        info = {}
        for mode in 'DNUE':
            ra, rb = [tuple(rt(v/g, mode)*g for v in col) for col in (A,B)]
            modes_a.append(ra)
            modes_b.append(rb)
            diff = [i for i in internal if ra[i] != rb[i]]
            info[mode] = {'n_differ': len(diff), 'diff_index0': diff,
                          'station_misses': sum(ra[i] != rb[i] for i in range(4,112,4))}
            for i in internal:
                out.append([str(g), mode, i, i//4+1, i%4, str(A[i]), str(B[i]),
                            str(ra[i]), str(rb[i]), int(ra[i] != rb[i])])
        info['independent_display_modes'] = minimal_points(modes_a, modes_b, internal)
        info['compatible_A_floor'] = minimal_points([modes_a[0]], modes_b, internal)
        by_grid[str(g)] = info
    return {'four_index_example': {str(i):[str(A[i]),str(B[i])] for i in (1,3,7,9,10,11)},
            'grid': by_grid, 'unrounded_diff_count': sum(A[i]!=B[i] for i in internal),
            'max_interior_difference': str(max(abs(A[i]-B[i]) for i in internal)),
            'k9': [str(A[9]),str(B[9])], 'fixed_indices': internal}


def negative(w):
    y = quarters(w)[:-1]
    z = [i//SIGN for i in y]
    r = Random(450)
    a, b = list(z), list(w)
    r.shuffle(a)
    r.shuffle(b)
    off = r.randrange(1,ARC)
    other = {'permuted_outputs':a, 'shuffled_widths':[k//SIGN for k in quarters(b)[:-1]],
             'reversed':z[::-1], 'phase':[(k+off)%ARC//SIGN for k in y],
             'half_turn':[(k+ARC//2)%ARC//SIGN for k in y],
             'equal_28':[k*12//112 for k in range(len(y))],
             'wrong_modulus_13':[k*13//ARC for k in y]}
    return {k:sum(i==j for i,j in zip(z,v)) for k,v in other.items()}


def time_status(angle, widths, rate):
    """Input arc seconds, positive arc seconds/day. Local constant-rate estimate in ghatis."""
    if not (0 <= angle < ARC and rate > 0):
        raise ValueError('domain')
    p = quarters(widths)
    i = bisect_right(p, angle)-1
    l, r = p[(i//4)*4], p[(i//4+1)*4]
    return (i//4+1, i%4+1, angle//SIGN, 60*Q(angle-l, rate), 60*Q(r-angle, rate))


def arabic_probe():
    # Only a conditional measurement design, not a claim that Or 5591 has quarters.
    step = Q(ARC,28)
    def even_ceiling(v):
        return 2*rt(v/2,'U')
    base = [even_ceiling(k*step) for k in range(29)]
    assert base == [46286*k-2*(k//7) for k in range(29)]
    v = quarters([Q(b-a) for a,b in zip(base, base[1:])])
    strict = quarters([step]*28)
    differences = [i for i in range(1,112) if even_ceiling(v[i]) != even_ceiling(strict[i])]
    assert all(k % 4 for k in differences)
    return dict(first= differences[:1], split_differences=differences,
                first_show=[even_ceiling(t[differences[0]]) for t in [strict,v]] if differences else [])


def inter_sign_recovery(w):
    y = quarters(w)
    # Which side of the next sign boundary? The bit is zero on unsplit cells.
    by_cell = {}
    for i in range(len(y)-1):
        boundary = (y[i]//SIGN+1)*SIGN
        by_cell[i] = [y[i]//SIGN, min(y[i+1],boundary)]
    for i,(sign,v) in by_cell.items():
        for x in (y[i], (y[i]+v)/2, v, (y[i+1]+v)/2):
            if x < y[i+1]:
                assert sign + (x >= v) == x//SIGN
    return [i for i,(_,v) in by_cell.items() if v < y[i+1]]


def calculate():
    assert freeze() == FROZEN
    meta = json.loads((DATA/'registry.json').read_text(encoding='utf-8'))
    old = json.loads((OLD/'registry.json').read_text(encoding='utf-8'))
    D = meta['D']
    for kind, value in [('short',1),('mean',2),('long',3)]:
        assert sorted(D['groups'][kind]) == [i for i,w in enumerate(WEIGHTS,1) if w == value]
    assert D['extra_after']+1 == CFG['slot'] and D['magha_number'] == 10
    t = tick_data(meta, old)
    metrics = {'freeze': FROZEN, 'grammar':'EXHAUSTIVE_WITHIN_DECLARED_GRAMMAR',
               'source':'TEXT_PARTIAL', 'source_digest':digest([meta,t])}
    scores, allops, fibers, time_rows, prec, aff, arcs, diag = [],[],[],[],[],[],[],[]
    for label, family in [('W',list(generate())),('M',list(inverse_grid()))]:
        by_vector = defaultdict(list)
        for i,(p,v) in enumerate(family):
            by_vector[v].append(i)
            allops.append([label,i,json.dumps(p),*v,int(v[-1]>0)])
        for v, ids in by_vector.items():
            fibers.append([label,*v,len(ids),' '.join(map(str,ids))])
        metrics[label] = dict(combinations=len(family), distinct=len(by_vector),
                              nonpositive=sum(v[-1]<=0 for p,v in family),
                              rows=score(t,family,label,scores))
    metrics['D'] = mean_tests(D, t['D'], prec)
    metrics['V'] = vatesvara(meta['V'])
    metrics['order'] = ambiguity(sex(D['primary_mean']), D['magha_before_leo_degrees'])
    models = {'E27':[Q(48000)]*27, 'G27':build_widths(Q(48000)),
              'J28':old_widths(), 'A28':build_widths(Q(47435)),
              'D28':build_widths(sex(D['primary_mean'])),
              'Dshort':build_widths(sex(D['ordinary'])),
              'V28':build_widths(Q(metrics['V']['mean_arcsec']))}
    metrics['partition'] = {}
    for key, w in models.items():
        calc, partial = fragments(key,w,arcs)
        calc.update(affine(key,w,partial,aff))
        rate = w[0]
        cuts = sorted(set(quarters(w)) | set(range(0, ARC+1, SIGN)))
        for x in cuts[:-1]:
            j, p, sign, elapsed, left = time_status(x,w,rate)
            assert sign == x//SIGN and min(elapsed,left) >= 0
            assert (elapsed+left)*rate == 60*w[j-1]
            assert sum(w[:j-1]) + rate*elapsed/60 == x
            time_rows.append([key,str(x),j,p,sign,str(rate),str(elapsed),str(left)])
        assert inter_sign_recovery(w) == calc['split_index0']
        rec = time_status(Q(115*3600), w, Q(47435))
        calc['example_115'] = list(rec[:3])+list(map(str,rec[3:]))
        metrics['partition'][key] = calc
    metrics['arabic_quarter_design'] = arabic_probe()
    metrics['controls'] = negative(models['D28'])
    metrics['discriminants'] = distinguish(diag)
    outputs = {
        'candidate_maps.csv': (['family','id','parameters','short','ordinary','long','extra','positive_X'],allops),
        'arithmetic_operator_search.csv': (['target','family','id','mismatches','error_ticks','code_bits'],scores),
        'kernel_image_fibers.csv': (['family','short','ordinary','long','extra','count','ids'],fibers),
        'condition_partition_search.csv': (['series','terms','mean_thirds','round','stage','short','ordinary','long','extra','fits'],prec),
        'affine.csv': (['family','transform','size','a','b','kernel','hits'],aff),
        'arcs.csv': (['family','index0','number','quarter1','sign0','start','end','span'],arcs),
        'inverse_time.csv': (['family','angle','slot1','quarter1','sign0','rate','elapsed','left'],time_rows),
        'discriminants.csv': (['grid','rule','index0','slot1','quarter_elapsed','A','B','shown_A','shown_B','differ'],diag)}
    metrics['counts'] = {f: len(v) for f,(_,v) in outputs.items()}
    metrics['csv_digests'] = {f:digest(v) for f,(_,v) in outputs.items()}
    return json.loads(json.dumps(metrics)), outputs


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--out',type=Path)
    args = p.parse_args()
    got, tables = calculate()
    if got != json.loads((DATA/'metrics.json').read_text(encoding='utf-8')):
        raise ValueError('results differ from published snapshot')
    print('A29-EXT-4.5 verified:', got['counts'])
    if args.out:
        args.out.mkdir(parents=True, exist_ok=False)
        for file,(names,rows) in tables.items():
            with (args.out/file).open('w',newline='',encoding='utf-8') as h:
                w = csv.writer(h)
                w.writerow(names)
                w.writerows(rows)
        for name,fields in [('negative_controls',['controls']),
                            ('isomorphism_certificate',['order','partition']),
                            ('inverse_reconstruction',['W','M','D','V','discriminants'])]:
            data = {k:got[k] for k in fields}
            (args.out/(name+'.json')).write_text(json.dumps(data,indent=2),encoding='utf-8')
        (args.out/'run.log').write_text('4.5 PASS\n'+digest([got])+'\n',encoding='utf-8')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run without -O')
    main()