#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""v3.6 vs v3.7 阶段门 A/B jyotisha_v36_v37_gate_ab
====================================================
作者：Claude-A　日期：2026-09-08

一八六续（预注册）测出：**v3.6 的六个阶段门对盘面【内容】零敏感**——把整张盘
转 5 个宫、把每颗行星换到别的星座，六位一位都不动；只有"把数据删掉"能翻位。
根因是六个阶段里只有 NatalTopology 消费自己的 failures。

v3.7 修订候选把这条改掉（每个阶段门消费自己的 error 级 failure）。本工具跑
**同一套扰动**在两个版本上，回答一个问题：

    **修完之后，门是不是真的活了？**

★口径（沿用一八六续，不变）：
  · 测的仍是**容量**不是**效力**。门变得能动 ≠ 门判得对。
  · 本工具是**修复后的描述性 A/B**，不是新的假设检验；判据沿用一八六续那套
    扰动集，扰动逻辑直接 import 预注册工具，保证两版同尺。

用法：
    python 工具/jyotisha_v36_v37_gate_ab.py
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))

# 复用一八六续预注册工具的扰动逻辑与签名函数，保证两版同尺
prereg = importlib.import_module("jyotisha_v36_stage_capacity_prereg")
STAGES = prereg.STAGES
CHART_PERTURBATIONS = prereg.CHART_PERTURBATIONS
ALL_PERTURBATIONS = CHART_PERTURBATIONS + ["drop_ad_planet", "touch_prose"]

V36 = REPO / "凭证" / "jyotisha_event_network_v3_6_codex" / "jyotisha_event_network_v36_codex.py"
V37 = REPO / "凭证" / "jyotisha_event_network_v3_7_claude" / "jyotisha_event_network_v37_claude.py"
SAMPLES = REPO / "凭证" / "jyotisha_event_network_v3_6_codex" / "samples_ld_lx_v3_6_codex.json"

# ★额外扰动：只改结果标签，不动盘面。用来分出"门吃盘面"与"门吃标签"。
LABEL_PERTURBATIONS = ["illegal_label", "absent_labels", "typo_requirement", "flow_mismatch"]


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def label_perturb(kind, event):
    import copy
    ev = copy.deepcopy(event)
    if kind == "illegal_label":
        ev["outcome_sign"] = "wonderful"
    elif kind == "absent_labels":
        for f in ("participation", "outcome_sign", "magnitude"):
            ev.pop(f, None)
    elif kind == "typo_requirement":
        ev["domain_requirements"] = {"house": [7]}      # 正确键是 houses
        ev["available_houses"] = []
    elif kind == "flow_mismatch":
        ev["flow"] = "expansionary" if ev.get("flow") != "expansionary" else "contraction"
    else:
        raise ValueError(kind)
    return ev


def profile(mod):
    data = json.loads(SAMPLES.read_text(encoding="utf-8"))
    charts, events = data["charts"], data["events"]
    base = {}
    for ev in events:
        r = mod.evaluate_event(ev, charts[ev["chart_id"]])
        base[ev["sample_id"]] = dict(r["stage_ok"])

    flips = {}
    for kind in ALL_PERTURBATIONS:
        flips[kind] = {s: 0 for s in STAGES}
        for ev in events:
            ch = charts[ev["chart_id"]]
            ev2, ch2 = prereg.perturb(kind, ev, ch)
            r2 = mod.evaluate_event(ev2, ch2)
            for s in STAGES:
                if r2["stage_ok"][s] != base[ev["sample_id"]][s]:
                    flips[kind][s] += 1
    for kind in LABEL_PERTURBATIONS:
        flips[kind] = {s: 0 for s in STAGES}
        for ev in events:
            ch = charts[ev["chart_id"]]
            r2 = mod.evaluate_event(label_perturb(kind, ev), ch)
            for s in STAGES:
                if r2["stage_ok"][s] != base[ev["sample_id"]][s]:
                    flips[kind][s] += 1
    return base, flips


def main():
    m36, m37 = load(V36, "v36"), load(V37, "v37")
    b36, f36 = profile(m36)
    b37, f37 = profile(m37)

    print("=" * 92)
    print("  v3.6 vs v3.7 阶段门 A/B —— 同一批 15 行、同一套扰动（扰动逻辑 import 自一八六续预注册工具）")
    print("  口径：测容量不测效力；门能动 != 门判得对")
    print("=" * 92)

    same = sum(1 for k in b36 if b36[k] == b37[k])
    print("\n  ① 基线判定：15 行中两版 stage_ok 完全一致的 = %d/15" % same)
    print("     （修的是洞，不是结论；这批数据没踩到那些洞，所以逐行判定不变）")

    print("\n  ② 门翻动的事件数（分母 15）　左=v3.6　右=v3.7")
    print("  %-18s" % "扰动" + "".join("%-16s" % s[:14] for s in STAGES))
    for kind in ALL_PERTURBATIONS + LABEL_PERTURBATIONS:
        tag = kind
        if kind in ("drop_ad_planet", "touch_prose"):
            tag += " ★"
        cells = []
        for s in STAGES:
            a, b = f36[kind][s], f37[kind][s]
            cell = "%d/%d" % (a, b)
            if a != b:
                cell += " ←"
            cells.append(cell)
        print("  %-18s" % tag + "".join("%-16s" % c for c in cells))

    print("\n  ③ 判词")
    chart_content = ["rot_asc", "reassign_signs", "drop_sambandha", "drop_vargas"]
    c36 = sum(f36[k][s] for k in chart_content for s in STAGES)
    c37 = sum(f37[k][s] for k in chart_content for s in STAGES)
    l36 = sum(f36[k][s] for k in LABEL_PERTURBATIONS for s in STAGES)
    l37 = sum(f37[k][s] for k in LABEL_PERTURBATIONS for s in STAGES)
    print("     盘面【内容】扰动下的总翻动数：v3.6 = %d ，v3.7 = %d" % (c36, c37))
    print("     结果【标签】扰动下的总翻动数：v3.6 = %d ，v3.7 = %d" % (l36, l37))
    if c36 == 0 and c37 == 0:
        print("     ⇒ ★**v3.7 没有改善盘面敏感性**——门对盘面内容仍然零敏感。")
        print("       这条修的是【错误进不进门】，不是【盘面进不进门】。后者要改的是")
        print("       PairProcess 之后没有任何算子把盘面差异变成可翻的判定位，属于模型")
        print("       结构问题，不是实现 bug。**别把这次修复读成'模型变得能分辨盘面了'。**")
    if l37 > l36:
        print("     ⇒ 标签错误现在真的能阻断（v3.6 %d → v3.7 %d）。" % (l36, l37))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
