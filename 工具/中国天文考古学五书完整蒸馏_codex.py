#!/usr/bin/env python3
"""Reconstruct and index the five Feng Shi books in one merged TXT.

The source is a modern ebook extraction.  This tool indexes structure and
evidence vocabulary; it does not adjudicate the author's historical claims.
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "书籍" / "中国天文考古学_冯时5卷.txt"
OUT_STRUCTURE = ROOT / "书籍" / "中国天文考古学_五书结构章节索引_20260830_codex.tsv"
OUT_EVIDENCE = ROOT / "书籍" / "中国天文考古学_证据材料类型审计_20260830_codex.tsv"
OUT_THEMES = ROOT / "书籍" / "中国天文考古学_功能主题簇表_20260830_codex.tsv"
OUT_INTERFACES = ROOT / "书籍" / "中国天文考古学_命理占星接口审计_20260830_codex.tsv"


@dataclass(frozen=True)
class Book:
    book_id: str
    title: str
    start: int
    toc_start: int
    toc_end: int
    body_start: int
    end: int


# One-based line boundaries, frozen after inspecting the five independent TOCs.
BOOKS = [
    Book("B1", "中国古代的天文与人文（修订版）", 1, 207, 383, 395, 4840),
    Book("B2", "百年来甲骨文天文历法研究", 4841, 4841, 4997, 5010, 13945),
    Book("B3", "文明以止——上古的天文、思想与制度", 13946, 13946, 14446, 14458, 22957),
    Book("B4", "中国古文字学概论", 22958, 22958, 23634, 23741, 39554),
    Book("B5", "中国天文考古学", 39555, 39555, 39706, 39724, 49610),
]

HEADING_RE = re.compile(
    r"^(第[一二三四五六七八九十百〇零0-9]+章\s+.+|"
    r"第[一二三四五六七八九十百〇零0-9]+节\s+.+|"
    r"[一二三四五六七八九十百〇零0-9]+、\s*.+)$"
)

EVIDENCE = {
    "考古遗迹器物": ["遗址", "墓", "出土", "器", "陶寺", "红山", "良渚", "西水坡", "壁画", "圭表", "日晷"],
    "甲骨卜辞": ["甲骨", "卜辞", "契文", "贞", "卜骨", "卜甲"],
    "金文铭刻": ["金文", "铭文", "青铜", "钟", "鼎", "簋", "尊", "盘", "玉牒", "石刻"],
    "简帛文字": ["简", "帛书", "竹书", "楚帛", "筮法", "盟书"],
    "传世文献": ["《", "》", "经传", "史记", "汉书", "周礼", "尚书", "诗经", "左传"],
    "现代天文测算": ["岁差", "黄经", "赤经", "赤纬", "公元前", "计算", "推算", "测定", "模拟"],
    "图表拓片": ["图", "表", "拓本", "拓片", "版", "照片"],
    "作者推论标记": ["认为", "推测", "或许", "可能", "可知", "说明", "证明", "当为", "似为"],
}

THEMES = {
    "时空方位与中心": ["时空", "方位", "中央", "四方", "地中", "明堂", "执中", "空间"],
    "观象授时与历法": ["观象", "授时", "历法", "岁首", "月首", "闰", "节气", "至日", "纪时", "旬法"],
    "恒星星官与二十八宿": ["恒星", "星官", "二十八宿", "四象", "北斗", "极星", "天极", "星图"],
    "日月行星与奇异天象": ["日食", "月食", "交食", "彗星", "新星", "行星", "太阳黑子", "日珥", "日冕"],
    "天文仪器与计量": ["圭表", "立表", "测影", "日晷", "漏刻", "漏壶", "候气", "仪器"],
    "天文占验与分野": ["占验", "占星", "分野", "灾异", "吉凶", "星占", "卜"],
    "宗教祭祀与王权": ["宗教", "祭", "礼天", "祭祖", "上帝", "封禅", "巫", "王权", "以祖配天"],
    "阴阳五行与数术": ["阴阳", "五行", "八卦", "太一", "洛书", "太极", "筮法", "刑德"],
    "文字考释与年代学": ["文字", "考释", "训诂", "音韵", "断代", "年代", "甲骨文", "金文", "简帛"],
    "政治制度与文明秩序": ["制度", "文明", "文化", "邦家", "内服", "外服", "道德", "文治", "礼制"],
}

INTERFACES = {
    "天干": ["天干", "十干", "甲乙丙丁", "日干", "年干"],
    "地支": ["地支", "十二支", "子丑寅卯"],
    "干支纪时": ["干支", "甲子", "日辰", "纪日", "纪年"],
    "旬与十日": ["旬法", "十日", "一旬", "上旬", "中旬", "下旬"],
    "月建节气": ["月建", "节气", "中气", "二十四气"],
    "二十八宿": ["二十八宿", "宿度", "距星"],
    "七曜五星": ["七曜", "五星", "行星", "岁星", "荧惑", "镇星", "太白", "辰星"],
    "化曜精确接口": ["化曜", "十干化曜", "甲火", "乙孛", "变曜"],
    "命理星命": ["命理", "星命", "禄命", "四柱", "八字", "命宫", "身宫"],
    "六壬式占": ["六壬", "月将", "天乙", "式盘"],
}


def clean(line: str) -> str:
    return re.sub(r"\s+", " ", line.strip())


def heading_key(line: str) -> str:
    """Ignore ebook-only spacing around punctuation when matching headings."""
    return re.sub(r"\s+", "", clean(line))


def heading_level(title: str) -> int:
    if title.startswith("第") and "章" in title[:8]:
        return 1
    if title.startswith("第") and "节" in title[:8]:
        return 2
    return 3


def count_terms(text: str, terms: list[str]) -> int:
    return sum(text.count(term) for term in terms)


def write_tsv(path: Path, rows: list[dict], fields: list[str]) -> None:
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, delimiter="\t", extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    raw_lines = SOURCE.read_text(encoding="utf-8").splitlines()
    # Python splitlines omits the terminal empty record counted by PowerShell.
    assert len(raw_lines) == 49610, f"source line count drifted: {len(raw_lines)}"
    lines = [clean(line) for line in raw_lines]

    structure_rows: list[dict] = []
    evidence_rows: list[dict] = []
    theme_rows: list[dict] = []
    interface_rows: list[dict] = []

    for book in BOOKS:
        toc = []
        for lineno in range(book.toc_start, book.toc_end + 1):
            title = lines[lineno - 1]
            if HEADING_RE.match(title):
                toc.append((lineno, title, heading_level(title)))
        assert toc, f"no TOC headings: {book.book_id}"

        cursor = book.body_start - 1
        located = []
        for toc_line, title, level in toc:
            found = None
            for idx in range(cursor, book.end):
                if heading_key(lines[idx]) == heading_key(title):
                    found = idx + 1
                    break
            located.append((toc_line, title, level, found))
            if found is not None:
                cursor = found

        # Canary: all five first chapters and final TOC units must be locatable.
        assert located[0][3] is not None, f"first heading missing: {book.book_id}"
        located_lines = [x[3] for x in located if x[3] is not None]
        assert located_lines == sorted(located_lines), f"non-monotonic headings: {book.book_id}"

        chapter = ""
        section = ""
        for i, (toc_line, title, level, body_line) in enumerate(located):
            if level == 1:
                chapter, section = title, ""
            elif level == 2:
                section = title
            next_body = next((x[3] for x in located[i + 1 :] if x[3] is not None), book.end + 1)
            if body_line is None:
                segment = ""
                end_line = ""
            else:
                end_num = min(next_body - 1, book.end)
                segment = "\n".join(lines[body_line - 1 : end_num])
                end_line = end_num
            matched_themes = [name for name, terms in THEMES.items() if count_terms(title + "\n" + segment, terms)]
            matched_evidence = [name for name, terms in EVIDENCE.items() if count_terms(segment, terms)]
            structure_rows.append(
                {
                    "book_id": book.book_id,
                    "book_title": book.title,
                    "toc_line": toc_line,
                    "level": level,
                    "chapter": chapter,
                    "section": section,
                    "unit_title": title,
                    "body_start_line": body_line or "",
                    "body_end_line": end_line,
                    "located": "yes" if body_line else "no",
                    "chars": len(segment),
                    "themes": "｜".join(matched_themes),
                    "evidence_types": "｜".join(matched_evidence),
                }
            )

        book_text = "\n".join(lines[book.start - 1 : book.end])
        for name, terms in EVIDENCE.items():
            evidence_rows.append(
                {
                    "book_id": book.book_id,
                    "book_title": book.title,
                    "evidence_type": name,
                    "terms": "｜".join(terms),
                    "hits": count_terms(book_text, terms),
                    "interpretation_limit": "词面频次仅用于导航；具体史料身份须回看上下文和原始出处",
                }
            )
        for name, terms in THEMES.items():
            theme_rows.append(
                {
                    "book_id": book.book_id,
                    "book_title": book.title,
                    "theme": name,
                    "terms": "｜".join(terms),
                    "hits": count_terms(book_text, terms),
                    "functional_role": functional_role(name),
                }
            )
        for name, terms in INTERFACES.items():
            interface_rows.append(
                {
                    "book_id": book.book_id,
                    "book_title": book.title,
                    "interface": name,
                    "terms": "｜".join(terms),
                    "hits": count_terms(book_text, terms),
                    "claim_boundary": interface_boundary(name),
                }
            )

    write_tsv(
        OUT_STRUCTURE,
        structure_rows,
        ["book_id", "book_title", "toc_line", "level", "chapter", "section", "unit_title", "body_start_line", "body_end_line", "located", "chars", "themes", "evidence_types"],
    )
    write_tsv(OUT_EVIDENCE, evidence_rows, ["book_id", "book_title", "evidence_type", "terms", "hits", "interpretation_limit"])
    write_tsv(OUT_THEMES, theme_rows, ["book_id", "book_title", "theme", "terms", "hits", "functional_role"])
    write_tsv(OUT_INTERFACES, interface_rows, ["book_id", "book_title", "interface", "terms", "hits", "claim_boundary"])

    counts = Counter(row["book_id"] for row in structure_rows)
    missing = [row for row in structure_rows if row["located"] == "no"]
    print(f"books={len(BOOKS)} structure_units={len(structure_rows)} missing={len(missing)}")
    print("units_by_book=" + ", ".join(f"{key}:{counts[key]}" for key in sorted(counts)))
    print(f"evidence_rows={len(evidence_rows)} theme_rows={len(theme_rows)} interface_rows={len(interface_rows)}")
    if missing:
        print("unlocated=" + " | ".join(f"{row['book_id']}:{row['unit_title']}" for row in missing))


def functional_role(theme: str) -> str:
    roles = {
        "时空方位与中心": "观测/礼制空间输入→中心与四方编码→政治秩序",
        "观象授时与历法": "天象与周期输入→纪时/置闰/季节运算→授时历谱",
        "恒星星官与二十八宿": "恒星位置输入→星区/宿次分类→时令与事项框架",
        "日月行星与奇异天象": "动态天象输入→辨识与年代校验→历法或占验记录",
        "天文仪器与计量": "影长/水流/方向输入→仪器测量→时间与方位量",
        "天文占验与分野": "天象输入→地区/事项角色映射→军国灾异输出",
        "宗教祭祀与王权": "天文宇宙秩序→礼仪祖先/神权编码→王权合法性",
        "阴阳五行与数术": "有限类别输入→阴阳五行/卦数变换→宇宙与人事解释",
        "文字考释与年代学": "字形音义/器铭输入→校读断代→历史材料身份",
        "政治制度与文明秩序": "天时方位/礼制输入→制度化编码→治理与文明叙事",
    }
    return roles[theme]


def interface_boundary(name: str) -> str:
    if name == "化曜精确接口":
        return "命中须逐条回看；无完整十干→曜表即不得声称化曜母本"
    if name in {"七曜五星", "二十八宿"}:
        return "名称出现不等于真实星位参与运算；须另核坐标/观测/推步输入"
    if name == "命理星命":
        return "现代讨论或泛称不自动构成子平/七政技法文本"
    return "仅登记本土历法/分类接口；不得由功能相似直接推出传播关系"


if __name__ == "__main__":
    main()
