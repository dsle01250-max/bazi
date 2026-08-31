from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


KEYWORDS = {
    "春秋经义": ("春秋", "公羊", "经曰", "传曰", "褒贬"),
    "天人灾异": ("天人", "灾", "异", "谴", "告", "符瑞", "同类相动"),
    "阴阳五行": ("阴阳", "五行", "相生", "相胜", "四时", "五事"),
    "祭祀求雨": ("郊", "祭", "祀", "求雨", "止雨", "山川"),
    "王道制度": ("王道", "君", "臣", "天子", "诸侯", "官制", "服制"),
}


def decode(path: Path) -> str:
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "gb18030"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise UnicodeError(path)


def title(text: str) -> str:
    lines = [line.strip().lstrip("#").strip() for line in text.splitlines() if line.strip()]
    return lines[0] if lines else "（空）"


def route(unit: int) -> tuple[str, str]:
    if unit <= 3:
        return "版本层", "版权/前言/目录"
    if unit <= 18:
        return "春秋经义", "以《春秋》叙事、名分和褒贬建立政治解释"
    if unit <= 27:
        return "受命与政制", "符瑞、立元、保位、考功、改制和官制象天"
    if unit <= 40:
        return "王道伦理", "禅让诛讨、服制爵国、仁义名号与人性"
    if unit in {41, 43}:
        return "五行基础", "五行定义、秩序与政治类比"
    if unit <= 57:
        return "天人阴阳", "人副天数、阴阳尊卑/终始/出入与同类相动"
    if unit <= 64:
        return "五行政治", "五行生胜顺逆、治乱、变救与五事"
    if unit <= 76:
        return "郊祀礼制", "郊祭、四祭、山川、求雨止雨与祭义"
    return "循天治理", "循天、天地运行、威德与天道施生"


def main() -> None:
    parser = argparse.ArgumentParser(description="Build complete functional routing index for 春秋繁露.")
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    rows = []
    headings = []
    for path in sorted(args.source.glob("ch*.txt")):
        match = re.fullmatch(r"ch(\d{3})\.txt", path.name)
        if not match:
            continue
        unit = int(match.group(1))
        text = decode(path)
        heading = title(text)
        topic, function = route(unit)
        counts = {name: sum(text.count(word) for word in words) for name, words in KEYWORDS.items()}
        rows.append((path.stem, heading, topic, function, len(text), *counts.values()))
        headings.append(heading)

    expected = list(range(1, 83))
    units = [int(row[0][2:]) for row in rows]
    assert units == expected, f"coverage mismatch: missing={sorted(set(expected) - set(units))}"
    assert [int(row[0][2:]) for row in rows[:-1]] != expected, "negative canary did not flip"
    assert rows[40][1].endswith("第三十八") and rows[41][1].endswith("第四十一"), "39/40 gap canary failed"
    assert rows[53][1].endswith("第五十三") and rows[54][1].endswith("第五十五"), "54 gap canary failed"
    assert len(rows[3:]) == 79, "substantive count canary failed"
    assert rows[40][2] == "五行基础" and rows[42][2] == "五行基础", "five-phase routing canary failed"

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(("unit", "title", "topic", "function", "chars", *KEYWORDS.keys()))
        writer.writerows(rows)
    print("PASS units=82 substantive=79 missing_original_numbers=39,40,54")


if __name__ == "__main__":
    main()
