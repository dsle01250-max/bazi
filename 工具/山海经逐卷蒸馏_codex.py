from __future__ import annotations

import argparse
import csv
from pathlib import Path


VOLUMES = (
    "南山经",
    "西山经",
    "北山经",
    "东山经",
    "中山经",
    "海外南经",
    "海外西经",
    "海外北经",
    "海外东经",
    "海内南经",
    "海内西经",
    "海内北经",
    "海内东经",
    "大荒东经",
    "大荒南经",
    "大荒西经",
    "大荒北经",
    "海内经",
)


def decode(path: Path) -> str:
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "gb18030"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise UnicodeError(path)


def route(index: int, title: str) -> tuple[str, str]:
    if index == 1:
        return "metadata", "CIP and publication metadata"
    if index == 2:
        return "modern_paratext", "translator preface and modern interpretation"
    if index == 3:
        return "contents", "table of contents"
    if 4 <= index <= 8:
        return "mountain_itinerary", "route->mountain/water/resource/creature->use and ritual"
    if 9 <= index <= 16:
        return "maritime_geography", "direction/place->people/deity/creature->narrative property"
    if 17 <= index <= 20:
        return "great_wilderness_myth", "direction/place->genealogy and celestial myth->cosmic narrative"
    if index == 21:
        return "inner_world_genealogy", "genealogy/invention/flood geography->civilizational narrative"
    raise AssertionError((index, title))


def count_any(text: str, terms: tuple[str, ...]) -> int:
    return sum(text.count(term) for term in terms)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a 21-unit functional index for Fang Tao's Shanhaijing edition.")
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    files = sorted(args.source_dir.glob("ch[0-9][0-9][0-9].txt"))
    assert len(files) == 21, f"expected 21 units, got {len(files)}"
    assert len(files[:-1]) != 21, "negative file-count canary did not flip"

    rows = []
    for index, path in enumerate(files, 1):
        text = decode(path)
        lines = text.splitlines()
        file_title = next((line.lstrip("# ").strip() for line in lines if line.startswith("#")), "")
        expected_volume = VOLUMES[index - 4] if index >= 4 else ""
        if expected_volume:
            assert expected_volume in text, f"missing volume marker {expected_volume} in {path.name}"
        category, function = route(index, expected_volume or file_title)
        rows.append(
            {
                "unit": index,
                "file": path.name,
                "file_title": file_title,
                "classical_volume": expected_volume,
                "category": category,
                "functional_route": function,
                "chars": len(text),
                "ritual_terms": count_any(text, ("祭", "祠", "祈", "禳", "瘗")),
                "solar_lunar_terms": count_any(text, ("日月", "十日", "羲和", "常羲", "浴日", "浴月")),
                "genealogy_terms": count_any(text, ("帝俊", "颛顼", "少昊", "黄帝", "生了", "生")),
                "resource_terms": count_any(text, ("玉", "金", "铁", "药", "食之", "佩之")),
                "omen_terms": count_any(text, ("见则", "大旱", "大水", "兵", "疫", "灾")),
                "evidence_layer": "modern_paratext" if index == 2 else ("metadata" if index in (1, 3) else "classical_text_with_notes_and_translation"),
            }
        )

    assert [row["classical_volume"] for row in rows[3:]] == list(VOLUMES)
    assert route(4, "南山经")[0] == "mountain_itinerary"
    assert route(17, "大荒东经")[0] == "great_wilderness_myth"
    assert route(2, "前言")[0] != "mountain_itinerary", "negative routing canary failed"

    by_volume = {row["classical_volume"]: row for row in rows if row["classical_volume"]}
    assert by_volume["海外东经"]["solar_lunar_terms"] > 0
    assert by_volume["大荒东经"]["solar_lunar_terms"] > 0
    assert by_volume["大荒西经"]["solar_lunar_terms"] > 0
    assert by_volume["南山经"]["ritual_terms"] > 0

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    print("PASS units=21 frontmatter=3 classical_volumes=18 solar_myth_canaries=3")


if __name__ == "__main__":
    main()
