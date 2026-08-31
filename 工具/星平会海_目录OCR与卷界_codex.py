#!/usr/bin/env python3
"""OCR Xingping Huihai contents pages for navigation, never as quoted text."""

from __future__ import annotations

import csv
from pathlib import Path

import cv2
import fitz
import numpy as np
from rapidocr_onnxruntime import RapidOCR


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "星平会海"
OUT = BOOK / "补源目录OCR_20260830_星平会海_codex.tsv"
PDFS = [
    ("上", BOOK / "星平会海_上_公开影印.pdf", range(11, 29)),
]


def render(page: fitz.Page, zoom: float = 1.5) -> np.ndarray:
    pix = page.get_pixmap(matrix=fitz.Matrix(zoom, zoom), alpha=False)
    image = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)
    return cv2.cvtColor(image, cv2.COLOR_RGB2BGR)


def main() -> None:
    engine = RapidOCR()
    with OUT.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["pdf_part", "physical_page", "line_no", "confidence", "text"], delimiter="\t")
        writer.writeheader()
        row_count = 0
        page_count = 0
        for volume, path, pages in PDFS:
            doc = fitz.open(path)
            for page_index in pages:
                if page_index >= len(doc):
                    continue
                result, _ = engine(render(doc[page_index]))
                ordered = sorted(result or [], key=lambda item: (min(point[1] for point in item[0]), min(point[0] for point in item[0])))
                if not ordered:
                    writer.writerow({"pdf_part": volume, "physical_page": page_index + 1, "line_no": 0, "confidence": 0, "text": ""})
                    row_count += 1
                for line_no, item in enumerate(ordered, 1):
                    writer.writerow(
                        {
                            "pdf_part": volume,
                            "physical_page": page_index + 1,
                            "line_no": line_no,
                            "confidence": round(float(item[2]), 4),
                            "text": item[1],
                        }
                    )
                    row_count += 1
                handle.flush()
                page_count += 1
                print(f"page={page_index + 1} lines={len(ordered)}", flush=True)
            doc.close()
    print(f"rows={row_count} pages={page_count} out={OUT}")


if __name__ == "__main__":
    main()
