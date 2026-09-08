#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""零结果登记闸 zero_result_gate（Claude-A, 2026-09-08）
=========================================================
【为什么要有这一条】
`preflight_mingli.py` 的 **P3 docstring 声称「任何 0/N 结论必须配正对照」，
但实现只硬编码覆盖 DoF 线三个函数**（`s_huayao`/`s_jiugong`/`s_qizheng`）——
一八五续查出的作用域超发。于是 Codex 的 v3.6 工件里那个
`aspect_reverse_route: 0` 完全不在 P3 视野里，而它恰好是**结构上不可能非零**的。

本闸补上通用扫描，并且**不把三种 0 当同一个 0**：

    LIVE      检测器已被证明能翻（有正对照且能跑）⇒ 这个 0 是**真零**
    NOT_RUN   分母为 0，什么都没测         ⇒ **不是零结果，是缺件**
    DEAD      检测器结构上不可能非零        ⇒ **红灯**（除非是已裁决的历史快照）

【机械判据】
  1. 扫 `凭证/**/*.json` 里的**全部零值整数字段**（bool 除外）。
     〔★2026-09-08 修（code-review 抓出）：初版只认 leaf 名为 count/*_count/n/hits
       的零，而头部却写「每个 0」——**又一次范围词超发，和它要修的 P3 同型**。
       实测那个命名过滤只覆盖 6/13＝**46%**，逃掉的里面包含 `blind_holdout` 与
       `checks_run`（后者正是「该行一条域证据都没查」那个数）。现已去掉过滤。〕
     登记表的 `json_path` 支持 `[*]` 通配（列表下标归一化），
     所以 `results[*].DomainConfirmation.checks_run` 一条即可覆盖整列。
  2. 逐条比对 `工具/零结果登记表.tsv`。
  3. **未登记的零 ⇒ 红灯**（这是本闸的主判据）。
  4. 登记为 DEAD 而**没有裁决引用**（verdict_ref 空）⇒ 红灯。
  5. 登记为 LIVE 但正对照命令**指向不存在的文件** ⇒ 红灯。
  6. NOT_RUN 与 DEAD 的条数**单列上报，不计入绿**——缺件必须与不过分开报。
  7. 打印**覆盖数/总数**（范围词不许裸奔）。

【★翻面 canary（两侧都测，否则本闸自己就是空转）】
  正：注入一个**未登记**的零 ⇒ 必须被抓；
  负：注入一个**已登记 LIVE**的零 ⇒ 必须不被抓（防误伤）；
  正：注入一条 **DEAD 但无裁决引用**的登记 ⇒ 必须被抓。

用法：
    python 工具/zero_result_gate.py            # 扫仓库
    python 工具/zero_result_gate.py --self-test
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
REGISTRY = HERE / "零结果登记表.tsv"
ZERO_LEAVES = {"count", "n", "hits"}
CLASSES = {"LIVE", "NOT_RUN", "DEAD"}


def walk(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from walk(v, "%s.%s" % (path, k) if path else str(k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from walk(v, "%s[%d]" % (path, i))
    else:
        yield path, obj


def is_zero_int(val) -> bool:
    """任何零值整数（不含 bool）——用于算命名覆盖率的分母。"""
    return isinstance(val, int) and not isinstance(val, bool) and val == 0


def normalize_path(path: str) -> str:
    """列表下标归一化：results[4].x -> results[*].x，让登记表一条覆盖整列。"""
    return re.sub(r"\[\d+\]", "[*]", path)


def is_zero_claim(path, val) -> bool:
    """★不再做命名过滤：任何零值整数都要登记。"""
    return is_zero_int(val)


def scan_zeros(root: Path) -> List[Tuple[str, str]]:
    out = []
    for f in sorted(root.glob("凭证/**/*.json")):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        rel = f.relative_to(root).as_posix()
        for p, v in walk(d):
            if is_zero_claim(p, v):
                out.append((rel, p))
    return out


def load_registry(path: Path) -> Dict[Tuple[str, str], Dict[str, str]]:
    reg = {}
    if not path.exists():
        return reg
    with path.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            key = (row["artifact"].strip(), row["json_path"].strip())
            # 登记表里写 [*] 的条目原样存；查表时两种键都试

            reg[key] = {k: (v or "").strip() for k, v in row.items()}
    return reg


def _run_control(cmd: str, root: Path):
    """真跑正对照命令，返回 (是否退出码 0, 说明)。"""
    import shlex
    import subprocess
    try:
        argv = shlex.split(cmd)
        if argv and argv[0] in ("python", "python3"):
            argv[0] = sys.executable
        r = subprocess.run(argv, cwd=str(root), capture_output=True,
                           timeout=180, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            tail = (r.stderr or r.stdout or "").strip().splitlines()
            return False, "退出码 %d: %s" % (r.returncode, tail[-1][:120] if tail else "")
        return True, "退出码 0"
    except Exception as e:
        return False, repr(e)[:140]


def check(zeros, registry, root: Path, run_controls: bool = True):
    """返回 (红灯列表, 分类计数, 覆盖数)。run_controls=False 仅供 self_test 用。"""
    red: List[str] = []
    counts = {c: 0 for c in CLASSES}
    covered = 0
    for key in zeros:
        entry = registry.get(key) or registry.get((key[0], normalize_path(key[1])))
        if entry is None:
            red.append("未登记的零结果：%s :: %s" % key)
            continue
        covered += 1
        cls = entry.get("class", "")
        if cls not in CLASSES:
            red.append("登记类别非法（%r）：%s :: %s" % (cls, key[0], key[1]))
            continue
        counts[cls] += 1
        if cls == "DEAD" and not entry.get("verdict_ref"):
            red.append("DEAD 但无裁决引用：%s :: %s" % key)
        if cls == "LIVE":
            pc = entry.get("positive_control", "")
            if not pc or pc.startswith("NONE"):
                red.append("LIVE 但无正对照命令：%s :: %s" % key)
            else:
                tokens = [t for t in pc.split() if t.endswith(".py")]
                missing = [t for t in tokens if not (root / t).exists()]
                if missing:
                    red.append("正对照命令指向不存在的文件（%s）：%s :: %s"
                               % (",".join(missing), key[0], key[1]))
                elif run_controls:
                    # ★2026-09-08:原先只查文件存在、从不运行 => 一个已经失效的正对照
                    # 仍会被判 LIVE("真零")。这正是本闸声称要防的"闸看起来在、其实没守"。
                    ok, detail = _run_control(pc, root)
                    if not ok:
                        red.append("正对照**运行失败**（%s）：%s :: %s" % (detail, key[0], key[1]))
    return red, counts, covered


def self_test() -> int:
    base_reg = {
        ("a.json", "x.count"): {"artifact": "a.json", "json_path": "x.count",
                                "class": "LIVE", "positive_control": "python 工具/zero_result_gate.py --self-test",
                                "verdict_ref": "test", "note": ""},
    }
    root = REPO
    # 负 canary：已登记 LIVE 的零，不得被抓
    red, counts, cov = check([("a.json", "x.count")], base_reg, root, run_controls=False)
    assert red == [], "负canary 失败：已登记 LIVE 的零被误伤 -> %s" % red
    assert counts["LIVE"] == 1 and cov == 1

    # 正 canary ①：未登记的零必须被抓
    red, _, _ = check([("b.json", "y.count")], base_reg, root, run_controls=False)
    assert any("未登记" in r for r in red), "正canary① 失败：未登记的零没被抓"

    # 正 canary ②：DEAD 但无裁决引用必须被抓
    reg2 = dict(base_reg)
    reg2[("c.json", "z.count")] = {"artifact": "c.json", "json_path": "z.count",
                                   "class": "DEAD", "positive_control": "NONE:structurally_impossible",
                                   "verdict_ref": "", "note": ""}
    red, _, _ = check([("c.json", "z.count")], reg2, root, run_controls=False)
    assert any("DEAD 但无裁决引用" in r for r in red), "正canary② 失败"

    # 正 canary ③：LIVE 但正对照指向不存在的文件必须被抓
    reg3 = dict(base_reg)
    reg3[("d.json", "w.count")] = {"artifact": "d.json", "json_path": "w.count",
                                   "class": "LIVE", "positive_control": "python 工具/不存在的东西.py --self-test",
                                   "verdict_ref": "test", "note": ""}
    red, _, _ = check([("d.json", "w.count")], reg3, root, run_controls=False)
    assert any("不存在的文件" in r for r in red), "正canary③ 失败"

    # 正 canary ④：类别非法必须被抓
    reg4 = dict(base_reg)
    reg4[("e.json", "v.count")] = {"artifact": "e.json", "json_path": "v.count",
                                   "class": "MAYBE", "positive_control": "", "verdict_ref": "", "note": ""}
    red, _, _ = check([("e.json", "v.count")], reg4, root, run_controls=False)
    assert any("类别非法" in r for r in red), "正canary④ 失败"

    # ★正canary⑤(2026-09-08 补):正对照命令**真跑失败**必须被抓。
    reg5 = dict(base_reg)
    reg5[("f.json", "u.count")] = {
        "artifact": "f.json", "json_path": "u.count", "class": "LIVE",
        # 这条命令文件存在但必定非零退出(未知参数)
        "positive_control": "python 工具/zero_result_gate.py --this-flag-does-not-exist",
        "verdict_ref": "test", "note": ""}
    red, _, _ = check([("f.json", "u.count")], reg5, root, run_controls=True)
    assert any("运行失败" in r for r in red), "正canary⑤ 失败:坏掉的正对照没被抓 -> %s" % red

    print("ZERO_RESULT_GATE_SELF_TEST_PASS 6")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--root", type=Path, default=REPO)
    args = ap.parse_args(argv)
    if args.self_test:
        return self_test()

    zeros = scan_zeros(args.root)
    registry = load_registry(REGISTRY)
    red, counts, covered = check(zeros, registry, args.root)

    print("   零值整数字段（全扫，无命名过滤）= %d ；登记覆盖 = %d/%d"
          % (len(zeros), covered, len(zeros)))
    print("   分类：LIVE(真零，检测器已证能翻)=%d ｜ NOT_RUN(分母为 0，缺件)=%d ｜ DEAD(结构性死检测器)=%d"
          % (counts["LIVE"], counts["NOT_RUN"], counts["DEAD"]))
    if counts["NOT_RUN"] or counts["DEAD"]:
        print("   ⚠ 缺件与死检测器**单列，不计入绿**：NOT_RUN=%d、DEAD=%d（各自的裁决引用见登记表）"
              % (counts["NOT_RUN"], counts["DEAD"]))
    for r in red:
        print("   ✗ " + r)
    return 2 if red else 0


if __name__ == "__main__":
    raise SystemExit(main())
