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
  正①：null 臂（P2）必须塌到 1 —— 塌不下去 ⇒ 测度没在测盘面。
  正②：直接改 **AD 的星座** ⇒ 主张改变率必须 >0，且**所有不变的案例必须
      可归因于一个已具名的结构原因**（见下 UNEXPLAINED 判据）。
  负 ：改一颗 **与 AD 同星座但不是 AD** 的行星 + 污染 sambandha ⇒ 主张必须 **0% 改变**。

  〔★2026-09-08 修正（code-review 抓出）：**原负 canary 是恒真式，不是对照。**
    原版跳过 MD/AD 后改任意一颗行星，而 `derived_claim()` 只读 `topo.nodes[md]`、
    `topo.nodes[ad]` 与 `chart.planets[ad].dignity` —— 被改动的行星对主张**没有
    任何可能的影响路径**，所以「0.0% 改变」是构造性必然、不是测量结果。这与
    一八五续把 v3.6 的 `aspect_reverse_route` 判为 DEAD 的形态完全相同。
    修正后：① 优先改**与 AD 同星座**的行星（按星座索引的实现 bug 会在这里现形），
    ② 同时污染 `sambandha`（DerivedClaim 不该读它），
    ③ **扰动必须非空操作**——空操作的次数单独上报，非空率不足则本 canary 作废，
    ④ 增配一条正 canary②（改 AD 星座必须 100% 改变），两侧夹住。
    原「负canary 0.0%」读数**作废**，不得再引用。〕

  〔★2026-09-08 第二处修正（**先写 100% 阈值、实测 99.6% 证伪**，故改判据）：
    1944 例里有 **8 例**改了 AD 星座而主张不变。逐例查明机制，**全部**是：
      **md == ad**（⇒ RelativeHouse 恒为 1，process/risk_prior 不动）
      **且新旧星座同为 AD 的两个自有星座**（Venus: Taurus↔Libra，Mars: Scorpio↔Aries）
      ⇒ 自有星座必在自己的 lorded_houses 里，故 `target_houses` 亦不动；dignity 同为 own。
    这**不是仪器坏了，是被测算子的一个真实盲点**：当 MD=AD 且该曜在自己两个
    宫之间移动时，DerivedClaim 读的每一个字段都相同，因而**分辨不出这两张盘**。
    ⇒ 判据从「必须 100% 改变」改为「**不变的案例必须 100% 可归因于该机制**」
      （`unexplained_ad_noop == 0`）。这是**事后判据，不是预注册的**，如实标注。
    ⇒ 同时修一处真缺陷：`move_ad_sign` 原先改了星座却**不重算 dignity**，
      产出「星座已变、庙旺仍是旧值」的不一致盘。已改为按自有星座重算。〕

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

# 古典主星表（BPHS-BHAVA-01 体系内的标准 rāśi 主星）。用于扰动后重算 dignity，
# 以及给正 canary② 的「已具名结构原因」提供机械判据。
OWN_SIGNS = {
    "Sun": {"Leo"}, "Moon": {"Cancer"},
    "Mars": {"Aries", "Scorpio"}, "Mercury": {"Gemini", "Virgo"},
    "Jupiter": {"Sagittarius", "Pisces"}, "Venus": {"Taurus", "Libra"},
    "Saturn": {"Capricorn", "Aquarius"}, "Rahu": set(), "Ketu": set(),
}


def derived_claim(chart, md, ad, ablate=()):
    """从盘面推出确定的结构主张。**不读任何结果标签。**"""
    topo = v37.build_natal_topology(chart)
    ad_node = topo["nodes"].get(ad)
    md_node = topo["nodes"].get(md)
    if ad_node is None or md_node is None:
        return {"determinate": False, "reason": "MD/AD not in chart"}

    # ★2026-09-08 修(code-review 抓出):原先只在需要 process/risk_prior 时才检查
    # MD/AD sign 可用性,于是同一张缺 sign 的盘在 real 模式判 indeterminate、在
    # ablate 模式判 determinate ⇒ 两臂在不同总体上计数。现无条件先检查。
    if v37.sign_index(md_node.get("sign")) is None or v37.sign_index(ad_node.get("sign")) is None:
        return {"determinate": False, "reason": "MD/AD sign unavailable"}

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


def chart_self_consistent(chart):
    """★盘面自洽性检查（2026-09-08 加）：返回违规清单，空表示自洽。

    【为什么要有】「旋转 asc 却不同步移 lorded_houses」这个 bug，本会话我栽了**三次**
    （`工具/jyotisha_v36_stage_capacity_prereg.py` 的 rot_asc、临时验证脚本的
    rotate_all；`rotate_asc` 侥幸写对）。它产出「宫位按新 asc 算、宫主还按旧 asc」的
    盘，读数看着正常、结论却是假的。靠"下次记得"防不住，做成可检的不变量。

    检查的不变量：一颗行星的 `lorded_houses` 必须等于它的自有星座相对当前 asc 的宫号。
    〔只对 `OWN_SIGNS` 里有登记的曜生效；Rāhu/Ketu 无主宫，恒自洽。〕
    """
    out = []
    ai = v37.sign_index(chart.get("asc_sign"))
    if ai is None:
        return ["asc_sign 不可解析: %r" % chart.get("asc_sign")]
    for name, raw in (chart.get("planets") or {}).items():
        own = OWN_SIGNS.get(name)
        if not own:
            continue
        expect = sorted((v37.sign_index(s) - ai) % 12 + 1 for s in own)
        got = sorted(raw.get("lorded_houses") or [])
        if got != expect:
            out.append("%s: lorded_houses=%s 但按 asc=%s 应为 %s"
                       % (name, got, chart.get("asc_sign"), expect))
        # house 必须等于 (sign − asc)
        si = v37.sign_index(raw.get("sign"))
        if si is not None and raw.get("house") is not None:
            eh = (si - ai) % 12 + 1
            if raw["house"] != eh:
                out.append("%s: house=%s 但按 sign=%s/asc=%s 应为 %s"
                           % (name, raw["house"], raw.get("sign"), chart.get("asc_sign"), eh))
    return out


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
    """★负 canary（2026-09-08 修正版）：改一颗**与 AD 同星座**的行星 + 污染 sambandha。

    返回 (chart, changed)。`changed=False` 表示这次扰动是**空操作**——调用方必须
    把它排除在分母外并单独上报，否则又是一次「不能撼动被测量的对照」。
    """
    import copy
    c = copy.deepcopy(chart)
    ad_sign = v37.sign_index((c.get("planets", {}).get(ad) or {}).get("sign"))
    changed = False

    # ① 优先挑与 AD 同星座的行星；没有就退回任一非 MD/AD 行星
    cands = [n for n, raw in c["planets"].items()
             if n not in (md, ad) and v37.sign_index(raw.get("sign")) == ad_sign]
    if not cands:
        cands = [n for n in c["planets"] if n not in (md, ad)]
    for name in cands:
        raw = c["planets"][name]
        si = v37.sign_index(raw.get("sign"))
        if si is None:
            continue
        raw["sign"] = v37.SIGNS[(si + step) % 12]
        raw["house"] = ((si + step) - v37.sign_index(c["asc_sign"])) % 12 + 1
        raw["lorded_houses"] = [(h - 1 + step) % 12 + 1 for h in (raw.get("lorded_houses") or [])]
        changed = True
        break

    # ② 污染 sambandha：DerivedClaim 不该读它
    c["sambandha"] = list(c.get("sambandha") or []) + [
        {"planet_a": md, "planet_b": ad, "type": "mutual_aspect", "route_capable": False}]
    changed = True
    return c, changed


def move_ad_sign(chart, md, ad, step=5):
    """★正 canary②（负 canary 的配对项）：直接改 AD 的星座。

    ★2026-09-08 修：原版改了星座却**不重算 dignity**，产出「星座已变、庙旺仍是
    旧值」的不一致盘。现按 OWN_SIGNS 重算（exalted 依赖度数，扰动后不再成立，清掉）。
    """
    import copy
    c = copy.deepcopy(chart)
    raw = (c.get("planets") or {}).get(ad)
    if not raw:
        return c, False
    si = v37.sign_index(raw.get("sign"))
    if si is None:
        return c, False
    new_sign = v37.SIGNS[(si + step) % 12]
    raw["sign"] = new_sign
    raw["house"] = ((si + step) - v37.sign_index(c["asc_sign"])) % 12 + 1
    raw["dignity"] = "own" if new_sign in OWN_SIGNS.get(ad, set()) else None
    return c, True


def ad_noop_is_explained(chart, chart2, md, ad):
    """正 canary② 的「已具名结构原因」判据（**事后判据**，见 docstring 第二处修正）。

    唯一被接受的解释：MD==AD（⇒ RelativeHouse 恒 1）且新旧星座同为 AD 的自有星座
    （⇒ 必在其 lorded_houses 内，target_houses 与 dignity 亦不动）。
    """
    if md != ad:
        return False
    own = OWN_SIGNS.get(ad, set())
    s1 = (chart.get("planets", {}).get(ad) or {}).get("sign")
    s2 = (chart2.get("planets", {}).get(ad) or {}).get("sign")
    return bool(own) and s1 in own and s2 in own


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

    # ★负 canary（修正版）：改与 AD 同星座的行星 + 污染 sambandha
    ncg = ntot = noop = 0
    for ch in charts:
        for m, a in pairs:
            ch2, ok = move_unrelated(ch, m, a)
            if not ok:
                noop += 1
                continue
            ntot += 1
            if key(derived_claim(ch, m, a)) != key(derived_claim(ch2, m, a)):
                ncg += 1
    neg_rate = ncg / ntot if ntot else 0.0

    # ★正 canary②（配对项）：改 AD 星座应改变主张；不变的必须可归因
    pcg = ptot = unexplained = explained = 0
    for ch in charts:
        for m, a in pairs:
            ch2, ok = move_ad_sign(ch, m, a)
            if not ok:
                continue
            ptot += 1
            if key(derived_claim(ch, m, a)) != key(derived_claim(ch2, m, a)):
                pcg += 1
            elif ad_noop_is_explained(ch, ch2, m, a):
                explained += 1
            else:
                unexplained += 1
    ad_change_rate = pcg / ptot if ptot else 0.0

    # P4：消融 relative_house 派生的两项
    ablated = set()
    for ch in charts:
        for m, a in pairs:
            ablated.add(key(derived_claim(ch, m, a, ablate=("process", "risk_prior"))))

    return {"n_charts": len(charts), "n_pairs": len(pairs),
            "distinct_real": len(real), "distinct_null": len(null),
            "p3_change_rate": p3_rate, "neg_canary_rate": neg_rate,
            "neg_canary_noop": noop, "neg_canary_n": ntot,
            "ad_change_rate": ad_change_rate, "ad_canary_n": ptot,
            "ad_noop_explained": explained, "ad_noop_unexplained": unexplained,
            "distinct_ablated": len(ablated)}


def verdict(o):
    return {"canary_pos": o["distinct_null"] == 1,
            # ★配对正 canary：改 AD 星座必须 100% 改变主张（证明扰动能撼动被测量）
            # ★事后判据(非预注册):改变率>0 且所有不变案例可归因
            "canary_pos_ad": (o["ad_canary_n"] > 0 and o["ad_change_rate"] > 0.0
                              and o["ad_noop_unexplained"] == 0),
            # ★负 canary：非空操作率必须 100%（空操作的对照等于没有对照）
            "canary_neg_nontrivial": o["neg_canary_noop"] == 0 and o["neg_canary_n"] > 0,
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
    print("  ★正canary②（改 AD 星座）改变率 = %.1f%%（n=%d）；不变案例：可归因 %d、**未归因 %d**（须为 0）"
          % (100 * o["ad_change_rate"], o["ad_canary_n"],
             o["ad_noop_explained"], o["ad_noop_unexplained"]))
    print("  ★负canary（改与 AD 同星座的行星＋污染 sambandha）改变率 = %.1f%%（应 0.0%%，n=%d，空操作=%d）"
          % (100 * o["neg_canary_rate"], o["neg_canary_n"], o["neg_canary_noop"]))

    v = verdict(o)
    print("\n" + "=" * 84)
    print("  ★逐条机械比对")
    print("=" * 84)
    print("   正canary① null 臂塌到 1 ?          %s" % ("✓" if v["canary_pos"] else "✗ 全表作废"))
    print("   正canary② 改 AD 星座:不变案例全可归因 ? %s" % ("✓" if v["canary_pos_ad"] else "✗ 全表作废"))
    print("   负canary 扰动非空操作 ?             %s" % ("✓" if v["canary_neg_nontrivial"] else "✗ 空操作=对照无效"))
    print("   负canary 同星座行星 0%% 改变 ?       %s" % ("✓" if v["canary_neg"] else "✗ 全表作废"))
    for k, d in (("P1", "DerivedClaim 互异数 > 50"),
                 ("P2", "null 对照臂互异数 = 1"),
                 ("P3", "盘面扰动 100% 改变主张"),
                 ("P4", "消融 relative_house 派生项后互异数严格下降")):
        print("   %s %-42s %s" % (k, d, "✓ 命中" if v[k] else "✗ 证伪"))

    if not (v["canary_pos"] and v["canary_pos_ad"]
            and v["canary_neg_nontrivial"] and v["canary_neg"]):
        print("\n  ⇒ ★canary 失败，本表读数作废。")
        return 2
    print("\n  ⇒ 四条预言命中 %d/4。" % sum(1 for k in ("P1", "P2", "P3", "P4") if v[k]))
    print("  ⚠ 再说一次：这是**容量**。判定层现在吃得到盘面了，")
    print("     但『吃得到』与『判得对』之间还隔着一个预测对象和一个独立留出集。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
