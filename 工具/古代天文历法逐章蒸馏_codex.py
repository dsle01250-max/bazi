from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


KEYWORDS = {
    "历法推步": ("历法", "推步", "回归年", "朔望月", "交食", "节气", "置闰"),
    "仪器观测": ("仪器", "圭表", "浑仪", "简仪", "漏刻", "观测", "星表"),
    "星占制度": ("星占", "天人感应", "分野", "占验", "灾异", "宫廷"),
    "思想源流": ("儒家", "佛教", "道教", "阴阳", "五行", "宇宙", "思想"),
    "法律禁令": ("严禁", "私习", "遣戍", "殊死", "禁令", "法律"),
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


def route(unit: int) -> tuple[str, str, str]:
    routes = {
        1: ("书志", "现代元数据", "书名/作者/内容简介"),
        2: ("书志", "现代元数据", "版权信息"),
        3: ("编写说明", "现代编委说明", "丛书定位/分类/编写边界"),
        4: ("天文历法史", "现代史述与作者判断", "思想制度/历法仪器/典籍人物/中西交流→历史叙述"),
        5: ("天文历法理论", "现代知识解释", "时间坐标/历法算法/天球坐标/仪器观测/星占理论→概念说明"),
        6: ("后记", "现代编委说明", "资料来源与致谢"),
    }
    return routes[unit]


def main() -> None:
    parser = argparse.ArgumentParser(description="Build complete file-level index for 古代天文历法.")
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
        topic, layer, function = route(unit)
        counts = {name: sum(text.count(word) for word in words) for name, words in KEYWORDS.items()}
        rows.append((path.stem, title(text), topic, layer, function, len(text), *counts.values()))

    units = [int(row[0][2:]) for row in rows]
    assert units == list(range(1, 7)), f"coverage mismatch: {units}"
    assert [int(row[0][2:]) for row in rows[:-1]] != list(range(1, 7)), "negative canary did not flip"
    assert rows[3][2] == "天文历法史" and rows[4][2] == "天文历法理论"
    assert rows[3][-1] > 0, "law-ban canary failed"
    assert rows[0][3] == "现代元数据" and rows[5][2] == "后记"

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(("unit", "title", "topic", "evidence_layer", "function", "chars", *KEYWORDS.keys()))
        writer.writerows(rows)
    print("PASS units=6 body_units=2 metadata_or_editorial=4")


if __name__ == "__main__":
    main()
