#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.7 判定层算子 DerivedClaim（★预注册） derived_claim_v3_7_claude
====================================================================
作者：Claude-A　日期：2026-09-08

【为什么要有这一层】
一八六续实测：v3.6 六个阶段门对盘面**内容**零敏感。一八七续 A/B 追查后确认：
v3.7 修完 error 阻断之后，**盘面信息进得了输出层，仍然进不了判定层**——
`relative_house` 在 15 行上有 8 个互异值，而 `stage_ok["PairProcess"]` 只有 1 个。
根因不是 bug，是**模型里没有任何算子把盘面差异变成一个可判定的东西**。

本文件补上那个算子。

【★★写死的假设（假设错了，本文件整段作废，不要挑着用）】
判定对象**不是**「某人吉凶」，**是**：

    **这套冻结的古典规则，能不能从【盘面 + 一个 MD/AD 对】推出一个确定的结构主张？**

理由两条：
  · 守 CLAUDE.md §2#1——复原并讲解传统如何推演，不对具体活人下命运断言；
  · 这是**唯一在没有留出集时就能测**的东西。用户三次未定盲测任务种类，
    本文件不等，改为把判定对象降到「规则的可判别性」这一层，先做出来。

【DerivedClaim 的定义（全部从盘面推，**一个结果标签都不读**）】
给定 chart 与有序对 (MD, AD)，输出：

    target_houses      AD 所主之宫 ∪ AD 落宫        BPHS-BHAVA-01/02 【A−】
    process            RelativeHouse(AD,MD) → 过程算子  ENG-V36-PAIR 【C·工程】
    risk_prior         相对宫 ∈{6,8,12} ? elevated : baseline  PHALADEEPika-RELATIVE-01 【B】
    executor_dignity   AD 的庙旺/落陷                 BPHS-STRENGTH-01 【A−】
    karaka_touch       AD 是否为该宫自然 Karaka        BRIHATJATAKA-KARAKA-01 【A−】

`min_evidence_grade` 随主张一起带出（= 参与推导的最低一级，当前恒为 C，
因为 process 是工程重构）。**别把整条主张当 A− 用。**

【★★开跑前钉死的四条预言（先写、后算；判据在 verdict() 里机械比对）】

  P1. **DerivedClaim 有实质容量**：中性历元网格上互异主张数 **> 50**。
      ⇒ 若 ≤50，说明这个算子也压不出信息，本条路线当场否掉。

  P2. **null 对照臂互异数 = 1**：一条忽略盘面、只回常量的算子必须产出唯一主张。
      ⇒ 若 >1，说明测度在读盘面以外的东西，全表作废。

  P3. **盘面内容扰动 100% 改变主张**：同一 (MD,AD) 对，asc 旋转 5 宫后
      主张改变率 **= 100%**（判定层终于吃到盘面）。
      ⇒ 若 <100%，P3 证伪。

  P4. **relative_house 对容量有实质贡献**：把 process/risk_prior 两项从主张里
      消融掉之后，互异主张数**严格下降**。
      ⇒ 若不降，说明那 8 个互异值是被 target_houses 完全吸收的冗余，
        「relative_house 是包里唯一有分辨率的算子」这句要改口。

【★注入式 canary】
  正：null 臂（P2）必须塌到 1 —— 塌不下去 ⇒ 测度没在测盘面。
  负：只改 **MD/AD 之外**的一颗行星（不参与本主张推导），主张必须 **0% 改变**
      —— 若变了 ⇒ 主张在读不该读的东西，全表作废。

【★口径（第三次重复，不许省）】
  测的是**容量**不是**效力**。容量>0 只说明这个算子能分辨不同的盘，
  **完全不说明它分辨得对**。要说"对"需要预测对象 + 独立留出集，本包两者皆无。
  中性历元网格，不使用任何真人生辰。

用法：
    python 凭证/jyotisha_event_network_v3_7_claude/derived_claim_v3_7_claude.py
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent

_spec = importlib.util.spec_from_file_location("v37", HERE / "jyotisha_event_network_v37_claude.py")
v37 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(v37)

_aspec = importlib.util.spec_from_file_location("adapter", HERE / "vedic_chart_adapter_v3_7_claude.py")
adapter = importlib.util.module_from_spec(_aspec)
_aspec.loader.exec_module(adapter)

# BRIHATJATAKA-KARAKA-01【A−】：Sun 魂 / Moon 心 / Mars 力 / Mercury 言 / Jupiter 知与康 / Venus 欲
NATURAL_KARAKA_HOUSES = {
    "Sun": {1, 9, 10}, "Moon": {4}, "Mars": {3, 6}, "Mercury": {2, 10},
    "Jupiter": {2, 5, 9, 11}, "Venus": {7, 12}, "Saturn": {6, 8, 12},
    "Rahu": set(), "Ketu": set(),
}

RULE_REFS = {
    "target_houses": ("BPHS-BHAVA-01/02", "A-"),
    "process": ("ENG-V36-PAIR", "C"),
    "risk_prior": ("PHALADEEPika-RELATIVE-01", "B"),
    "executor_dignity": ("BPHS-STRENGTH-01", "A-"),
    "karaka_touch": ("BRIHATJATAKA-KARAKA-01", "A-"),
}
_GRADE_ORDER = ["A", "A-", "B", "B/C", "C"]


def derived_claim(chart, md, ad, ablate=()):
    """从盘面推出确定的结构主张。**不读任何结果标签。**"""
    topo = v37.build_natal_topology(chart)
    ad_node = topo["nodes"].get(ad)
    md_node = topo["nodes"].get(md)
    if ad_node is None or md_node is None:
        return {"determinate": False, "reason": "MD/AD not in chart"}

    fields = {}
    if "target_houses" not in ablate:
        houses = set(ad_node.get("lorded_houses") or [])
        if ad_node.get("house"):
            houses.add(ad_node["house"])
        fields["target_houses"] = tuple(sorted(houses))
    if "process" not in ablate or "risk_prior" not in ablate:
        mi, ai = v37.sign_index(md_node.get("sign")), v37.sign_index(ad_node.get("sign"))
        if mi is None or ai is None:
            return {"determinate": False, "reason": "MD/AD sign unavailable"}
        rel = (ai - mi) % 12 + 1
        if "process" not in ablate:
            fields["process"] = v37.PROCESS_BY_RELATIVE_HOUSE[rel]
        if "risk_prior" not in ablate:
            fields["risk_prior"] = "elevated" if rel in v37.RISK_PRIOR_HOUSES else "baseline"
    if "executor_dignity" not in ablate:
        fields["executor_dignity"] = (chart.get("planets", {}).get(ad, {}) or {}).get("dignity") or "plain"
    if "karaka_touch" not in ablate:
        tgt = set(fields.get("target_houses", ()))
        fields["karaka_touch"] = bool(tgt & NATURAL_KARAKA_HOUSES.get(ad, set()))

    grades = [RULE_REFS[k][1] for k in fields if k in RULE_REFS]
    worst = max(grades, key=lambda g: _GRADE_ORDER.index(g)) if grades else "C"
    return {"determinate": True, "md": md, "ad": ad, "claim": fields,
            "rule_refs": {k: RULE_REFS[k][0] for k in fields if k in RULE_REFS},
            "min_evidence_grade": worst}


def null_claim(chart, md, ad, ablate=()):
    """★对照臂：完全忽略盘面，回常量。必须塌到 1 个互异主张。"""
    return {"determinate": True, "md": md, "ad": ad,
            "claim": {"target_houses": (1,), "process": "identity_merge",
                      "risk_prior": "baseline", "executor_dignity": "plain",
                      "karaka_touch": False},
            "rule_refs": {}, "min_evidence_grade": "C"}


def key(c):
    return json.dumps(c.get("claim"), sort_keys=True, default=str) if c.get("determinate") else "<indet>"


def neutral_charts(n=24):
    """中性历元网格：2000-2023 每年 6 月 15 日 12:00 UT @Greenwich。不用真人生辰。"""
    out = []
    for i in range(n):
        out.append(adapter.structured_chart(2000 + i, 6, 15, 12, 0, 51.4778, 0.0, 0))
    return out


def rotate_asc(chart, step=5):
    import copy
    c = copy.deepcopy(chart)
    idx = v37.sign_index(c["asc_sign"])
    c["asc_sign"] = v37.SIGNS[(idx + step) % 12]
    for name, raw in c["planets"].items():
        si = v37.sign_index(raw.get("sign"))
        if si is not None:
            raw["house"] = (si - v37.sign_index(c["asc_sign"])) % 12 + 1
            raw["lorded_houses"] = [(h - 1 - step) % 12 + 1 for h in (raw.get("lorded_houses") or [])]
    return c


def move_unrelated(chart, md, ad, step=4):
    """★负 canary：只动一颗不参与本主张推导的行星。主张必须 0% 改变。"""
    import copy
    c = copy.deepcopy(chart)
    for name, raw in c["planets"].items():
        if name in (md, ad):
            continue
        si = v37.sign_index(raw.get("sign"))
        if si is None:
            continue
        raw["sign"] = v37.SIGNS[(si + step) % 12]
        raw["house"] = ((si + step) - v37.sign_index(c["asc_sign"])) % 12 + 1
        break
    return c


def run():
    charts = neutral_charts()
    grahas = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]
    pairs = [(m, a) for m in grahas for a in grahas]

    real, null = set(), set()
    for ch in charts:
        for m, a in pairs:
            real.add(key(derived_claim(ch, m, a)))
            null.add(key(null_claim(ch, m, a)))

    # P3：asc 旋转后主张改变率
    changed = total = 0
    for ch in charts:
        ch2 = rotate_asc(ch)
        for m, a in pairs:
            total += 1
            if key(derived_claim(ch, m, a)) != key(derived_claim(ch2, m, a)):
                changed += 1
    p3_rate = changed / total if total else 0.0

    # ★负 canary：只动无关行星
    ncg = ntot = 0
    for ch in charts:
        for m, a in pairs:
            ch2 = move_unrelated(ch, m, a)
            ntot += 1
            if key(derived_claim(ch, m, a)) != key(derived_claim(ch2, m, a)):
                ncg += 1
    neg_rate = ncg / ntot if ntot else 0.0

    # P4：消融 relative_house 派生的两项
    ablated = set()
    for ch in charts:
        for m, a in pairs:
            ablated.add(key(derived_claim(ch, m, a, ablate=("process", "risk_prior"))))

    return {"n_charts": len(charts), "n_pairs": len(pairs),
            "distinct_real": len(real), "distinct_null": len(null),
            "p3_change_rate": p3_rate, "neg_canary_rate": neg_rate,
            "distinct_ablated": len(ablated)}


def verdict(o):
    return {"canary_pos": o["distinct_null"] == 1,
            "canary_neg": o["neg_canary_rate"] == 0.0,
            "P1": o["distinct_real"] > 50,
            "P2": o["distinct_null"] == 1,
            "P3": o["p3_change_rate"] == 1.0,
            "P4": o["distinct_ablated"] < o["distinct_real"]}


def main():
    print("=" * 84)
    print("  v3.7 判定层算子 DerivedClaim（★预注册判据见本文件 docstring）")
    print("  ★写死的假设：判定对象＝【规则能否从盘面推出确定的结构主张】，不是某人吉凶")
    print("  ★口径：测容量不测效力。容量>0 不说明它分辨得【对】。中性历元，无真人生辰。")
    print("=" * 84)
    o = run()
    print("\n  中性历元数 = %d ； (MD,AD) 有序对 = %d ； 主张总数 = %d"
          % (o["n_charts"], o["n_pairs"], o["n_charts"] * o["n_pairs"]))
    print("  互异主张数（真实算子）      = %d" % o["distinct_real"])
    print("  互异主张数（★null 对照臂）  = %d" % o["distinct_null"])
    print("  互异主张数（消融 relative_house 派生项） = %d" % o["distinct_ablated"])
    print("  asc 旋转 5 宫后主张改变率   = %.1f%%" % (100 * o["p3_change_rate"]))
    print("  ★负canary（只动无关行星）改变率 = %.1f%%（应 0.0%%）" % (100 * o["neg_canary_rate"]))

    v = verdict(o)
    print("\n" + "=" * 84)
    print("  ★逐条机械比对")
    print("=" * 84)
    print("   正canary null 臂塌到 1 ?            %s" % ("✓" if v["canary_pos"] else "✗ 全表作废"))
    print("   负canary 无关行星 0%% 改变 ?         %s" % ("✓" if v["canary_neg"] else "✗ 全表作废"))
    for k, d in (("P1", "DerivedClaim 互异数 > 50"),
                 ("P2", "null 对照臂互异数 = 1"),
                 ("P3", "盘面扰动 100% 改变主张"),
                 ("P4", "消融 relative_house 派生项后互异数严格下降")):
        print("   %s %-42s %s" % (k, d, "✓ 命中" if v[k] else "✗ 证伪"))

    if not (v["canary_pos"] and v["canary_neg"]):
        print("\n  ⇒ ★canary 失败，本表读数作废。")
        return 2
    print("\n  ⇒ 四条预言命中 %d/4。" % sum(1 for k in ("P1", "P2", "P3", "P4") if v[k]))
    print("  ⚠ 再说一次：这是**容量**。判定层现在吃得到盘面了，")
    print("     但『吃得到』与『判得对』之间还隔着一个预测对象和一个独立留出集。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
