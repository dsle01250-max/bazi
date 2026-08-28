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


def find_after(lines: list[str], needles: tuple[str, ...], start: int) -> int:
    for index in range(start, len(lines)):
        if all(needle in lines[index] for needle in needles):
            return index
    raise AssertionError(f"anchor not found after line {start + 1}: {needles}")


def count_any(text: str, terms: tuple[str, ...]) -> int:
    return sum(text.count(term) for term in terms)


def main() -> None:
    parser = argparse.ArgumentParser(description="Rebuild and index the dissertation's OCR chapter structure.")
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    text = decode(args.source)
    lines = text.splitlines()

    abstract = find_after(lines, ("摘", "要"), 80)
    chapter_1 = find_after(lines, ("第一章 导论",), abstract + 1)
    chapter_2 = find_after(lines, ("第二章 十二生肖纪年研究",), chapter_1 + 1)
    chapter_3 = find_after(lines, ("第三章 十二生肖纪月研究",), chapter_2 + 1)
    chapter_4 = find_after(lines, ("二十八宿纪日研究", "问题与资料"), chapter_3 + 1)
    chapter_5 = find_after(lines, ("第五章",), chapter_4 + 1)
    chapter_6 = find_after(lines, ("第六章",), chapter_5 + 1)
    chapter_7 = find_after(lines, ("第七章", "其他纪日法"), chapter_6 + 1)
    chapter_8 = find_after(lines, ("第八章 结语",), chapter_7 + 1)
    references = find_after(lines, ("参考文献",), chapter_8 + 1)
    acknowledgements = find_after(lines, ("致谢",), references + 1)

    starts = [
        ("front_matter", 0, "metadata", "title/contents/edition metadata"),
        ("abstracts", abstract, "author_summary", "research questions->chapter claims"),
        ("chapter_1", chapter_1, "method", "materials and prior studies->research design"),
        ("chapter_2", chapter_2, "zodiac_year", "animal/year names->linguistic and calendrical reconstruction"),
        ("chapter_3", chapter_3, "zodiac_month", "month names/images->month-cycle reconstruction"),
        ("chapter_4", chapter_4, "lodge_day", "day books/lodge cycles->selection-day algorithms and transmission hypotheses"),
        ("chapter_5", chapter_5, "time_of_day", "day-evening tables/time labels->daily scheduling systems"),
        ("chapter_6", chapter_6, "stellar_calendar", "Pleiades/Antares observations->season/intercalation model"),
        ("chapter_7", chapter_7, "other_day_counts", "Jianchu and graphical counts->selection-day indexing"),
        ("chapter_8", chapter_8, "synthesis", "chapter models->two-calendar historical synthesis"),
        ("references", references, "bibliography", "source inventory"),
        ("acknowledgements", acknowledgements, "paratext", "author acknowledgements"),
    ]
    boundaries = [start for _, start, _, _ in starts] + [len(lines)]
    assert boundaries == sorted(boundaries) and len(set(boundaries)) == len(boundaries)

    rows: list[dict[str, object]] = []
    segments: dict[str, str] = {}
    for index, (name, start, category, route) in enumerate(starts):
        end = boundaries[index + 1]
        segment = "\n".join(lines[start:end])
        segments[name] = segment
        rows.append(
            {
                "segment": name,
                "start_line": start + 1,
                "end_line": end,
                "chars": len(segment),
                "category": category,
                "functional_route": route,
                "manuscript_terms": count_any(segment, ("简", "帛", "日书", "甲骨", "敦煌", "回鹘")),
                "algorithm_terms": count_any(segment, ("纪日", "纪月", "纪年", "置闰", "积日", "建除", "七元甲子")),
                "cross_culture_terms": count_any(segment, ("印度", "希腊", "藏语", "藏缅", "内布拉", "西方")),
                "hypothesis_terms": count_any(segment, ("推测", "猜测", "可能", "或许", "似乎", "假设")),
                "evidence_layer": "modern_author_analysis",
            }
        )

    assert len(rows) == 12 and len([name for name in segments if name.startswith("chapter_")]) == 8
    assert "七元甲子" in segments["chapter_4"] and "符天历" in segments["chapter_4"]
    assert "日夕表" in segments["chapter_5"] and "十六时制" in segments["chapter_5"]
    assert "火历" in segments["chapter_6"] and "内布拉" in segments["chapter_6"]
    assert "建除" in segments["chapter_7"] and "戎历日" in segments["chapter_7"]
    assert "大胆的" in segments["chapter_8"] and "猜测" in segments["chapter_8"]
    assert find_after(["第一章 导论"], ("第一章 导论",), 0) == 0
    try:
        find_after(["目录中的第一章"], ("第一章 导论",), 0)
    except AssertionError:
        pass
    else:
        raise AssertionError("negative heading canary did not flip")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    print(
        "PASS segments=12 chapters=8 "
        f"lines={len(lines)} self_limited_hypothesis=1 output={args.output}"
    )


if __name__ == "__main__":
    main()
