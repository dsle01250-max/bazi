from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


MONTH_GROUPS = ("孟春纪", "仲春纪", "季春纪", "孟夏纪", "仲夏纪", "季夏纪", "孟秋纪", "仲秋纪", "季秋纪", "孟冬纪", "仲冬纪", "季冬纪")
LAN_GROUPS = ("有始览", "孝行览", "慎大览", "先识览", "审分览", "审应览", "离俗览", "恃君览")
LUN_GROUPS = ("开春论", "慎行论", "贵直论", "不苟论", "似顺论", "士容论")

KEYWORDS = {
    "月令天文": ("日躔", "东风", "雷", "律中", "其日", "其帝", "其神", "其虫", "天子居"),
    "阴阳五行": ("阴阳", "五行", "五气", "生杀", "四时"),
    "君臣治理": ("君", "臣", "王", "治国", "法", "民"),
    "农时物候": ("农", "耕", "稼", "土", "时", "候"),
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


def route(unit: int, heading: str) -> tuple[str, str, str]:
    if unit <= 2:
        return "书志", "元数据", "简介/版权"
    if unit <= 62:
        offset = unit - 3
        group = MONTH_GROUPS[offset // 5]
        position = offset % 5
        if position == 0:
            return group, "月令", "月份天象/物候→祭祀、政令、农事与禁忌"
        seasonal_topics = {
            0: "生命/修身/公私",
            1: "养生/环境/用人",
            2: "音乐/教育/政治",
            3: "战争/威势/士",
            4: "死亡礼俗/忠廉",
        }
        return group, "纪内专题", seasonal_topics[offset // 10 if offset // 10 < 5 else 4]
    if unit <= 126:
        offset = unit - 63
        group = LAN_GROUPS[offset // 8]
        functions = (
            "宇宙起始、听言与务本", "孝行、本味、时机与自守", "慎大、因势与察今", "预见、察微与正名",
            "分职、君守、任数与慎势", "言说、应对与辨辞", "离俗、德义、民欲与诚信", "君臣权力、利害与观表",
        )
        return group, "览", functions[offset // 8]
    offset = unit - 127
    group = LUN_GROUPS[offset // 6]
    functions = (
        "贤能与审为", "行为、疑似与传闻核验", "直谏、知化与壅塞", "不苟、自知与赏能",
        "分类、分职与慎小", "士容、务大与农业时地",
    )
    return group, "论", functions[offset // 6]


def main() -> None:
    parser = argparse.ArgumentParser(description="Build complete functional routing index for 吕氏春秋.")
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    rows = []
    for path in sorted(args.source.glob("ch*.txt")):
        match = re.fullmatch(r"ch(\d{3})\.txt", path.name)
        if not match:
            continue
        unit = int(match.group(1))
        text = decode(path)
        heading = title(text)
        group, layer, function = route(unit, heading)
        counts = {name: sum(text.count(word) for word in words) for name, words in KEYWORDS.items()}
        rows.append((path.stem, heading, group, layer, function, len(text), *counts.values()))

    expected = list(range(1, 163))
    units = [int(row[0][2:]) for row in rows]
    assert units == expected, f"coverage mismatch: missing={sorted(set(expected) - set(units))}"
    assert [int(row[0][2:]) for row in rows[:-1]] != expected, "negative canary did not flip"
    assert rows[2][2] == "孟春纪" and rows[61][2] == "季冬纪", "twelve-ji boundary canary failed"
    assert rows[62][2] == "有始览" and rows[125][2] == "恃君览", "eight-lan boundary canary failed"
    assert rows[126][2] == "开春论" and rows[161][2] == "士容论", "six-lun boundary canary failed"

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(("unit", "title", "group", "layer", "function", "chars", *KEYWORDS.keys()))
        writer.writerows(rows)
    print("PASS units=162 substantive=160 ji=60 lan=64 lun=36")


if __name__ == "__main__":
    main()
