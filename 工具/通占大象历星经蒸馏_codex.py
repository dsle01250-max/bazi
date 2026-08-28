from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


def decode(path: Path) -> str:
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "gb18030"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise UnicodeError(path)


def title_and_anchor(text: str) -> tuple[str, str]:
    lines = [line.lstrip("# ").strip() for line in text.splitlines() if line.strip()]
    title = lines[0] if lines else ""
    anchor = next((line for line in lines[1:] if line != title and len(line) >= 12), "")
    return title, anchor


def route(index: int, title: str) -> tuple[str, str]:
    if index in (1, 2):
        return "metadata", "platform metadata"
    if index == 3:
        return "modern_introduction", "modern history-of-astronomy and astrology claims"
    if index == 4:
        return "partial_text_after_lacuna", "explicit lost sheet, then surviving circumpolar star entries"
    if 5 <= index <= 21:
        return "upper_star_office", "star office position/count/role->brightness or intrusion->political omen"
    if index == 22:
        return "lower_compilation", "many star offices and lodges concatenated under the first heading"
    if index in (23, 24):
        return "lower_star_office", "star office position/role->planetary intrusion->military omen"
    raise AssertionError((index, title))


def count_any(text: str, terms: tuple[str, ...]) -> int:
    return sum(text.count(term) for term in terms)


def main() -> None:
    parser = argparse.ArgumentParser(description="Index the 24 extracted units of Tongzhan Daxiang Lixing Jing.")
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--mirror", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    files = sorted(args.source_dir.glob("ch[0-9][0-9][0-9].txt"))
    mirror = decode(args.mirror)
    assert len(files) == 24, f"expected 24 units, got {len(files)}"
    assert len(files[:-1]) != 24, "negative unit-count canary did not flip"

    rows = []
    for index, path in enumerate(files, 1):
        text = decode(path)
        title, anchor = title_and_anchor(text)
        category, function = route(index, title)
        star_entry_lines = sum(
            1
            for line in text.splitlines()
            if re.search(r"(?:星|宿)[，,]", line) and len(line.strip()) >= 12
        )
        rows.append(
            {
                "unit": index,
                "file": path.name,
                "title": title,
                "category": category,
                "functional_route": function,
                "chars": len(text),
                "star_entry_lines": star_entry_lines,
                "position_terms": count_any(text, ("在", "入", "去北辰", "度")),
                "dynamic_terms": count_any(text, ("守", "犯", "入斗", "彗", "孛", "晕", "蚀", "芒角", "动")),
                "political_terms": count_any(text, ("天子", "大臣", "兵", "国", "天下", "将军")),
                "natural_terms": count_any(text, ("水灾", "大旱", "风雨", "饥", "疫", "谷")),
                "mirror_anchor_hit": int(bool(anchor) and anchor in mirror),
                "evidence_layer": "modern" if index <= 3 else "transmitted_text",
            }
        )

    by_index = {row["unit"]: row for row in rows}
    assert by_index[4]["title"] == "卷上 原缺文一张"
    assert "四辅四星" in decode(files[3]), "lacuna boundary canary failed"
    upper = decode(files[6])
    assert "第一名天枢，为土星" in upper
    assert "第三名玑，主木及祸，亦名金星" in upper
    lower = decode(files[21])
    assert "建六星" in lower and "主司七耀行得失" in lower
    assert "南斗六星" in lower and "牵牛六星" in lower
    assert sum(row["mirror_anchor_hit"] for row in rows) == 24, "split/mirror identity canary failed"
    assert route(3, "本书简介")[0] != route(7, "内厨")[0], "negative layer canary failed"

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    print("PASS units=24 mirror_hits=24 lacuna_preserved=1 internal_planetary_conflict=1")


if __name__ == "__main__":
    main()
