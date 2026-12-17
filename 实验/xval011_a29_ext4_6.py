"""Reconstruct J28 widths without inferring a source's rounding or coordinates.

All independent offsets are integer ticks of 1/60 arcsec unless otherwise stated.
An interval certificate represents every choice for the third width, even empty
intervals. No bound on X other than exact closure and positivity.
"""
import argparse
import csv
import hashlib
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import accumulate, combinations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HERE = ROOT / 'xval011_a29_ext4_6'
CONFIG = HERE / 'exhaustive_search_config.json'
C = json.loads(CONFIG.read_text(encoding='utf-8'))
J = ROOT / 'xval011_a29_ext4_4' / 'starts.csv'
H = ROOT / 'xval011_a29_ext4_5' / 'exhaustive_search_config.json'
K = C['ticks_per_second']
MODES = C['major_rounding']
W = C['class_width_seconds']
TURN = C['closure']
LO, HI = C['offset_ticks_inclusive']
AXES = range(LO, HI+1)
X = C['x_after']
TYPES = [i-1 for i in json.loads(H.read_text(encoding='utf-8'))['halfUnits']]
TYPES.insert(X, 3)
COUNTS = C['counts']
COEF = [(1,0,0),(0,1,0),(0,0,1),tuple(-n for n in COUNTS)]
A = (30,0,-30)
B = (0,0,0)


def dot(p,t):
    return p[0]*t[0]+p[1]*t[1]+p[2]*t[2]


def parse(v):
    return sum(int(a)*u for a,u in zip(v.split(':'),[3600,60,1]))


with J.open(encoding='utf-8-sig', newline='') as f:
    ROWS = list(csv.DictReader(f))
LABEL = [r['row'] for r in ROWS]
BASE = [parse(r['J28_start']) for r in ROWS]+[TURN]
WIDTH = [b-a for a,b in zip(BASE,BASE[1:])]
P = [B]
for ix in TYPES:
    P.append(tuple(x+y for x,y in zip(P[-1],COEF[ix])))


def check_inputs():
    assert len(WIDTH) == len(TYPES) == 28 and BASE[0] == 0
    assert [TYPES.count(i) for i in range(3)] == COUNTS
    assert LABEL == list(map(str,range(1,22)))+['X']+list(map(str,range(22,28)))
    assert WIDTH == [(W+[TURN-dot(COUNTS,W)])[t] for t in TYPES]
    assert all(w == sum(parse(a) for a in r['J28_pieces'].split('+'))
               for w,r in zip(WIDTH,ROWS))
    assert P[-1] == B and min(WIDTH)*K > sum(COUNTS)*max(-LO,HI)


def quant(p,d,mode):
    """Round p/d to units of the requested grid, also at signed ties."""
    q,r = divmod(p,d)
    if mode == 'D':
        return q
    if mode == 'U':
        return q + (r != 0)
    if mode == 'N':
        return q + (2*r >= d)
    if mode == 'E':
        return q + (2*r > d or (2*r == d and q%2 == 1))
    raise ValueError(mode)


def cell(y,mode):
    h = K//2
    t = y%2
    return dict(D=(0,K-1), U=(1-K,0), N=(-h,h-1), E=(t-h,h-t))[mode]


def inverse():
    """Exact projection in l for fixed (s,m) using closed integer cells."""
    for mode in MODES:
        slabs = [(*p,*cell(y,mode)) for y,p in zip(BASE[1:-1],P[1:-1])]
        for s,m in product(AXES,repeat=2):
            lo,hi = LO,HI
            for a,b,c,left,right in slabs:
                z = a*s + b*m
                if c == 0:
                    if not left <= z <= right:
                        lo,hi = 1,0
                        break
                else:
                    if c < 0:
                        lower,upper,k = z-right,z-left,-c
                    else:
                        lower,upper,k = left-z,right-z,c
                    lo,hi = max(lo,-((-lower)//k)), min(hi,upper//k)
                    if lo > hi:
                        break
            yield mode,s,m,lo,hi


def unpack(entries):
    models = {k:[] for k in MODES}
    for k,s,m,lo,hi in entries:
        models[k].extend((s,m,l) for l in range(lo,hi+1))
    return models


def forward(t):
    """Independent reconstruction by adding widths, including X."""
    w = [v*K+z for v,z in zip(W,t)]
    w.append(TURN*K-dot(COUNTS,w))
    return list(accumulate((w[k] for k in TYPES),initial=0))


def consistent(t,mode):
    return [quant(z,K,mode) for z in forward(t)] == BASE


def interior(t,n):
    return [(n-j)*l+j*r for l,r in zip(t,t[1:]) for j in range(1,n)]


def code(mode,t,n,g):
    return tuple(quant(u,n*g,mode) for u in interior(forward(t),n))


def exact_cell(y,k):
    """Closure endpoints, with membership flags. Units are arcseconds."""
    h = F(1,2)
    both = y%2 == 0
    return {'D':(0,1,True,False), 'U':(-1,0,False,True),
            'N':(-h,h,True,False), 'E':(-h,h,both,both)}[k]


def ratio_intervals():
    """No grid. Project exact 1:2:3 hypothesis onto m - 47435 arcsec."""
    intervals = {}
    for k in MODES:
        iv = []
        for p,y in zip(P[1:-1],BASE[1:-1]):
            a,b,left,right = exact_cell(y,k)
            slope = F(dot(p,(1,2,3)),2)
            base = F(dot(p,A),K)
            assert slope
            lo,hi = (a-base)/slope,(b-base)/slope
            iv.append((lo,hi,left,right) if slope>0 else (hi,lo,right,left))
        intervals[k] = iv
    return intervals


def intersect(iv):
    lo = max(r[0] for r in iv)
    hi = min(r[1] for r in iv)
    left = all(r[2] for r in iv if r[0] == lo)
    right = all(r[3] for r in iv if r[1] == hi)
    if hi < lo or (hi == lo and not (left and right)):
        return None
    return [str(lo),str(hi),left,right]


def ratio_witnesses():
    # For the floor, delta=0 needs active slopes of both signs at zero error.
    # 'N' needs both signs at half error in order to exclude a neighbourhood.
    # Thus at least 4 observations. Cross-check by exact subset enumeration.
    iv = ratio_intervals()
    totals = []
    for n in range(1,5):
        hit = []
        for sub in combinations(range(27),n):
            if intersect([iv['D'][i] for i in sub]) != ['0','0',True,True]:
                continue
            if not any(intersect([iv[k][i] for i in sub]) for k in 'UNE'):
                hit.append([i+1 for i in sub])
        totals.append(len(hit))
    return {k:intersect(v) for k,v in iv.items()}, totals,hit


def cross(a,b):
    return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))


def hull():
    """Vertices for the common CLOSED relaxation of N and E, in arcsec.

    All inequalities are |p.t| <= 1/2. The origin is strictly feasible.
    With independent normals at 1,2,4 the region is bounded. Keep the
    cells open at excluded ties separately, also along edges and faces.
    """
    normals = sorted({tuple(u*x for x in p) for p in P[1:-1] for u in [-1,1]})
    pts = set()
    for p,q,r in combinations(normals,3):
        a,b,c = cross(q,r),cross(r,p),cross(p,q)
        d = dot(p,a)
        if not d:
            continue
        v = tuple(x+y+z for x,y,z in zip(a,b,c))
        if all(abs(dot(n,v)) <= abs(d) for n in P[1:-1]):
            pts.add(tuple(F(x,2*d) for x in v))
    return sorted(pts)


def feasible(t,k):
    for p,y in zip(P[1:-1],BASE[1:-1]):
        e = dot(p,t)
        a,b,l,r = exact_cell(y,k)
        if not ((e>a or e==a and l) and (e<b or e==b and r)):
            return False
    return True


def extrema(vertices):
    result = {}
    for desc,p in zip(['s','m','l','x'],COEF):
        bound = max(dot(v,p) for v in vertices)
        # A face meets a partially open polytope iff its vertex barycentre does.
        sides = []
        for h in [-bound,bound]:
            pts = [v for v in vertices if dot(v,p) == h]
            mid = tuple(sum(c)/len(pts) for c in zip(*pts))
            sides.append([str(h),feasible(mid,'N'),feasible(mid,'E')])
        result[desc] = sides
    return result


def breaks(n,g):
    """Continuous D-family. t = excess of short arc over 23717, in seconds."""
    stem = interior(BASE,n)
    rise = interior([p[0]-p[2] for p in P],n)
    cuts = {F(0),F(1)}
    for y,a in zip(stem,rise):
        assert 0 <= a <= n
        den = n*g
        for q in range(y*K//den+1, (y+a)*K//den+1):
            cuts.add(F(q*den-y*K,a*K))
    return sorted(cuts)


def locate(cuts,x):
    return next((lo,hi) for lo,hi in zip(cuts,cuts[1:]) if lo <= x < hi)


def design():
    # Post-hoc extension includes denominators omitted by the fixed list.
    def detect(n):
        xs = code('D',A,n,K)
        ys = code('D',(31,0,-31),n,K)
        return [[LABEL[j//(n-1)],j%(n-1)+1,x,y]
                for j,(x,y) in enumerate(zip(xs,ys)) if x != y]
    first = next(n for n in range(2,62) if detect(n))
    return {'first_split_30_31':first,'locations':detect(first),
            'through_30':[str(x) for x in locate(sorted(set().union(
                *(breaks(n,K) for n in range(2,31)))),F(1,2))]}


def partitions(params,out):
    """Refine exact equivalence classes in each row across all models.

    Labels are interned tuples, never truncated hashes. Identical prefix
    IDs plus identical new block IDs imply identical full prefixes. The
    four modes share the same interner. Retain inverse class membership.
    """
    groups = [(k,t) for k,ts in params.items() for t in ts]
    a,b = groups.index(('D',A)),groups.index(('D',B))
    ids = range(len(groups))
    residual = [[dot(p,t) for p in P] for k,t in groups]
    blocks = []
    for j in range(28):
        obs = [(k,r[j],r[j+1]) for (k,t),r in zip(groups,residual)]
        uniq = {z:i for i,z in enumerate(sorted(set(obs)))}
        blocks.append((list(uniq),[uniq[z] for z in obs]))
    grids = C['interior_grids_ticks']
    cumulative = {g:[0]*len(groups) for g in grids}
    modes = {m:[i for i,(k,t) in enumerate(groups) if k==m] for m in MODES}
    report, observed = {},{}
    for n in C['interior_parts']:
        states = [[0]*len(groups) for g in grids]
        # Row codes depend only on the base start parity, base width, mode
        # and adjacent residuals. Reuse identical blocks between rows.
        cache = {}
        for j,(local,ix) in enumerate(blocks):
            key = (BASE[j]%2,WIDTH[j])
            mem,enc = cache.setdefault(key,({},[{} for g in grids]))
            codes = []
            for z in local:
                if z not in mem:
                    k,l,r = z
                    start = key[0]*K+l
                    delta = key[1]*K+r-l
                    nums = range(n*start+delta,n*(start+delta),delta)
                    values = []
                    for g,reg in zip(grids,enc):
                        row = tuple(quant(u,n*g,k) for u in nums)
                        values.append(reg.setdefault(row,len(reg)))
                    mem[z] = tuple(values)
                codes.append(mem[z])
            for h,old in enumerate(states):
                pair = {}
                v = [r[h] for r in codes]
                states[h] = [pair.setdefault((u,v[t]),len(pair)) for u,t in zip(old,ix)]
        for g,seq in zip(grids,states):
            tag = f'{n}/{g}'
            cache2 = {}
            cumulative[g] = [cache2.setdefault(pair,len(cache2))
                             for pair in zip(cumulative[g],seq)]
            cuts = breaks(n,g)
            assert len({seq[i] for i in modes['D']}) == len(
                {locate(cuts,F(t[0],K)) for t in params['D']})
            lo,hi = locate(cuts,F(1,2))
            row = [len(set(seq)),seq.count(seq[a]),seq.count(seq[b]),
                   len(cuts)-1,str(lo),str(hi)]
            for k,entries in modes.items():
                hist = Counter(seq[i] for i in entries)
                row += [len(hist),max(hist.values()),hist[seq[a]],hist[seq[b]]]
            report[tag] = row
            if n == 4:
                observed[g] = seq
            if out:
                # One record per candidate id. See candidate_maps.csv for the inverse.
                (out/f'partition_n{n}_g{g}.txt').write_bytes(
                    ('\n'.join(map(str,seq))+'\n').encode())
                write_csv(out,f'cuts_n{n}_g{g}.csv',['start','end_open'],
                          zip(cuts,cuts[1:]))
    joint = {}
    for g,seq in cumulative.items():
        allcuts = sorted(set().union(*(breaks(n,g) for n in C['interior_parts'])))
        joint[str(g)] = dict(classes=len(set(seq)), D_classes=len({seq[i] for i in modes['D']}),
                            D_A_interval=list(map(str,locate(allcuts,F(1,2)))),
                            same_A=[list(groups[i]) for i in ids if seq[i]==seq[a]],
                            same_B_count=seq.count(seq[b]))
    return report,joint,observed


def quarter(params,observed,out):
    """Recheck class identities by direct, uncached evaluation, including ties."""
    groups = [(k,t) for k,ts in params.items() for t in ts]
    subsets = {'2_3/4':[5],'3_1/2':[7],'both':[5,7],'old_1_3_7_11':[0,2,5,8]}
    ref = interior(forward(A),4)
    result = {}
    for g,seq in observed.items():
        lookup = {}
        same = [set() for _ in ref]
        matches = dict.fromkeys(subsets,0)
        direct = code('D',A,4,g)
        counts = [0]*84
        for (k,t),idx in zip(groups,seq):
            v = code(k,t,4,g)
            assert lookup.setdefault(v,idx) == idx
            for name,sub in subsets.items():
                matches[name] += all(v[i]==direct[i] for i in sub)
            for i,(y,w) in enumerate(zip(v,direct)):
                if y==w:
                    counts[i] += 1
                    same[i].add(t)
        assert len(lookup) == len(set(seq))
        best = min(counts)
        result[str(g)] = dict(same_A=matches,best=best,
            best_k=[i//3*4+i%3+1 for i,num in enumerate(counts) if num==best],
            widths_mid=len(same[7]),widths_2_3=len(same[5]))
        if out:
            write_csv(out,f'observation_g{g}.csv',['label','quarter','A_exact','A_display','pairs','widths'],
                ((LABEL[i//3],i%3+1,F(x,4*K),F(direct[i]*g,K),counts[i],len(same[i]))
                 for i,x in enumerate(ref)))
    # When the displayed value is an exact input rather than a quantized reading.
    result['exact_midpoint'] = [[k,t] for k,t in groups if
        interior(forward(t),4)[7] == ref[7]]
    return result


def write_csv(folder,name,header,lines):
    with (folder/name).open('w',newline='',encoding='utf-8') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow(header)
        w.writerows(lines)


def bias_range():
    """Eliminate one common additive bias analytically, still at 1:2:3.

    For a fixed mean offset d, all allowed translations form one interval.
    Every pair of residuals must be within 1 arcsecond. At span exactly 1,
    only half-even can work, with even targets at both edges.
    """
    r = [(F(dot(p,A),K),F(dot(p,(1,2,3)),2)) for p in P]
    bounds = [(F(1-x+a,y-b),i,j) for i,(x,y) in enumerate(r)
              for j,(a,b) in enumerate(r) if y!=b]
    sides = [max(t for t in bounds if t[0]<0),min(t for t in bounds if t[0]>0)]
    def shift(d,k):
        iv = []
        for (x,s),v in zip(r,BASE):
            a,b,l,h = exact_cell(v,k)
            iv.append((a-x-s*d,b-x-s*d,l,h))
        return intersect(iv)
    return {'delta_limits_and_indices':[[str(d),i,j,shift(d,'E')] for d,i,j in sides],
            'shift_at_zero':{k:shift(0,k) for k in MODES}}


def minimum_marks(params):
    """Find shortest subset having the same inverse as all 84 D(A) displays."""
    x = code('D',A,4,K)
    rows = [code(k,t,4,K) for k,ts in params.items() for t in ts]
    # One byte per row, so bit_count is the cardinality.
    bits = [int.from_bytes(bytes(r[i]==v for r in rows),'little') for i,v in enumerate(x)]
    full = bits[0]
    for b in bits:
        full &= b
    def match(sub):
        v = bits[sub[0]]
        for i in sub[1:]:
            v &= bits[i]
        return v == full
    for size in (1,2,3):
        hits = [[i//3*4+i%3+1 for i in q]
                for q in combinations(range(84),size) if match(q)]
        if hits:
            return full.bit_count(),hits
    raise AssertionError('expected a witness in three or fewer readings')


def real_mean(reg):
    v = reg['V']
    return F(TURN*v['lunar'],v['risings']-v['solar'])


def weigh(m):
    return [m/2,m,3*m/2,TURN-27*m]


def checks(params,reg):
    unique = sorted(set().union(*params.values()))
    m = real_mean(reg)
    per_mode = {}
    for k,vs in params.items():
        short = {t for t in vs if 2*t[0] == 60+t[1]}
        long = {t for t in vs if 2*t[2] == -60+3*t[1]}
        per_mode[k] = [len(short),len(long),len(short & long)]
    blocks = [interior(forward(t),4) for t in unique]
    midpoint = {str(g):[sum(quant(r[7],4*g,k)==94870*K//g for r in blocks)
                         for k in MODES] for g in C['interior_grids_ticks']}
    # Displayed width, difference of displayed cumulative ends, and total.
    prose = reg['J']['summary_seconds']
    predicted = [int(x) for x in weigh(F(W[1]))]
    assert predicted == prose and reg['J']['summary_total'] == W[1]*27
    common = [F(BASE[i]) + F(dot(p,A),K)+F(dot(p,(1,2,3)),2)*(m-W[1])
              for i,p in enumerate(P)]
    matches = {k:sum(quant(y.numerator,y.denominator,k)==v
                  for y,v in zip(common[1:-1],BASE[1:-1])) for k in MODES}
    assert [int(F(v,K)) for v in forward(A)] == BASE
    return dict(ratio_counts=per_mode,midpoint_independent_rounding=midpoint,
        floor_widths=predicted,shortfall_prose=TURN-dot(COUNTS,prose)-prose[3],
        long_by_endpoint_difference=sorted({WIDTH[i] for i,v in enumerate(TYPES) if v==2}),
        mean_offset=str(m-W[1]),V_exact_fit_of_27=matches,
        V_widths=list(map(str,weigh(m))),
        endpoint_first_quarters_unique=len({tuple(quant(u,4,'D') for u in
           interior([quant(v,K,k) for v in forward(t)],4))
           for k,vs in params.items() for t in vs}))


def phase_score(arcs,stars,turn):
    """Exact circular sweep over common phase. Arcs [a,b), sign positive."""
    events = defaultdict(int)
    before = 0
    for (l,r),s in zip(arcs,stars):
        a,b = (l-s)%turn,(r-s)%turn
        before += a>b
        events[a] += 1
        events[b] -= 1
    zero = before + events.pop(0,0)
    best = cur = zero
    off = 0
    for ix in sorted(events):
        cur += events[ix]
        if cur > best:
            best,off = cur,ix
    assert cur == before
    return zero,best,off


def half_arcs(spans):
    # v.10. Positions follow original labels, never include X.
    assert len(spans) == 27
    windows = []
    for i,(l,r) in enumerate(spans):
        h = ((i+1)%27)  # Revati = 0, Asvini = 1
        shift = 0 if h<6 else 1 if h<18 else 2
        assert (r-l)%4==0
        a = l+(r-l)//4*shift
        windows.append((a,a+(r-l)//2))
    return windows


def conjunction(reg,out):
    """Post-reading coordinate mismatch check. No physical identification.

    Delete any one of 28; exhaust all 27*phi(27) affine permutations, both
    angle directions, all shared translations. A phase jump per row is forbidden.
    Compare separately the named order (0-based affine identity; delete X).
    """
    pol = reg['V']['polar_sign_deg']
    stars = [i*108000+int(x*3600) for i,seq in enumerate(pol) for x in seq]
    assert len(stars)==28 and stars[-1]==TURN
    m = real_mean(reg)
    cut = [parse(r['G27_start']) for r in ROWS if r['row']!='X']+[TURN]
    systems = {'E27':[48000*i for i in range(28)],'G27':cut,
               'J_A':[F(x,K) for x in forward(A)],'J_B':BASE,
               'V_ratio':list(accumulate([weigh(m)[i] for i in TYPES],initial=0))}
    summary = {}
    for key,points in systems.items():
        k = 4*math.lcm(*(v.denominator for v in points))
        pts = [int(v*k) for v in points]
        spans = [(a,b) for j,(a,b) in enumerate(zip(pts,pts[1:]))
                 if len(points)==28 or j!=X]
        windows = half_arcs(spans)
        ring = TURN*k
        named = [v*k for j,v in enumerate(stars) if j!=X]
        direct = phase_score(windows,named,ring)
        assert direct[0] == sum(l<=s<r for (l,r),s in zip(windows,named))
        closed = sum((l<=s<=r) for (l,r),s in zip(windows,named))
        outer = phase_score(spans,named,ring)
        u = [i for i in range(27) if math.gcd(i,27)==1]
        trials = []
        for delete in range(28):
            raw = [v*k for j,v in enumerate(stars) if j!=delete]
            for a,b in product(u,range(27)):
                select = [raw[(a*i+b)%27] for i in range(27)]
                for sign in (1,-1):
                    subset = select if sign==1 else [-x for x in select]
                    h,j,d = phase_score(windows,subset,ring)
                    trials.append([delete+1,a,b,sign,h,j,d])
        best = max(r[5] for r in trials)
        hit = [r for r in trials if r[5]==best]
        permitted = [r[5] for r in trials if r[1:4]==[1,0,1]]
        summary[key] = dict(fixed=direct[0],closed=closed,shift=direct[1],
            phase=str(F(direct[2],k)),whole=[*outer[:2]],delete_best=max(permitted),
            all_affine_best=best,multiplicity=len(hit),witness=hit[0],
            ticks_per_second=k,trial_count=len(trials))
        if out:
            write_csv(out,'affine_'+key+'.csv',
                ['delete1','mult','offset0','sense','fixed','best','one_phase_ticks'],trials)
            write_csv(out,'windows_'+key+'.csv',['label','polar','lo','hi','hit_at_zero'],
                ((i+1,F(s,k),F(l,k),F(r,k),int(l<=s<r))
                 for i,((l,r),s) in enumerate(zip(windows,named))))
    return summary


def digest(f):
    return hashlib.sha256(f.read_bytes().replace(b'\r\n',b'\n')).hexdigest()


def sources():
    data = json.loads((HERE/'registry.json').read_text(encoding='utf-8'))
    earlier = json.loads((H.parent/'registry.json').read_text(encoding='utf-8'))
    for field in ['risings','solar','lunar']:
        data['V'][field] = earlier['V'][field]
    return data


def run(out):
    check_inputs()
    reg = sources()
    assert C['base'] == reg['parent']
    out.mkdir(parents=True,exist_ok=False)
    entries = list(inverse())
    write_csv(out,'arithmetic_operator_search.csv',['mode','s','m','l_min','l_max'],entries)
    models = unpack(entries)
    groups = [(k,t) for k,ts in models.items() for t in ts]
    assert all(consistent(t,k) for k,t in groups)
    write_csv(out,'candidate_maps.csv',['id','mode','s','m','l','x','fits_ratio'],
              ((i,k,*t,-dot(t,COUNTS),int(2*t[0]==K+t[1] and 2*t[2]==3*t[1]-K))
               for i,(k,t) in enumerate(groups)))
    h = hull()
    write_csv(out,'nearest_closed_vertices.csv',['s','m','l','N','E'],
              ((*p,int(feasible(p,'N')),int(feasible(p,'E'))) for p in h))
    write_csv(out,'slabs.csv',['index','target','s','m','l','mode','lower','upper','incl_lo','incl_hi'],
              ((i,y,*p,k,*exact_cell(y,k)) for i,(y,p) in
               enumerate(zip(BASE[1:-1],P[1:-1]),1) for k in MODES))
    ratios,counts,hits = ratio_witnesses()
    write_csv(out,'ratio_witnesses.csv',['end1','end2','end3','end4'],hits)
    goal,triples = minimum_marks(models)
    write_csv(out,'quarter_witnesses.csv',['k1','k2','k3'],triples)
    print('Complete inverse, continuous cells and witnesses checked.',flush=True)
    scores,joint,observed = partitions(models,out)
    fields = ['distinct','pairs_A','pairs_B','D_continuous_classes','D_A_start','D_A_end_open']
    fields += [k+'_'+s for k in MODES for s in ['distinct','max_fiber','pairs_A','pairs_B']]
    write_csv(out,'condition_partition_search.csv',['parts/grid_ticks',*fields],
              ([key,*v] for key,v in scores.items()))
    write_csv(out,'kernel_image_fibers.csv',['n/grid','class_id','size'],
        ((f'4/{g}',idx,count) for g,v in observed.items()
         for idx,count in sorted(Counter(v).items())))
    q = quarter(models,observed,out)
    print('All 42 partition comparisons and independent quarter check complete.',flush=True)
    controls = checks(models,reg)
    print('Running polar-position negative controls.',flush=True)
    windows = conjunction(reg,out)
    certificate = dict(ratio_delta=ratios,ratio_witnesses_n1_to_n4=counts,
                       shortest_example=[1,3,26,27], example_present=[1,3,26,27] in hits,
                       offset=bias_range(),vertices=len(h),closed_hull_limits=extrema(h))
    assert certificate['example_present']
    result = dict(input_sha256_lf={str(f.relative_to(ROOT).as_posix()):digest(f) for f in
              [CONFIG,H,J,H.parent/'registry.json',HERE/'registry.json']},
              search_space=len(MODES)*len(AXES)**3, survivors=len(groups),
              distinct_widths=len(set().union(*models.values())),
              by_mode={k:len(v) for k,v in models.items()},continuous=certificate,
              controls=controls,quarter=q, shortest_full_D_A_quarter_subset=dict(
                  size=len(triples[0]),first=triples[0],count=len(triples),remaining=goal),
              column_names=fields, rows=scores, joint=joint, posthoc=design(), polar=windows)
    for file,data in [('isomorphism_certificate',certificate),('negative_controls',controls),
                      ('inverse_reconstruction',joint),('metrics',result)]:
        (out/(file+'.json')).write_bytes((json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode())
    actual = json.loads((out/'metrics.json').read_text(encoding='utf-8'))
    gold = HERE/'metrics.json'
    if gold.exists() and actual != json.loads(gold.read_text(encoding='utf-8')):
        raise ValueError('Mismatch against checked-in metrics')
    print('Verified against committed metrics.' if gold.exists() else 'First run, metrics generated.')
    print('space',result['search_space'],'survivors',len(groups),'unique widths',result['distinct_widths'])
    return actual


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--out',type=Path,required=True)
    run(cli.parse_args().out)
