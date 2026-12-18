"""作者：Codex。TX015: equal sampled positions/velocities vs unequal interiors."""
import argparse
from dataclasses import asdict
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "研究整理/三线交叉_codex/TX015/actual.json"
REF = "cac687690170496b46e71d51c9144a2ca3bc5c5c"
ENGINE = "实验/xval011_a29_ext3_time_window_engine.py"
PIN = "29298f9ef41ac4a3d052eb50f9a6b696ac8338a0"
C = 3/8
ARMS = {"coarse": (1/4, False, 1e-8), "tight": (1/4, False, 1e-12),
        "fine": (1/32, False, 1e-8), "peak_split": (1/4, True, 1e-8)}


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def sample(t, k):
    u = 8*(t-C)
    m = max(0, 1-u*u)
    return [40+32*t+k*m*m, 41+32*t, 32-32*k*u*m, 32]


def oracle(k):
    if k < 1:
        return []
    offset = math.sqrt(1-1/math.sqrt(k))/8
    return [[C-offset, C+offset, True, True]]


def assess(truth, observed):
    if len(truth) != len(observed):
        return dict(match=False, max_error=None, reason="component count")
    worst = 0.0
    for (a, b, lc, rc), (x, y, xl, xr) in zip(truth, observed):
        if (a == b, lc, rc) != (x == y, xl, xr):
            return dict(match=False, max_error=None, reason="singleton or closure")
        worst = max(worst, abs(x-a), abs(y-b))
    return dict(match=worst <= 1e-6, max_error=worst, reason="endpoint comparison")


def load_engine():
    # Load only the reviewed, pinned blob; never use a mutable branch checkout.
    body = subprocess.check_output(["git", "-C", str(ROOT), "show", REF+":"+ENGINE])
    require(hashlib.sha1(b"blob %d\0" % len(body)+body).hexdigest() == PIN, "wrong engine")
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)/"tx015_engine.py"
        path.write_bytes(body)
        spec = importlib.util.spec_from_file_location("tx015_engine", path)
        module = importlib.util.module_from_spec(spec)
        require(spec.name not in sys.modules, "import collision")
        sys.modules[spec.name] = module
        try:
            spec.loader.exec_module(module)
        finally:
            del sys.modules[spec.name]
    return module


def evaluate(engine, k, arm):
    step, split, tol = ARMS[arm]
    axis = engine.TimeAxis("UT1", "day", "synthetic offset; no ephemeris")
    track = set()

    def margin(t):
        track.add(t)
        f, g, _, _ = sample(t, k)
        return f-g

    cuts = [0., C, 1.] if split else [0., 1.]
    pieces, calls = [], []
    for a, b in zip(cuts, cuts[1:]):
        events = engine.scan_root_events(margin, a, b, step, time_tol=tol)
        ws = engine.feasible_windows([engine.Constraint("f>=g", margin)], a, b, step, axis, time_tol=tol)
        calls.append(dict(start=a, end=b, events=[asdict(e) for e in events]))
        pieces.extend(ws.intervals)
    windows = [[i.start, i.end, i.left_closed, i.right_closed] for i in engine.merge_intervals(pieces)]
    return dict(calls=calls, unique_evaluations=len(track), sampled_peak=C in track, windows=windows)


def run(engine, archive):
    require(32-128/(3*math.sqrt(3)) > 0, "trajectory not increasing")
    require(not assess([], [[C, C, True, True]])["match"], "missing singleton")
    require(not assess(oracle(2), [[*oracle(2)[0][:2], False, True]])["match"], "missing endpoint")
    records, samples = {}, [sample(i/4, 0.5) for i in range(5)]
    for k in (0.5, 1, 2):
        require([sample(i/4, k) for i in range(5)] == samples, "coarse aliasing")
        expected = oracle(k)
        for a, b, _, _ in expected:
            for t in (a, b):
                f, g, *_ = sample(t, k)
                require(abs(f-g) < 1e-12, "oracle")
        results = {}
        for arm in ARMS:
            got = evaluate(engine, k, arm) if engine else archive["records"][str(k)]["tests"][arm]["observed"]
            results[arm] = dict(observed=got, assessment=assess(expected, got["windows"]))
        records[str(k)] = dict(exact=expected, tests=results)
    return dict(author="Codex", commit=REF, path=ENGINE, blob=PIN, arms=ARMS,
                sample_fields=["f", "g", "df", "dg"], coarse=samples, records=records)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--check", action="store_true")
    modes.add_argument("--write", action="store_true")
    parser.add_argument("--live", action="store_true")
    opts = parser.parse_args()
    if opts.write and not opts.live:
        parser.error("new measurements require --live")
    saved = None if opts.live else json.loads(OUT.read_text(encoding="utf-8"))
    data = run(load_engine() if opts.live else None, saved)
    body = json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False)+"\n"
    if opts.write:
        OUT.write_bytes(body.encode())
    require(OUT.read_text(encoding="utf-8") == body, "different test record")
    print("LIVE" if opts.live else "REPLAY", "matches refer to window topology and endpoints")
    for key, result in data["records"].items():
        print(key, {arm: case["assessment"]["match"] for arm, case in result["tests"].items()})
