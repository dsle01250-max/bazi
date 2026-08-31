from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


CN = {"一": 1, "二": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}
HEADING = re.compile(r"^(.{1,40}?)第([一二三四五六七八九十百]+)$")
KEYWORDS = {
    "推步观测": ("推步", "历", "度", "日影", "候气", "交道", "晷"),
    "干犯星官": ("干犯", "列宿", "中外官", "入月", "相犯", "分野"),
    "军国输出": ("天子", "君", "臣", "兵", "军", "将军", "国"),
    "灾异输出": ("灾", "凶", "吉", "饥", "旱", "水", "疾", "丧"),
}


def decode(path: Path) -> str:
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "gb18030"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise UnicodeError(path)


def cn_number(value: str) -> int:
    if value in {"百", "一百"}:
        return 100
    if "十" in value:
        left, right = value.split("十", 1)
        tens = CN.get(left, 1)
        return tens * 10 + CN.get(right, 0)
    return CN[value]


def route(number: int) -> tuple[int, str, str, str]:
    if number <= 6:
        return 1, "总论与日象", "混合：天文/征占", "天体与历数框架→日象/日食分类→军国灾异"
    if number <= 14:
        return 2, "月象", "混合：天文/征占", "月行与交食框架→月/五星/宿官关系→军国灾异"
    if number <= 21:
        layer = "缺佚" if number == 20 else "方法论/制度"
        return 3, "占法与制度", layer, "分野/日期/应期/修德/史司→占验治理接口"
    if number <= 27:
        return 4, "五星总论与岁星", "行星征占", "五星状态/入宿/犯官→分野与军国输出"
    if number <= 33:
        return 5, "荧惑与填星", "行星征占", "荧惑/填星状态与位置→军国灾异"
    if number <= 39:
        return 6, "太白与辰星", "行星征占", "太白/辰星状态与位置→战争/水旱/政事"
    if number <= 46:
        return 7, "流星与客星", "突发天象征占", "流星/客星轨迹与犯宿官→事件分类"
    if number <= 52:
        return 8, "彗孛杂星与云气", "突发天象/气象征占", "彗孛杂星/气候/云形→军国灾异"
    if number <= 67:
        return 9, "军占云气", "军事气象征占", "云气色形方位/入宿官→敌我胜负与行动"
    return 10, "风角与五音", "仪器观测+schematic征占", "风向风力/五音/干支六情→远近应期与军政事项"


def sections(source: Path) -> list[dict[str, object]]:
    found: list[dict[str, object]] = []
    for path in sorted(source.glob("ch00[3-6].txt")):
        lines = decode(path).splitlines()
        starts: list[tuple[int, int, str]] = []
        for index, line in enumerate(lines):
            clean = line.strip()
            match = HEADING.fullmatch(clean)
            if not match or clean.startswith("乙巳占 卷"):
                continue
            number = cn_number(match.group(2))
            if 1 <= number <= 100:
                starts.append((index, number, clean))
        for position, (start, number, heading) in enumerate(starts):
            end = starts[position + 1][0] if position + 1 < len(starts) else len(lines)
            body = "\n".join(lines[start + 1 : end]).strip()
            volume, topic, layer, function = route(number)
            counts = {name: sum(body.count(word) for word in words) for name, words in KEYWORDS.items()}
            found.append(
                {
                    "section": number,
                    "title": heading,
                    "volume": volume,
                    "source_file": path.name,
                    "line_start": start + 1,
                    "topic": topic,
                    "evidence_layer": layer,
                    "function": function,
                    "chars": len(body),
                    **counts,
                }
            )
    found.append(
        {
            "section": 20,
            "title": "辨惑第二十（目录明记阙）",
            "volume": 3,
            "source_file": "-",
            "line_start": "-",
            "topic": "占法与制度",
            "evidence_layer": "缺佚",
            "function": "缺文，不由相邻章节推补",
            "chars": 0,
            **{name: 0 for name in KEYWORDS},
        }
    )
    return sorted(found, key=lambda row: int(row["section"]))


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the 100-section functional index for 乙巳占.")
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    assert cn_number("一百") == 100, "hundred-title canary failed"
    rows = sections(args.source)
    numbers = [int(row["section"]) for row in rows]
    assert numbers == list(range(1, 101)), f"section closure failed: {numbers}"
    assert len({int(row["section"]) for row in rows if row["source_file"] != "-"}) == 99
    assert rows[19]["evidence_layer"] == "缺佚" and rows[19]["chars"] == 0
    assert rows[18]["title"] == "修德第十九" and rows[20]["title"] == "史司第二十一"
    assert rows[67]["title"] == "候风法第六十八" and rows[99]["title"].endswith("第一百")
    assert [int(row["section"]) for row in rows[:-1]] != list(range(1, 101)), "negative canary did not flip"

    fields = (
        "section", "title", "volume", "source_file", "line_start", "topic",
        "evidence_layer", "function", "chars", *KEYWORDS.keys(),
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    print("PASS sections=100 extant=99 missing=[20] volumes=10 source_units=6")


if __name__ == "__main__":
    main()
