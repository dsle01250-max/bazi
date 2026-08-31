#!/usr/bin/env python3
"""OCR selected modern-edition pages; output is navigation, not quotation."""

from __future__ import annotations

import csv
from pathlib import Path

import fitz
import numpy as np
from rapidocr_onnxruntime import RapidOCR


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "星平会海"
OUT = BOOK / "补源异常页OCR_20260830_星平会海_codex.tsv"
TARGETS = {
    "四余变曜": range(20, 23),
    "十干变曜定局": range(61, 65),
    "五星变局": range(180, 185),
}


def locate(book_page: int) -> tuple[str, Path, int]:
    if book_page <= 388:
        physical = book_page + 26
        return "上", BOOK / "星平会海_上_公开影印.pdf", physical
    physical = book_page - 369
    return "下", BOOK / "星平会海_下_公开影印.pdf", physical


def main() -> None:
    engine = RapidOCR()
    docs: dict[Path, fitz.Document] = {}
    with OUT.open("w", encoding="utf-8-sig", newline="") as handle:
        fields = ["topic", "book_page", "pdf_part", "physical_page", "line_no", "confidence", "text"]
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        count = 0
        for topic, pages in TARGETS.items():
            for book_page in pages:
                part, path, physical = locate(book_page)
                doc = docs.setdefault(path, fitz.open(path))
                page = doc[physical - 1]
                pix = page.get_pixmap(matrix=fitz.Matrix(1.5, 1.5), alpha=False)
                image = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)
                result, _ = engine(image)
                ordered = sorted(result or [], key=lambda item: (min(p[1] for p in item[0]), min(p[0] for p in item[0])))
                for line_no, item in enumerate(ordered, 1):
                    writer.writerow(
                        {
                            "topic": topic,
                            "book_page": book_page,
                            "pdf_part": part,
                            "physical_page": physical,
                            "line_no": line_no,
                            "confidence": round(float(item[2]), 4),
                            "text": item[1],
                        }
                    )
                    count += 1
                handle.flush()
                print(f"topic={topic} book_page={book_page} physical={physical} lines={len(ordered)}", flush=True)
    for doc in docs.values():
        doc.close()
    print(f"rows={count} out={OUT}")


if __name__ == "__main__":
    main()
