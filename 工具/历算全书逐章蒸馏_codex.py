from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


KEYWORDS = {
    "历法推步": ("岁实", "朔策", "冬至", "历元", "日躔", "月离", "七政", "五星", "交食"),
    "观测仪器": ("测", "候", "日影", "仪", "北极出地", "纬度", "宿度"),
    "数学算法": ("三角", "方程", "开方", "句股", "乘", "除", "比例", "筹算", "笔算"),
    "中西比较": ("西历", "西法", "西洋", "回回历", "周髀", "授时", "大统历"),
}


def decode(path: Path) -> str:
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "gb18030"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise UnicodeError(path)


def first_title(text: str) -> str:
    lines = [line.strip().lstrip("#").strip() for line in text.splitlines() if line.strip()]
    return lines[0] if lines else "（空）"


def first_subtitle(text: str) -> str:
    lines = [line.strip().replace(" ", "") for line in text.splitlines() if line.strip()]
    for line in lines:
        if "弧三角举要" in line and len(line) <= 30:
            return line
    skip = ("钦定四库全书", "<子部", "历算全书", "厯算全书", "歴算全书", "宣城梅文鼎撰")
    for line in lines[1:100]:
        if line.startswith(skip):
            continue
        if line in {"序", "自序"}:
            continue
        if re.fullmatch(r"卷[一二三四五六七八九十百]+", line):
            continue
        return line[:80]
    return "（未识别）"


def route(unit: int) -> tuple[str, str]:
    if unit <= 4:
        return "书志", "简介/提要/序"
    if unit <= 10:
        return "历学总论", "中西历法比较、岁实、恒星移动、盈缩高卑与答问"
    if unit <= 18:
        return "天文数学", "球面三角、环中黍尺、岁周地度、授时三差与冬至考"
    if unit <= 23:
        return "七政观测", "五星模型、火星本法、七政细草、揆日候星与仪器"
    if unit <= 31:
        return "交食推步", "大统历参数、盈缩立成、日月食算法与几何"
    if unit <= 41:
        return "算术工具", "古算、筹算、笔算、开方与比例"
    if unit <= 48:
        return "方程测量", "方程、刊误、测量与御杂法"
    if unit <= 59:
        return "几何三角", "句股、平面三角、八线割圆与方圆幂积"
    return "高等几何", "几何补编、少广拾遗与立体测量"


def main() -> None:
    parser = argparse.ArgumentParser(description="Build complete functional routing index for 历算全书.")
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    rows = []
    volume_numbers = []
    for path in sorted(args.source.glob("ch*.txt")):
        match = re.fullmatch(r"ch(\d{3})\.txt", path.name)
        if not match:
            continue
        unit = int(match.group(1))
        text = decode(path)
        title = first_title(text)
        volume_match = re.search(r"卷([一二三四五六七八九十百]+)", title)
        if volume_match:
            volume_numbers.append((unit, volume_match.group(1)))
        topic, function = route(unit)
        counts = {name: sum(text.count(word) for word in words) for name, words in KEYWORDS.items()}
        rows.append((path.stem, title, first_subtitle(text), topic, function, len(text), *counts.values()))

    expected = list(range(1, 64))
    units = [int(row[0][2:]) for row in rows]
    assert units == expected, f"coverage mismatch: missing={sorted(set(expected) - set(units))}"
    assert [int(row[0][2:]) for row in rows[:-1]] != expected, "negative canary did not flip"
    assert rows[17][1].startswith("卷十四") and rows[18][1].startswith("卷十六"), "volume-15 gap canary failed"
    assert "弧三角" in rows[10][2] and "弧三角" in rows[11][2], "astronomy-math routing canary failed"

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(("unit", "title", "subtitle", "topic", "function", "chars", *KEYWORDS.keys()))
        writer.writerows(rows)
    print(f"PASS units={len(rows)} first={rows[0][0]} last={rows[-1][0]} volume15_gap=YES")


if __name__ == "__main__":
    main()
