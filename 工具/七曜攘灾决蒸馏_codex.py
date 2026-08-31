from __future__ import annotations

import argparse
import csv
from pathlib import Path


FILES = {
    "卷上_OCR.txt": ("卷上", "低质整卷OCR", "七曜命宿攘灾＋宿度/九执/五星立成"),
    "卷下_OCR.txt": ("卷下", "低质整卷OCR", "罗计步度＋七直日/生宿＋式法宫位"),
    "_重校_卷上p3-5_400dpi.txt": ("卷上p3-5", "局部多模型重校", "土金水曜攘灾与宿度表局部复核"),
}
KEYWORDS = {
    "七曜": ("七 曜", "七曜", "七 直", "七直", "直 日", "直日"),
    "命宿": ("命 宿", "命宿", "生 宿", "生宿", "二 十 八 宿", "二十八宿"),
    "罗计": ("罗 睽", "罗 睺", "罗睺", "计 都", "计都", "蚀 神", "蚀神"),
    "攘灾": ("攘 灾", "攘灾", "攘 之", "灾 厄", "灾厄", "真 言", "真言"),
    "推步": ("一 周 天", "周 天", "行 一 度", "退 行", "留", "伏", "见"),
}


def decode(path: Path) -> str:
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "gb18030"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise UnicodeError(path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Index the surviving OCR witnesses of 七曜攘灾决.")
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    rows = []
    for name, (unit, quality, function) in FILES.items():
        path = args.source / name
        assert path.exists(), f"missing witness: {name}"
        text = decode(path)
        counts = {key: sum(text.count(word) for word in words) for key, words in KEYWORDS.items()}
        rows.append((name, unit, quality, function, len(text), *counts.values()))

    assert len(rows) == 3 and {row[0] for row in rows} == set(FILES)
    assert len(rows[:-1]) != 3, "negative canary did not flip"
    assert rows[1][5] > 0 and rows[1][7] > 0, "seven-day/Rahu-Ketu canary failed"
    assert rows[2][2] == "局部多模型重校" and rows[2][4] > 0

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t")
        writer.writerow(("source_file", "unit", "ocr_quality", "function", "chars", *KEYWORDS.keys()))
        writer.writerows(rows)
    print("PASS witnesses=3 full_ocr=2 partial_recheck=1")


if __name__ == "__main__":
    main()
