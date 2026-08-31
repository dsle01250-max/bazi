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


def original_blocks(text: str) -> list[str]:
    pattern = r"【原文】[：:]?\s*(.*?)(?=【现代解读】|【注解】|【现代启示】|\Z)"
    return [match.strip() for match in re.findall(pattern, text, flags=re.S)]


def count_any(text: str, terms: tuple[str, ...]) -> int:
    return sum(text.count(term) for term in terms)


def route(index: int) -> tuple[str, str, str]:
    routes = {
        1: ("modern_intro", "platform identity and modern summary", "modern_platform"),
        2: ("copyright", "digital distributor metadata", "modern_platform"),
        3: ("editorial_front", "2025 editor principles and modern essays", "modern_editor_2025"),
        4: ("volume_1", "cosmology+five-element planet/residual relations->condition theory", "labeled_original_with_editorial_intrusion"),
        5: ("volume_2", "year-stem transformations+planet states+auxiliary significators", "labeled_original_with_editorial_intrusion"),
        6: ("volume_3", "shensha critique+calendar history+sun-based life-house setup", "labeled_original_with_editorial_intrusion"),
        7: ("volume_4", "houses/lords/aspect verbs/limits+ten year-stem roles", "labeled_original_with_editorial_intrusion"),
        8: ("volume_5", "lodge-degree conflict+shape/qi+precession correction", "labeled_original_with_editorial_intrusion"),
        9: ("volume_6", "multi-use planets+source criticism+aspect/orb rules", "labeled_original_with_editorial_intrusion"),
        10: ("volume_7", "configurations+case reasoning+special-topic outputs+limit tables", "labeled_original_with_editorial_intrusion"),
    }
    return routes[index]


def main() -> None:
    parser = argparse.ArgumentParser(description="Separate Qianyuan Mizhi's labeled originals from 2025 additions.")
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    files = sorted(args.source_dir.glob("ch[0-9][0-9][0-9].txt"))
    assert len(files) == 10, f"expected 10 units, got {len(files)}"
    expected_blocks = [0, 0, 0, 2, 4, 2, 2, 3, 3, 6]
    rows: list[dict[str, object]] = []
    originals: dict[int, str] = {}
    for index, path in enumerate(files, 1):
        text = decode(path)
        blocks = original_blocks(text)
        original = "\n".join(blocks)
        originals[index] = original
        category, function, layer = route(index)
        rows.append(
            {
                "unit": index,
                "file": path.name,
                "title": next((line.lstrip("# ").strip() for line in text.splitlines() if line.strip()), ""),
                "chars": len(text),
                "category": category,
                "functional_route": function,
                "evidence_layer": layer,
                "original_blocks": len(blocks),
                "labeled_original_chars": len(original),
                "non_original_chars": len(text) - len(original),
                "astronomy_terms": count_any(original, ("太阳", "太阴", "五星", "七政", "四余", "黄道", "纬度", "岁差")),
                "huayao_terms": count_any(original, ("化禄", "天官", "七煞", "正财", "偏财", "伤官", "食神", "正印", "偏印", "劫财", "元禄")),
                "timelord_terms": count_any(original, ("行限", "大限", "小限", "童限", "限度", "流年")),
                "critique_terms": count_any(original, ("谬", "妄", "不可从", "宜辟", "屏弃", "削之", "穿凿")),
            }
        )

    assert [int(row["original_blocks"]) for row in rows] == expected_blocks
    assert sum(expected_blocks) == 22
    assert "甲对应转化为火" in originals[5] and "癸对应转化为罗睺" in originals[5]
    ten_roles = ("天官", "七煞", "正财", "偏财", "伤官", "食神", "正印", "偏印", "劫财", "元禄")
    assert all(role in originals[7] for role in ten_roles)
    assert "神煞甚伙" in originals[6] and "十不一验" in originals[6]
    assert "流年小限之谬" in originals[8] and "觜宿距星" in originals[8]
    assert "竹箩三限" in originals[9] and "均宜廓清" in originals[9]
    assert "相照之光" in originals[9] and "纬度同" in originals[9]
    assert "2025年3月" in decode(files[2])
    assert route(3)[2] != route(4)[2], "negative layer canary did not flip"

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    print("PASS units=10 volumes=7 labeled_original_blocks=22 modern_editor_layer=isolated")


if __name__ == "__main__":
    main()
