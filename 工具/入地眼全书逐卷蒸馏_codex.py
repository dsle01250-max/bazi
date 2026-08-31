from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


VOLUMES = {
    3: ("第一卷 天星", "cosmology_and_24_mountain_dragon_types", "mixed_classical_with_modern_punctuation"),
    4: ("第二卷 龙法", "terrain_lineage_and_dragon_morphology", "classical_text_layer"),
    5: ("第三卷 穴法", "site_point_identification", "classical_text_layer"),
    6: ("第四卷 砂法", "surrounding_landform_shape_direction_qi", "classical_text_layer"),
    7: ("第五卷 拔砂法", "mansion_degree_element_to_sand_relation", "classical_text_layer"),
    8: ("第六卷 水法", "water_shape_direction_and_na_jia", "classical_text_layer"),
    9: ("第七卷 二十四局水法", "24_direction_water_arrival_departure_rules", "classical_text_layer"),
    10: ("第八卷 向法", "orientation_fan_trigram_nine_star_and_critique", "classical_text_layer"),
    11: ("第九卷 阴宅", "burial_site_summary_and_nine_star_rules", "classical_text_layer"),
    12: ("第十卷 阳宅", "eight_house_door_road_stove_engine", "classical_text_layer"),
}


def decode(path: Path) -> str:
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "gb18030"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise UnicodeError(path)


def count_any(text: str, terms: tuple[str, ...]) -> int:
    return sum(text.count(term) for term in terms)


def route(index: int) -> tuple[str, str, str]:
    if index == 1:
        return "平台简介", "modern_marketing_identity_claims", "modern_platform"
    if index == 2:
        return "现代文前", "modern_overview_and_attribution", "modern_editorial"
    if index == 13:
        return "目录", "navigation_for_ten_volumes", "modern_platform"
    return VOLUMES[index]


def main() -> None:
    parser = argparse.ArgumentParser(description="Distill all 13 repository units of Ru Di Yan Quan Shu.")
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    files = sorted(args.source_dir.glob("ch[0-9][0-9][0-9].txt"))
    assert len(files) == 13, len(files)
    rows: list[dict[str, object]] = []
    texts: dict[int, str] = {}
    for index, path in enumerate(files, 1):
        text = decode(path)
        texts[index] = text
        title, function, layer = route(index)
        first_heading = next((line.strip() for line in text.splitlines() if line.strip()), "")
        rows.append(
            {
                "unit": index,
                "file": path.name,
                "expected_title": title,
                "first_heading": first_heading,
                "chars": len(text),
                "functional_route": function,
                "evidence_layer": layer,
                "terrain_terms": count_any(text, ("龙", "穴", "砂", "水", "向")),
                "observational_terms": count_any(text, ("高耸", "低平", "弯抱", "屈曲", "方位", "罗盘", "明堂")),
                "mansion_degree_terms": count_any(text, ("二十八宿", "宿度", "坐度", "度")),
                "fan_trigram_terms": count_any(text, ("翻卦", "辅武", "贪巨", "禄文", "廉贞", "净阴净阳")),
                "eight_house_terms": count_any(text, ("八宅", "东四宅", "西四宅", "门", "路", "灶")),
                "critique_terms": count_any(text, ("伪书", "谬", "不可", "无用", "哄人", "害人")),
                "huayao_exact_terms": count_any(text, ("化曜", "十干化曜", "甲火乙孛")),
                "huayao_role_vocabulary": count_any(text, ("天禄", "天暗", "天贵", "天刑")),
            }
        )

    for index, (title, _, _) in VOLUMES.items():
        assert title in texts[index]
    assert "第二卷 龙法" in texts[13] and "第十卷 阳宅" in texts[13]
    assert "二十八宿所属" in texts[7] and "座度消砂" in texts[7]
    assert "翻卦掌诀" in texts[10] and "辅武贪巨四卦上则吉" in texts[10]
    assert "地盘立向，人盘消砂，天盘纳水" in texts[10]
    assert "《八宅周书》" in texts[12] and "东四宅" in texts[12] and "西四宅" in texts[12]
    classical = "\n".join(texts[index] for index in range(3, 13))
    assert "十干化曜" not in classical and "甲火乙孛" not in classical and "化曜" not in classical
    assert sum(int(row["huayao_exact_terms"]) for row in rows) == 0
    assert classical.count("天禄") == 1 and "文武全才食天禄" in classical

    # Negative canary: the modern introduction must not be routed as classical evidence.
    assert route(2)[2] != route(3)[2]

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    print("PASS units=13 volumes=10 modern_layers=3 exact_huayao_terms=0")


if __name__ == "__main__":
    main()
