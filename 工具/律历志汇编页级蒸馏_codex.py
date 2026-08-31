from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


PAGE_RE = re.compile(r"^=== p(\d{3}) ===\s*$", re.MULTILINE)


SECTIONS = (
    (1, 4, "汇编目录与前置页"),
    (5, 146, "旧唐书历志"),
    (147, 414, "新唐书历志"),
    (415, 434, "旧五代史历志"),
    (435, 470, "新五代史司天考"),
    (471, 471, "扫描文件元数据"),
)


CATEGORIES = (
    ("历法沿革与议论", ("歷法", "曆法", "改曆", "造曆", "正朔", "上元", "受命")),
    ("历元常数与算术", ("日法", "通法", "統法", "策", "率", "分母", "積年", "元法")),
    ("日躔气朔置闰", ("冬至", "夏至", "氣", "朔", "望", "閏", "日躔", "晷")),
    ("月行交食", ("月離", "月行", "交食", "日食", "月食", "蝕", "交道", "九道")),
    ("五星推步", ("五星", "七政", "歲星", "熒惑", "鎮星", "太白", "辰星", "留", "伏", "退")),
    ("宿度坐标与观测", ("二十八宿", "宿度", "去極", "赤道", "黃道", "黄道", "渾儀", "測景")),
    ("漏刻昼夜", ("漏刻", "晝漏", "夜漏", "刻分", "更籌")),
    ("历政采用与废替", ("詔", "奏", "頒", "施行", "不可用", "復用", "司天", "太史")),
    ("校勘与版本说明", ("校勘記", "原作", "當作", "各本", "按", "考異")),
)


KEY_TERMS = (
    "大衍", "麟德", "宣明", "崇玄", "調元", "欽天", "符天", "九執", "天竺",
    "五星", "七政", "日食", "月食", "交食", "宿度", "去極", "赤道", "黃道",
    "朔", "閏", "冬至", "上元", "日法", "月離", "太白", "辰星",
)


def decode(path: Path) -> str:
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "gb18030"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise UnicodeError(path)


def pages(text: str) -> dict[int, str]:
    matches = list(PAGE_RE.finditer(text))
    result: dict[int, str] = {}
    for index, match in enumerate(matches):
        number = int(match.group(1))
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        result[number] = text[match.end():end].strip()
    return result


def section_for(page: int) -> str:
    for start, end, name in SECTIONS:
        if start <= page <= end:
            return name
    raise AssertionError(page)


def classify(text: str) -> tuple[str, int]:
    scored = []
    for category, terms in CATEGORIES:
        score = sum(text.count(term) for term in terms)
        scored.append((score, category))
    score, category = max(scored)
    return (category, score) if score else ("OCR难判/表格页", 0)


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a page-level locator for the Tang-to-Five-Dynasties calendar treatise OCR.")
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    text = decode(args.source)
    page_map = pages(text)
    assert sorted(page_map) == list(range(1, 472)), (len(page_map), min(page_map), max(page_map))

    # Fixed title-page anchors. These establish broad source routing, not exact juan boundaries.
    assert "新唐書志一" in page_map[147]
    assert "新唐書" in page_map[381] and "志六下" in page_map[381]
    assert "舊五代史" in page_map[415]
    assert "新五代史司天考一" in page_map[435]
    assert "Images have been losslessly embedded" in page_map[471]
    assert all(term in text for term in ("大衍", "麟德", "宣明", "調元", "符天"))

    rows: list[dict[str, object]] = []
    for number in range(1, 472):
        body = page_map[number]
        section = section_for(number)
        category, category_score = classify(body)
        is_source = 5 <= number <= 470
        evidence_status = "uncorrected_ocr_locator" if is_source else "front_or_scan_metadata"
        rows.append(
            {
                "page": f"p{number:03d}",
                "source_section": section,
                "chars": len(body),
                "primary_function": category if is_source else "非史志正文",
                "function_score": category_score if is_source else 0,
                "evidence_status": evidence_status,
                "term_hits": ";".join(f"{term}:{body.count(term)}" for term in KEY_TERMS if term in body),
                "preview": re.sub(r"\s+", " ", body)[:140],
            }
        )

    assert sum(row["evidence_status"] == "uncorrected_ocr_locator" for row in rows) == 466
    assert rows[470]["source_section"] == "扫描文件元数据"
    assert rows[470]["primary_function"] == "非史志正文"
    assert all(rows[n - 1]["source_section"] == "旧五代史历志" for n in range(415, 435))

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    counts = {name: sum(row["source_section"] == name for row in rows) for _, _, name in SECTIONS}
    print(f"PASS pages={len(rows)} source_pages=466 sections={counts} metadata_canary=PASS")


if __name__ == "__main__":
    main()
