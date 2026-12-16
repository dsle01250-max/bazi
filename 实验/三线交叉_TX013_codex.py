"""作者：Codex。TX013 joint horizon support; archived projections plus direct witnesses."""
import argparse
import csv
import hashlib
import io
import json
import math
from collections import Counter
from pathlib import Path

HOME = Path(__file__).resolve().parents[1] / "研究整理/三线交叉_codex"
PIN = "8cc3daa7cf6fcf0287a04bff16ef7c8e8756f4d30f7e035147d4f7f590ce71e4"
LAT = (0, 20, 30, 40, 50, 60)
C = math.cos(math.radians(23.4392911))
S = math.sin(math.radians(23.4392911))
LORDS = (("木日土", "月金火", "水土木", "火金月"), ("日木土", "金月火", "土水木", "金火月"))


def check(ok, why):
    if not ok:
        raise ValueError(why)


def sin(x):
    return math.sin(math.radians(x))


def cos(x):
    return math.cos(math.radians(x))


def ra(x):
    t = math.degrees(math.atan2(C * sin(x), cos(x)))
    return t + 360 * round((x - t) / 360)


def half_day(lam, phi):
    sd = S*sin(lam)
    return math.degrees(math.acos(-math.tan(math.radians(phi))*sd / math.sqrt(1-sd*sd)))


def observe(lam, w, phi):
    # Direct altitude and the east intersection of the ecliptic with the horizon.
    t = ra(lam) + w
    sd = S*sin(lam)
    alt = sin(phi)*sd + cos(phi)*math.sqrt(1-sd*sd)*cos(w)
    asc = math.degrees(math.atan2(cos(t), -C*sin(t)-math.tan(math.radians(phi))*S)) % 360
    return int(asc // 30), int(alt > 0), asc, alt


def allowed(j, solar):
    diff = (j-solar) % 12
    return {0, 1} if diff in (0, 6) else {int(diff < 6)}


def daylight(solar, rising):
    # Only two sector differences read the within-sector order. Exact ties are not day.
    d = (int(rising // 30)-int(solar // 30)) % 12
    if d == 0:
        return int(rising % 30 > solar % 30)
    if d == 6:
        return int(rising % 30 < solar % 30)
    return int(d < 6)


def test_gate():
    n = 0
    for s in range(12):
        for j in range(12):
            for x, y in ((5, 15), (15, 15), (15, 5)):
                lam, asc = 30*s+x, 30*j+y
                check(daylight(lam, asc) == int(0 < (asc-lam) % 360 < 180), (lam, asc))
                n += 1
    return n


def upper(row, phi, a, w0):
    # H0 monotone on the 15-degree interval. Only strict straddles occur here.
    hs = [half_day(x, phi) for x in (a, a+15)]
    far = max(abs(w0), abs(w0+30))
    near = max(w0, -w0-30, 0)
    check(min(abs(near-max(hs)), abs(far-min(hs))) > 1e-8, "touch: evaluate endpoints separately")
    light = {b for b, ok in ((0, far > min(hs)), (1, near < max(hs))) if ok}
    signs = set(map(int, row[f"east{phi}"].split()))
    pairs = {(j, b) for j in signs for b in light & allowed(j, int(a//30))}
    return signs, light, pairs


def witness(a, w0, phi, target):
    # Sampling constructs only the lower bound. Never infer absence from a missed sample.
    found = {}
    for n in (2, 8, 32, 128, 512):
        for i in range(n):
            lam = a+(i+0.5)*15/n
            for k in range(n):
                w = w0+(k+0.5)*30/n
                j, b, asc, alt = observe(lam, w, phi)
                if abs(alt) < 1e-8 or min(asc % 30, 30-asc % 30) < 1e-7:
                    continue
                check((j, b) in target, (a, w0, phi, j, b, "unexpected pair"))
                check(b == (abs(w) < half_day(lam, phi)), "altitude")
                check(daylight(lam, asc) == b, "two-sector comparator")
                scale = math.hypot(cos(phi)*cos(ra(lam)+w), cos(phi)*C*sin(ra(lam)+w)+sin(phi)*S)
                check(abs(alt - scale*sin(asc-lam)) < 1e-12, "projection")
                found.setdefault((j, b), (lam, w))
                if found.keys() == target:
                    return found
    raise ValueError(("unwitnessed, not excluded", a, w0, phi, target-found.keys()))


def output(pair):
    j, b = pair
    return LORDS[b][j % 4]


def pack(pairs):
    return " ".join(f"{j}:{b}" for j, b in sorted(pairs))


def minimal(i):
    return (i-1).bit_length()


def example(a, w0, phi, signs, light, pairs, found):
    examples = []
    for pair, (x, w) in sorted(found.items()):
        j, b, angle, alt = observe(x, w, phi)
        examples.append(dict(j=j, day=b, triple=output(pair), lam=x, w=w, theta=(ra(x)+w) % 360,
                             asc=angle, sin_alt=alt))
    return dict(start=a, lower_hour_angle=w0, latitude=phi, witnesses=examples,
                impossible=pack({(j, b) for j in signs for b in light}-pairs))


def fixed_theta():
    # Same phase and same solar half-sector; cross sunrise by varying lambda and w jointly.
    center, phi = 322.5, 40
    theta = ra(center)-half_day(center, phi)
    results = []
    for x in (center-0.5, center+0.5):
        w = theta-ra(x)
        j, b, angle, alt = observe(x, w, phi)
        check(-105 < w < -75, "Mao hour")
        results.append(dict(lam=x, w=w, theta=theta, j=j, asc=angle, day=b,
                            triple=output((j, b)), sin_alt=alt))
    check(results[0]["j"] == results[1]["j"] and results[0]["day"] != results[1]["day"], "phase")
    return results


def run():
    body = (HOME/"TX012/cells.csv").read_text(encoding="utf-8")
    check(hashlib.sha256(body.encode()).hexdigest() == PIN, "TX012 table changed")
    check(len({output((j, b)) for j in range(12) for b in range(2)}) == 8, "output partition")
    rows, cases, summary = [], {}, {}
    for phi in LAT:
        raw_n = joint_n = mixed = both = 0
        sizes, bits = Counter(), Counter()
        for r in csv.DictReader(io.StringIO(body)):
            n, q, h = (int(r[k]) for k in ("n", "q", "H"))
            a, w0 = (315+30*(n-1)+15*q) % 360, 30*(h-6)-15
            signs, light, pairs = upper(r, phi, a, w0)
            found = witness(a, w0, phi, pairs)
            check(found and found.keys() == pairs, "bounds not tight")
            check({p[0] for p in pairs} == signs and {p[1] for p in pairs} == light, "projection")
            check(len(pairs) == len(signs)+len(light)-1, "not a single split")
            if (n, q, h) in ((1, 0, 7), (1, 0, 3)) and phi in (40, 50):
                cases[f"{phi}_{h}"] = example(a, w0, phi, signs, light, pairs, found)
            naive = len(signs)*len(light)
            labels = {output(p) for p in pairs}
            raw_n += naive
            joint_n += len(pairs)
            mixed += len(light) == 2
            both += naive > len(pairs)
            sizes[len(labels)] += 1
            bits[minimal(len(labels))] += 1
            rows.append(dict(n=n, q=q, H=h, lat=phi, solar=a//30, product=naive,
                             joint=pack(pairs), labels=len(labels), bits=minimal(len(labels)),
                             witnesses=" ".join(f"{x}:{w}" for p, (x,w) in sorted(found.items()))))
        summary[phi] = dict(candidate_pairs=raw_n, reachable=joint_n, excluded=raw_n-joint_n,
                            mixed=mixed, product_overstates=both, label_count=sizes, min_bits=bits)
    check(len({(r["n"], r["q"], r["H"], r["lat"]) for r in rows}) == len(rows) == 1728, "coverage")
    check(cases["40_7"]["impossible"] == "" and len(cases["40_7"]["witnesses"]) == 3, "fixed day")
    check(any(r["product"] > len(r["joint"].split()) for r in rows), "control")
    label_hist = Counter(r["labels"] for r in rows)
    # Readout via class (mod 4) with and without an independent daylight bit.
    need_flag = 0
    for row in rows:
        pairs = [tuple(map(int, token.split(":"))) for token in row["joint"].split()]
        reduced = {(j % 4, b) for j, b in pairs}
        check(len(reduced) == row["labels"], "quotient")
        need_flag += len({j for j, b in reduced}) != len(reduced)
    check(need_flag == sum(s["mixed"] for s in summary.values()), "mixed")
    info = dict(gate_cases=test_gate(), label_hist=label_hist, flag_needed=need_flag,
                differing_signs_collapsed=sum(s["reachable"] for s in summary.values())-
                sum(r["labels"] for r in rows), author="Codex", base=PIN, by_latitude=summary, examples=cases, same_theta=fixed_theta(),
                total={k: sum(r[k] for r in summary.values()) for k in
                       ("candidate_pairs", "reachable", "excluded", "mixed", "product_overstates")})
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return {"actual.json": json.dumps(info, ensure_ascii=False, indent=2)+"\n", "joint.csv": buf.getvalue()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for name, data in run().items():
        path = HOME/"TX013"/name
        if args.write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data.encode())
        check(path.read_text(encoding="utf-8") == data, name)
        print(name, hashlib.sha256(data.encode()).hexdigest())
