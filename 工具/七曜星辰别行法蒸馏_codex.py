from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


ENTRY = re.compile(r"^(.{1,8}(?:宿|星))直日[　 ]+(?:其)?鬼名(.{1,12}?)[　 ]")


def decode(path: Path) -> str:
    raw = path.read_bytes()
    for encoding in ("utf-8-sig", "gb18030"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    raise UnicodeError(path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Structure the 30 duty-day entries in 七曜星辰别行法.")
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    text = decode(args.source)
    rows = []
    for line_number, line in enumerate(text.splitlines(), 1):
        clean = line.strip()
        match = ENTRY.match(clean)
        if not match:
            continue
        label, ghost = match.groups()
        rows.append(
            {
                "entry": len(rows) + 1,
                "line": line_number,
                "duty_label": label,
                "ghost_name": ghost.strip(),
                "chars": len(clean),
                "paper_money": int("纸钱" in clean or "钱" in clean),
                "wine_food": int("酒" in clean or "脯" in clean or "茶" in clean),
                "lamp": int("灯" in clean),
                "drawing_or_nailing": int("画" in clean or "书其" in clean or "钉" in clean),
                "same_day_recovery_claim": int("当日" in clean and ("差" in clean or "平复" in clean)),
                "death_claim": int("死" in clean),
            }
        )

    assert len(rows) == 30, f"expected 30 entries, got {len(rows)}"
    assert len(rows[:-1]) != 30, "negative canary did not flip"
    labels = [row["duty_label"] for row in rows]
    assert labels.count("斗宿") == 2, "duplicate-Dou witness canary failed"
    assert labels[-2:] == ["辰星", "文星"], f"tail canary failed: {labels[-2:]}"
    assert rows[0]["duty_label"] == "昴星" and rows[0]["ghost_name"] == "黑林尼"

    fields = tuple(rows[0])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    print("PASS entries=30 duplicate_dou=2 tail=[辰星,文星]")


if __name__ == "__main__":
    main()
