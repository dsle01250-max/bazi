#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
传承引擎 · 子平天干应用层语义矩阵 (Codex v0.1, 2026-06-05)
=========================================================

研究定位：
  - 本工具只还原子平中"天干如何从地支取得结构力量"。
  - 输出月令、藏干、通根、十神、合冲会局等结构信号。
  - 不输出吉凶、贵贱、寿夭、职业、亲属等命运断语。

用法：
  python 工具\\传承引擎\\bazi_semantics_codex.py --pillars 庚午 壬午 辛亥 甲午

规则来源锚：
  - 命理约言 ch004: 月令为先，支藏诸干有气但不可拘分日。
  - 命理约言 ch005: 以月令为提纲，取日干为主宰，诸神皆因命主生克。
  - 命理约言 ch006: 旺相休囚按四序取之。
  - 现有 bazi_gen.py: 月令五行与旺相休囚最小实现。
"""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from typing import Iterable


GAN = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
ZHI = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]

GAN_ELEMENT = {
    "甲": "木",
    "乙": "木",
    "丙": "火",
    "丁": "火",
    "戊": "土",
    "己": "土",
    "庚": "金",
    "辛": "金",
    "壬": "水",
    "癸": "水",
}

GAN_POLARITY = {
    "甲": "阳",
    "丙": "阳",
    "戊": "阳",
    "庚": "阳",
    "壬": "阳",
    "乙": "阴",
    "丁": "阴",
    "己": "阴",
    "辛": "阴",
    "癸": "阴",
}

SHENG = {"木": "火", "火": "土", "土": "金", "金": "水", "水": "木"}
KE = {"木": "土", "土": "水", "水": "火", "火": "金", "金": "木"}

# 本气/中气/余气采用通行藏干表。权重只用于结构诊断，不作断命分数。
HIDDEN_STEMS = {
    "子": [("癸", "本气", 3)],
    "丑": [("己", "本气", 3), ("癸", "中气", 2), ("辛", "余气", 1)],
    "寅": [("甲", "本气", 3), ("丙", "中气", 2), ("戊", "余气", 1)],
    "卯": [("乙", "本气", 3)],
    "辰": [("戊", "本气", 3), ("乙", "中气", 2), ("癸", "余气", 1)],
    "巳": [("丙", "本气", 3), ("戊", "中气", 2), ("庚", "余气", 1)],
    "午": [("丁", "本气", 3), ("己", "中气", 2)],
    "未": [("己", "本气", 3), ("丁", "中气", 2), ("乙", "余气", 1)],
    "申": [("庚", "本气", 3), ("壬", "中气", 2), ("戊", "余气", 1)],
    "酉": [("辛", "本气", 3)],
    "戌": [("戊", "本气", 3), ("辛", "中气", 2), ("丁", "余气", 1)],
    "亥": [("壬", "本气", 3), ("甲", "中气", 2)],
}

BRANCH_ELEMENT = {
    "寅": "木",
    "卯": "木",
    "巳": "火",
    "午": "火",
    "申": "金",
    "酉": "金",
    "亥": "水",
    "子": "水",
    "辰": "土",
    "戌": "土",
    "丑": "土",
    "未": "土",
}

SEASON_SCORE = {"旺": 3, "相": 2, "休": 0, "囚": -1, "死": -2}

SANHUI = [
    ("寅卯辰", "木", {"寅", "卯", "辰"}),
    ("巳午未", "火", {"巳", "午", "未"}),
    ("申酉戌", "金", {"申", "酉", "戌"}),
    ("亥子丑", "水", {"亥", "子", "丑"}),
]

SANHE = [
    ("亥卯未", "木", {"亥", "卯", "未"}),
    ("寅午戌", "火", {"寅", "午", "戌"}),
    ("巳酉丑", "金", {"巳", "酉", "丑"}),
    ("申子辰", "水", {"申", "子", "辰"}),
]

LIUHE = [
    ("子丑", "土", {"子", "丑"}),
    ("寅亥", "木", {"寅", "亥"}),
    ("卯戌", "火", {"卯", "戌"}),
    ("辰酉", "金", {"辰", "酉"}),
    ("巳申", "水", {"巳", "申"}),
    ("午未", "土", {"午", "未"}),
]

CHONG = [
    ("子午", {"子", "午"}),
    ("丑未", {"丑", "未"}),
    ("寅申", {"寅", "申"}),
    ("卯酉", {"卯", "酉"}),
    ("辰戌", {"辰", "戌"}),
    ("巳亥", {"巳", "亥"}),
]

POSITIONS = ["年", "月", "日", "时"]


@dataclass(frozen=True)
class Pillar:
    label: str
    stem: str
    branch: str

    @property
    def text(self) -> str:
        return self.stem + self.branch


def parse_pillar(label: str, value: str) -> Pillar:
    value = value.strip()
    if len(value) != 2 or value[0] not in GAN or value[1] not in ZHI:
        raise ValueError(f"{label}柱格式须为一干一支，如 庚午；收到: {value!r}")
    return Pillar(label=label, stem=value[0], branch=value[1])


def parse_pillars(values: Iterable[str]) -> list[Pillar]:
    items = list(values)
    if len(items) != 4:
        raise ValueError("--pillars 需要四柱：年 月 日 时")
    return [parse_pillar(label, value) for label, value in zip(POSITIONS, items)]


def month_element(month_branch: str) -> str:
    return BRANCH_ELEMENT[month_branch]


def seasonal_state(element: str, month_branch: str) -> str:
    ling = month_element(month_branch)
    if element == ling:
        return "旺"
    if SHENG[ling] == element:
        return "相"
    if SHENG[element] == ling:
        return "休"
    if KE[element] == ling:
        return "囚"
    return "死"


def ten_god(day_stem: str, target_stem: str) -> str:
    day_el = GAN_ELEMENT[day_stem]
    target_el = GAN_ELEMENT[target_stem]
    same_polarity = GAN_POLARITY[day_stem] == GAN_POLARITY[target_stem]

    if target_el == day_el:
        return "比肩" if same_polarity else "劫财"
    if SHENG[day_el] == target_el:
        return "食神" if same_polarity else "伤官"
    if SHENG[target_el] == day_el:
        return "偏印" if same_polarity else "正印"
    if KE[target_el] == day_el:
        return "七杀" if same_polarity else "正官"
    if KE[day_el] == target_el:
        return "偏财" if same_polarity else "正财"
    raise AssertionError("unreachable five-element relation")


def root_records(stem: str, pillars: list[Pillar]) -> list[dict]:
    records: list[dict] = []
    for pillar in pillars:
        for hidden, rank, weight in HIDDEN_STEMS[pillar.branch]:
            if hidden == stem:
                bonus = 1 if pillar.label == "月" else 0
                records.append(
                    {
                        "branch": pillar.branch,
                        "position": pillar.label,
                        "rank": rank,
                        "weight": weight + bonus,
                        "note": "月支根加权" if bonus else "",
                    }
                )
    return records


def structure_signals(branches: list[str]) -> tuple[list[dict], dict[str, int]]:
    branch_set = set(branches)
    signals: list[dict] = []
    element_bonus = {element: 0 for element in ["木", "火", "土", "金", "水"]}

    for name, element, needed in SANHUI:
        hit = needed & branch_set
        if len(hit) == 3:
            signals.append({"type": "三会", "pattern": name, "element": element, "state": "成局", "branches": sorted(hit)})
            element_bonus[element] += 4
        elif len(hit) == 2:
            signals.append({"type": "三会", "pattern": name, "element": element, "state": "半会/待成", "branches": sorted(hit)})
            element_bonus[element] += 1

    for name, element, needed in SANHE:
        hit = needed & branch_set
        if len(hit) == 3:
            signals.append({"type": "三合", "pattern": name, "element": element, "state": "成局", "branches": sorted(hit)})
            element_bonus[element] += 3
        elif len(hit) == 2:
            signals.append({"type": "三合", "pattern": name, "element": element, "state": "半合/待成", "branches": sorted(hit)})
            element_bonus[element] += 1

    for name, element, needed in LIUHE:
        if needed <= branch_set:
            signals.append({"type": "六合", "pattern": name, "element": element, "state": "合象候选", "branches": sorted(needed)})
            element_bonus[element] += 1

    for name, needed in CHONG:
        if needed <= branch_set:
            signals.append({"type": "冲", "pattern": name, "element": "", "state": "动根/扰动候选", "branches": sorted(needed)})

    return signals, element_bonus


def analyze(pillars: list[Pillar]) -> dict:
    day_stem = pillars[2].stem
    month_branch = pillars[1].branch
    branches = [pillar.branch for pillar in pillars]
    signals, element_bonus = structure_signals(branches)

    hidden_expansion = []
    root_pool = {element: 0 for element in ["木", "火", "土", "金", "水"]}
    for pillar in pillars:
        items = []
        for hidden, rank, weight in HIDDEN_STEMS[pillar.branch]:
            element = GAN_ELEMENT[hidden]
            root_pool[element] += weight
            items.append(
                {
                    "stem": hidden,
                    "element": element,
                    "polarity": GAN_POLARITY[hidden],
                    "ten_god": ten_god(day_stem, hidden),
                    "rank": rank,
                    "weight": weight,
                }
            )
        hidden_expansion.append({"position": pillar.label, "branch": pillar.branch, "hidden": items})

    visible_pool = {element: 0 for element in ["木", "火", "土", "金", "水"]}
    stems = [pillar.stem for pillar in pillars]
    for stem in stems:
        visible_pool[GAN_ELEMENT[stem]] += 1

    stem_rows = []
    for idx, pillar in enumerate(pillars):
        stem = pillar.stem
        element = GAN_ELEMENT[stem]
        roots = root_records(stem, pillars)
        root_score = sum(item["weight"] for item in roots)
        season = seasonal_state(element, month_branch)
        same_visible = sum(1 for other_idx, other in enumerate(stems) if other_idx != idx and GAN_ELEMENT[other] == element)
        structure_score = element_bonus[element]
        diagnostic_score = SEASON_SCORE[season] + root_score + same_visible + structure_score
        stem_rows.append(
            {
                "position": pillar.label,
                "stem": stem,
                "branch": pillar.branch,
                "element": element,
                "polarity": GAN_POLARITY[stem],
                "ten_god": "日主" if pillar.label == "日" else ten_god(day_stem, stem),
                "seasonal_state": season,
                "season_score": SEASON_SCORE[season],
                "roots": roots,
                "root_score": root_score,
                "same_element_visible": same_visible,
                "structure_score": structure_score,
                "diagnostic_score": diagnostic_score,
            }
        )

    element_matrix = []
    for element in ["木", "火", "土", "金", "水"]:
        season = seasonal_state(element, month_branch)
        element_matrix.append(
            {
                "element": element,
                "seasonal_state": season,
                "season_score": SEASON_SCORE[season],
                "visible_count": visible_pool[element],
                "hidden_root_score": root_pool[element],
                "structure_score": element_bonus[element],
                "diagnostic_score": SEASON_SCORE[season] + visible_pool[element] + root_pool[element] + element_bonus[element],
            }
        )

    return {
        "pillars": [pillar.text for pillar in pillars],
        "day_stem": day_stem,
        "day_element": GAN_ELEMENT[day_stem],
        "month_branch": month_branch,
        "month_element": month_element(month_branch),
        "stem_rows": stem_rows,
        "hidden_expansion": hidden_expansion,
        "structure_signals": signals,
        "element_matrix": element_matrix,
        "method_note": "diagnostic_score仅为结构显影权重，不是吉凶评分；合化是否成化须另查月令、透干与源典派别。",
    }


def _root_text(roots: list[dict]) -> str:
    if not roots:
        return "无同干根"
    parts = []
    for item in roots:
        suffix = f"+{item['weight']}"
        note = f",{item['note']}" if item["note"] else ""
        parts.append(f"{item['position']}{item['branch']}:{item['rank']}({suffix}{note})")
    return "；".join(parts)


def render_text(result: dict) -> str:
    out = []
    out.append("=== 子平天干应用层语义矩阵 Codex v0.1（结构显影·非断命）===")
    out.append(f"四柱：{' '.join(result['pillars'])}")
    out.append(
        f"日主：{result['day_stem']}·{result['day_element']}；"
        f"月令：{result['month_branch']}月·当令{result['month_element']}"
    )
    out.append("")
    out.append("[一] 天干如何从地支取力")
    out.append("位 干 五行 阴阳 十神 月令 通根 同行透出 结构 权重")
    for row in result["stem_rows"]:
        out.append(
            f"{row['position']}  {row['stem']}  {row['element']}  {row['polarity']}  "
            f"{row['ten_god']}  {row['seasonal_state']}({row['season_score']:+d})  "
            f"{_root_text(row['roots'])}  同行{row['same_element_visible']}  "
            f"结构{row['structure_score']:+d}  合计{row['diagnostic_score']:+d}"
        )

    out.append("")
    out.append("[二] 地支藏干展开（地支作为根气容器）")
    for item in result["hidden_expansion"]:
        hidden = "；".join(
            f"{h['stem']}({h['element']},{h['polarity']},{h['ten_god']},{h['rank']},+{h['weight']})"
            for h in item["hidden"]
        )
        out.append(f"{item['position']}{item['branch']}：{hidden}")

    out.append("")
    out.append("[三] 五行结构池（看哪类气被月令/根气/结构托起）")
    out.append("五行 月令 透干数 藏根分 结构分 合计")
    for row in result["element_matrix"]:
        out.append(
            f"{row['element']}  {row['seasonal_state']}({row['season_score']:+d})  "
            f"{row['visible_count']}  {row['hidden_root_score']}  "
            f"{row['structure_score']:+d}  {row['diagnostic_score']:+d}"
        )

    out.append("")
    out.append("[四] 地支结构信号（只列候选，不判成败吉凶）")
    if result["structure_signals"]:
        for signal in result["structure_signals"]:
            element = f"→{signal['element']}" if signal["element"] else ""
            out.append(f"{signal['type']} {signal['pattern']}{element}：{signal['state']}（{''.join(signal['branches'])}）")
    else:
        out.append("无三会/三合/六合/六冲候选。")

    out.append("")
    out.append("说明：合计权重只用于显示结构层次，不是断命分数。下一步需接源典规则校正藏干分歧、十二长生、调候与格局权重。")
    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(description="子平天干应用层语义矩阵（结构显影·非断命）")
    parser.add_argument("--pillars", nargs=4, metavar=("YEAR", "MONTH", "DAY", "HOUR"), help="四柱，如：庚午 壬午 辛亥 甲午")
    parser.add_argument("--json", action="store_true", help="输出 JSON 结构")
    args = parser.parse_args()

    pillars = parse_pillars(args.pillars or ["庚午", "壬午", "辛亥", "甲午"])
    result = analyze(pillars)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(render_text(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
