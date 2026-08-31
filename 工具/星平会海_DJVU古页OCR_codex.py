#!/usr/bin/env python3
"""Build page-level OCR navigation for CADAL DjVu scans without altering sources."""

from __future__ import annotations

import argparse
import csv
import subprocess
import tempfile
from pathlib import Path

import cv2
from rapidocr_onnxruntime import RapidOCR


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "星平会海"
DDJVU = Path(r"C:\Program Files (x86)\DjVuLibre\ddjvu.exe")
DJVUSED = Path(r"C:\Program Files (x86)\DjVuLibre\djvused.exe")


def page_count(source: Path) -> int:
    result = subprocess.run(
        [str(DJVUSED), "-e", "n", str(source)],
        check=True,
        capture_output=True,
        text=True,
    )
    return int(result.stdout.strip())


def render_page(source: Path, page: int, target: Path) -> None:
    subprocess.run(
        [
            str(DDJVU),
            "-format=tiff",
            "-size=1800x2600",
            f"-page={page}",
            str(source),
            str(target),
        ],
        check=True,
        capture_output=True,
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--volume", type=int, default=1, choices=range(1, 8))
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--end", type=int)
    args = parser.parse_args()

    sources = sorted(BOOK.glob("CADAL*.djvu"))
    source = sources[args.volume - 1]
    total = page_count(source)
    start = max(1, args.start)
    end = min(total, args.end or total)
    out = BOOK / f"补源古页OCR_20260830_CADAL卷{args.volume}_codex.tsv"
    engine = RapidOCR()

    mode = "a" if out.exists() and start > 1 else "w"
    with out.open(mode, encoding="utf-8-sig", newline="") as handle:
        fields = ["cadal_volume", "scan_page", "line_no", "confidence", "text"]
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        if mode == "w":
            writer.writeheader()
        with tempfile.TemporaryDirectory(prefix="xingping_djvu_") as temp_dir:
            image_path = Path(temp_dir) / "page.tif"
            for page in range(start, end + 1):
                render_page(source, page, image_path)
                image = cv2.imread(str(image_path), cv2.IMREAD_COLOR)
                if image is None:
                    raise RuntimeError(f"failed to read rendered page {page}")
                result, _ = engine(image)
                ordered = sorted(
                    result or [],
                    key=lambda item: (min(p[1] for p in item[0]), min(p[0] for p in item[0])),
                )
                for line_no, item in enumerate(ordered, 1):
                    writer.writerow(
                        {
                            "cadal_volume": args.volume,
                            "scan_page": page,
                            "line_no": line_no,
                            "confidence": round(float(item[2]), 4),
                            "text": item[1],
                        }
                    )
                handle.flush()
                print(f"volume={args.volume} page={page}/{end} lines={len(ordered)}", flush=True)
    print(f"source={source.name} pages={start}-{end}/{total} out={out}")


if __name__ == "__main__":
    main()
