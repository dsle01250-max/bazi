#!/usr/bin/env python3
"""Audit current book-source coverage without conflating source completeness."""

from __future__ import annotations

import csv
import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOKS = ROOT / "书籍"
OUT = BOOKS / "_蒸馏覆盖矩阵_20260830_codex.tsv"
SOURCE_EXTS = {".txt", ".pdf", ".epub", ".html", ".djvu"}
LIMIT_TERMS = ["缺章", "缺卷", "不完整", "残卷", "混编", "OCR", "粗文本", "图表", "现存卷", "当前版本", "当前电子本"]

ROOT_MAP = {
    "中国天文考古学_冯时5卷.txt": "蒸馏_20260830_中国天文考古学冯时五书_codex.md",
    "Carmen_Astrologicum_Dorotheus_UmarTabari英译.txt": "Carmen_Astrologicum_Dorotheus英译Dykes/蒸馏_20260830_CarmenAstrologicum_Dykes英译_codex.md",
    "AlBiruni_Tafhim_RamsayWright英译.txt": "AlBiruni_Elements_of_Astrology英译/蒸馏_20260829_AlBiruniTafhimRamsayWright英译_codex.md",
    "Tetrabiblos_Ptolemy_Robbins英译.txt": "Tetrabiblos_托勒密Ashmand英译/蒸馏_20260829_TetrabiblosAshmand英译_codex.md",
    "BrihatJataka_Varahamihira英译.txt": "Brihat_Jataka_伐罗诃密希罗英译/蒸馏_20260829_BrihatJataka1905英译_codex.md",
    "西天聿斯经_Mak2014_SCIAMVS学术校订本.txt": "蒸馏_20260830_西天聿斯经Mak2014学术校订本_codex.md",
    "黄帝内经素问七篇大论_五运六气.txt": "蒸馏_20260830_素问七篇大论五运六气混编文本_codex.md",
    "天官经.txt": "蒸馏_20260830_天官经短本_codex.md",
    "西天聿斯经.txt": "蒸馏_20260830_西天聿斯经Mak2014学术校订本_codex.md",
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def limit_signals(reports: list[Path]) -> str:
    text = "\n".join(path.read_text(encoding="utf-8", errors="replace") for path in reports)
    return "｜".join(term for term in LIMIT_TERMS if term in text)


def main() -> None:
    rows = []
    all_sources = [p for p in BOOKS.rglob("*") if p.is_file() and p.suffix.lower() in SOURCE_EXTS]
    hash_groups: dict[str, list[Path]] = {}
    for source in all_sources:
        hash_groups.setdefault(sha256(source), []).append(source)

    for directory in sorted((p for p in BOOKS.iterdir() if p.is_dir()), key=lambda p: p.name):
        sources = [p for p in directory.rglob("*") if p.is_file() and p.suffix.lower() in SOURCE_EXTS]
        if not sources:
            continue
        reports = [p for p in directory.rglob("*.md") if "蒸馏" in p.name and "索引" not in p.name]
        rows.append(
            {
                "unit_type": "directory",
                "unit": directory.name,
                "source_count": len(sources),
                "source_bytes": sum(p.stat().st_size for p in sources),
                "distill_count": len(reports),
                "coverage_status": "covered_current_holdings" if reports else "missing_distillation",
                "report_paths": "｜".join(str(p.relative_to(BOOKS)) for p in reports),
                "declared_source_limits": limit_signals(reports) if reports else "",
                "duplicate_source_files": sum(1 for p in sources if len(hash_groups[sha256(p)]) > 1),
                "scope_rule": "报告覆盖当前仓库持有文本；原书是否完帙另看诚实缺口",
            }
        )

    root_sources = [p for p in BOOKS.iterdir() if p.is_file() and p.suffix.lower() in SOURCE_EXTS]
    assert {p.name for p in root_sources} == set(ROOT_MAP), "root source mapping drifted"
    for source in sorted(root_sources, key=lambda p: p.name):
        report = BOOKS / ROOT_MAP[source.name]
        assert report.exists(), f"mapped report missing: {report}"
        duplicates = [p for p in hash_groups[sha256(source)] if p != source]
        rows.append(
            {
                "unit_type": "root_source",
                "unit": source.name,
                "source_count": 1,
                "source_bytes": source.stat().st_size,
                "distill_count": 1,
                "coverage_status": "mapped_report_or_mirror",
                "report_paths": str(report.relative_to(BOOKS)),
                "declared_source_limits": limit_signals([report]),
                "duplicate_source_files": len(duplicates),
                "scope_rule": "根文件已映射至正文报告；镜像不重复计独立见证",
            }
        )

    with OUT.open("w", encoding="utf-8-sig", newline="") as f:
        fields = ["unit_type", "unit", "source_count", "source_bytes", "distill_count", "coverage_status", "report_paths", "declared_source_limits", "duplicate_source_files", "scope_rule"]
        writer = csv.DictWriter(f, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)

    missing = [row for row in rows if row["coverage_status"] == "missing_distillation"]
    print(f"units={len(rows)} directories={sum(r['unit_type']=='directory' for r in rows)} root_sources={sum(r['unit_type']=='root_source' for r in rows)}")
    print(f"sources={sum(r['source_count'] for r in rows)} bytes={sum(r['source_bytes'] for r in rows)} missing={len(missing)}")
    print(f"units_with_declared_limits={sum(bool(r['declared_source_limits']) for r in rows)}")
    if missing:
        print("missing_units=" + " | ".join(row["unit"] for row in missing))


if __name__ == "__main__":
    main()
