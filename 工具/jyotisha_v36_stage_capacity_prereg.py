#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.6 六阶段结构敏感性（★预注册） jyotisha_v36_stage_capacity_prereg
====================================================================
作者：Claude-A　日期：2026-09-08

【问题】Jyotiṣa 事件网络 v3.6 有六个阶段：

    NatalTopology → ADModule → PairProcess → MDTransmission
                  → DomainConfirmation → Outcome

一八五续评审已确认：15 行全部 training-fit、没有预测函数，**因此"预测判别力"
无法测**。本轮**只测能测的那一件**——

    **结构敏感性 / 容量上限**：每个阶段的输出与阶段门，实际由什么决定？
    盘面（chart）、事件自带字段（event），还是恒定？

【★★口径限定（先写死，防止被读成别的东西）】
  · 本实验测**容量（capacity）**，不测**效力（validity）**。
  · **容量 = 0 是决定性的**（一个恒定的位不可能承载判别力）；
    **容量 > 0 什么都不证明**（能变 ≠ 变得对）。
  · 不涉及个体命运解读；扰动施加在结构上，不产生任何关于 ld/lx 本人的主张。
  · 样本仍是那 15 行 training-fit，**本实验不改变其证据级**。

【方法】对每个事件跑基线，再逐个施加扰动、重跑，比对
  ① `stage_ok` 六元组（阶段门层）
  ② 各阶段输出签名（阶段输出层）

扰动集：
  rot_asc          asc_sign 旋转 +5，并**同步移动 lorded_houses**（真旋转，盘面自洽）
                   〔2026-09-08 修：初版不移 lorded_houses，产出不自洽的盘〕
  reassign_signs   每颗行星按固定 seed 重指派星座（盘面）
  drop_sambandha   sambandha 清空（盘面）
  drop_vargas      chart.vargas 清空（盘面）
  drop_chart_sign  删掉盘面里 MD/AD 两颗的 sign 字段（盘面）
  ★drop_ad_planet  把该事件的 AD 行星整个从盘里删掉  ← **正 canary**
  ★touch_prose     只改 notes / period 文本            ← **负 canary**

【★★开跑前钉死的四条预言（先写、后算；判据在 verdict() 里机械比对）】

  P1. **盘面扰动下，`stage_ok` 六位中只有 `DomainConfirmation` 可能翻**；
      NatalTopology / ADModule / PairProcess / MDTransmission / Outcome
      五位在 rot_asc、reassign_signs、drop_sambandha、drop_vargas、
      drop_chart_sign 下**恒 True**。
      ⇒ 若翻了别的位，P1 证伪。

  P2. **MDTransmission 门结构性恒真**：全数据集 `md_transmission_required`
      声明数 = 0，故 `not (required and ...)` 恒 True，**任何扰动都翻不动它**
      （含正 canary）。⇒ 若它翻了，P2 证伪。

  P3. **PairProcess 不吃盘面**：事件自带 `md_sign`/`ad_sign` 覆盖盘面值
      （见 `pair_process():130-131`），故 `drop_chart_sign` 下
      **PairProcess 输出签名 15/15 不变**。⇒ 若有任何一条变了，P3 证伪。

  P4. **信息在阶段输出里，不在阶段门里**：`relative_house` 在 15 行上的
      互异值数 **> 1**，而 `stage_ok["PairProcess"]` 的互异值数 **= 1**。
      ⇒ 若两者相等，P4 证伪。

【★注入式 canary（防"测度瞎了"与"什么都变"两侧）】
  正 canary：`drop_ad_planet` **必须**让 ADModule 门翻 False（≥1 条事件）。
             翻不动 ⇒ 扰动机制失效，全表作废。
  负 canary：`touch_prose` **必须**让六元组 15/15 全不变。
             若变了 ⇒ 测度在读噪声，全表作废。

用法：
    python 工具/jyotisha_v36_stage_capacity_prereg.py
仅标准库 + 只读导入 v3.6 模块，不改任何既有文件。
"""

from __future__ import annotations

import copy
import importlib.util
import json
import os
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

REPO = Path(__file__).resolve().parent.parent
PKG = REPO / "凭证" / "jyotisha_event_network_v3_6_codex"
MODULE = PKG / "jyotisha_event_network_v36_codex.py"
SAMPLES = PKG / "samples_ld_lx_v3_6_codex.json"

STAGES = ["NatalTopology", "ADModule", "PairProcess",
          "MDTransmission", "DomainConfirmation", "Outcome"]
CHART_PERTURBATIONS = ["rot_asc", "reassign_signs", "drop_sambandha",
                       "drop_vargas", "drop_chart_sign"]


def load_module():
    spec = importlib.util.spec_from_file_location("v36", MODULE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def stage_signature(result, stage):
    """阶段输出签名：取该阶段结果里与判别相关的字段，稳定序列化。"""
    blob = result.get(stage)
    if stage == "NatalTopology":
        blob = result.get("natal_topology")
    if blob is None:
        return "<none>"
    return json.dumps(blob, ensure_ascii=False, sort_keys=True, default=str)


def perturb(kind, event, chart, seed_offset=5):
    """返回 (event, chart) 的扰动副本。只动结构，不动结果标签。"""
    ev, ch = copy.deepcopy(event), copy.deepcopy(chart)
    signs = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra",
             "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]
    idx = {s.lower(): i for i, s in enumerate(signs)}

    if kind == "rot_asc":
        # ★2026-09-08 修(code-review 抓出):初版只改 asc_sign,不同步移动 lorded_houses,
        # 得到的是一张【宫位与宫主不自洽】的盘;而 derived_claim.rotate_asc 会移。
        # 同名扰动两个语义 ⇒ 一八六续与一八八续的读数不可并置。现统一为"真旋转"。
        cur = idx.get(str(ch.get("asc_sign", "")).lower())
        if cur is not None:
            ch["asc_sign"] = signs[(cur + seed_offset) % 12]
            for _n, _raw in (ch.get("planets") or {}).items():
                _raw.pop("house", None)          # 迫使 house 由新 asc 重算
                _raw["lorded_houses"] = [(h - 1 - seed_offset) % 12 + 1
                                         for h in (_raw.get("lorded_houses") or [])]

    elif kind == "reassign_signs":
        for n, (name, raw) in enumerate(sorted((ch.get("planets") or {}).items())):
            cur = idx.get(str((raw or {}).get("sign", "")).lower())
            if cur is not None:
                raw["sign"] = signs[(cur + seed_offset + n) % 12]
                raw.pop("house", None)   # 迫使 house 由 asc/sign 重算

    elif kind == "drop_sambandha":
        ch["sambandha"] = []

    elif kind == "drop_vargas":
        ch["vargas"] = {}

    elif kind == "drop_chart_sign":
        for name in (ev.get("md"), ev.get("ad")):
            raw = (ch.get("planets") or {}).get(name)
            if raw:
                raw.pop("sign", None)

    elif kind == "drop_ad_planet":          # ★正 canary
        (ch.get("planets") or {}).pop(ev.get("ad"), None)

    elif kind == "touch_prose":             # ★负 canary
        ev["notes"] = str(ev.get("notes", "")) + " [prose-only perturbation]"
        ev["period"] = str(ev.get("period", "")) + " (annotated)"

    else:
        raise ValueError("unknown perturbation: %r" % kind)
    return ev, ch


def run():
    mod = load_module()
    data = json.loads(SAMPLES.read_text(encoding="utf-8"))
    charts, events = data["charts"], data["events"]

    baseline = {}
    for ev in events:
        ch = charts[ev["chart_id"]]
        r = mod.evaluate_event(ev, ch)
        baseline[ev["sample_id"]] = {
            "stage_ok": dict(r["stage_ok"]),
            "sig": {s: stage_signature(r, s) for s in STAGES},
            "relative_house": (r.get("PairProcess") or {}).get("relative_house"),
        }

    # 每种扰动 → {阶段: 门翻动的事件数}, {阶段: 输出变化的事件数}
    gate_flips, sig_changes = {}, {}
    for kind in CHART_PERTURBATIONS + ["drop_ad_planet", "touch_prose"]:
        gate_flips[kind] = {s: 0 for s in STAGES}
        sig_changes[kind] = {s: 0 for s in STAGES}
        for ev in events:
            ch = charts[ev["chart_id"]]
            ev2, ch2 = perturb(kind, ev, ch)
            r2 = mod.evaluate_event(ev2, ch2)
            base = baseline[ev["sample_id"]]
            for s in STAGES:
                if r2["stage_ok"][s] != base["stage_ok"][s]:
                    gate_flips[kind][s] += 1
                if stage_signature(r2, s) != base["sig"][s]:
                    sig_changes[kind][s] += 1

    declared_required = sum(1 for e in events if e.get("md_transmission_required"))
    rel_distinct = len({b["relative_house"] for b in baseline.values()})
    pair_gate_distinct = len({b["stage_ok"]["PairProcess"] for b in baseline.values()})
    tuple_patterns = {tuple(b["stage_ok"][s] for s in STAGES) for b in baseline.values()}

    return {"baseline": baseline, "gate_flips": gate_flips,
            "sig_changes": sig_changes, "declared_required": declared_required,
            "rel_distinct": rel_distinct, "pair_gate_distinct": pair_gate_distinct,
            "tuple_patterns": tuple_patterns, "n_events": len(events)}


def verdict(out):
    ok = {}

    # ★canary 先判：任一失败 ⇒ 全表作废
    pos_ok = out["gate_flips"]["drop_ad_planet"]["ADModule"] >= 1
    neg_ok = all(v == 0 for v in out["gate_flips"]["touch_prose"].values()) and \
             all(v == 0 for v in out["sig_changes"]["touch_prose"].values())

    # P1：盘面扰动下只有 DomainConfirmation 可能翻
    others = [s for s in STAGES if s != "DomainConfirmation"]
    p1 = all(out["gate_flips"][k][s] == 0 for k in CHART_PERTURBATIONS for s in others)

    # P2：MDTransmission 门任何扰动都翻不动
    p2 = out["declared_required"] == 0 and \
        all(out["gate_flips"][k]["MDTransmission"] == 0 for k in out["gate_flips"])

    # P3：drop_chart_sign 下 PairProcess 输出 15/15 不变
    p3 = out["sig_changes"]["drop_chart_sign"]["PairProcess"] == 0

    # P4：relative_house 互异数 > PairProcess 门互异数(=1)
    p4 = out["rel_distinct"] > 1 and out["pair_gate_distinct"] == 1

    ok.update({"canary_pos": pos_ok, "canary_neg": neg_ok,
               "P1": p1, "P2": p2, "P3": p3, "P4": p4})
    return ok


def main():
    print("=" * 78)
    print("  v3.6 六阶段结构敏感性（★预注册判据见本文件 docstring）")
    print("  口径：测【容量上限】不测【效力】；容量=0 决定性，容量>0 什么都不证明")
    print("=" * 78)
    out = run()
    print("\n  事件数 = %d ; md_transmission_required 声明数 = %d"
          % (out["n_events"], out["declared_required"]))
    print("  relative_house 互异值数 = %d ; stage_ok['PairProcess'] 互异值数 = %d"
          % (out["rel_distinct"], out["pair_gate_distinct"]))
    print("  stage_ok 六元组互异模式数 = %d" % len(out["tuple_patterns"]))

    print("\n  ── 阶段【门】翻动的事件数（分母 %d） ──" % out["n_events"])
    head = "  %-16s" % "扰动" + "".join("%-13s" % s[:12] for s in STAGES)
    print(head)
    for k, row in out["gate_flips"].items():
        mark = " ★" if k in ("drop_ad_planet", "touch_prose") else "  "
        print("  %-16s" % (k + mark) + "".join("%-13d" % row[s] for s in STAGES))

    print("\n  ── 阶段【输出】变化的事件数（分母 %d） ──" % out["n_events"])
    print(head)
    for k, row in out["sig_changes"].items():
        mark = " ★" if k in ("drop_ad_planet", "touch_prose") else "  "
        print("  %-16s" % (k + mark) + "".join("%-13d" % row[s] for s in STAGES))

    v = verdict(out)
    print("\n" + "=" * 78)
    print("  ★逐条机械比对")
    print("=" * 78)
    print("   正canary drop_ad_planet 让 ADModule 门翻 ≥1 ? %s" %
          ("✓" if v["canary_pos"] else "✗ 扰动机制失效 ⇒ 全表作废"))
    print("   负canary touch_prose 六位与输出 15/15 不变 ? %s" %
          ("✓" if v["canary_neg"] else "✗ 测度在读噪声 ⇒ 全表作废"))
    for key, desc in (("P1", "盘面扰动下只有 DomainConfirmation 可能翻"),
                      ("P2", "MDTransmission 门结构性恒真"),
                      ("P3", "PairProcess 不吃盘面(drop_chart_sign 输出不变)"),
                      ("P4", "信息在阶段输出里不在阶段门里")):
        print("   %s %-42s %s" % (key, desc, "✓ 命中" if v[key] else "✗ 证伪"))

    if not (v["canary_pos"] and v["canary_neg"]):
        print("\n  ⇒ ★canary 失败，本表全部读数作废。")
        return 2
    hits = sum(1 for k in ("P1", "P2", "P3", "P4") if v[k])
    print("\n  ⇒ 四条预言命中 %d/4。" % hits)
    print("  ⚠ 再说一次口径：以上全是【容量】读数。容量=0 说明该位不可能承载判别力；")
    print("     容量>0 **不**说明它判别得对——那需要预测函数与独立留出集，本包两者皆无。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
