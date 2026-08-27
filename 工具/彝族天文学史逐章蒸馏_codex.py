from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


LINE_RE = re.compile(r"`(ch\d{3}\.txt)`\s+—\s+(.+?)（约\s*(\d+)\s*字）")


def classify(unit: int) -> tuple[str, str]:
    if unit <= 5:
        return "书志", "元数据/前言/目录"
    if unit == 6:
        return "版本层", "扫描OCR全文镜像；与拆章正文重复，误字严重"
    ranges = (
        (7, 15, "文化史背景"),
        (16, 22, "上古天文学史"),
        (23, 29, "恒星观测"),
        (30, 36, "天体观测"),
        (37, 42, "十二兽历"),
        (43, 51, "十月太阳历"),
        (52, 60, "火把节/星回节"),
        (61, 72, "夏小正十月历论证"),
        (73, 80, "阴阳历"),
        (81, 86, "宇宙论"),
        (87, 94, "星占"),
        (95, 102, "八卦"),
        (103, 103, "附录"),
    )
    for start, end, topic in ranges:
        if start <= unit <= end:
            return topic, "正文"
    raise ValueError(unit)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a complete chapter routing index for 彝族天文学史.")
    parser.add_argument("--toc", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    rows = []
    for line in args.toc.read_text(encoding="utf-8-sig").splitlines():
        match = LINE_RE.search(line)
        if not match:
            continue
        filename, title, chars = match.groups()
        unit = int(filename[2:5])
        topic, layer = classify(unit)
        rows.append((filename[:-4], title.strip(), topic, layer, int(chars)))

    units = [int(row[0][2:]) for row in rows]
    expected = list(range(1, 104))
    assert units == expected, f"coverage mismatch: missing={sorted(set(expected) - set(units))}"
    negative = rows[:-1]
    assert [int(row[0][2:]) for row in negative] != expected, "negative canary did not flip"

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(("unit", "title", "topic", "layer", "toc_chars"))
        writer.writerows(rows)
    print(f"PASS units={len(rows)} first={rows[0][0]} last={rows[-1][0]}")


if __name__ == "__main__":
    main()
