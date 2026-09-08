#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""跨盘碰撞的机制（★预注册） collision_mechanism_prereg
========================================================
作者：Claude-A　日期：2026-09-08

【为什么】一九二续在散布网格上测出 **148 次跨盘碰撞**（两张不同的盘在同一
(MD,AD) 下被压成同一条主张），并**明确没有编解释**。本文件查它的机制。

【★先把两件事分开——这是本轮的全部要点】

    **采样重复**：网格里两张盘恰好有相同的关键三元组 ⇒ **不是算子的信息损失**，
                 是我的网格里出现了重复样本。
    **真信息损失**：**不同**三元组被压成**同一条**主张 ⇒ **这才是算子丢了东西**。

把 148 次不加区分地叫「盲点」，等于把我自己的采样问题记到算子头上。

【关键三元组的推导（读代码得出，不是猜）】
`derived_claim` 实际只读四样东西：
  · `ad_node.lorded_houses` ← 由 **asc** 决定（自有星座相对上升点的宫号）
  · `ad_node.house`         ← 由 **(ad_sign, asc)** 决定
  · `ad` 的 dignity          ← 由 **ad_sign** 决定
  · `rel = (ad_sign − md_sign) mod 12` ← 由 **(ad_sign, md_sign)** 决定
⇒ **claim = f(asc_sign, ad_sign, md_sign)**，盘里其余一切（其他行星、度数、
  sambandha、vargas）**在构造上就不可见**。故关键三元组 = `(asc, ad_sign, md_sign)`。

【★★开跑前钉死的三条预言（先写、后算）】

  C1. **存在「三元组相同」的碰撞**（即网格里有重复样本）。⇒ 若为 0，C1 证伪。

  C2. **存在「三元组不同、主张相同」的碰撞**——即算子确有真信息损失。
      ⇒ 若为 0，说明 148 次**全部**是采样重复，算子在三元组这一层是**无损**的，
        C2 证伪（而这会是对算子有利的结论）。

  C3. **真信息损失的碰撞，其 `rel` 必定相同**。
      理由：`process` 是 12→12 的双射（`PROCESS_BY_RELATIVE_HOUSE`），rel 不同
      则 process 必不同、主张必不同。故差异只可能被 `target_houses` 的**集合性**
      吸收。⇒ 若存在 rel 不同却主张相同的碰撞，C3 证伪，说明我对算子的读解有误。

【★注入式 canary（两侧）】
  ★自洽：本表用到的每一张盘（含扰动后的）都必须通过 `dc.chart_self_consistent()`
      ——「旋转 asc 却不同步移 lorded_houses」这个 bug 本会话已犯三次，产出的盘
      宫位按新 asc、宫主按旧 asc，读数看着正常而结论是假的。现做成硬闸。
  正：构造两张 `(asc, ad_sign, md_sign)` 完全相同、但其余行星不同的盘
      ⇒ **必须**判为碰撞（证明检测识别得出碰撞，且证实"其余一切不可见"）。
  负：构造两张只有 `md_sign` 不同（故 rel 不同）的盘
      ⇒ **必须**判为不碰撞（证明检测不把不同的判成相同）。

【★口径】测容量，不测效力。中性历元网格，不使用任何真人生辰。

用法：
    python 凭证/jyotisha_event_network_v3_7_claude/collision_mechanism_prereg_v3_7_claude.py
"""

from __future__ import annotations

import copy
import importlib.util
import sys
from collections import Counter
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
_s = importlib.util.spec_from_file_location("dc", HERE / "derived_claim_v3_7_claude.py")
dc = importlib.util.module_from_spec(_s)
_s.loader.exec_module(dc)

_r = importlib.util.spec_from_file_location("res", HERE / "claim_resolution_prereg_v3_7_claude.py")
res = importlib.util.module_from_spec(_r)
_r.loader.exec_module(res)

GRAHAS = res.GRAHAS
PAIRS = res.PAIRS


def triple(chart, md, ad):
    """关键三元组 (asc_sign, ad_sign, md_sign)。"""
    p = chart.get("planets", {})
    return (chart.get("asc_sign"),
            (p.get(ad) or {}).get("sign"),
            (p.get(md) or {}).get("sign"))


def rel_of(chart, md, ad):
    p = chart.get("planets", {})
    mi = dc.v37.sign_index((p.get(md) or {}).get("sign"))
    ai = dc.v37.sign_index((p.get(ad) or {}).get("sign"))
    if mi is None or ai is None:
        return None
    return (ai - mi) % 12 + 1


def run():
    charts = res.spread_charts()
    same_triple = 0
    diff_triple = []          # (md, ad, i, j)
    rel_mismatch = 0
    for m, a in PAIRS:
        seen = {}
        for i, ch in enumerate(charts):
            k = dc.key(dc.derived_claim(ch, m, a))
            if k in seen:
                j = seen[k]
                if triple(ch, m, a) == triple(charts[j], m, a):
                    same_triple += 1
                else:
                    diff_triple.append((m, a, j, i))
                    if rel_of(ch, m, a) != rel_of(charts[j], m, a):
                        rel_mismatch += 1
            else:
                seen[k] = i

    # 真信息损失的碰撞：差异出现在哪一位？
    diff_where = Counter()
    for m, a, j, i in diff_triple:
        t1, t2 = triple(charts[j], m, a), triple(charts[i], m, a)
        tag = "".join(c for c, x, y in zip("Aam", t1, t2) if x != y)  # A=asc a=ad_sign m=md_sign
        diff_where[tag] += 1

    # ★正 canary：三元组相同、其余行星不同 ⇒ 必碰撞
    base = copy.deepcopy(charts[0])
    twin = copy.deepcopy(charts[0])
    md, ad = "Jupiter", "Saturn"
    for n, raw in twin["planets"].items():
        if n in (md, ad):
            continue
        si = dc.v37.sign_index(raw.get("sign"))
        if si is not None:
            raw["sign"] = dc.v37.SIGNS[(si + 3) % 12]
            raw["house"] = ((si + 3) - dc.v37.sign_index(twin["asc_sign"])) % 12 + 1
    pos_ok = (dc.key(dc.derived_claim(base, md, ad)) == dc.key(dc.derived_claim(twin, md, ad))
              and triple(base, md, ad) == triple(twin, md, ad))

    # ★负 canary：只改 md_sign（rel 变） ⇒ 必不碰撞
    other = copy.deepcopy(charts[0])
    si = dc.v37.sign_index(other["planets"][md]["sign"])
    other["planets"][md]["sign"] = dc.v37.SIGNS[(si + 4) % 12]
    # ★自洽闸首次运行就抓到这里:改了星座却没更新 house(同一 bug 类,第四次)。
    other["planets"][md]["house"] = ((si + 4) - dc.v37.sign_index(other["asc_sign"])) % 12 + 1
    neg_ok = dc.key(dc.derived_claim(base, md, ad)) != dc.key(dc.derived_claim(other, md, ad))

    # ★自洽闸：本表用到的每张盘都必须自洽，否则读数作废
    inconsistent = []
    for i, ch in enumerate(charts + [base, twin, other]):
        v = dc.chart_self_consistent(ch)
        if v:
            inconsistent.append((i, v[:2]))

    return {"inconsistent": inconsistent,
            "n_charts": len(charts), "total": same_triple + len(diff_triple),
            "same_triple": same_triple, "diff_triple": len(diff_triple),
            "rel_mismatch": rel_mismatch, "diff_where": dict(diff_where),
            "canary_pos": pos_ok, "canary_neg": neg_ok,
            "examples": diff_triple[:5], "charts": charts}


def verdict(o):
    return {"self_consistent": not o["inconsistent"],
            "canary_pos": o["canary_pos"], "canary_neg": o["canary_neg"],
            "C1": o["same_triple"] > 0,
            "C2": o["diff_triple"] > 0,
            "C3": o["rel_mismatch"] == 0}


def main():
    print("=" * 84)
    print("  跨盘碰撞的机制（★预注册判据见 docstring）")
    print("  ★要点：把【采样重复】与【真信息损失】分开——不然是把我的网格问题记到算子头上")
    print("=" * 84)
    o = run()
    print("\n  散布网格 %d 张盘 × %d 个有序对；碰撞总数 = %d"
          % (o["n_charts"], len(PAIRS), o["total"]))
    print("  ① **采样重复**（三元组 (asc, ad_sign, md_sign) 相同）= %d" % o["same_triple"])
    print("  ② **真信息损失**（三元组不同、主张相同）    = %d" % o["diff_triple"])
    if o["total"]:
        print("     ⇒ 真信息损失占碰撞的 %.1f%%" % (100.0 * o["diff_triple"] / o["total"]))
    print("  ③ 真信息损失里 rel 不同的 = %d（C3 预测为 0）" % o["rel_mismatch"])
    if o["diff_where"]:
        print("     差异出现在哪一位（A=asc, a=ad_sign, m=md_sign）：%s" % o["diff_where"])
    for m, a, j, i in o["examples"]:
        print("     例：(MD=%s, AD=%s) 盘#%d %s  ==  盘#%d %s"
              % (m, a, j, triple(o["charts"][j], m, a), i, triple(o["charts"][i], m, a)))

    v = verdict(o)
    print("\n" + "=" * 84)
    print("  ★逐条机械比对")
    print("=" * 84)
    print("   ★盘面自洽（lorded_houses 与 asc 一致）?      %s"
          % ("✓" if v["self_consistent"] else "✗ 全表作废：%s" % o["inconsistent"][:2]))
    print("   正canary 三元组相同+其余不同 ⇒ 必碰撞 ? %s" % ("✓" if v["canary_pos"] else "✗ 全表作废"))
    print("   负canary 只改 md_sign ⇒ 必不碰撞 ?      %s" % ("✓" if v["canary_neg"] else "✗ 全表作废"))
    for k, d in (("C1", "存在三元组相同的碰撞（采样重复）"),
                 ("C2", "存在三元组不同、主张相同的碰撞（真信息损失）"),
                 ("C3", "真信息损失的碰撞 rel 必定相同")):
        print("   %s %-44s %s" % (k, d, "✓ 命中" if v[k] else "✗ 证伪"))

    if not (v["self_consistent"] and v["canary_pos"] and v["canary_neg"]):
        print("\n  ⇒ ★canary 失败，本表读数作废。")
        return 2
    print("\n  ⇒ 三条预言命中 %d/3。" % sum(1 for k in ("C1", "C2", "C3") if v[k]))
    print("  ⚠ 口径不变：这是容量读数。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
