#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build a chapter index and a 10 stems x 12 months coverage matrix."""

from __future__ import annotations

import argparse
import csv
import importlib.util
import re
from collections import Counter
from pathlib import Path


GAN = list("甲乙丙丁戊己庚辛壬癸")
MONTHS = ["正", "二", "三", "四", "五", "六", "七", "八", "九", "十", "十一", "十二"]
HUAYAO = ("化曜", "变曜", "甲火乙孛", "十干化曜")
CASE_RE = re.compile(
    r"[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]"
    r"(?:[、，, ]+[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]){3}"
)


def load_helper(path: Path):
    spec = importlib.util.spec_from_file_location("qiongtong_helper", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def title_of(text: str) -> str:
    match = re.search(r"^#\s*(.+)$", text, re.M)
    return match.group(1).strip() if match else ""


def classify(number: int, title: str, text: str) -> str:
    if number == 1:
        return "platform_metadata"
    if number in (2, 3, 147):
        return "preface_or_postface"
    if 4 <= number <= 10:
        return "five_phase_foundation"
    if title.startswith("卷") and number not in (99, 111, 123, 135):
        return "volume_opening_or_embedded_material"
    if "总论" in title:
        return "seasonal_general_rule"
    if title in ("正月", "二月"):
        return "case_only_companion"
    return "stem_month_rule_and_cases"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--chapter-output", type=Path, required=True)
    parser.add_argument("--matrix-output", type=Path, required=True)
    parser.add_argument("--helper", type=Path, required=True)
    args = parser.parse_args()

    files = sorted(args.source_dir.glob("ch[0-9][0-9][0-9].txt"))
    assert [p.name for p in files] == [f"ch{i:03d}.txt" for i in range(1, 148)]
    toc = read(args.source_dir / "_目录.md")
    assert [int(x) for x in re.findall(r"`ch(\d{3})\.txt`", toc)] == list(range(1, 148))

    chapters = []
    joined = []
    for number, path in enumerate(files, 1):
        text = read(path)
        joined.append(text)
        title = title_of(text)
        chapters.append(
            {
                "chapter": f"ch{number:03d}",
                "title": title,
                "chars": len(re.sub(r"\s+", "", text)),
                "layer": classify(number, title, text),
                "xu_note_markers": text.count("【徐乐吾注】"),
                "editorial_an_markers": len(re.findall(r"^按[:：]", text, re.M)),
                "chart_examples": len(CASE_RE.findall(text)),
                "modern_date_or_person": bool(
                    re.search(r"光绪|宣统|民国|同治|咸丰|道光|嘉庆|陈济棠|萧耀南", text)
                ),
                "exact_huayao_terms": ";".join(term for term in HUAYAO if term in text),
                "preview": re.sub(r"\s+", " ", text.split("\n", 3)[-1])[:140],
            }
        )

    helper = load_helper(args.helper)
    titles = helper.load_titles()
    matrix = []
    located = 0
    for gan in GAN:
        for month in range(1, 13):
            chapter = helper.find_chapter(gan, month, titles)
            if chapter:
                located += 1
                sentence = helper.lead_sentence(chapter, gan, month, titles)
                use = helper.extract_use(sentence)
                matrix.append(
                    {
                        "stem": gan,
                        "month": month,
                        "month_cn": MONTHS[month - 1] + "月",
                        "repository_status": "present",
                        "chapter": chapter,
                        "chapter_title": titles[chapter],
                        "lead_use_stems": "".join(use),
                        "lead_sentence": sentence,
                        "external_version_note": "",
                    }
                )
            else:
                assert (gan, month) == ("甲", 9)
                matrix.append(
                    {
                        "stem": gan,
                        "month": month,
                        "month_cn": "九月",
                        "repository_status": "missing_external_versions_present",
                        "chapter": "",
                        "chapter_title": "",
                        "lead_use_stems": "丁",
                        "lead_sentence": "",
                        "external_version_note": "Wikisource/CTP/NLC scan all preserve 九月甲木; not merged into repository text",
                    }
                )

    assert len(chapters) == 147
    assert len(matrix) == 120 and located == 119
    assert sum(row["repository_status"] == "present" for row in matrix) == 119
    assert all(not row["exact_huayao_terms"] for row in chapters)
    assert helper.extract_use("三月木气将竭，先取庚，次取壬。") == ["庚", "壬"]
    assert helper.extract_use("三月木气将竭，枝叶繁茂。") == []
    # Real canaries for hidden January chapters and the known missing cell.
    assert next(r for r in matrix if r["stem"] == "庚" and r["month"] == 1)["chapter"] == "ch099"
    assert next(r for r in matrix if r["stem"] == "癸" and r["month"] == 1)["chapter"] == "ch135"
    assert next(r for r in matrix if r["stem"] == "甲" and r["month"] == 9)["repository_status"].startswith("missing")

    args.chapter_output.parent.mkdir(parents=True, exist_ok=True)
    with args.chapter_output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=chapters[0].keys(), delimiter="\t")
        writer.writeheader()
        writer.writerows(chapters)
    with args.matrix_output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=matrix[0].keys(), delimiter="\t")
        writer.writeheader()
        writer.writerows(matrix)

    layers = Counter(row["layer"] for row in chapters)
    print(
        "PASS chapters=147 cells=120 repository_cells=119 external_gap=甲九月 "
        f"xu_notes={sum(int(r['xu_note_markers']) for r in chapters)} "
        f"charts={sum(int(r['chart_examples']) for r in chapters)} huayao_exact=0 layers={dict(layers)}"
    )


if __name__ == "__main__":
    main()
