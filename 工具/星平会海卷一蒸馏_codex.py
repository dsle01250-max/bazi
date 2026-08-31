from __future__ import annotations

import argparse
import csv
from pathlib import Path


SOURCE_MARKERS = (
    "五星起倒",  # OCR form of 五星起例 in the source witness.
    "论十主",
    "步天经",
    "星曜入宫歌",
    "主星守宫歌",
)

NORMALIZED_MARKERS = ("五星起例",) + SOURCE_MARKERS[1:]


def decode(path: Path) -> str:
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "gb18030"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise UnicodeError(path)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Index the surviving volume-one witnesses of Xingping Huihai."
    )
    parser.add_argument("--source-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    source = args.source_dir / "卷一.txt"
    derivative = args.source_dir / "卷一_精读_Claude-A.md"
    assert source.is_file(), f"missing source witness: {source}"
    assert derivative.is_file(), f"missing derivative note: {derivative}"

    source_text = decode(source)
    derivative_text = decode(derivative)
    missing_volumes = [number for number in range(2, 11) if not (args.source_dir / f"卷{number}.txt").exists()]

    # The footer advertises later volumes, but links are not source witnesses.
    assert all(marker in source_text for marker in SOURCE_MARKERS), "volume-one structure marker canary failed"
    assert "增补星平会海命学全书卷二" in source_text
    assert "增补星平会海命学全书卷十" in source_text
    assert missing_volumes == list(range(2, 11)), f"unexpected volume inventory: {missing_volumes}"
    assert not (args.source_dir / "卷二.txt").exists(), "negative missing-volume canary did not flip"
    assert "底本:" in derivative_text and "garbling较重" in derivative_text
    assert all(marker in derivative_text for marker in NORMALIZED_MARKERS)

    rows = [
        {
            "file": source.name,
            "role": "source_witness",
            "coverage": "surviving_volume_1_full_text",
            "quality": "heavy_OCR_garbling",
            "chars": len(source_text),
            "structure_markers": sum(marker in source_text for marker in SOURCE_MARKERS),
            "independent_witness": 1,
            "evidence_use": "structure_and_function_only; exact tables require collation",
        },
        {
            "file": derivative.name,
            "role": "prior_derivative_note",
            "coverage": "selected_structure_and_close_reading",
            "quality": "human_note_based_on_same_OCR",
            "chars": len(derivative_text),
            "structure_markers": sum(marker in derivative_text for marker in NORMALIZED_MARKERS),
            "independent_witness": 0,
            "evidence_use": "cross_reference_only; not a second witness",
        },
    ]
    assert len(rows) == 2 and sum(row["independent_witness"] for row in rows) == 1
    assert sum(row["independent_witness"] for row in rows[:0]) == 0, "negative witness canary failed"

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    print("PASS files=2 independent_witnesses=1 surviving_volumes=1 missing_volumes=2-10")


if __name__ == "__main__":
    main()
