#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J58 lightweight regression: J55/J56/J57 standalone scripts.
No GitHub Actions or third-party package; run from the '实验' directory:
    python 实验/历推J58_三轮回归入口_无第三方依赖_chatgpt.py
Verifies syntax, exit status, and independent output invariants; historical manuscripts are not tested.
"""
import json
import os
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
TARGETS = {
    "J55": "历推J55_梵唐十二宫宿足同构_28宿宿直循环与错位负控_chatgpt.py",
    "J56": "历推J56_840土曜儒略公历换算_27宿28宿错位_1113双日界负控_chatgpt.py",
    "J57": "历推J57_1004_1007_1010具注历积日纳音七曜_420周期与牛女界限_chatgpt.py",
}


def check_record(tag, obj):
    if tag == "J55":
        assert obj["cross_language_exact_zodiac_signs"] == 12
        assert obj["quarters_total"] == 108
        assert all(count == 0 for count in obj["wrong_zodiac_sign_shifts_matches"].values())
    elif tag == "J56":
        assert obj["JDN"] == 2027905
        assert obj["same_seed_first_27_vs_28_mismatch_day"] == 25
        assert obj["1113_julian_old_JDN"] == 2127595
        assert obj["1113_julian_next_JDN"] == 2127596
    elif tag == "J57":
        assert obj["period_days"] == 420
        assert obj["nayin_weekday_same_glyph_8_days"] == 3
        assert len(obj["anchors"]) == 7
        assert obj["1007_month8_day9_frozen"]["ancient_9th_day_ink"] == "UNREAD"


def main():
    outputs = []
    env = os.environ.copy()
    env.pop("PYTHONOPTIMIZE", None)  # Preserve assertions in child scripts.
    for tag, filename in TARGETS.items():
        path = HERE / filename
        if not path.is_file():
            raise FileNotFoundError(f"{tag}: missing {path}")
        proc = subprocess.run(
            [sys.executable, "-B", str(path)], capture_output=True, text=True,
            encoding="utf-8", env=env, timeout=20, check=True,
        )
        obj = json.loads(proc.stdout)
        check_record(tag, obj)
        outputs.append({"script": tag, "result": "PASS", "file": filename})
    print(json.dumps({
        "result": "PASS", "executed": len(outputs), "python_version": sys.version.split()[0],
        "tests": outputs,
        "limits": ["Model and date arithmetic only", "Does not verify ancient images or orbital ephemerides", "Does not imply remote GitHub Actions CI"],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
