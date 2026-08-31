#!/usr/bin/env python3
"""Transcribe Xingping Huihai p61 table and compare every cell to Zhangguo."""

from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "书籍" / "星平会海" / "补源十干变曜100格_20260830_星平会海_codex.tsv"
ZHANGGUO = ROOT / "书籍" / "_十干变曜功能表_20260827_codex.tsv"
STEMS = list("甲乙丙丁戊己庚辛壬癸")
ROWS = {
    "禄": list("火孛木金土月水气计罗"),
    "暗": list("孛木金土月水气计罗火"),
    "福": list("木金土月水气计罗火孛"),
    "耗": list("金土月水气计罗火孛木"),
    "荫": list("土月水气计罗火孛木金"),
    "贵": list("月水气计罗火孛木金土"),
    "刑": list("水气计罗火孛木金土月"),
    "印": list("气计罗火孛木金土月水"),
    "囚": list("计罗火孛木金土月水气"),
    "权": list("罗火孛木金土月水气计"),
}
POLARITY = {role: "吉" for role in ["禄", "福", "荫", "贵", "印", "权"]} | {role: "凶" for role in ["暗", "耗", "刑", "囚"]}


def main() -> None:
    with ZHANGGUO.open(encoding="utf-8-sig", newline="") as handle:
        old = {(row["年干"], row["角色"]): row["承担曜"] for row in csv.DictReader(handle, delimiter="\t")}
    rows = []
    for role, luminaries in ROWS.items():
        assert len(luminaries) == 10
        for stem, luminary in zip(STEMS, luminaries, strict=True):
            rows.append(
                {
                    "年干": stem,
                    "角色": role,
                    "吉凶圆点": POLARITY[role],
                    "承担曜": luminary,
                    "张果表承担曜": old[(stem, role)],
                    "逐格一致": luminary == old[(stem, role)],
                    "星平定位": "现代排印书页61/上册物理87",
                }
            )
    assert len(rows) == 100
    assert all(row["逐格一致"] for row in rows)
    with OUT.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    print(f"cells={len(rows)} matches={sum(row['逐格一致'] for row in rows)} out={OUT}")


if __name__ == "__main__":
    main()
