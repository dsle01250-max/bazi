#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DerivedClaim 分辨率上限与盲点普查（★预注册） claim_resolution_prereg
========================================================================
作者：Claude-A　日期：2026-09-08

【为什么】一九一续修 canary 时**意外撞见**一个盲点：MD==AD 且该曜在自己两个
自有星座之间移动时，DerivedClaim 读的每个字段都相同、**分辨不出这两张盘**
（8/1944）。那是碰运气发现的，不是查出来的。本文件把它查全：

    **DerivedClaim 的分辨率上限是多少？它把哪些不同的盘压成同一条主张？**

这是「容量」问题的正面形式：一八八续问「它能不能分辨」，本轮问「它最多能分辨
几种」。**任何未来的预测任务，其可达上限都被这个数封顶。**

【方法】中性历元网格 24 张盘 × 81 个有序 (MD,AD) 对。
  ① **分辨率**：固定 (MD,AD)，24 张盘产生多少条互异主张？（上限 24）
  ② **碰撞**：哪两张盘被压成同一条？按机制归类。
  ③ **单点可见性**：把 AD 移到其余 11 个星座，有几个产生互异主张？（上限 12）

【★★开跑前钉死的三条预言（先写、后算）】

  R1. **分辨率达不到上限**：对 (MD,AD) 平均的互异主张数 **< 24**
      （即网格上必然存在碰撞）。⇒ 若 = 24，本条证伪，算子比我以为的更细。

  R2. **存在 MD ≠ AD 的碰撞**：碰撞不全部来自已具名的 MD==AD 机制。
      ⇒ 若所有碰撞都是 MD==AD，说明一九一续那条机制已经穷尽了盲点，R2 证伪。

  R3. **单点可见性 < 12**：把 AD 移遍 12 个星座，平均互异主张数 **< 12**
      （即"AD 在哪个星座"这一位信息**没有被完整读出**）。
      ⇒ 若 = 12，说明 AD 星座被完整分辨，R3 证伪。

【★注入式 canary（两侧）】
  正：把主张换成**包含 AD 星座本身**的加强版 ⇒ 单点可见性必须 = 12
      （证明测度能读出满分辨率，不是它本身瞎）。
  负：**同一张盘**与自身比较 ⇒ 碰撞率必须 = 100%、互异数必须 = 1
      （证明比较逻辑不会把相同的东西判成不同）。

【★★事后发现的一处测量假象（2026-09-08，跑完才查出，如实标注）】
  原网格 `dc.neutral_charts()` 是**每年 6 月 15 日 12:00 UT** —— 于是
  **太阳在 24 张盘里只走过 2 个星座**（恒在双子），水星/金星被太阳锁住
  （各 2 / 4 个星座）。碰撞排名 Sun 110 / Mercury 98 / Venus 49 最高，
  **完全由这个网格设计决定，不是算子的性质**。
  ⇒ 原网格上的分辨率数值**不可解释为算子分辨率**。本文件因此增加一个
    **散布网格**（在年内散开日期，让内行星走遍黄道），两个网格**并排报**，
    把假象摆出来而不是悄悄换掉。R1–R3 的预注册判据仍按**原网格**判定。

【★口径（照旧，不许省）】
  测**容量上限**，不测效力。分辨率高**不**说明分得对。
  中性历元网格，不使用任何真人生辰。

用法：
    python 凭证/jyotisha_event_network_v3_7_claude/claim_resolution_prereg_v3_7_claude.py
"""

from __future__ import annotations

import copy
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("dc", HERE / "derived_claim_v3_7_claude.py")
dc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(dc)

GRAHAS = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]
PAIRS = [(m, a) for m in GRAHAS for a in GRAHAS]


def strong_claim(chart, md, ad):
    """★正 canary 用的加强版主张：在原主张上补 AD 所在星座本身。"""
    c = dc.derived_claim(chart, md, ad)
    if not c.get("determinate"):
        return "<indet>"
    cl = dict(c["claim"])
    cl["_ad_sign"] = (chart.get("planets", {}).get(ad) or {}).get("sign")
    return json.dumps(cl, sort_keys=True, default=str)


def set_ad_sign(chart, ad, sign_idx):
    """把 AD 放到指定星座，并同步重算 house 与 dignity（不动 lorded_houses）。"""
    c = copy.deepcopy(chart)
    raw = (c.get("planets") or {}).get(ad)
    if not raw:
        return None
    new_sign = dc.v37.SIGNS[sign_idx % 12]
    raw["sign"] = new_sign
    raw["house"] = (sign_idx - dc.v37.sign_index(c["asc_sign"])) % 12 + 1
    raw["dignity"] = "own" if new_sign in dc.OWN_SIGNS.get(ad, set()) else None
    return c


def spread_charts(n=24):
    """★散布网格（事后新增）：在年内散开日期，让内行星走遍黄道。

    原网格固定 6/15，太阳恒在双子、内行星被锁住。这里让日期在年内均匀散开，
    同时跨年，使日心快曜与慢曜都有变化。
    """
    out = []
    for i in range(n):
        doy = int(1 + i * (365.0 / n))          # 年内均匀散开
        mo, dd = 1, doy
        for m_len in (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31):
            if dd <= m_len:
                break
            dd -= m_len
            mo += 1
        out.append(dc.adapter.structured_chart(2000 + i, mo, dd, 12, 0, 51.4778, 0.0, 0))
    return out


def resolution_of(charts):
    """固定 (MD,AD) 下,charts 产生多少互异主张;返回 (平均, 最小, 最大, 碰撞数)。"""
    res, coll = {}, 0
    for m, a in PAIRS:
        seen = set()
        for ch in charts:
            k = dc.key(dc.derived_claim(ch, m, a))
            if k in seen:
                coll += 1
            else:
                seen.add(k)
        res[(m, a)] = len(seen)
    return (sum(res.values()) / len(res), min(res.values()), max(res.values()), coll)


def sign_spread(charts):
    """各曜在网格里实际走过的星座数——用来暴露网格设计缺陷。"""
    return {g: len({(ch["planets"][g] or {}).get("sign") for ch in charts}) for g in GRAHAS}


def run():
    charts = dc.neutral_charts()

    # ① 分辨率：固定 (MD,AD)，24 张盘产生多少互异主张
    res = {}
    collisions = []          # (md, ad, chart_i, chart_j)
    for m, a in PAIRS:
        seen = {}
        for i, ch in enumerate(charts):
            k = dc.key(dc.derived_claim(ch, m, a))
            if k in seen:
                collisions.append((m, a, seen[k], i))
            else:
                seen[k] = i
        res[(m, a)] = len(seen)
    mean_res = sum(res.values()) / len(res)

    # ② 碰撞归类：MD==AD 与否
    coll_same = sum(1 for c in collisions if c[0] == c[1])
    coll_diff = len(collisions) - coll_same
    coll_by_ad = Counter(c[1] for c in collisions if c[0] != c[1])

    # ③ 单点可见性：AD 移遍 12 星座
    vis, vis_strong = [], []
    for ch in charts:
        for m, a in PAIRS:
            ks, kss = set(), set()
            for s in range(12):
                ch2 = set_ad_sign(ch, a, s)
                if ch2 is None:
                    continue
                ks.add(dc.key(dc.derived_claim(ch2, m, a)))
                kss.add(strong_claim(ch2, m, a))
            vis.append(len(ks))
            vis_strong.append(len(kss))
    mean_vis = sum(vis) / len(vis)
    mean_vis_strong = sum(vis_strong) / len(vis_strong)

    # ★负 canary：同一张盘与自身比
    self_same = all(dc.key(dc.derived_claim(charts[0], m, a))
                    == dc.key(dc.derived_claim(copy.deepcopy(charts[0]), m, a))
                    for m, a in PAIRS)

    # ★事后:散布网格对照
    sp = spread_charts()
    sp_stats = resolution_of(sp)
    orig_spread = sign_spread(charts)
    sp_spread = sign_spread(sp)

    return {"spread_stats": sp_stats, "orig_sign_spread": orig_spread,
            "spread_sign_spread": sp_spread,
            "n_charts": len(charts), "n_pairs": len(PAIRS),
            "mean_resolution": mean_res, "min_resolution": min(res.values()),
            "max_resolution": max(res.values()),
            "n_collisions": len(collisions), "coll_same_md_ad": coll_same,
            "coll_diff_md_ad": coll_diff, "coll_diff_by_ad": dict(coll_by_ad),
            "mean_visibility": mean_vis, "mean_visibility_strong": mean_vis_strong,
            "visibility_hist": dict(Counter(vis)),
            "self_identity_ok": self_same}


def verdict(o):
    return {"canary_pos": abs(o["mean_visibility_strong"] - 12.0) < 1e-9,
            "canary_neg": o["self_identity_ok"],
            "R1": o["mean_resolution"] < o["n_charts"],
            "R2": o["coll_diff_md_ad"] > 0,
            "R3": o["mean_visibility"] < 12.0}


def main():
    print("=" * 84)
    print("  DerivedClaim 分辨率上限与盲点普查（★预注册判据见 docstring）")
    print("  ★口径：测容量上限，不测效力。分辨率高不说明分得对。中性历元，无真人生辰。")
    print("=" * 84)
    o = run()
    print("\n  网格：%d 张中性盘 × %d 个有序 (MD,AD) 对" % (o["n_charts"], o["n_pairs"]))
    print("  ① 分辨率（固定 (MD,AD)，24 张盘产生多少互异主张，上限 24）")
    print("       平均 = %.2f ； 最小 = %d ； 最大 = %d"
          % (o["mean_resolution"], o["min_resolution"], o["max_resolution"]))
    print("  ② 碰撞（不同的盘被压成同一条主张）")
    print("       总数 = %d ； 其中 MD==AD = %d ； **MD≠AD = %d**"
          % (o["n_collisions"], o["coll_same_md_ad"], o["coll_diff_md_ad"]))
    if o["coll_diff_by_ad"]:
        print("       MD≠AD 的碰撞按 AD 分布：%s" % o["coll_diff_by_ad"])
    print("  ③ 单点可见性（AD 移遍 12 星座，产生多少互异主张，上限 12）")
    print("       平均 = %.3f ； 分布 = %s" % (o["mean_visibility"], o["visibility_hist"]))
    print("       ★正canary（主张补上 AD 星座本身）平均 = %.3f（应 = 12.000）"
          % o["mean_visibility_strong"])

    print("\n  ★★事后诊断：原网格有设计缺陷，上面 ① ② 的数值**不可解释为算子分辨率**")
    print("     各曜在网格里走过的星座数（12 = 走遍黄道）")
    print("       原网格(每年 6/15)：%s" % o["orig_sign_spread"])
    print("       散布网格(年内散开)：%s" % o["spread_sign_spread"])
    print("     ⇒ 原网格里 **Sun 只走过 %d 个星座**、Mercury %d、Venus %d ——"
          % (o["orig_sign_spread"]["Sun"], o["orig_sign_spread"]["Mercury"],
             o["orig_sign_spread"]["Venus"]))
    print("       碰撞排名 Sun/Mercury/Venus 最高，是**我固定了一年中的同一天**造成的。")
    m2, mn2, mx2, c2 = o["spread_stats"]
    print("     散布网格上重测：分辨率 平均 = %.2f（原 %.2f）；最小 %d；最大 %d；碰撞 %d（原 %d）"
          % (m2, o["mean_resolution"], mn2, mx2, c2, o["n_collisions"]))

    v = verdict(o)
    print("\n" + "=" * 84)
    print("  ★逐条机械比对")
    print("=" * 84)
    print("   正canary 加强版可见性 = 12 ?        %s" % ("✓" if v["canary_pos"] else "✗ 全表作废"))
    print("   负canary 同盘自比恒等 ?             %s" % ("✓" if v["canary_neg"] else "✗ 全表作废"))
    for k, d in (("R1", "分辨率平均 < 24（网格上存在碰撞）"),
                 ("R2", "存在 MD≠AD 的碰撞（盲点不止已具名机制）"),
                 ("R3", "单点可见性 < 12（AD 星座没被完整读出）")):
        print("   %s %-40s %s" % (k, d, "✓ 命中" if v[k] else "✗ 证伪"))

    if not (v["canary_pos"] and v["canary_neg"]):
        print("\n  ⇒ ★canary 失败，本表读数作废。")
        return 2
    print("\n  ⇒ 三条预言命中 %d/3。" % sum(1 for k in ("R1", "R2", "R3") if v[k]))
    print("  ⚠ 这是**分辨率上限**：任何未来预测任务的可达上限被它封顶；")
    print("     但分辨率高**不**说明分得对——那仍需预测对象与独立留出集。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
