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


def title_of(text: str) -> str:
    for line in text.splitlines():
        clean = line.lstrip("# ").strip()
        if clean:
            return clean
    return ""


def route(index: int, title: str) -> tuple[str, str]:
    if index <= 2:
        return "modern_paratext", "modern metadata and editorial policy"
    if index == 3:
        return "volume_program", "define compass body, 24-layer program, and simplification policy"
    if 4 <= index <= 13:
        return "core_orientation_layers", "magnetic orientation->bagua/branches/24 mountains->fractional direction and dragon rules"
    if index == 14:
        return "qi_layer_program", "24 solar terms/72 pentads->three bureaux and directional layout"
    if 15 <= index <= 18:
        return "derived_assignment", "dragon/hexagram/lodge/qimen/luma keys->sand and water roles"
    if 19 <= index <= 28:
        return "fractional_and_calendrical_layers", "60/120 divisions, hexagrams, five movements/six qi, seam needle, expanding dragon"
    if index == 29:
        return "explicit_gap", "missing original content; no reconstruction"
    if 30 <= index <= 33:
        return "celestial_overlay", "lodge degrees/zodiacal stations/fields->directional auspice overlay"
    if index == 34:
        return "volume_program", "introduce double-mountain and three-harmony materials"
    if 35 <= index <= 37:
        return "lineage_verse", "mnemonic verse and attributed method statement"
    if index == 38:
        return "theoretical_synthesis", "shape/qi/number and earlier method comparison"
    if 39 <= index <= 48:
        return "supplementary_lookup", "mountain/water/palace/star key->fixed geomantic judgment"
    if index == 49:
        return "contents", "navigation list"
    raise AssertionError((index, title))


def count_any(text: str, terms: tuple[str, ...]) -> int:
    return sum(text.count(term) for term in terms)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a functional chapter index for Luojing Toujie.")
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    files = sorted(args.source_dir.glob("ch[0-9][0-9][0-9].txt"))
    assert len(files) == 49, f"expected 49 chapters, got {len(files)}"
    assert len(files[:-1]) != 49, "negative chapter-count canary did not flip"

    rows = []
    for index, path in enumerate(files, 1):
        text = decode(path)
        title = title_of(text)
        category, function = route(index, title)
        layer_match = re.search(r"第([一二三四五六七八九十百]+)层", title)
        rows.append(
            {
                "chapter": index,
                "file": path.name,
                "title": title,
                "category": category,
                "functional_route": function,
                "declared_layer": layer_match.group(1) if layer_match else "",
                "chars": len(text),
                "direction_terms": count_any(text, ("正针", "缝针", "中针", "天池", "磁", "坐向")),
                "calendar_terms": count_any(text, ("冬至", "夏至", "二十四气", "七十二候", "五运", "六气")),
                "stellar_terms": count_any(text, ("二十八宿", "七曜", "星度", "十二次", "分野")),
                "division_terms": count_any(text, ("分金", "穿山", "透地", "六十龙", "二十四山")),
                "judgment_terms": count_any(text, ("吉", "凶", "祸", "福", "贵", "绝")),
                "evidence_state": "explicit_missing" if index == 29 else ("modern" if index in (1, 2, 49) else "transmitted_text"),
            }
        )

    by_index = {row["chapter"]: row for row in rows}
    assert by_index[4]["title"] == "天池"
    assert by_index[9]["title"].startswith("第五层正针二十四向")
    assert by_index[23]["title"].startswith("第十四层五运六气")
    assert by_index[29]["category"] == "explicit_gap"
    assert "原古书内容缺" in decode(files[28])
    assert by_index[30]["title"].startswith("第二十一层")
    assert by_index[33]["title"].startswith("第二十四层")
    assert by_index[49]["category"] == "contents"
    assert route(29, "missing")[0] != route(30, "第二十一层")[0], "negative gap canary failed"

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    print("PASS chapters=49 explicit_gap=ch029 preserved_layers=1-19,21-24")


if __name__ == "__main__":
    main()
