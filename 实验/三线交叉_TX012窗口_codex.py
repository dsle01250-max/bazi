"""作者：Codex。TX012 related interval controls; no change to upstream sources."""
import argparse
import hashlib
import importlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "研究整理/三线交叉_codex/TX012/window_controls.json"
REV = "881c885974550665b06bb891561d3bcae24faaec"
MODULE = "xval011_a29_ext3_time_window_engine"
PINS = {MODULE: "a0c8313064bd88f8ea15b7636b1139f3a5b8ed72",
        "test_"+MODULE: "446525763b5fbeda257dad43bf5bce07360895bf"}


def run():
    # Only two inspected, object-pinned source files. No checkout, branch edits or network.
    with tempfile.TemporaryDirectory() as d:
        for name, pin in PINS.items():
            body = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{REV}:实验/{name}.py"])
            if hashlib.sha1(b"blob %d\0" % len(body)+body).hexdigest() != pin or name in sys.modules:
                raise RuntimeError(name)
            (Path(d)/(name+".py")).write_bytes(body)
        sys.path.insert(0, d)
        try:
            e, tests = [importlib.import_module(name) for name in PINS]
            suite = unittest.defaultTestLoader.loadTestsFromModule(tests)
            names = sorted(unittest.defaultTestLoader.getTestCaseNames(tests.TestA29Ext3))
            log = io.StringIO()
            result = unittest.TextTestRunner(stream=log).run(suite)
            if not result.wasSuccessful() or result.testsRun != len(names) or result.skipped:
                raise RuntimeError(log.getvalue())
            cases = []
            for center, radius in [(0.5, 0), (0.49, 0), (0.49, 0.02), (0.49, 0.05)]:
                def margin(t):
                    return radius**2 - (t-center)**2
                rule = e.Constraint("peak", margin, "ge")
                expected = [(center-radius, center+radius)]
                old = e.feasible_windows([rule], 0, 1, 0.4)
                # Analytically complete derivative partition for this quadratic family only.
                # For closed sets keep the critical point and both endpoints independently.
                cuts = [0.0, center, 1.0]
                for a, b in zip(cuts, cuts[1:]):
                    if margin(a)*margin(b) < 0:
                        cuts.append(e.bisect_root(margin, a, b, tol=1e-14))
                cuts.sort()
                pieces = [(x, x) for x in cuts if margin(x) >= -1e-12]
                pieces += [(a, b) for a, b in zip(cuts, cuts[1:]) if margin((a+b)/2) >= 0]
                fixed = e.merge_intervals(pieces)
                if len(fixed) != 1 or max(abs(x-y) for x, y in zip(fixed[0], expected[0])) > 1e-9:
                    raise RuntimeError((fixed, expected))
                cases.append(dict(center=center, radius=radius, truth=expected, upstream=old, partition=fixed))
            if cases[0]["upstream"] != [(0, 1)] or cases[1]["upstream"] != []:
                raise RuntimeError("canary no longer detects both failures")
            short = e.scan_roots(lambda x: x-0.3, 0, 0.1, 0.4)
            clipped = e.scan_roots(lambda x: x-0.3, 0, 0.1, min(0.1, 0.4))
            if clipped or not short or min(short) <= 0.1:
                raise RuntimeError("range control changed")
            return dict(commit=REV, blobs=PINS, passed=names, interval=[0, 1], step=0.4, cases=cases,
                        out_of_domain=dict(interval=[0, 0.1], step=0.4, function="x-0.3",
                                           expected=[], upstream=short, clipped=clipped))
        finally:
            sys.path.pop(0)
            for name in PINS:
                sys.modules.pop(name, None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    text = json.dumps(run(), ensure_ascii=False, indent=2)+"\n"
    if args.write:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_bytes(text.encode("utf-8"))
    if OUTPUT.read_text(encoding="utf-8") != text:
        raise RuntimeError("results changed")
    print(hashlib.sha256(text.encode("utf-8")).hexdigest())
