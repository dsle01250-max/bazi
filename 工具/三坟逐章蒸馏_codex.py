from __future__ import annotations

import argparse
import csv
from pathlib import Path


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


def first_anchor(text: str) -> str:
    lines = [line.lstrip("# ").strip() for line in text.splitlines() if line.strip()]
    for line in lines[1:]:
        if len(line) >= 12 and line not in ("简介", "版权信息页", "序", "山坟", "气坟", "形坟"):
            return line
    return ""


def route(index: int) -> tuple[str, str, str]:
    routes = {
        1: ("modern_metadata", "platform description->modern identity claim", "modern_platform"),
        2: ("copyright", "digital distributor metadata", "modern_platform"),
        3: ("song_preface", "discovery narrative+three-part taxonomy->authenticity defense", "song_attributed_preface"),
        4: ("shan_fen", "8x8 social/cosmic classes->genealogy+Jia-calendar polity narrative", "transmitted_pseudoclassic"),
        5: ("qi_fen", "8x8 process classes->governmental norm catalogue", "transmitted_pseudoclassic"),
        6: ("xing_fen", "8x8 natural-form classes->bureaucratic offices+second discovery narrative", "transmitted_pseudoclassic"),
    }
    return routes[index]


def table_rows(text: str) -> int:
    lines = [line.strip() for line in text.splitlines()]
    start = lines.index("爻卦大象") + 1
    count = 0
    for line in lines[start:]:
        if not line:
            continue
        if "政典" in line or "太古河图代姓纪" in line:
            break
        count += 1
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description="Index the six extracted units of Gu San Fen.")
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--mirror", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    files = sorted(args.source_dir.glob("ch[0-9][0-9][0-9].txt"))
    mirror = decode(args.mirror)
    mirror_compact = "".join(mirror.split())
    assert len(files) == 6, f"expected six units, got {len(files)}"

    rows: list[dict[str, object]] = []
    texts: dict[int, str] = {}
    for index, path in enumerate(files, 1):
        text = decode(path)
        texts[index] = text
        category, function, layer = route(index)
        anchor = first_anchor(text)
        rows.append(
            {
                "unit": index,
                "file": path.name,
                "title": next((line.lstrip("# ").strip() for line in text.splitlines() if line.strip()), ""),
                "chars": len(text),
                "category": category,
                "functional_route": function,
                "evidence_layer": layer,
                "table_rows": table_rows(text) if index >= 4 else 0,
                "calendar_terms": count_any(text, ("甲历", "历起", "日月岁时", "阴阳历数", "天时")),
                "cosmic_terms": count_any(text, ("天", "地", "日", "月", "星", "阴", "阳")),
                "government_terms": count_any(text, ("君", "臣", "民", "政", "官", "刑", "礼")),
                "authenticity_terms": count_any(text, ("伪书", "上古", "古文", "石匣", "篆字", "亡")),
                "mirror_anchor_hit": int(bool(anchor) and "".join(anchor.split()) in mirror_compact),
            }
        )

    assert [row["table_rows"] for row in rows[3:]] == [8, 8, 8]
    assert "命臣潜龙氏作甲历" in texts[4] and "历起甲寅" in texts[4]
    assert "司日月星辰，阴阳历数" in texts[6]
    assert "后序（唐末隐士）" in texts[6] and "天复中" in texts[6] and "石匣" in texts[6]
    mirror_hits = [int(row["mirror_anchor_hit"]) for row in rows]
    assert mirror_hits == [0, 0, 1, 1, 1, 1], mirror_hits
    assert route(1)[2] != route(4)[2], "negative layer canary did not flip"
    try:
        route(7)
    except KeyError:
        pass
    else:
        raise AssertionError("negative unit canary did not flip")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    print("PASS units=6 transmitted_mirror_hits=4/4 modern_frontmatter_hits=0/2 tables=8/8/8 discovery_layers=2")


if __name__ == "__main__":
    main()
