#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成全库逐书蒸馏覆盖矩阵。

本工具只回答“哪些书有结构化语料、哪些已有蒸馏、主表明确引用了多少章节”。
它不把文件存在等同于读完，也不把章节引用代理冒充实际精读覆盖率。
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / '七政四余复原引擎'))
from kaiyuan_duplicate_aliases import canonical_chapter_number, is_kaiyuan_alias_filename


MAINLINE_TERMS = (
    "星命", "星学", "七政", "四余", "张果", "聿斯", "灵台", "宿曜", "开元占经",
    "禄命", "李虚中", "珞琭", "五行精纪", "命理探原", "渊海", "子平",
    "神峰", "穷通", "命理约言", "紫微", "六壬", "御定星历考原",
)
GAP_TERMS = (
    "断语层未蒸", "未逐章读", "未读", "未蒸", "部分蒸馏", "登记未读",
    "诚实缺口", "版本未考", "待核", "缺章",
)
TEXT_SUFFIXES = {".txt", ".md", ".html", ".htm"}
SOURCE_SUFFIXES = TEXT_SUFFIXES | {".pdf", ".epub", ".docx", ".doc"}


@dataclass
class BookRow:
    book: str
    source_files: int
    chapter_files: int
    source_chars: int
    distill_files: int
    distill_rows: int
    cited_chapters_proxy: int
    chapter_proxy_ratio: str
    explicit_read_claim: str
    distill_status: str
    argument_layer_gap: str
    honest_gap: str
    mainline: str
    priority_score: int
    priority_reason: str
    distill_names: str


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def chapter_number(path: Path) -> int | None:
    match = re.fullmatch(r"(?:ch|vol|p)(\d+)\.txt", path.name, re.I)
    return int(match.group(1)) if match else None


def expand_chapter_refs(text: str) -> set[int]:
    refs: set[int] = set()
    for start, end in re.findall(r"(?<!\d)(\d{3})\s*[-~–—]\s*(\d{3})(?!\d)", text):
        a, b = int(start), int(end)
        if 0 <= b - a <= 400:
            refs.update(range(a, b + 1))
    for value in re.findall(r"(?<!\d)(\d{3})(?!\d)", text):
        refs.add(int(value))
    return refs


def main_table_text(text: str) -> str:
    """Only count references before the first post-table section; gaps must not inflate coverage."""
    starts = [text.find(marker) for marker in ("## 一、主表", "## 一、主表(", "## 一、主表（")]
    starts = [pos for pos in starts if pos >= 0]
    if not starts:
        return ""
    section = text[min(starts):]
    end = re.search(r"\n##\s+[二三四五六七八九十]+[、.]", section)
    return section[:end.start()] if end else section


def substantive_chapter_refs(text: str) -> set[int]:
    """Exclude rows that explicitly register unread or directory-only material."""
    refs: set[int] = set()
    section = main_table_text(text)
    for line in section.splitlines():
        if not re.match(r"^\|\s*\d+\s*\|", line):
            continue
        if any(marker in line for marker in ("登记未读", "未逐章读", "目录级事实")):
            continue
        refs |= expand_chapter_refs(line)
    return refs


def table_row_count(text: str) -> int:
    count = 0
    for line in text.splitlines():
        if re.match(r"^\|\s*\d+\s*\|", line):
            count += 1
    return count


def explicit_read_claim(texts: list[str], actual_chapters: set[int]) -> str:
    refs: set[int] = set()
    evidence = False
    for text in texts:
        for line in text.splitlines():
            if re.search(r"(读过的只有|现仅.{0,20}精读|已读.{0,30}ch|精读.{0,30}ch)", line):
                evidence = True
                refs |= expand_chapter_refs(line)
    if not evidence:
        return "未声明"
    matched = refs & actual_chapters
    return f"{len(matched)}章自述" if matched else "已声明但章号未解析"


def classify_distill(files: list[Path], combined: str) -> tuple[str, str, str]:
    if not files:
        return "未蒸馏", "未知", "无蒸馏文件"
    names = " ".join(path.name for path in files)
    partial = "部分" in names or "这是部分蒸馏" in combined or "不是完本" in combined
    argument_gap = "是" if re.search(r"断语层.{0,12}(未蒸|未逐章|未读)", combined) else "未声明"
    matched_gaps = [term for term in GAP_TERMS if term in combined]
    if partial:
        status = "部分蒸馏"
    elif any(term in combined for term in ("未逐章读", "登记未读", "断语层未蒸")):
        status = "骨架蒸馏"
    else:
        status = "已有蒸馏"
    gap = "、".join(matched_gaps) if matched_gaps else "未声明缺口"
    return status, argument_gap, gap


def priority(row: BookRow) -> tuple[int, str]:
    score = 0
    reasons = []
    if row.distill_status == "未蒸馏":
        score += 5
        reasons.append("未蒸馏")
    elif row.distill_status == "部分蒸馏":
        score += 4
        reasons.append("部分稿")
    elif row.distill_status == "骨架蒸馏":
        score += 2
        reasons.append("骨架有缺口")
    if row.mainline == "是":
        score += 4
        reasons.append("主线相关")
    if row.chapter_files >= 100:
        score += 3
        reasons.append("章节>=100")
    elif row.chapter_files >= 20:
        score += 2
        reasons.append("章节>=20")
    elif row.chapter_files > 0:
        score += 1
        reasons.append("已有章节文本")
    if row.source_chars >= 500_000:
        score += 3
        reasons.append("语料>=50万字")
    elif row.source_chars >= 100_000:
        score += 2
        reasons.append("语料>=10万字")
    elif row.source_chars > 0:
        score += 1
    if row.source_chars == 0 and row.source_files == 0:
        score -= 4
        reasons.append("源未结构化")
    return score, "、".join(reasons)


def inspect_book(book_dir: Path, distill_root: Path | None = None) -> BookRow:
    source_files = [
        path for path in book_dir.rglob("*")
        if path.is_file() and path.suffix.lower() in SOURCE_SUFFIXES and "蒸馏_" not in path.name
        and not (book_dir.name == "开元占经" and is_kaiyuan_alias_filename(path.name))
    ]
    chapter_paths = [path for path in source_files if chapter_number(path) is not None]
    textual = [path for path in source_files if path.suffix.lower() in TEXT_SUFFIXES]
    source_chars = sum(len(read_text(path)) for path in textual)
    distill_dirs = [book_dir]
    if distill_root is not None:
        supplemental = distill_root / "书籍" / book_dir.name
        if supplemental != book_dir and supplemental.is_dir():
            distill_dirs.append(supplemental)
    # The source checkout and an agent worktree can contain the same distillation.
    # Merge by filename, letting the supplemental worktree override its base copy.
    distill_by_name: dict[str, Path] = {}
    for directory in distill_dirs:
        for path in directory.glob("蒸馏_*.md"):
            distill_by_name[path.name] = path.resolve()
    distills = sorted(distill_by_name.values())
    distill_texts = [read_text(path) for path in distills]
    combined = "\n".join(distill_texts)
    status, argument_gap, gap = classify_distill(distills, combined)
    rows = sum(table_row_count(text) for text in distill_texts)
    refs: set[int] = set()
    for text in distill_texts:
        refs |= substantive_chapter_refs(text)
    if book_dir.name == '开元占经':
        refs = {canonical_chapter_number(number) for number in refs}
    actual_chapters = {chapter_number(path) for path in chapter_paths}
    actual_chapters.discard(None)
    cited = len(refs & actual_chapters)
    ratio = f"{cited}/{len(actual_chapters)} ({cited/len(actual_chapters):.1%})" if actual_chapters else "N/A"
    mainline = "是" if any(term in book_dir.name for term in MAINLINE_TERMS) else "否"
    row = BookRow(
        book=book_dir.name,
        source_files=len(source_files),
        chapter_files=len(chapter_paths),
        source_chars=source_chars,
        distill_files=len(distills),
        distill_rows=rows,
        cited_chapters_proxy=cited,
        chapter_proxy_ratio=ratio,
        explicit_read_claim=explicit_read_claim(distill_texts, actual_chapters),
        distill_status=status,
        argument_layer_gap=argument_gap,
        honest_gap=gap,
        mainline=mainline,
        priority_score=0,
        priority_reason="",
        distill_names=";".join(path.name for path in distills) or "-",
    )
    row.priority_score, row.priority_reason = priority(row)
    return row


def write_tsv(path: Path, rows: list[BookRow]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(asdict(rows[0]).keys()), delimiter="\t")
        writer.writeheader()
        writer.writerows(asdict(row) for row in rows)


def write_markdown(path: Path, rows: list[BookRow], source_root: Path) -> None:
    counts = {}
    for row in rows:
        counts[row.distill_status] = counts.get(row.distill_status, 0) + 1
    structured = sum(row.chapter_files > 0 for row in rows)
    mainline = [row for row in rows if row.mainline == "是"]
    queue = sorted(rows, key=lambda row: (-row.priority_score, -row.source_chars, row.book))[:25]
    lines = [
        "# 全库蒸馏覆盖矩阵（Codex）",
        "",
        "作者：Codex  ",
        "日期：2026-08-27  ",
        f"扫描源：`{source_root}`",
        "性质：文件与蒸馏覆盖审计，不是研究结论，也不是实际精读完成率。",
        "",
        "## 一、总览",
        "",
        f"- 书籍目录：**{len(rows)}**",
        f"- 有 `chNNN.txt` 结构化章节：**{structured}**",
        f"- 主线相关目录：**{len(mainline)}**",
        *[f"- {key}：**{value}**" for key, value in sorted(counts.items())],
        "",
        "## 二、判据限制",
        "",
        "- `已有蒸馏` 只表示文件存在且未机械检出明确的部分标记，不等于全书精读完成。",
        "- `主表章节代理覆盖率` 只数蒸馏主表明确引用的 `chNNN`，不数缺口段；它可能低估合并章节，也不能证明断语层已读。",
        "- `断语层缺口` 只有作者明确写出时才标“是”；未声明不等于不存在。",
        "- 优先分是排队工具：未蒸馏/部分稿、主线相关、章节多、语料大加分；不代表学术价值等级。",
        "",
        "## 三、优先队列（前25）",
        "",
        "| 排名 | 书 | 分数 | 状态 | 章节 | 字符数 | 明示精读 | 主表结构引用 | 理由 |",
        "|---:|---|---:|---|---:|---:|---|---|---|",
    ]
    for rank, row in enumerate(queue, 1):
        lines.append(
            f"| {rank} | {row.book} | {row.priority_score} | {row.distill_status} | "
            f"{row.chapter_files} | {row.source_chars} | {row.explicit_read_claim} | "
            f"{row.chapter_proxy_ratio} | {row.priority_reason} |"
        )
    lines += [
        "",
        "## 四、主线书覆盖",
        "",
        "| 书 | 状态 | 蒸馏行 | 章节 | 明示精读 | 主表结构引用 | 断语层缺口 | 诚实缺口标记 |",
        "|---|---|---:|---:|---|---|---|---|",
    ]
    for row in sorted(mainline, key=lambda item: (-item.priority_score, item.book)):
        lines.append(
            f"| {row.book} | {row.distill_status} | {row.distill_rows} | {row.chapter_files} | "
            f"{row.explicit_read_claim} | {row.chapter_proxy_ratio} | {row.argument_layer_gap} | {row.honest_gap} |"
        )
    lines += [
        "",
        "## 五、下一步合同",
        "",
        "1. 先从优先队列中选择一批主线书，补齐统一 Tier1 主表，不在蒸馏阶段作新来源结论。",
        "2. 蒸馏后生成异常队列：同名异法、异名同法、输入缺失、操作缺环、输出角色漂移、版本缺章。",
        "3. 精读只进入异常队列对应章节，另记论证类型、作者反驳对象、改写理由与直接引文。",
        "4. 来源判断最后执行同源/平行/表面相似三分，不从关键词重合直接推出传播。",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, default=Path.cwd())
    parser.add_argument("--output-root", type=Path, default=Path.cwd())
    parser.add_argument("--distill-root", type=Path, default=None)
    parser.add_argument("--date", default="20260827")
    args = parser.parse_args()
    books = args.source_root / "书籍"
    if not books.is_dir():
        raise SystemExit(f"missing books directory: {books}")
    rows = [inspect_book(path, args.distill_root) for path in sorted(books.iterdir()) if path.is_dir()]
    if not rows:
        raise SystemExit("no book directories found")
    rows.sort(key=lambda row: row.book)
    out = args.output_root / "书籍"
    tsv = out / f"_蒸馏覆盖矩阵_{args.date}_codex.tsv"
    md = out / f"_蒸馏覆盖矩阵_{args.date}_codex.md"
    write_tsv(tsv, rows)
    write_markdown(md, rows, args.source_root)
    print(f"books={len(rows)}")
    print(f"tsv={tsv}")
    print(f"md={md}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
