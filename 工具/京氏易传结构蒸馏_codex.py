from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


PLANETS = ("镇星", "太白", "太阴", "岁星", "荧惑")
MANSIONS = (
    "参", "井", "鬼", "柳", "星", "张", "翼", "轸", "角", "亢", "氐", "房", "心", "尾",
    "箕", "斗", "牛", "女", "虚", "危", "室", "壁", "奎", "娄", "胃", "昴", "毕", "觜",
)
PALACE_ORDER = (
    "乾", "姤", "遁", "否", "观", "剥", "晋", "大有",
    "震", "豫", "解", "恒", "升", "井", "大过", "随",
    "坎", "节", "屯", "既济", "革", "丰", "明夷", "师",
    "艮", "贲", "大畜", "损", "睽", "履", "中孚", "渐",
    "坤", "复", "临", "泰", "大壮", "夬", "需", "比",
    "巽", "小畜", "家人", "益", "无妄", "噬嗑", "颐", "蛊",
    "离", "旅", "鼎", "未济", "蒙", "涣", "讼", "同人",
    "兑", "困", "萃", "咸", "蹇", "谦", "小过", "归妹",
)


def decode(path: Path) -> str:
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "gb18030"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise UnicodeError(path)


def parse_sections(text: str) -> list[dict[str, str]]:
    pattern = re.compile(r"卷([上中])[ \t]+([^\r\n]+)")
    matches = list(pattern.finditer(text))
    rows: list[dict[str, str]] = []
    for index, match in enumerate(matches):
        body = text[match.end() : matches[index + 1].start() if index + 1 < len(matches) else text.find("卷下 卷下")]
        heading = match.group(2).strip()
        name = heading.split()[-1]
        planet_match = re.search(r"五星从位起(镇星|太白|太阴|岁星|荧惑)", body)
        mansion_match = re.search(r"([角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸])宿.{0,4}?(?:起|入|降)", body)
        node_as_mansion = "计都从位降" in body or "计宿从位降" in body
        build_match = re.search(r"建始([^，。\r\n]+)", body)
        accumulate_match = re.search(r"积算起([^，。\r\n]+)", body)
        rows.append(
            {
                "raw_index": str(index + 1),
                "volume": match.group(1),
                "heading": heading,
                "hexagram": name,
                "planet": planet_match.group(1) if planet_match else "",
                "mansion": mansion_match.group(1) if mansion_match else ("斗" if node_as_mansion else ""),
                "build_start": build_match.group(1).strip() if build_match else "",
                "accumulate_start": accumulate_match.group(1).strip() if accumulate_match else "",
                "chars": str(len(body)),
            }
        )
    return rows


def collapse_adjacent_duplicates(rows: list[dict[str, str]]) -> tuple[list[dict[str, str]], list[str]]:
    clean: list[dict[str, str]] = []
    duplicates: list[str] = []
    for row in rows:
        if clean and row["heading"] == clean[-1]["heading"]:
            duplicates.append(row["heading"])
            continue
        clean.append(row)
    return clean, duplicates


def main() -> None:
    parser = argparse.ArgumentParser(description="Audit the transmitted three-volume Jing Shi Yi Zhuan structure.")
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--derived-table", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    text = decode(args.source)
    table = decode(args.derived_table)
    raw_rows = parse_sections(text)
    rows, duplicates = collapse_adjacent_duplicates(raw_rows)
    canonical = list(PALACE_ORDER)

    assert len(raw_rows) == 66, len(raw_rows)
    assert duplicates == ["离下坎上 既济", "巽下艮上 蛊"], duplicates
    assert len(rows) == 64
    assert [row["hexagram"] for row in rows] == canonical
    compact = re.sub(r"\s+", "", text)
    for palace_line in (
        "乾：姤遁否观剥晋大有", "震：豫解恒升井大过随", "坎：节屯既济革丰明夷师", "艮：贲大畜损睽履中孚渐",
        "坤：复临泰大壮夬需比", "巽：小畜家人益无妄噬嗑颐蛊", "离：旅鼎未济蒙涣讼同人", "兑：困萃咸蹇谦小过归妹",
    ):
        assert palace_line in compact
    missing = [(row["raw_index"], row["hexagram"], row["planet"], row["mansion"]) for row in rows if not row["planet"] or not row["mansion"]]
    assert not missing, missing
    assert "才十之一" in text and "辨正文字之舛谬" in text
    assert "位五星，降二十八宿" in text
    assert "八卦鬼为系爻" in text and "福德为宝爻" in text and "同气为专爻" in text
    assert "total=66" in table, "derived-table defect must remain visible"

    planet_mismatches: list[int] = []
    mansion_mismatches: list[int] = []
    for index, row in enumerate(rows):
        expected_planet = PLANETS[index % len(PLANETS)]
        expected_mansion = MANSIONS[index % len(MANSIONS)]
        row["canonical_index"] = str(index + 1)
        row["expected_planet"] = expected_planet
        row["planet_cycle_match"] = str(row["planet"] == expected_planet).lower()
        row["expected_mansion"] = expected_mansion
        row["mansion_cycle_match"] = str(row["mansion"] == expected_mansion).lower()
        if row["planet"] != expected_planet:
            planet_mismatches.append(index + 1)
        if row["mansion"] != expected_mansion:
            mansion_mismatches.append(index + 1)

    # Canary: retaining either duplicated XHTML section must break canonical closure.
    assert [row["hexagram"] for row in raw_rows] != canonical

    args.output.parent.mkdir(parents=True, exist_ok=True)
    fields = (
        "canonical_index", "raw_index", "volume", "heading", "hexagram", "planet", "expected_planet",
        "planet_cycle_match", "mansion", "expected_mansion", "mansion_cycle_match", "build_start",
        "accumulate_start", "chars",
    )
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

    print(
        "PASS raw_sections=66 canonical_hexagrams=64 "
        f"duplicates={','.join(duplicates)} planet_mismatches={planet_mismatches} "
        f"mansion_mismatches={mansion_mismatches}"
    )


if __name__ == "__main__":
    main()
