#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""信息贡献闸 information_contribution_gate（Claude-A, 2026-09-08）
===================================================================
【为什么要有这一条】
一八八续的教训：我用「消融前后互异数下降」去说 `relative_house` 有贡献，
但**去掉一个 12 值字段本来就几乎必然减少元组互异数**——那是构造性必然，
不是证据。真正的对照是**同基数随机标签**。

    要说「字段 F 有信息」，光比【消融前后】不够，必须比【同基数随机标签】。

一八九续把这条记为待办（当时只有一次性脚本）。本文件把它做成机械件。

【★分类名只描述判据本身，不含解释】
这是一八八续立的纪律（我连续两次给读数起了比它支持的更强的名字）。所以三类叫：

    NO_GAIN_OVER_ABLATION   real <= ablate            —— 加上该字段没有增加度量
    INSIDE_RANDOM_RANGE     经验 p > alpha              —— 与随机标签不可区分
    OUTSIDE_RANDOM_RANGE    经验 p <= alpha             —— 与随机标签可区分

〔★2026-09-08 修（code-review 抓出）：初版直接拿 **10 次抽样的 min/max** 当硬边界，
  没有零假设、没有 p、没有不确定性处理——极端统计量在 n=10 下极不稳定，边界情形
  会随 seed 翻分类，而闸会把这种翻转报成「结论漂移」红灯。且与项目 P8「报 p 须
  声明检验类型」冲突。现改为**单侧经验 Monte Carlo p（加一校正）**：
      p = (#{随机臂至少与 real 同样极端} + 1) / (n_random + 1)
  并配**设计容量闸**：若 1/(n_random+1) > alpha，该设计在最理想情况下也到不了
  显著，直接判 UNDERPOWERED 红灯，而**不是**悄悄判 INSIDE（这正是 P8 的规矩）。〕

**解释写在登记表的 note 与备忘里，不写在类名里。**
（例：`OUTSIDE_RANDOM_RANGE` 且 real 偏低 = 该字段与其余字段共享底层量、是相关
不是独立；这句是解释，不是判据。）

【探针契约】登记的每条主张必须提供一个模块，暴露：

    contribution_probe(mode, seed=0, grid=N) -> float
    mode ∈ {"real", "ablate", "random"}

【机械判据】
  1. 登记表里每条主张，当场重算三种 mode，得出分类；
  2. **重算分类 != 登记的 expected_class ⇒ 红灯**（结论漂移／移靶都会在这里现形）；
  3. 探针模块不存在、不暴露 contribution_probe、或声明基数与探针不符 ⇒ 红灯。

【★翻面 canary（两侧都测，否则本闸自己就是空转）】
  正①：字段=与其余部分**独立的噪声**   ⇒ 必须判 INSIDE_RANDOM_RANGE（不得判 OUTSIDE）
  正②：字段=**部分相关**（只切开一部分组）⇒ 必须判 OUTSIDE_RANDOM_RANGE
  正③：字段=其余部分的**确定性函数**   ⇒ 必须判 NO_GAIN_OVER_ABLATION
        〔2026-09-08：此条原先我预期 OUTSIDE，**被 canary 当场抓错**——
          一个完全由其余部分决定的字段【一点新分辨力都不加】，real==ablate，
          判 NO_GAIN 才是对的。错的是我的预期，不是分类器。〕
  正④：字段=**常量**                 ⇒ 必须判 NO_GAIN_OVER_ABLATION
  正⑤：登记类别与重算**不符**         ⇒ 必须红灯
  负 ：登记类别与重算**相符**         ⇒ 必须不红（防误伤）

用法：
    python 工具/information_contribution_gate.py
    python 工具/information_contribution_gate.py --self-test
"""

from __future__ import annotations

import argparse
import csv
import importlib.util
import random
import sys
from pathlib import Path
from types import ModuleType  # noqa: F401
from typing import Callable, Dict, List, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
REGISTRY = HERE / "信息贡献登记表.tsv"

NO_GAIN = "NO_GAIN_OVER_ABLATION"
INSIDE = "INSIDE_RANDOM_RANGE"
OUTSIDE = "OUTSIDE_RANDOM_RANGE"
CLASSES = {NO_GAIN, INSIDE, OUTSIDE}
ALPHA = 0.05


def empirical_p(real: float, randoms: List[float]) -> float:
    """单侧经验 Monte Carlo p（加一校正）。方向由 real 落在随机分布哪一侧决定。"""
    n = len(randoms)
    if n == 0:
        return 1.0
    mid = sorted(randoms)[n // 2]
    if real <= mid:
        extreme = sum(1 for r in randoms if r <= real)
    else:
        extreme = sum(1 for r in randoms if r >= real)
    return (extreme + 1) / (n + 1)


def design_floor(n_random: int) -> float:
    """该设计在最理想情况下能到的最小 p。"""
    return 1.0 / (n_random + 1)


def classify(real: float, ablate: float, randoms: List[float]) -> str:
    """判据表达式即分类名，不做解释。"""
    if real <= ablate:
        return NO_GAIN
    return OUTSIDE if empirical_p(real, randoms) <= ALPHA else INSIDE


def measure(probe: Callable, grid: int, n_random: int):
    real = probe("real", grid=grid)
    ablate = probe("ablate", grid=grid)
    randoms = [probe("random", seed=k, grid=grid) for k in range(n_random)]
    return real, ablate, randoms


def load_probe(module_rel: str, root: Path) -> Tuple[Callable, "ModuleType"]:
    path = root / module_rel
    if not path.exists():
        raise FileNotFoundError(module_rel)
    spec = importlib.util.spec_from_file_location("probe_%s" % path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    fn = getattr(mod, "contribution_probe", None)
    if fn is None:
        raise AttributeError("%s 未暴露 contribution_probe" % module_rel)
    return fn, mod


def load_registry(path: Path) -> List[Dict[str, str]]:
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as fh:
        return [{k: (v or "").strip() for k, v in row.items()}
                for row in csv.DictReader(fh, delimiter="\t")]


def run_registry(rows, root: Path, verbose=True):
    red: List[str] = []
    results = []
    for row in rows:
        cid = row.get("claim_id", "?")
        try:
            probe, mod = load_probe(row["probe_module"], root)
        except Exception as e:
            red.append("%s：探针不可用（%r）" % (cid, e))
            continue
        declared_card = int(row.get("cardinality") or 0)
        actual_card = getattr(mod, "CARDINALITY", None)
        if actual_card is not None and declared_card and actual_card != declared_card:
            red.append("%s：声明基数 %d != 探针 CARDINALITY %d" % (cid, declared_card, actual_card))
            continue
        grid = int(row.get("grid") or 8)
        n_random = int(row.get("n_random") or 10)
        try:
            real, ablate, randoms = measure(probe, grid, n_random)
        except Exception as e:
            red.append("%s：探针运行失败（%r）" % (cid, e))
            continue
        # ★设计容量闸(P8 规矩):到不了显著的设计,直接红灯,不许悄悄判 INSIDE
        floor = design_floor(n_random)
        if floor > ALPHA:
            red.append("%s：**设计欠功效** n_random=%d ⇒ 最小可达 p=%.4f > alpha=%.2f，"
                       "该设计答不了这个问题（不是 INSIDE，是测不了）" % (cid, n_random, floor, ALPHA))
            continue
        got = classify(real, ablate, randoms)
        pval = empirical_p(real, randoms)
        exp = row.get("expected_class", "")
        if exp not in CLASSES:
            red.append("%s：登记类别非法（%r）" % (cid, exp))
            continue
        if got != exp:
            red.append("%s：**结论漂移** 登记=%s 重算=%s（real=%.0f ablate=%.0f "
                       "rand=[%.0f..%.0f] p=%.4f）"
                       % (cid, exp, got, real, ablate, min(randoms), max(randoms), pval))
        results.append((cid, row.get("field", ""), real, ablate, randoms, got, exp))
        if verbose:
            print("   %-28s field=%-10s real=%.0f ablate=%.0f rand=[%.0f..%.0f] "
                  "p=%.4f(单侧MC加一, n=%d, 下界%.4f) ⇒ %s%s"
                  % (cid, row.get("field", ""), real, ablate, min(randoms), max(randoms),
                     pval, n_random, floor, got, "" if got == exp else "  ✗与登记不符"))
    return red, results


# ────────────────────────── 合成探针（canary 用） ──────────────────────────
def _synthetic(kind: str):
    """构造四种**已知答案**的探针，用来两侧夹住分类器。

    构造：40 个条目，其余部分 rest = i % 20（20 个互异值），故 ablate 恒 = 20。
      noise         字段与 rest 独立随机 ⇒ 行为与随机标签臂同分布 ⇒ INSIDE
      partial       字段只切开 5 组      ⇒ real=25：高于 ablate 但远低于随机 ⇒ OUTSIDE
      deterministic 字段 = rest 的函数   ⇒ 一点新分辨力都不加，real=ablate ⇒ NO_GAIN
      constant      字段恒定             ⇒ 同上 ⇒ NO_GAIN
    """
    # ★2026-09-08 修(code-review 抓出):初版 BASE_N 恒为 40、完全忽略 grid,
    # 于是四条 canary 都没验过契约里 grid 的语义。现让规模随 grid 变。
    CARD = 12

    def probe(mode="real", seed=0, grid=8):
        BASE_N = 5 * grid
        rng_field = random.Random(7)          # 字段本身固定，不随 seed 变
        rng_rand = random.Random(1000 + seed)  # 随机标签臂
        half = BASE_N // 2
        seen = set()
        for i in range(BASE_N):
            rest = i % half                    # 其余部分：half 个互异值
            dup = i // half                    # 0/1：同一 rest 的两个副本
            if mode == "ablate":
                seen.add(("rest", rest))
                continue
            if mode == "random":
                seen.add(("rest", rest, rng_rand.randrange(CARD)))
                continue
            if kind == "noise":                # 与其余部分独立的噪声
                f = rng_field.randrange(CARD)
            elif kind == "partial":            # 只切开一部分组（部分相关）
                f = dup if rest < max(1, half // 4) else 0
            elif kind == "deterministic":      # 其余部分的确定性函数
                f = rest % CARD
            elif kind == "constant":           # 常量
                f = 0
            else:
                raise ValueError(kind)
            seen.add(("rest", rest, f))
        return float(len(seen))

    return probe


def self_test() -> int:
    # 正① 噪声字段 ⇒ 必须 INSIDE（不得 OUTSIDE）
    p = _synthetic("noise")
    r, a, rs = measure(p, 8, 20)
    got = classify(r, a, rs)
    assert got == INSIDE, "正canary① 失败:噪声字段判成 %s(应 %s) real=%s rand=[%s..%s]" % (
        got, INSIDE, r, min(rs), max(rs))

    # 正② 部分相关字段 ⇒ 必须 OUTSIDE（高于 ablate 但远低于随机）
    p = _synthetic("partial")
    r, a, rs = measure(p, 8, 20)
    got = classify(r, a, rs)
    assert got == OUTSIDE, "正canary② 失败:部分相关字段判成 %s(应 %s) real=%s ablate=%s rand=[%s..%s]" % (
        got, OUTSIDE, r, a, min(rs), max(rs))

    # 正③ 确定性字段 ⇒ 必须 NO_GAIN（它一点新分辨力都不加）
    p = _synthetic("deterministic")
    r, a, rs = measure(p, 8, 20)
    got = classify(r, a, rs)
    assert got == NO_GAIN, "正canary③ 失败:确定性字段判成 %s(应 %s)" % (got, NO_GAIN)

    # 正④ 常量字段 ⇒ 必须 NO_GAIN
    p = _synthetic("constant")
    r, a, rs = measure(p, 8, 20)
    got = classify(r, a, rs)
    assert got == NO_GAIN, "正canary④ 失败:常量字段判成 %s(应 %s)" % (got, NO_GAIN)

    # 正④ 登记类别与重算不符 ⇒ 必须红灯；负 相符 ⇒ 不得红灯
    # ★正canary⑦(2026-09-08 补):欠功效的设计必须红灯,不得悄悄判 INSIDE
    under = {"claim_id": "syn_underpowered", "probe_module": "工具/information_contribution_gate.py",
             "field": "f", "cardinality": "12", "grid": "8", "n_random": "5",
             "expected_class": INSIDE, "verdict_ref": "test", "note": ""}
    red, _ = run_registry([under], REPO, verbose=False)
    assert any("设计欠功效" in r for r in red), "正canary⑦ 失败:欠功效设计没红灯"

    row_ok = {"claim_id": "syn_ok", "probe_module": "工具/information_contribution_gate.py",
              "field": "f", "cardinality": "12", "grid": "8", "n_random": "20",
              "expected_class": INSIDE, "verdict_ref": "test", "note": ""}
    # 用本文件自身当探针模块：它暴露 contribution_probe（下方定义，等价于噪声探针）
    red, _ = run_registry([row_ok], REPO, verbose=False)
    assert red == [], "负canary 失败:相符却红灯 -> %s" % red
    row_bad = dict(row_ok, claim_id="syn_bad", expected_class=OUTSIDE)
    red, _ = run_registry([row_bad], REPO, verbose=False)
    assert any("结论漂移" in r for r in red), "正canary⑤ 失败:不符却没红灯"

    # ★正canary⑥(2026-09-08 补):grid 必须真的影响测量,否则契约形同虚设
    p = _synthetic("noise")
    assert p("ablate", grid=8) != p("ablate", grid=24), "grid 未影响测量 ⇒ 契约形同虚设"

    print("INFO_CONTRIB_GATE_SELF_TEST_PASS 8")
    return 0


# 本文件自身也暴露一个探针（= 噪声探针），仅供 self_test 的登记表 canary 使用。
CARDINALITY = 12
_self_probe = _synthetic("noise")


def contribution_probe(mode="real", seed=0, grid=8):
    return _self_probe(mode, seed=seed, grid=grid)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args(argv)
    if args.self_test:
        return self_test()
    try:
        self_test()
    except AssertionError as e:
        print("   ✗ canary 失败:%s ⇒ 闸空转" % e)
        return 2
    rows = load_registry(REGISTRY)
    if not rows:
        print("   登记表为空 ⇒ **未测到**（不是通过）")
        return 3
    print("   登记的信息贡献主张 = %d 条" % len(rows))
    red, _ = run_registry(rows, REPO)
    for r in red:
        print("   ✗ " + r)
    return 2 if red else 0


if __name__ == "__main__":
    raise SystemExit(main())
