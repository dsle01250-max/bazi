"""作者：Codex。TX012, archived labels vs. conditional geometry, no ephemeris or network."""
import argparse
import csv
import hashlib
import io
import json
import math
import subprocess
from collections import Counter
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "研究整理/三线交叉_codex/TX012"
GZ = "5907750c47102aa8f2287b01584d36433a3456dd"
A = "881c885974550665b06bb891561d3bcae24faaec"
IR = "01765121029bb38b2c2ab42c6f64bf143871c2a1"
SOURCES = {
    "grid": (GZ, "原始证据/GZ1258_三方主锚点分离与同刻跨地区日夜门控实际输出_chatgpt.json"),
    "rules": (GZ, "实验/GZ1258_三方主锚点分离与同刻跨地区日夜门控_swiss.py"),
    "roles": (GZ, "研究整理/GZ1258_三方主锚点分离与同刻跨地区日夜门控_chatgpt.md"),
    "phase": (IR, "研究整理/独立重建/IR004_安命操作成本与直接天球相位.md"),
    "sun": (A, "书籍/五行精纪/ch031.txt"),
    "plate": (A, "书籍/命理探原/ch027.txt"),
    "mental": (A, "书籍/命理探原/ch030.txt"),
    "x12": (A, "实验/xval011_a12_mingong_reflection_identity.py"),
    "x13": (A, "实验/xval011_a13_four_pillar_operator_isomorphisms.py"),
    "x21": (A, "研究整理/XVAL-011-A21_A12至A19跨模块有类型算子审计_chatgpt.md"),
    "x30": (A, "实验/xval011_a30_horizon_meridian_geometry.py"),
    "anchors": (A, "研究整理/xval011_a30_anchor_grid.csv"),
}
B = "子丑寅卯辰巳午未申酉戌亥"
Z = "白羊 金牛 双子 巨蟹 狮子 室女 天秤 天蝎 人马 摩羯 宝瓶 双鱼".split()
T = (("木日土", "月金火", "水土木", "火金月"), ("日木土", "金月火", "土水木", "金火月"))
LAT = (0, 20, 30, 40, 50, 60)
EPS = math.radians(23.4392911)
D = range(12)


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def read_sources():
    # Never import or execute other branches. Require pinned commits locally.
    src, manifest = {}, {}
    for key, (rev, path) in SOURCES.items():
        raw = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{rev}:{path}"])
        oid = hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest()
        src[key] = raw.decode("utf-8-sig")
        manifest[key] = dict(commit=rev, path=path, blob=oid)
    require(manifest["grid"]["blob"] == "1979c4f0ec1c5e83b1f0b62d852d570013a80871", "grid")
    require(manifest["phase"]["blob"] == "7dc891f68e4d2b2fd03acdfae4b4199deba88008", "IR")
    for key, quote in (("sun", "如当生是卯时，即太阳在处，便是命宫"),
                       ("plate", "即以卯字所临手掌定位之支为某宫"),
                       ("mental", "寅一卯二辰三巳四午五末六"), ("x12", "hour + 3 - month_slot")):
        require(quote in src[key], key)
        manifest[key]["locator"] = quote
    return src, manifest


def triple(s, day):
    return T[day][s % 4]


def grid_test(data):
    meta, grid = data["meta"], data["grid"]
    sun, moon = Z.index(meta["sun"]), Z.index(meta["moon"])
    expected = set(product((25, 40.14, 55), (-60, 0, 60, 94.66, 120, 150)))
    require(len(grid) == 18 and {(r["lat"], r["lon"]) for r in grid} == expected, "locations")
    out = []
    for r in grid:
        day, h = r["day"], B.index(r["hour"])
        require(isinstance(day, bool) and day == (r["altitude"] > 0), "day")
        require(h == int(((r["last"] + 1) % 24) // 2), "hour")
        a, p = Z.index(r["ascendant"]), (sun + h - 3) % 12
        require(Z[p] == r["predicted"] and triple(a, day) == r["asc_lords"], "asc")
        light = sun if day else moon
        require(Z[light] == r["sect_anchor"] and triple(light, day) == r["sect_lords"], "light")
        out.append({**r, "substituted": triple(p, day), "ordered_equal": triple(a, day) == triple(p, day),
                    "wrong_light_call": triple(p, day) != triple(light, day)})
    splits = []
    for lon in sorted({r["lon"] for r in out}):
        same = [r for r in out if r["lon"] == lon]
        require(len({(r["last"], r["hour"], r["day"], r["sect_lords"]) for r in same}) == 1, lon)
        if len({r["asc_lords"] for r in same}) > 1:
            splits.append(lon)
    controls = {}
    for day in (False, True):
        pairs = [(a, p) for a, p in product(D, repeat=2) if triple(a, day) == triple(p, day)]
        require(pairs == [(a, p) for a, p in product(D, repeat=2) if (a-p) % 4 == 0], day)
        controls["day" if day else "night"] = dict(ordered=len(pairs), off_diagonal=len(pairs)-12,
            first_only=sum(triple(a, day)[0] == triple(p, day)[0] for a, p in product(D, repeat=2)))
    require(triple(0, True) == triple(4, True) != triple(5, True), "control")
    require(triple(1, True) != triple(3, True) and triple(1, True)[0] == triple(3, True)[0], "ordered")
    return dict(meta=meta, rows=out, longitude_splits=splits, controls=controls,
                ordered_kept=sum(r["ordered_equal"] for r in out),
                incorrect_light_substitution_changes=sum(r["wrong_light_call"] for r in out))


def ra(lam):
    x = math.radians(lam)
    v = math.degrees(math.atan2(math.cos(EPS)*math.sin(x), math.cos(x)))
    return v + 360*round((lam-v)/360)


def boundary(k, lat):
    # lat=None: meridian. Otherwise rising boundary in unwrapped sidereal degrees.
    lam = 30*k
    if lat is None:
        return ra(lam)
    dec = math.asin(math.sin(EPS)*math.sin(math.radians(lam)))
    return ra(lam) - math.degrees(math.acos(-math.tan(math.radians(lat))*math.tan(dec)))


def direct(theta, lat):
    t = math.radians(theta)
    if lat is None:
        y, x = math.sin(t), math.cos(EPS)*math.cos(t)
    else:
        y, x = math.cos(t), -math.sin(t)*math.cos(EPS)-math.tan(math.radians(lat))*math.sin(EPS)
    return int((math.degrees(math.atan2(y, x)) % 360) // 30)


def support(lo, hi, lat):
    # Intersect half-open intervals. Snap equal endpoints (roundoff at cardinal points).
    windows = []
    for k in range(math.floor(lo/30)-1, math.floor(hi/30)+9):
        a, b = boundary(k, lat), boundary(k+1, lat)
        require(b > a, "non-monotone horizon")
        x, y = max(lo, a), min(hi, b)
        if y-x > 1e-9:
            require(direct((x+y)/2, lat) == k % 12, (lat, k, x, y))
            windows.append((k % 12, x, y))
    require(abs(sum(y-x for _, x, y in windows) - (hi-lo)) < 1e-8, "partition")
    return windows


def plate(n, h):
    # At the fixed slot u is the moving label h. Return the slot under the moving Mao.
    u = (1-n) % 12
    labels = [(h+i-u) % 12 for i in D]
    return labels.index(3), labels[3]


def mental(n, h):
    hour_num = (h-2) % 12 + 1
    total = n + hour_num
    complement = (14 if total < 14 else 26) - total
    return (complement + 1) % 12


def north_limit(k, lo, hi):
    # k is unwrapped. Over 0..60 N the boundaries are monotone in latitude.
    def possible(lat):
        return boundary(k, lat) < hi and boundary(k+1, lat) > lo
    require(possible(0), k)
    if possible(60):
        return None
    j, end = (k, hi) if boundary(k, 60) >= hi else (k+1, lo)
    lam = math.radians(30*j)
    dec = math.asin(math.sin(EPS)*math.sin(lam))
    root = -math.cos(math.radians(ra(30*j)-end))/math.tan(dec)
    phi = math.degrees(math.atan(root))
    require(0 < phi <= 60 and abs(boundary(j, phi)-end) < 1e-9, phi)
    require(possible(phi-1e-6) and not possible(phi+1e-6), "latitude crossing")
    return round(phi, 9)


def census(rows):
    # Complete finite family for each fixed binary slice, not a search over all functions.
    x = [(r["n"], r["H"]) for r in rows]
    targets = {key: tuple(r[key] for r in rows) for key in ("G12", "G30", "P", "B", "ZB", "MC")}
    hits = {key: [] for key in targets}
    for a, b, c in product(D, repeat=3):
        image = tuple((a*i+b*j+c) % 12 for i, j in x)
        for key, target in targets.items():
            if image == target:
                hits[key].append([a, b, c])
    require(all(len(h) == 1 for h in hits.values()), hits)
    return hits


def geometry(anchors):
    require(len(anchors) == 144 and {(int(r["M"]), int(r["H"])) for r in anchors}
            == set(product(D, repeat=2)), "anchor grid")
    rows, windows, witness = [], [], []
    for r in anchors:
        m, h = int(r["M"]), int(r["H"])
        n, g = (m-2) % 12 + 1, int(r["G_bazi"])
        lam, w = (255+30*m) % 360, 30*(h-6)
        require(float(r["lambda_month_start_deg"]) == lam and float(r["hour_angle_center_deg"]) == w, r)
        theta = ra(lam)+w
        mc = direct(theta, None)
        require(mc == int(r["MC_sign_index"]) == g == (m+h+2) % 12, "MC")
        require(all(direct(theta, t) == int(r[f"ASC_{t}_sign"]) for t in LAT), "ASC")
        p, rev = plate(n, h)
        require(g == (rev+1) % 12 and rev == (n+h+2) % 12 and p == (6-rev) % 12, "reflection")
        require((10-p) % 12 == (g+3) % 12, "encoding")
        if h == 3:
            require(p == (1-n) % 12, "Mao identity")
        for q in (0, 1):
            b = plate((n+q-1) % 12 + 1, h)[0]
            z = (10-b) % 12
            start = lam+15*q
            require(b == mental((n+q-1) % 12 + 1, h), "complement")
            require(z == (g+3+q) % 12 == (int(start//30)+h-3) % 12, "solar")
            row = dict(n=n, m=m, H=h, q=q, G12=rev, P=p, B=b, ZB=z, G30=g, MC=mc)
            rows.append(row)
            # Whole rectangle, not just the central hour or a denser sample grid.
            lo, hi = ra(start)+w-15, ra(start+15)+w+15
            rec = dict(row, lo=round(lo, 9), hi=round(hi, 9))
            for lat in (None, *LAT):
                vals = support(lo, hi, lat)
                name = "meridian" if lat is None else f"east{lat}"
                rec[name] = " ".join(str(k) for k, _, _ in vals)
            rec["north_exit"] = north_limit(start//30+h-3, lo, hi)
            for t in LAT:
                before = rec["north_exit"] is None or t < rec["north_exit"]
                require(before == (str(z) in rec[f"east{t}"].split()), "exit")
            windows.append(rec)
            if (n, h, q) == (1, 6, 0):
                for dt in (-12, 12):
                    u = ra(start+7.5)+w+dt
                    j = direct(u, 40)
                    witness.append(dict(n=n, H=h, q=q, lambda_deg=start+7.5, offset_deg=dt,
                                        theta=round(u % 360, 9), mc=direct(u, None), asc40=j,
                                        day_order=triple(j, True)))
    require(len({v["mc"] for v in witness}) == 2 and len({v["asc40"] for v in witness}) == 1, "alias")
    require(plate(3, 10) == (3, 3) and plate(1, 3) == (0, 6), "two source controls")
    data = {"example": witness, "affine_domain": "a*n+b*H+c mod 12 per q; 1728 each",
            "MC_field": "month-start / hour-center anchor only, repeated for joining q slices"}
    for q in (0, 1):
        part = [r for r in rows if r["q"] == q]
        data[f"q{q}"] = dict(affine=census(part),
            same_read_direction=sum(r["G12"] == r["B"] for r in part),
            zodiac_equals_anchor_MC=sum(r["ZB"] == r["MC"] for r in part))
    first = min(r["north_exit"] for r in windows if r["north_exit"] is not None)
    data["first_north_exit"] = [r for r in windows if r["north_exit"] == first]
    data["reachable"] = {}
    for name in ("meridian", *(f"east{t}" for t in LAT)):
        sizes, contains, quotient = Counter(), Counter(), Counter()
        for r in windows:
            group = list(map(int, r[name].split()))
            sizes[len(group)] += 1
            quotient[len({k % 4 for k in group})] += 1
            contains["G30"] += r["G30"] in group
            contains["ZB"] += r["ZB"] in group
        data["reachable"][name] = dict(cardinality=sizes, mod4=quotient, possible=contains)
    return data, windows


def run():
    src, manifest = read_sources()
    grid = grid_test(json.loads(src["grid"]))
    geom, cells = geometry(list(csv.DictReader(io.StringIO(src["anchors"]))))
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(cells[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(cells)
    actual = dict(author="Codex", experiment="TX012", sources=manifest, archived=grid, geometry=geom)
    return {"actual.json": json.dumps(actual, indent=2, ensure_ascii=False)+"\n", "cells.csv": buf.getvalue()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--preview", action="store_true")
    args = parser.parse_args()
    files = run()
    if args.preview:
        result = json.loads(files["actual.json"])
        del result["archived"]["rows"]
        print(json.dumps([result["archived"], result["geometry"]], ensure_ascii=False))
    else:
        for name, body in files.items():
            if args.write:
                OUT.mkdir(parents=True, exist_ok=True)
                (OUT/name).write_bytes(body.encode("utf-8"))
            require((OUT/name).read_text(encoding="utf-8") == body, name)
            print(name, hashlib.sha256(body.encode("utf-8")).hexdigest())
