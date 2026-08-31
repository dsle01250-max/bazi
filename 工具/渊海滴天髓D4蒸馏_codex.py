#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reproducible indexes for board item D4."""

from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


PILLAR = r"[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]"
CASE_RE = re.compile(PILLAR + r"(?:[、，, ]+" + PILLAR + r"){3}")
HUAYAO = ("化曜", "变曜", "甲火乙孛", "十干化曜")
CRITICIZED_LATER = {"六甲趋乾格", "勾陈得位格", "从革格"}


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def title(text: str) -> str:
    match = re.search(r"^#\s*(.+)$", text, re.M)
    assert match
    return match.group(1).strip()


def preview(text: str, heading: str) -> str:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    lines = [line for line in lines if not line.startswith("#") and line != heading]
    return re.sub(r"\s+", " ", " ".join(lines))[:180]


def mechanisms(text: str) -> str:
    rules = {
        "explicit_or_hidden_collision": ("冲", "倒冲", "飞天"),
        "combination_or_restraint": ("合", "绊"),
        "virtual_arch": ("拱", "夹"),
        "following_or_transformation": ("从", "化"),
        "seasonal_strength": ("月令", "旺", "衰"),
        "role_assignment": ("官星", "财", "印绶", "食神", "伤官", "七杀"),
        "fortune_progression": ("岁运", "大运", "行运"),
    }
    return ";".join(name for name, words in rules.items() if any(word in text for word in words))


def write_tsv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys(), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--yuanhai", type=Path, required=True)
    parser.add_argument("--ditiansui", type=Path, required=True)
    parser.add_argument("--yuanhai-output", type=Path, required=True)
    parser.add_argument("--ditiansui-output", type=Path, required=True)
    args = parser.parse_args()

    yh_numbers = list(range(101, 122)) + list(range(123, 145)) + [229, 235]
    yh_rows = []
    for number in yh_numbers:
        path = args.yuanhai / f"ch{number:03d}.txt"
        text = read(path)
        heading = title(text)
        if 101 <= number <= 121:
            layer = "inner_pattern_prose"
        elif 123 <= number <= 144:
            layer = "outer_pattern_prose"
        else:
            layer = "separate_verse_formula"
        yh_rows.append(
            {
                "chapter": f"ch{number:03d}",
                "title": heading,
                "layer": layer,
                "chars": len(re.sub(r"\s+", "", text)),
                "chart_examples": len(CASE_RE.findall(text)),
                "eyebrow_notes": text.count("【眉批】"),
                "mechanisms": mechanisms(text),
                "criticized_by_shenfeng": heading in CRITICIZED_LATER,
                "exact_huayao_terms": ";".join(term for term in HUAYAO if term in text),
                "preview": preview(text, heading),
            }
        )

    dt_rows = []
    for number in range(26, 67):
        path = args.ditiansui / f"ch{number:03d}.txt"
        text = read(path)
        heading = title(text)
        if number <= 37:
            layer = "structural_principle"
        elif number <= 44:
            layer = "kinship_and_diagnostic_topic"
        elif number <= 60:
            layer = "configuration_and_relation_topic"
        elif number <= 64:
            layer = "human_outcome_topic"
        else:
            layer = "timing_and_lifecycle"
        dt_rows.append(
            {
                "chapter": f"ch{number:03d}",
                "title": heading,
                "layer": layer,
                "chars": len(re.sub(r"\s+", "", text)),
                "has_original_note": "原注：" in text,
                "has_ren_commentary": "任氏曰：" in text,
                "chart_examples": len(CASE_RE.findall(text)),
                "mechanisms": mechanisms(text),
                "exact_huayao_terms": ";".join(term for term in HUAYAO if term in text),
                "preview": preview(text, heading),
            }
        )

    assert len(yh_rows) == 45
    assert sum(row["layer"] == "inner_pattern_prose" for row in yh_rows) == 21
    assert sum(row["layer"] == "outer_pattern_prose" for row in yh_rows) == 22
    assert sum(row["layer"] == "separate_verse_formula" for row in yh_rows) == 2
    assert sum(bool(row["criticized_by_shenfeng"]) for row in yh_rows) == 3
    assert len(dt_rows) == 41
    original_note_gaps = [row["chapter"] for row in dt_rows if not row["has_original_note"]]
    ren_commentary_gaps = [row["chapter"] for row in dt_rows if not row["has_ren_commentary"]]
    assert original_note_gaps == ["ch047", "ch053"]
    assert ren_commentary_gaps == ["ch041"]
    assert all(not row["exact_huayao_terms"] for row in yh_rows + dt_rows)
    # Negative canary: verse chapters must not be counted as additional pattern prose witnesses.
    assert next(row for row in yh_rows if row["chapter"] == "ch229")["layer"] == "separate_verse_formula"
    # Real chapter canaries.
    assert next(row for row in yh_rows if row["chapter"] == "ch139")["title"] == "夹丘格"
    assert next(row for row in dt_rows if row["chapter"] == "ch065")["title"].endswith("岁运")

    write_tsv(args.yuanhai_output, yh_rows)
    write_tsv(args.ditiansui_output, dt_rows)
    print(
        "PASS yuanhai=45(inner21 outer22 verse2 criticized_retained3) "
        f"yuanhai_cases={sum(int(r['chart_examples']) for r in yh_rows)} "
        "ditiansui=41(original_note_gaps=ch047,ch053 ren_gap=ch041) "
        f"ditiansui_cases={sum(int(r['chart_examples']) for r in dt_rows)} huayao_exact=0"
    )


if __name__ == "__main__":
    main()
