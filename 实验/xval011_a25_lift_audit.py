#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""XVAL-011-A25: audit all C5 affine involutions, C60 lifts, slot fibers and SCCs."""
from collections import Counter, deque
from pathlib import Path
import argparse, csv, subprocess, tempfile, os

ROOT = Path(os.environ.get("XVAL_ROOT", Path(__file__).resolve().parents[1]))
A = (1, 1, 1, -1)
P1 = (1, -1, 0, 0)
P0 = (0, 0, -1, 1)

def ident(n): return (1, 0, 0, 1)
def mm(a, b, n):
    return tuple(sum(a[2*i+k] * b[2*k+j] for k in range(2)) % n
                 for i in range(2) for j in range(2))
def mv(a, x, n):
    return tuple(sum(a[2*i+k] * x[k] for k in range(2)) % n for i in range(2))
def apply_aff(m, v, x, n):
    z = mv(m, x, n)
    return ((z[0] + v[0]) % n, (z[1] + v[1]) % n)
def crt_t(c, b):
    return next(t for t in range(60) if t % 12 == c and t % 5 == b)
def class_params(k):
    return (1, 0) if k == 0 else (4, k - 1)
def lift(c, k):
    a, b = class_params(k)
    return (11 if a == 1 else 59), crt_t(c, b)
def slot(i): return (i // 2) % 15

def audit_lifts():
    fiber_hist = Counter(); by_class = {}; a8_hist = Counter(); fixed_hist = Counter()
    for k in range(6):
        a5, b5 = class_params(k)
        single = two = 0
        for c in range(12):
            alpha, t = lift(c, k)
            fixed = 0
            for i in range(60):
                z = (alpha * i + t) % 60
                assert (alpha * z + t) % 60 == i
                assert z % 12 == (c - i) % 12
                assert z % 5 == (a5 * (i % 5) + b5) % 5
                fixed += (z == i)
                lhs = (16 * z) % 60
                rhs = (alpha * ((16 * i) % 60) + t) % 60
                assert (lhs - rhs) % 60 == (15 * c) % 60
            expected_fixed = (10 if k == 0 else 2) if c % 2 == 0 else 0
            assert fixed == expected_fixed
            fixed_hist[fixed] += 1
            a8_hist[(c % 4, (15 * c) % 60)] += 1
            for r in range(15):
                outs = set()
                for eps in range(2):
                    for eta in range(2):
                        i = 2*r + eps + 30*eta
                        z = (alpha*i + t) % 60
                        out = slot(z); outs.add(out)
                        if k == 0:
                            assert out == (11*r + (t + 11*eps)//2) % 15
                        else:
                            assert out == ((t - 2*r - eps)//2) % 15
                fiber_hist[len(outs)] += 1
                if len(outs) == 1: single += 1
                else: two += 1
        by_class[k] = {"single_valued_slots": single, "two_valued_slots": two}
    assert fiber_hist == {1: 450, 2: 630}
    assert by_class[0] == {"single_valued_slots": 0, "two_valued_slots": 180}
    for k in range(1, 6):
        assert by_class[k] == {"single_valued_slots": 90, "two_valued_slots": 90}
    assert a8_hist == {(0,0):18, (1,15):18, (2,30):18, (3,45):18}
    assert fixed_hist == {10: 6, 2: 30, 0: 36}
    return by_class

def affine5_group(k1, k2):
    a1, b1 = class_params(k1); a2, b2 = class_params(k2)
    gens = [(tuple(x % 5 for x in A), (0, 0)),
            ((a1, 0, 0, 1), (b1, 0)),
            ((1, 0, 0, a2), (0, b2))]
    start = (ident(5), (0, 0)); seen = {start}; q = deque([start])
    while q:
        m, v = q.popleft()
        for gm, gv in gens:
            nm = mm(gm, m, 5); z = mv(gm, v, 5)
            nv = ((z[0] + gv[0]) % 5, (z[1] + gv[1]) % 5)
            t = (nm, nv)
            if t not in seen: seen.add(t); q.append(t)
    unseen = set((x, y) for x in range(5) for y in range(5)); orbit_sizes = []
    while unseen:
        x = min(unseen); orb = set()
        for m, v in seen:
            z = mv(m, x, 5)
            orb.add(((z[0]+v[0])%5, (z[1]+v[1])%5))
        unseen -= orb; orbit_sizes.append(len(orb))
    return len(seen), sorted(orbit_sizes)

def gens_n(k1, k2, n, section=None):
    a1, b1 = class_params(k1); a2, b2 = class_params(k2)
    alpha1 = 11 if a1 == 1 else 59
    alpha2 = 11 if a2 == 1 else 59
    gs = [(tuple(x % n for x in A), (0, 0), "A")]
    for c in range(12):
        t = crt_t(c, b1) % n
        gs.append(((alpha1 % n, 0, 0, 1), (t, 0), "R1"))
    for c in range(12):
        t = crt_t(c, b2) % n
        gs.append(((1, 0, 0, alpha2 % n), (0, t), "R2"))
    if section == "P1": gs.append((tuple(x % n for x in P1), (0,0), "P1"))
    if section == "P0": gs.append((tuple(x % n for x in P0), (0,0), "P0"))
    return gs

def scc_hist(k1, k2, n, section=None):
    N = n*n; gs = gens_n(k1, k2, n, section)
    adj = [[] for _ in range(N)]; rev = [[] for _ in range(N)]
    for x in range(n):
        for y in range(n):
            i = x*n+y
            for m, v, _ in gs:
                z = apply_aff(m, v, (x,y), n); j = z[0]*n+z[1]
                adj[i].append(j); rev[j].append(i)
    seen = bytearray(N); finish = []
    for root in range(N):
        if seen[root]: continue
        seen[root] = 1; st = [(root, 0)]
        while st:
            x, k = st[-1]
            if k < len(adj[x]):
                y = adj[x][k]; st[-1] = (x, k+1)
                if not seen[y]: seen[y] = 1; st.append((y,0))
            else: finish.append(x); st.pop()
    seen = bytearray(N); hist = Counter()
    for root in reversed(finish):
        if seen[root]: continue
        seen[root] = 1; st = [root]; size = 0
        while st:
            x = st.pop(); size += 1
            for y in rev[x]:
                if not seen[y]: seen[y] = 1; st.append(y)
        hist[size] += 1
    return dict(sorted(hist.items()))

def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f: return list(csv.DictReader(f))

def audit_tables(run_cpp=False):
    sem_path = ROOT / "研究整理/xval011_a25_pair_semigroup.csv"
    c15_path = ROOT / "研究整理/xval011_a25_c15_group.csv"
    sem = read_csv(sem_path); c15 = read_csv(c15_path)
    assert len(sem) == len(c15) == 36
    for row in sem:
        size = int(row["semigroup_size"])
        ranks = sum(int(row[f"rank{r}"]) for r in (225,450,900,1800,3600))
        assert size == ranks
        assert int(row["idempotents_rank225"]) == 16
        assert int(row["idempotents_rank3600"]) == 1
        assert int(row["unit_group_order"]) == 576
    if run_cpp:
        cpp = ROOT / "实验/xval011_a25_semigroup_enum.cpp"
        with tempfile.TemporaryDirectory() as td:
            exe = Path(td) / "a25_enum"
            subprocess.run(["g++", "-O3", "-std=c++17", str(cpp), "-o", str(exe)], check=True)
            out60 = subprocess.check_output([str(exe)], text=True)
            out15 = subprocess.check_output([str(exe), "--c15"], text=True)
        def csv_rows(s): return list(csv.DictReader(s.splitlines()))
        got60, got15 = csv_rows(out60), csv_rows(out15)
        assert len(got60) == len(got15) == 36
        for a, b in zip(got60, sem):
            for key in ("class_y","class_d","semigroup_size","rank225","rank450","rank900","rank1800","rank3600","idempotents_rank225","idempotents_rank3600"):
                assert a[key] == b[key], (key,a,b)
        for a, b in zip(got15, c15):
            for key in ("class_y","class_d","group_order"):
                assert a[key] == b[key], (key,a,b)
    return sem, c15

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-cpp", action="store_true", help="compile and rerun both 36-class C++17 enumerators")
    args = ap.parse_args()
    audit_lifts()
    sem, c15 = audit_tables(args.run_cpp)
    scc_categories = Counter(); c15_categories = Counter()
    for k1 in range(6):
        for k2 in range(6):
            g5, orbs5 = affine5_group(k1,k2)
            if (k1,k2)==(0,0): assert (g5,orbs5)==(8,[1,8,8,8])
            elif k1<=1 and k2<=1: assert (g5,orbs5)==(32,[1,8,16])
            else: assert (g5,orbs5)==(800,[25])
            h60 = scc_hist(k1,k2,60)
            h60p1 = scc_hist(k1,k2,60,"P1")
            h60p0 = scc_hist(k1,k2,60,"P0")
            h15 = scc_hist(k1,k2,15)
            assert h60 == h60p1 == h60p0
            if (k1,k2)==(0,0):
                assert h60 == {144:1,1152:3}; assert h15 == {9:1,72:3}
            elif k1<=1 and k2<=1:
                assert h60 == {144:1,1152:1,2304:1}; assert h15 == {9:1,72:1,144:1}
            else:
                assert h60 == {3600:1}; assert h15 == {225:1}
            scc_categories[tuple(h60.items())] += 1
            c15_categories[tuple(h15.items())] += 1
    lifts = [(k,c,*lift(c,k)) for k in range(6) for c in range(12)]
    counts = Counter()
    for k1,c1,a1,t1 in lifts:
        for k2,c2,a2,t2 in lifts:
            if a1 == a2: counts["q_descends"] += 1
            if a1 == a2 and t1 == 0 and t2 == 0: counts["commutes_A15"] += 1
            if a1 == a2 and t2 == 0: counts["commutes_P1"] += 1
            if a1 == a2 and t1 == 0: counts["commutes_P0"] += 1
            if c1 % 4 == 0 and c2 % 4 == 0: counts["commutes_A8"] += 1
    assert counts == {"q_descends":3744,"commutes_A15":2,"commutes_P1":72,"commutes_P0":72,"commutes_A8":324}
    print("XVAL-011-A25 PASS", {"lifts":72,"pair_classes":36,"slot_fibers":{1:450,2:630},
          "compatibility":dict(counts),"C60_SCC_classes":dict(scc_categories),
          "C15_SCC_classes":dict(c15_categories),"semigroup_rows":len(sem),
          "C15_group_rows":len(c15),"run_cpp":args.run_cpp})

if __name__ == "__main__": main()
