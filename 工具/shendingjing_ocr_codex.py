"""Create a navigation-only OCR layer. Does not modify or transcribe the PDF."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile

from PIL import Image


SCAN_SHA = "29fc7660c0d104a8c4379c543ea6e4d77cb832775f78b06bb6c0342a6fab81c6"
MODEL_SHA = "1df02a4b210e5c217b783819538b63e9dfe6904e2b5e53b62664f1b9f7a989d0"
N = 321
SCALE = 1550


def run(args):
    env = {**os.environ, "OMP_THREAD_LIMIT": "1"}
    model = args.modeldir / "chi_tra_vert.traineddata"
    for path, expected in ((args.pdf, SCAN_SHA), (model, MODEL_SHA)):
        if sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Unexpected digest: {path}")
    version = subprocess.check_output([args.tesseract, "--version"], text=True).splitlines()[0]
    with tempfile.TemporaryDirectory(prefix="shendingjing-ocr-") as tmp:
        folder = Path(tmp)
        subprocess.run(["pdftoppm", "-scale-to", str(SCALE), "-gray", "-png", str(args.pdf), str(folder / "p")], check=True)

        def recognize(page):
            path = folder / f"p-{page:03}.png"
            with Image.open(path) as bitmap:
                width, height = bitmap.size
            tsv = subprocess.run([args.tesseract, str(path), "stdout", "--tessdata-dir", str(args.modeldir),
                                  "-l", "chi_tra_vert", "--psm", "5", "-c", "tessedit_create_tsv=1"], env=env,
                                 check=True, capture_output=True).stdout.decode("utf-8")
            cols = {}
            parser = csv.DictReader(io.StringIO(tsv), delimiter="\t", quoting=csv.QUOTE_NONE)
            if not parser.fieldnames or "level" not in parser.fieldnames:
                raise ValueError(f"Missing TSV header in OCR of page {page}")
            for word in parser:
                if word["level"] != "5" or not word["text"]:
                    continue
                key = tuple(word[k] for k in ("block_num", "par_num", "line_num"))
                x, y, w, h = (int(word[k]) for k in ("left", "top", "width", "height"))
                cols.setdefault(key, []).append((word["text"], (x, y, x+w, y+h)))
            lines = []
            for col in cols.values():
                edges = list(zip(*(box for _, box in col)))
                pixels = [min(edges[0]), min(edges[1]), max(edges[2]), max(edges[3])]
                box = [round(1000 * v / m) for v, m in zip(pixels, (width, height, width, height))]
                lines.append({"text": " ".join(word for word, _ in col), "box_1000": box})
            return {"page": page, "render_px": [width, height], "lines": lines}

        with ThreadPoolExecutor(args.jobs) as pool:
            pages = list(pool.map(recognize, range(1, N + 1)))
        if [x["page"] for x in pages] != list(range(1, N + 1)):
            raise ValueError("Missing OCR pages")
    header = {"version": version, "model_sha256": MODEL_SHA, "pdf_sha256": SCAN_SHA,
              "render": f"pdftoppm grayscale PNG, scale-to {SCALE}", "psm": 5,
              "status": "UNREVIEWED_NAVIGATION_ONLY"}
    with args.out.open("x", encoding="utf-8", newline="\n") as out:
        for row in [header, *pages]:
            out.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")
    print(json.dumps({"pages": len(pages), "nonempty": sum(bool(p["lines"]) for p in pages),
                      "recognized_lines": sum(len(p["lines"]) for p in pages)}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--tesseract", default="tesseract")
    parser.add_argument("--modeldir", type=Path, required=True)
    parser.add_argument("--jobs", type=int, default=6)
    run(parser.parse_args())
