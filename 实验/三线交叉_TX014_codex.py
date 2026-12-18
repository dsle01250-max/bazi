"""作者：Codex。TX014. Simultaneous horizon events vs. independent interval enclosures."""
import argparse
import csv
import io
import json
import math
from collections import Counter
from functools import lru_cache
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "研究整理/三线交叉_codex/TX014"
DAY = 86400
WIDTHS = (600, 1800, 3600)
WINDOWS = {"before": (-1801, -1), "cross": (-900, 900), "after": (1, 1801)}
EPS = 23.4392911


def check(ok, why):
    if not ok:
        raise ValueError(why)


def sin(x):
    return math.sin(math.radians(x))


def cos(x):
    return math.cos(math.radians(x))


def wrap(x):
    return (x+180) % 360 - 180


def project(phi, theta, eps):
    x = cos(phi)*cos(theta)
    y = cos(phi)*sin(theta)*cos(eps) + sin(phi)*sin(eps)
    z = sin(phi)*cos(eps) - cos(phi)*sin(theta)*sin(eps)
    k = math.hypot(x, y)
    check(abs(phi)+eps < 90 and k > 0, "outside east-intersection contract")
    return math.degrees(math.atan2(x, -y)) % 360, k, z


def model(lam0, target, rate=1):
    # Model seconds, not historical UT. East / west seeded analytically, not fitted.
    phi = 40
    ra = math.degrees(math.atan2(cos(EPS)*sin(lam0), cos(lam0))) % 360
    sd = sin(EPS)*sin(lam0)
    half = math.degrees(math.acos(-math.tan(math.radians(phi))*sd/math.sqrt(1-sd**2)))
    theta0 = ra + (half if target == 180 else -half)
    lower = 361*(cos(EPS)-math.tan(math.radians(phi))*sin(EPS)) / (
        1+math.tan(math.radians(phi))*sin(EPS))**2
    check(lower > rate >= 0, "monotonicity")

    def at(t):
        a, _, _ = project(phi, theta0+361*t/DAY, EPS)
        return (lam0+rate*t/DAY) % 360, a

    return at, theta0, lower-rate


def lift(get, target):
    # Local continuous lift, including a crossing of coordinate zero.
    l0, a0 = get(0)
    delta0 = wrap(a0-l0-target)
    check(abs(delta0) < 1e-6, "wrong root")

    def at(t):
        lam, asc = get(t)
        x, y = wrap(lam-l0), wrap(asc-a0)
        check(max(abs(x), abs(y)) < 80, "not a local chart")
        return delta0+y, x
    return at


def span(at, t, u):
    a, l = at(t)
    b, m = at(u)
    check(t < u and b > a and m >= l and b-m > a-l, "need increasing tracks")
    return a-l, b-m, a-m, b-l


def topology(lo, hi, left=True, right=True):
    check(lo <= hi, "reverse")
    if lo == hi == 0:
        return "coincident"
    if lo < 0 < hi:
        return "cross"
    if (lo == 0 and left) or (hi == 0 and right):
        return "touch"
    return "clear"


def root(fn, a, b):
    fa, fb = fn(a), fn(b)
    if fa == 0:
        return a
    if fb == 0:
        return b
    check(fa*fb < 0, ("unbracketed", a, b, fa, fb))
    for _ in range(45):
        if b-a < 0.00002:
            break
        c = (a+b)/2
        fc = fn(c)
        if fc == 0:
            return c
        if fa*fc < 0:
            b = c
        else:
            a, fa = c, fc
    return (a+b)/2


def margins(at, length, lead, lag):
    # Signed residuals of the two artificial endpoint pairings.
    return (at(-lead)[0]-at(-lead-length)[1], at(lag)[0]-at(lag+length)[1])


def widths(at, limit=120):
    results = []
    for length in WIDTHS:
        lead = root(lambda x: margins(at, length, x, 0)[0], -1, limit)
        lag = root(lambda x: margins(at, length, 0, x)[1], -1, limit)
        results.append([length, round(lead, 6), round(lag, 6)])
    return results


def compare(name, target, at, edges, frozen=False):
    rows = []
    for label, (t, u) in WINDOWS.items():
        lo, hi, outer_lo, outer_hi = span(at, t, u)
        dl = at(u)[1]-at(t)[1]
        check(max(abs(lo-outer_lo-dl), abs(outer_hi-hi-dl)) < 1e-10, "enlargement")
        jointly, box = topology(lo, hi), topology(outer_lo, outer_hi)
        check((jointly == "cross") == (label == "cross"), (name, label))
        check(box == (jointly if frozen else "cross"), (name, box))
        rows.append(dict(case=name, boundary=target, window=label, start_s=t, stop_s=u,
                         joint_min=round(lo, 9), joint_max=round(hi, 9),
                         outer_min=round(outer_lo, 9), outer_max=round(outer_hi, 9),
                         solar_motion=round(dl, 9), joint=jointly, outer=box))
    check([x[0] for x in edges] == list(WIDTHS), "window lengths")
    for length, lead, lag in edges:
        check(max(map(abs, margins(at, length, lead, lag))) < 1e-6, "outer edge")
        check(min(lead, lag) > 0 if not frozen else max(abs(lead), abs(lag)) < 0.0001, "drift")
    return rows


def controls():
    tests = {"open": topology(-1, 0, True, False), "closed": topology(-1, 0),
             "strict": topology(-1, 1), "on": topology(0, 0)}
    check(list(tests.values()) == ["clear", "touch", "cross", "coincident"], "endpoint")
    at, _, _ = model(322.5, 0)
    for t in (-1801, -1, 1, 1801):
        l, a = at(t)
        check(abs(wrap((a+72) % 360-(l+72) % 360) - wrap(a-l)) < 1e-10, "common offset")
    l, a = at(-1)
    check(wrap(a-l) < 0 < wrap(a+0.02-l), "differential offset")
    # Non-monotone negative control: endpoints alone miss two roots.
    def curved(t):
        return 0.25-t*t
    check(topology(curved(-1), curved(1)) == "clear" and curved(0) > 0, "turning point")
    try:
        span(lambda t: (curved(t), 0), -1, 1)
    except ValueError:
        pass
    else:
        raise ValueError("rejected model accepted")
    # Same endpoints, reversed second clock: the independent envelope is now exact.
    for v in (-1, 0, 1, 3):
        x, y = (0, 2), (0, v)
        corners = [p-q for p in x for q in y]
        along = [p-q for p, q in zip(x, y)]
        excess = min(2, max(v, 0))
        check((min(along)-min(corners), max(corners)-max(along)) == (excess, excess), "linear control")
    return dict(endpoint=tests, shared_offset_deg=72, unilateral_offset_deg=0.02,
                unilateral_before_after=[wrap(a-l), wrap(a+0.02-l)])


def capture():
    import swisseph as swe
    from importlib.metadata import version
    epoch = swe.julday(2026, 12, 16, 0, swe.GREG_CAL)
    data = dict(epoch_jd_ut1=epoch, length_s=2*DAY, lib=swe.version, package=version("pysweph"),
                fields=["lambda", "beta", "asc", "ra", "dec", "theta", "epsilon"], events=[])

    def position(jd, body, flags):
        values, returned, warning = swe.calc_ut(jd, body, flags)
        check(not warning, warning)
        check((returned & flags) == flags, ("unexpected flags", flags, returned))
        return values

    for phi in (40, 50):
        @lru_cache(maxsize=8192)
        def raw(t):
            jd = epoch+t/DAY
            e = position(jd, swe.SUN, swe.FLG_MOSEPH | swe.FLG_SPEED)
            q = position(jd, swe.SUN, swe.FLG_MOSEPH | swe.FLG_EQUATORIAL)
            check(e[3] > 0, "solar speed")
            asc = swe.houses_ex(jd, phi, 0, b"P", 0)[1][0]
            eps = position(jd, swe.ECL_NUT, swe.FLG_MOSEPH)[0]
            return e[0], e[1], asc, q[0], q[1], (15*swe.sidtime(jd)) % 360, eps

        def altitude(t):
            _, _, _, ra, dec, theta, _ = raw(t)
            return sin(phi)*sin(dec)+cos(phi)*cos(dec)*cos(theta-ra)

        # Discover sign changes on the independent equatorial readout. No clock rounding to civil time.
        for i in range(0, 2*DAY, 600):
            if altitude(i)*altitude(i+600) >= 0:
                continue
            target = 0 if altitude(i) < 0 else 180

            def phase(t):
                lam, _, asc, *_ = raw(t)
                return wrap(asc-lam-target)

            full = root(altitude, i, i+600)
            r = root(phase, full-60, full+60)
            local = lift(lambda dt: (raw(r+dt)[0], raw(r+dt)[2]), target)
            offsets = set(range(-3720, 3721, 60))
            offsets.update(t for endpoints in WINDOWS.values() for t in endpoints)
            edges = widths(local)
            for length, lead, lag in edges:
                offsets.update((-lead, -lead-length, lag, lag+length))
            offsets.update((full-r, full-r-0.001, full-r+0.001, -0.001, 0.001))
            samples = [[dt, *raw(r+dt)] for dt in sorted(offsets)]
            data["events"].append(dict(phi=phi, target=target, root_s=r, eq_s=full,
                                       bracket_s=[i, i+600], edges=edges, samples=samples))
    data["moon"] = moon_capture(swe, position, epoch)
    return data


def moon_capture(swe, position, epoch):
    # Transfer after the horizon test, not an independent ephemeris or fitted times.
    @lru_cache(maxsize=2048)
    def get(t):
        jd = epoch+t/DAY
        return tuple(position(jd, body, swe.FLG_MOSEPH | swe.FLG_SPEED)[0]
                     for body in (swe.SUN, swe.MOON))

    data = []
    for target in (84, 96):
        def diff(t):
            solar, lunar = get(t)
            return wrap(lunar-solar-target)

        r = root(diff, 0, 2*DAY)
        at = lift(lambda x: get(r+x), target)
        edges = widths(at, limit=3600)
        offsets = set(range(-7200, 7201, 60))
        offsets.update(t for endpoints in WINDOWS.values() for t in endpoints)
        offsets.update((-0.001, 0.001))
        for length, lead, lag in edges:
            offsets.update((-lead, -lead-length, lag, lag+length))
        data.append(dict(target=target, root_s=r, edges=edges,
                         samples=[[dt, *get(r+dt)] for dt in sorted(offsets)]))
    return data


def moon_test(events):
    ref = {84: 17*3600+16*60+20.704, 96: DAY+17*3600+56*60+28.507}
    check([e["target"] for e in events] == [84, 96], "lunar coverage")
    rows, stats = [], []
    for event in events:
        t = event["target"]
        base = event["root_s"]
        table = {dt: (solar, lunar) for dt, solar, lunar in event["samples"]}
        at = lift(table.__getitem__, t)
        check(span(at, -0.001, 0.001)[0] < 0 < span(at, -0.001, 0.001)[1], "lunar root")
        for x in range(-7200, 7200, 60):
            span(at, x, x+60)
        rows.extend(compare(f"MoonSun_{t}", t, at, event["edges"]))
        stats.append(dict(target=t, root_s=base, published_s=ref[t], difference_s=base-ref[t],
                          within_original_half_second=abs(base-ref[t]) <= 0.5, edges=event["edges"]))
    return rows, stats


def replay(e):
    phi, target = e["phi"], e["target"]
    table, alt, errors = {}, {}, []
    for dt, lam, beta, asc, ra, dec, theta, eps in e["samples"]:
        table[dt] = lam, asc
        ahat, k, z = project(phi, theta, eps)
        alt[dt] = sin(phi)*sin(dec)+cos(phi)*cos(dec)*cos(theta-ra)
        corrected = k*cos(beta)*sin(asc-lam)+z*sin(beta)
        errors.append(abs(corrected-alt[dt]))
        check(abs(wrap(ahat-asc)) < 1e-6, "ASC implementation")
    check(max(errors) < 2e-8, "equatorial vs ecliptic")
    at = lift(table.__getitem__, target)
    t = e["eq_s"]-e["root_s"]
    check(alt[t-0.001]*alt[t+0.001] < 0, "equatorial root")
    check(span(at, -0.001, 0.001)[0] < 0 < span(at, -0.001, 0.001)[1], "projected root")
    rates = [(at(x+60)[0]-at(x)[0] - (at(x+60)[1]-at(x)[1]))*1440
             for x in range(-3720, 3720, 60)]
    check(all(0 < at(x+60)[1]-at(x)[1] for x in range(-3720, 3720, 60))
          and min(rates) > 0, "minute audit")
    label = f"N{phi}_{'rise' if target == 0 else 'set'}_{int(e['root_s']//DAY)+16}"
    rows = compare(label, target, at, e["edges"])
    for r in rows:
        real_cross = alt[r["start_s"]]*alt[r["stop_s"]] < 0
        check(real_cross == (r["joint"] == "cross"), "beta sensitivity")
    return rows, dict(case=label, projected_s=e["root_s"], equatorial_s=e["eq_s"],
                      shift_s=t, max_sine_error=max(errors), min_sampled_rate_deg_day=min(rates),
                      solar_beta_at_projection=next(p[2] for p in e["samples"] if p[0] == 0),
                      edges=e["edges"])


def run(data):
    check(data["epoch_jd_ut1"] == 2461390.5 and data["length_s"] == 2*DAY, "clock")
    check(Counter((e["phi"], e["target"], int(e["root_s"]//DAY)) for e in data["events"]) ==
          Counter((p,b,d) for p in (40,50) for b in (0,180) for d in range(2)), "event coverage")
    rows, models, events = [], [], []
    for key, lam, target, speed in (("mao", 322.5, 0, 1), ("west", 322.5, 180, 1),
                                    ("wrap", 0, 0, 1), ("fixed", 322.5, 0, 0)):
        get, theta0, bound = model(lam, target, speed)
        at = lift(get, target)
        check(abs(at(0)[0]) < 1e-9, "geometric root")
        if key == "mao":
            check(abs(theta0-246.94259303029258) < 1e-9, "TX013 seed")
        if key == "wrap":
            check(get(-1)[0] > 359 and get(1)[0] < 1, "wrap")
        edges = widths(at)
        rows.extend(compare(key, target, at, edges, speed == 0))
        models.append(dict(case=key, lambda0=lam, theta0=theta0, min_rate_deg_day=bound, edges=edges))
    for e in data["events"]:
        new, summary = replay(e)
        rows.extend(new)
        events.append(summary)
    other_rows, lunar = moon_test(data["moon"])
    rows.extend(other_rows)
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    out = dict(author="Codex", controls=controls(), model=models, ephemeris=events, moon=lunar,
               edge_columns=["length_s", "extra_before_s", "extra_after_s"])
    return {"actual.json": dump(out), "windows.csv": buf.getvalue()}


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False)+"\n"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    ap.add_argument("--live", action="store_true", help="compute fresh Swiss data, requires pysweph")
    args = ap.parse_args()
    if args.write and not args.live:
        ap.error("new results require --live")
    archive = OUT/"swiss.json"
    data = capture() if args.live else json.loads(archive.read_text(encoding="utf-8"))
    files = run(data)
    if args.live:
        files["swiss.json"] = dump(data)
    for name, expected in files.items():
        path = OUT/name
        if args.write:
            path.write_bytes(expected.encode())
        check(path.read_text(encoding="utf-8") == expected, name)
        print("OK", name)
