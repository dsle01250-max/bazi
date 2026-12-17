"""Finite numeric grammars, anonymous until their candidate digests have been checked."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import accumulate, combinations, product
from math import gcd
from random import Random
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / 'xval011_a29_ext4_4'
CFG = json.loads((DATA / 'exhaustive_search_config.json').read_text(encoding='utf-8'))
S = 420
FULL = S * CFG['full']
W = FULL // 28
F, J = CFG['F'], CFG['J']


def rnd(x, mode='I', g=1):
    if mode == 'I':
        return x
    v = g * S
    a, r = divmod(x, v)
    add = {'D': False, 'U': r != 0, 'N': 2*r >= v,
           'E': 2*r > v or (2*r == v and a % 2 == 1)}[mode]
    return v * (a + int(add))


def f_family():
    ops = [('I', 1)] + list(product(F['modes'], F['grid']))
    for (ma, ga), q, (mb, gb) in product(ops, F['q'], ops):
        d = rnd(W, ma, ga)
        r = [k % q if q else k for k in range(1, 29)]
        x = tuple(k*W + t*(d-W) for k, t in enumerate(r, 1))
        y = tuple(rnd(v, mb, gb) for v in x)
        yield (ma, ga, q, mb, gb), x, y


def j_family():
    for base, pat, a, b, split in product(J['base60'], J['patterns'],
                                         J['modes'], J['modes'], J['split']):
        m = rnd(base*(S//60), a)
        assert m % 2 == 0
        wts = [2 if pat == 'flat' else 2+(i in J['large'])-(i in J['small'])
               for i in range(1, 28)]
        v = [rnd(m//2*t, b) for t in wts]
        r = FULL - (27*m if split == 'pre' else sum(v))
        if r < 0:
            continue
        for i in (range(J['insert'][0], J['insert'][1]+1) if r else [0]):
            z = v.copy()
            if i:
                z.insert(i-1, r)
            x = tuple(accumulate(z))
            for o in J['modes']:
                yield (base, pat, a, b, split, i, o), x, tuple(rnd(t, o) for t in x)


def digest(it):
    h = hashlib.sha256()
    for row in it:
        h.update((json.dumps(row, separators=(',', ':'))+'\n').encode())
    return h.hexdigest()


def freeze():
    return {'config': digest([CFG]), **{k: [len(v), len(set(x for _, x, y in v)),
            len(set(y for _, x, y in v)), digest(v)] for k, v in
            [('F', list(f_family())), ('J', list(j_family()))]}}

FROZEN = {"config":"e236857f9c286efd61fb329251e3999c1c99210687dd326ec8b0972964c37149","F":[8214,73,1617,"19fd7156cc6c7819907d47f5385f4b2f231de02f69432a5a308bd2ae055af688"],"J":[14500,478,1003,"61fca8178f2bba21c7c9efcf442f9e3ae87701dc37390803aa689f71e3ebc2c4"]}


def incidence(a, b, maxk, tol):
    return sum(1 << (k-2) for k in range(2, maxk+1)
               if abs(a[k-1]-b[k-1]) > tol)


def minimal_masks(items):
    # To hit a subset is already to hit its superset.
    keep = []
    for m in sorted(set(items), key=lambda k: (k.bit_count(), k)):
        if not any(m & old == old for old in keep):
            keep.append(m)
    return tuple(keep)


def solve_masks(items):
    @lru_cache(None)
    def search(masks):
        if not masks:
            return 0, 1, ()
        best, count, lex = 100, 0, ()
        # Disjoint branches: the FIRST selected bit of this constraint.
        pivot, omit = masks[0], 0
        while pivot:
            b = pivot & -pivot
            pivot ^= b
            child = minimal_masks(m & ~omit for m in masks if not m & b)
            omit |= b
            if child and not child[0]:
                continue
            n, c, t = search(child)
            val = tuple(sorted(t+(b.bit_length()+1,)))
            if n+1 < best:
                best, count, lex = n+1, c, val
            elif n+1 == best:
                count += c
                lex = min(lex, val)
        return best, count, lex

    assert 0 not in items
    size, num, sol = search(minimal_masks(items))
    assert num and size == len(sol)
    assert all(m & sum(1 << (k-2) for k in sol) for m in items)
    return [size, num, list(sol)]


def diagnostic(yset, target, maxk, eps):
    tol = int(2*eps*S)
    pairs = Counter(incidence(a, b, maxk, tol) for a, b in combinations(yset, 2))
    tg = Counter(incidence(target, b, maxk, tol) for b in yset if b != target)
    out = {}
    for title, arr in [('target', tg), ('all', pairs)]:
        bad = arr.pop(0, 0)
        opt = solve_masks(arr)
        out[title] = {'unseparated': bad, 'min_for_separable': opt,
                      'all_possible': not bad}
    singles = {k: out['target']['unseparated']+sum(n for m, n in tg.items()
               if not m & (1 << (k-2))) for k in range(2, maxk+1)}
    out['unseparated_by_12_or_13'] = [singles[12], singles[13]]
    out['best_single'] = [min(singles.values()),
                          [k for k, v in singles.items() if v == min(singles.values())]]
    return out


def cond(f, first):
    rows = [(p, x, y) for p, x, y in f if y[0] == first*S]
    groups = defaultdict(set)
    for _, x, y in rows:
        groups[y].add(x)
    yset = sorted(groups)
    target = tuple((k//7*324000 + (k % 7)*first)*S for k in range(1, 29))
    a = {str(j): {str(e): diagnostic(yset, target, j, e) for e in F['eps']}
         for j in (27, 28)}
    return dict(parameters=len(rows), latent=len({x for _, x, y in rows}),
                observable=len(groups), latent_per_display=dict(Counter(map(len, groups.values()))),
                target_latent=len(groups[target]),
                target_parameters=sum(y == target for _, _, y in rows),
                discriminators=a)


def timings(text):
    if text == '?':
        return None
    a = list(map(int, text.split(':')))
    assert 1 <= len(a) <= 3 and all(0 <= x < 60 for x in a[1:])
    return S * sum(x*b for x, b in zip(a, (3600, 60, 1)))


def read_csv(path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def table():
    from xval011_a29_ext4_2_mansion_geometry import (
        garga_27_widths_arcsec, brahma_siddhanta_28_widths_arcsec,
        legacy_flat_28_control_arcsec)
    rows = read_csv(DATA / 'starts.csv')
    assert [r['row'] for r in rows] == list(map(str, range(1, 22))) + ['X'] + list(map(str, range(22, 28)))
    starts = {c: tuple(timings(r[c+'_start']) for r in rows if r[c+'_start'])
              for c in ('E27', 'G27', 'J28')}
    ends = {key: a[1:] + (FULL,) for key, a in starts.items()}
    widths = {key: tuple(b-a for a, b in zip(v, ends[key])) for key, v in starts.items()}
    pieces = [(k+1, tuple(map(timings, r['J28_pieces'].split('+'))))
              for k, r in enumerate(rows)]
    for k, v in pieces:
        assert sum(v) == widths['J28'][k-1]
        start = starts['J28'][k-1]
        boundaries = [p for p in range(30*3600*S, FULL, 30*3600*S)
                      if start < p < ends['J28'][k-1]]
        assert [start+t for t in list(accumulate(v))[:-1]] == boundaries
    assert sum(len(v) for _, v in pieces) == 39
    for key, w in [('G27', garga_27_widths_arcsec()),
                   ('J28', brahma_siddhanta_28_widths_arcsec())]:
        assert [x*S for x in w] == list(widths[key])
    old = list(accumulate(w*S for w in legacy_flat_28_control_arcsec()))
    assert old[-1] == FULL and old[1] != ends['J28'][1]
    return starts, ends, widths, old


def proof_j(starts, ends, widths, old):
    g = ends['G27']
    j = ends['J28']
    xx = widths['J28'][21]
    assert xx == 15255*S
    # Collapse the extra interval once; k counts the 27 ordinary sectors.
    yy = tuple(t - (i >= 22)*xx for i, t in enumerate(j, 1) if i != 22)
    z = [v // (24000*S) for v in g]
    assert all(x == count*24000*S for x, count in zip(g, z))
    model = tuple((k*47435//2)*S for k in z)
    assert yy == model
    inv = tuple(((y//S*48000+47434)//47435)*S for y in yy)
    assert inv == g
    low = max(Fraction(2*(y//S), k) for y, k in zip(yy, z))
    high = min(Fraction(2*(y//S+1), k) for y, k in zip(yy, z))
    # Recover half-unit counts using just the displayed widths and fixed mean.
    units = []
    for i, d in enumerate(widths['J28']):
        if i == 21:
            continue
        choices = [h for h in (1, 2, 3) if abs(2*d-47435*S*h) <= S]
        assert len(choices) == 1
        units.extend(choices)
    assert list(accumulate(units)) == z
    assert sum(units) == 54 and z[-1] == 54
    # Exhaust every relative order of the 12 non-ordinary items.
    equivalent = []
    for pos in combinations(range(12), 6):
        binary = [1 if i in pos else 3 for i in range(12)]
        local = list(accumulate(23717 if h == 1 else 71153 for h in binary))
        carried = [t*47435//2 for t in accumulate(binary)]
        if local == carried:
            equivalent.append(''.join(map(str, binary)))
    assert equivalent == ['13'*6]
    v = J['base60'][0]*(S//60)
    assert v == (13*3600+10*60+34)*S + 52*(S//60)
    src = json.loads((DATA/'registry.json').read_text(encoding='utf-8'))
    checks = {}
    for name, spec in src['widths'].items():
        vals = [t*(S//60) for t in spec['thirds']]
        small, mean, large, extra = vals
        tot = 6*small + 15*mean + 6*large
        checks[name] = {'residual_needed_60': (FULL-tot)//(S//60),
                        'cycle_error_60': (tot+extra-FULL)//(S//60)}
    assert [checks[n]['cycle_error_60'] for n in ('T', 'S113', 'I215', 'S22')] == [0, -360, 0, 0]
    assert 27*v + 15258*S + 36*(S//60) == FULL
    assert [v//2, v, 3*v//2] == [t*(S//60) for t in src['widths']['T']['thirds'][:3]]
    # Legacy and mismatched model controls use internal boundaries only.
    literal = [23717 if h == 1 else 47435 if h == 2 else 71152 for h in units]
    literal.insert(21, 15255)
    guesses = {'legacy': old, 'literal_113': list(accumulate(x*S for x in literal)),
               'angular_28': [W*i for i in range(1, 29)]}
    checks2 = {}
    for key, y in guesses.items():
        dif = [(i, (a-b)//(S//7)) for i, (a, b) in enumerate(zip(y, j), 1) if a != b]
        checks2[key] = dict(internal_hits=sum(a == b for a, b in zip(y[:-1], j[:-1])),
                            first_miss_in_sevenths=dif[0], closure_7=(y[-1]-FULL)//(S//7))
    return {'width_check_thirds': checks, 'controls': checks2,
            'mean_interval': [str(low), str(high)], 'alternate_order_cases': 924,
            'equal_by_both_methods': equivalent, 'inverse_units': units,
            'odd_prefixes': [i for i, k in enumerate(z, 1) if k % 2],
            'insert_slot': 22, 'extra_starts_ends': [t//S for t in j[20:22]],
            'arcs_verified': sum(map(len, starts.values())), 'sign_pieces_verified': 39}


def colored(v):
    ids = {}
    return tuple(ids.setdefault(a, len(ids)) for a in v)


def affine_controls(widths, base):
    """Every affine relabelling including non-units; output colours also anonymous."""
    rows, wins = [], {}
    for i in range(28):
        w = widths['J28']
        src = w[:i]+w[i+1:]
        tgt = colored(widths['G27'])
        for a, b in product(range(27), repeat=2):
            f = tuple((a*k+b) % 27 for k in range(27))
            # A bijective renaming cannot change the equality partition.
            exact = colored(src[j] for j in f) == tgt
            injective = gcd(a, 27) == 1
            if exact:
                wins.setdefault('deletion', []).append([i+1, a, b, injective])
            rows.append(('deletion', i+1, 27, a, b, gcd(a, 27), int(injective), int(exact)))
    for title, src in [('F26', base), ('J28', widths['J28']), ('G27', widths['G27'])]:
        n = len(src)
        for a, b in product(range(n), repeat=2):
            f = tuple((a*k+b) % n for k in range(n))
            h = gcd(a, n)
            assert len(set(f)) == n//h
            exact = tuple(src[j] for j in f) == src
            if exact:
                wins.setdefault(title, []).append([a, b, h == 1])
            rows.append((title, 0, n, a, b, h, int(h == 1), int(exact)))
    return rows, wins


def prove_f():
    ref = tuple((k*46286-2*(k//7))*S for k in range(1, 29))
    assert ref == tuple(rnd(k*W, 'U', 2) for k in range(1, 29))
    assert ref == tuple((k//7*324000+k%7*46286)*S for k in range(1, 29))
    exact = tuple(k*W for k in range(1, 29))
    assert max(y-x for x, y in zip(exact, ref)) == 12*S//7
    assert sum(y-x for x, y in zip(exact, ref)) == 24*S
    return ref, tuple(y-x for x, y in zip((0,)+ref, ref))


def score(y, t):
    dif = [abs(a-b) for a, b in zip(y, t) if b is not None]
    return len(dif) - dif.count(0), sum(dif)


def fit(domain, family, t):
    costs = Counter()
    best = None
    ties, table_scores = [], []
    v = tuple(x for x in t if x is not None)
    n = len(v)
    for i, (p, x, y) in enumerate(family):
        if len(y) != len(t):
            continue
        val = score(y, t)
        costs[val] += 1
        if best is None or val < best:
            best, ties = val, []
        if val == best:
            ties.append((p, x, y))
        train = score(y[:8], t[:8])[0]
        # Fixed-length parameter index + one mismatch mask + 30 bits per literal.
        bits = (len(family)-1).bit_length()+n+30*val[0]
        table_scores.append((domain, i, n, n-val[0], val[1], train, val[0]-train, bits))
    assert len(ties) == costs[best]
    return {'known': n, 'hits': n-best[0], 'abs_error_ticks': best[1],
            'tied_parameters': len(ties), 'latent': len(set(x for p, x, y in ties)),
            'display': len(set(y for p, x, y in ties)),
            'example': list(ties[0][0]), 'slots': sorted({p[5] for p, x, y in ties if len(p) == 7}),
            'winners_sha256': digest(ties)}, table_scores, ties


def pair_checks(f):
    first = 46280
    target = tuple((k//7*324000+k%7*first)*S for k in range(1, 29))
    old = {y for p, x, y in f if p[0:2] == ('D', 10) and p[3] == 'I'}
    assert len(old) == 6 and target in old
    assert all(abs(a[k-1]-target[k-1]) > 20*S for k in [12, 13] for a in old-{target})
    y20 = {y for _, _, y in f if y[0] == first*S}
    y26 = {y for _, _, y in f if y[0] == 46286*S}
    opts = {}
    for name, sy in [('20', y20), ('20or26', y20 | y26),
                     ('integral20', {y for y in y20 if not any(a % S for a in y)})]:
        for e in [0, 5, 10]:
            masks = [incidence(target, y, 28, 2*e*S) for y in sy-{target}]
            singles = [k for k in range(2, 29) if all(m & (1 << (k-2)) for m in masks)]
            pairs = [[i, j] for i, j in combinations(range(2, 29), 2)
                     if all(m & ((1 << (i-2)) | (1 << (j-2))) for m in masks)]
            no_axes = [p for p in pairs if all(k % 7 for k in p)]
            opts[name+'_'+str(e)] = dict(N=len(sy), bad=masks.count(0), singles=singles,
                                        count=len(pairs), first=pairs[:1],
                                        avoid_quarters=len(no_axes), first_off_axis=no_axes[:1])
    alt = sorted({(t[0]//S, t[1]//S, t[4]//S, t[6]//S) for t in y20
                  if t[4] == target[4] and t[6] == target[6]})
    assert len(alt) == 1
    assert opts['20_5']['count'] == 26
    return opts




def phase_sensitivity(f):
    # Post-hoc: add a free common offset to the displayed series,
    # fixed by a noiseless first reading. No change in the grid phase.
    first = 46280*S
    shapes = {tuple(v-y[0]+first for v in y) for p, x, y in f}
    t = tuple((k//7*324000+k%7*46280)*S for k in range(1, 29))
    assert t in shapes
    result = {'n': len(shapes), 'identical_parameters': sum(
        tuple(v-y[0]+first for v in y) == t for p, x, y in f)}
    for e in [0, 5, 10]:
        m = Counter(incidence(t, y, 28, 2*e*S) for y in shapes if t != y)
        bad = m.pop(0, 0)
        result[str(e)] = {'unseparated': bad, 'min_for_separable': solve_masks(m),
                          'miss_5_8': bad+sum(n for u, n in m.items()
                                              if not u & ((1 << 3) | (1 << 6)))}
    return result


def partitions_witness(f):
    t = tuple((k//7*324000+k%7*46280)*S for k in range(1, 29))
    y = {z for _, _, z in f if z[0] == 46280*S}
    left = sorted(z for z in y if abs(z[4]-t[4]) <= 10*S)
    assert len(left) == 4 and t in left
    out = [[v[k-1] for k in (2, 5, 7, 8, 12, 13, 14, 28)] for v in left]
    assert all(abs(z[7]-t[7]) > 10*S and abs(z[6]-t[6]) > 10*S for z in left if z != t)
    return out


def test_hitting():
    # Independent brute-force cross-check of the optimum, ties and lexicographic rule.
    rng = Random(441)
    for _ in range(30):
        cs = {rng.randrange(1, 256) for _ in range(25)}
        valid = [tuple(i+2 for i in range(8) if y & (1 << i))
                 for y in range(256) if all(y & m for m in cs)]
        n = min(map(len, valid))
        opt = sorted(t for t in valid if len(t) == n)
        assert solve_masks(cs) == [n, len(opt), list(opt[0])]


def checks(t):
    n = len(t)
    rng = Random(4400+n)
    o = list(range(n))
    rng.shuffle(o)
    s = tuple(t[i] for i in o)
    w = [b-a for a, b in zip((0,)+t, t)]
    rng.shuffle(w)
    alt = [FULL*i//(n+1) for i in range(1, n+1)]
    phase = rng.randrange(1, FULL)
    ctrl = {'label_permutation': s, 'width_permutation': tuple(accumulate(w)),
            'reverse': tuple(reversed(t)), 'rotate_one': t[1:]+t[:1],
            'random_phase': tuple((a+phase) % FULL for a in t),
            'halfturn': tuple((a+FULL//2) % FULL for a in t),
            'opposite': tuple((-a) % FULL for a in t), 'n_plus_1': alt}
    return {k: sum(a == b for a, b in zip(t[:-1], v[:-1]) if b is not None)
            for k, v in ctrl.items()}


def package(f, j, all_scores, ar, result):
    def rows():
        for tag, family in [('F', f), ('J', j)]:
            for i, (p, x, y) in enumerate(family):
                yield tag, i, json.dumps(p), digest([x]), digest([y]), *y

    def fibers():
        for tag, family in [('F', f), ('J', j)]:
            groups = defaultdict(lambda: defaultdict(list))
            for i, (p, x, y) in enumerate(family):
                groups[y][x].append(i)
            for y, by_x in groups.items():
                for x, idx in by_x.items():
                    yield (tag, digest([y]), digest([x]), len(by_x), len(idx),
                           ' '.join(map(str, idx)), *x)
    return {
        'candidate_maps.csv': (['family', 'id', 'parameters', 'latent', 'display'] +
                               ['Y'+str(k) for k in range(1, 29)], rows()),
        'arithmetic_operator_search.csv': (['domain', 'id', 'n', 'matches', 'L1_ticks',
                                            'miss_1_8', 'miss_later', 'code_bits'], all_scores),
        'condition_partition_search.csv': (['scope', 'dropped_slot', 'n', 'a', 'b',
                                             'kernel_size', 'bijective', 'preserves'], ar),
        'kernel_image_fibers.csv': (['family', 'display', 'latent', 'distinct_latent',
                                     'n_parameters_for_latent', 'ids'] +
                                    ['X'+str(k) for k in range(1, 29)], fibers()),
        'negative_controls.json': result['negative'],
        'isomorphism_certificate.json': result['affine'],
        'inverse_reconstruction.json': {k: result[k] for k in ('J', 'conditional', 'robustness', 'phase', 'survivors5_ticks')},
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    result = {'frozen': freeze(), 'status': 'EXHAUSTIVE_WITHIN_DECLARED_GRAMMAR',
              'target_status': 'PARTIAL_FACSIMILE_ROLE_OPEN'}
    assert result['frozen'] == FROZEN
    result['input_digest'] = digest([read_csv(DATA/'starts.csv'),
                                     read_csv(HERE/'xval011_a29_ext4_3'/'witnesses.csv'),
                                     json.loads((DATA/'registry.json').read_text(encoding='utf-8'))])
    # No source-specific inputs until both ordered vector hashes have passed.
    starts, ends, widths, old = table()
    tj = proof_j(starts, ends, widths, old)
    ref, sizes = prove_f()
    f, j = list(f_family()), list(j_family())
    records = read_csv(HERE/'xval011_a29_ext4_3'/'witnesses.csv')
    ar, sym = affine_controls(widths, sizes)
    result['affine'] = {'tests': len(ar), 'matches': sym}
    result['J'] = tj
    result['conditional'] = {str(a): cond(f, a) for a in F['condition']}
    result['robustness'] = pair_checks(f)
    result['phase'] = phase_sensitivity(f)
    result['survivors5_ticks'] = {'k': [2, 5, 7, 8, 12, 13, 14, 28], 'data': partitions_witness(f)}
    test_hitting()
    result['fit'], all_scores = {}, []
    for key in ['B', 'P', 'E27', 'G27', 'J28']:
        if key in ('B', 'P'):
            t = tuple(timings(r[key+'_end']) for r in records)
            typ = f
        else:
            t = ends[key][:-1]+(None,)  # omit imposed 360; zero not scored
            typ = j
        v, scores, ties = fit(key, typ, t)
        result['fit'][key] = v
        all_scores.extend(scores)
        if key in ('B', 'P'):
            v['ref_is_winner'] = any(y == ref for p, x, y in ties)
            v['ref_misses'] = [i for i, (a, b) in enumerate(zip(ref, t), 1)
                               if b is not None and a != b]
        else:
            assert v['hits'] == len(t)-1
            v['distinct_full_vectors'] = len(set(y for p, x, y in ties))
    result['negative'] = {'F26': checks(ref), 'J28': checks(ends['J28']),
                          'G27': checks(ends['G27']), 'closure': tj['controls']}
    result['score_rows'] = len(all_scores)
    result['reverse_alias'] = {'forced_26': sum(y == ref for _, x, y in f),
                               'error_arcsec_total': 24}
    for k, z in result['conditional'].items():
        for e in [0, 5]:
            dp = z['discriminators']['28'][str(e)]['target']
            if k == '46280':
                assert dp['min_for_separable'][:2] == [2, result['robustness']['20_'+str(e)]['count']]
    # All JSON keys normalized before checking the repository copy.
    result = json.loads(json.dumps(result))
    expected = DATA / 'metrics.json'
    if not expected.exists() or result != json.loads(expected.read_text(encoding='utf-8')):
        raise ValueError('metrics mismatch')
    print('4.4 verified. F, J, scored rows, affine checks:', len(f), len(j), len(all_scores), len(ar))
    if args.out:
        args.out.mkdir(parents=True, exist_ok=False)
        for name, data in package(f, j, all_scores, ar, result).items():
            path = args.out / name
            if name.endswith('.csv'):
                with path.open('w', newline='', encoding='utf-8') as h:
                    w = csv.writer(h)
                    header, entries = data
                    w.writerow(header)
                    for row in entries:
                        w.writerow([*row]+['']*(len(header)-len(row)))
            else:
                path.write_text(json.dumps(data, indent=2)+'\n', encoding='utf-8')
        (args.out/'run.log').write_text('PASS 4.4\n'+digest([result])+'\n', encoding='utf-8')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Do not run this audit with -O')
    main()