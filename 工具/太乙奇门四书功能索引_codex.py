#!/usr/bin/env python3
"""Build reproducible chapter-level functional indexes for four Taiyi/Qimen books."""

from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOKS = ROOT / "书籍"
NAMES = ["太乙秘书", "太乙金镜式经", "奇门遁甲全书", "金函玉镜奇门遁甲秘笈全书"]

CLUSTERS = {
    "历法定局": r"上元|积年|积日|积月|冬至|夏至|节气|置闰|超神|接气|阴遁|阳遁|年局|月局|日局|时局|定局|三元|六纪",
    "九宫布盘": r"九宫|八卦|飞宫|布局|地盘|天盘|宫位|飞布|飞泊|移宫|太乙所在|天目所在|计神所在",
    "干支角色": r"日干|时干|年干|月干|十干|六仪|六甲|三奇|甲子|太岁|合神|月建|干支",
    "主客关系": r"主客|主人|客人|主算|客算|主大将|客大将|主参将|客参将|主宾|我军|敌|原告|被告",
    "星门神将": r"九星|八门|值符|直符|值使|直使|天目|文昌|始击|计神|天乙|九天|九地|太阴|六合|太乙诸星",
    "生克格局": r"生克|生尅|克制|尅制|旺相|休囚|入墓|空亡|门迫|宫迫|伏吟|反吟|掩|迫|击|关|囚|格|三奇得使",
    "专题占断": r"占$|占 |占曰|婚姻|行人|疾病|词讼|官禄|求财|交易|出行|晴雨|走失|生产|孕|宅|坟|造葬|兵|战|胜负",
    "方位行动": r"方位|方向|出军|行兵|阵|旗|出行|趋避|天门|地户|太冲|天马|伏兵|奇兵",
    "符咒仪式": r"符式|神符|咒|步斗|禹步|斋戒|祭|召神|玉女反闭|闭六戊|阴符",
    "天文历算": r"太阳|二十八宿|分野|黄道|赤道|晷|冬至|历法|四分历|岁差|月将|北极|星度",
    "论源校法": r"源流|原始|序言|序$|提要|后序|错误|检点|考|按曰|臣按|引证|旧法|今法",
}


SECTION_RE = re.compile(r"^=== ch(?P<order>\d+) \| (?P<href>[^|]+) \| (?P<title>.*?) ===\n", re.M)


def chapters(path: Path) -> list[dict[str, object]]:
    raw = path.read_text(encoding="utf-8")
    matches = list(SECTION_RE.finditer(raw))
    rows = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(raw)
        text = raw[match.end():end].strip()
        rows.append({
            "order": int(match.group("order")),
            "href": match.group("href").strip(),
            "title": match.group("title").strip(),
            "chars": len(text),
            "text": text,
        })
    return rows


def classify(title: str, text: str) -> list[str]:
    sample = title + "\n" + text
    return [name for name, pattern in CLUSTERS.items() if re.search(pattern, sample)] or ["未分类"]


def main() -> None:
    for name in NAMES:
        directory = BOOKS / name
        rows = chapters(directory / f"{name}_原文提取_codex.txt")
        counter: Counter[str] = Counter()
        output = directory / f"{name}_功能索引_20260830_codex.tsv"
        with output.open("w", encoding="utf-8-sig", newline="") as handle:
            writer = csv.DictWriter(
                handle,
                fieldnames=["order", "title", "chars", "functional_clusters", "evidence_excerpt"],
                delimiter="\t",
            )
            writer.writeheader()
            for row in rows:
                clusters = classify(str(row["title"]), str(row["text"]))
                counter.update(clusters)
                evidence = re.sub(r"\s+", " ", str(row["text"]))[:240]
                writer.writerow({
                    "order": row["order"],
                    "title": row["title"],
                    "chars": row["chars"],
                    "functional_clusters": "|".join(clusters),
                    "evidence_excerpt": evidence,
                })
        print(name, len(rows), dict(counter))


if __name__ == "__main__":
    main()
