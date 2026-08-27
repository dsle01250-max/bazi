from __future__ import annotations

import argparse
import csv
from pathlib import Path


STEMS = tuple("甲乙丙丁戊己庚辛壬癸")
STARS = ("火", "孛", "木", "金", "土", "月", "水", "气", "计", "罗")
ROLES = ("禄", "暗", "福", "耗", "荫", "贵", "刑", "印", "囚", "权")
TOPICS = {
    "禄": "官禄",
    "暗": "相貌",
    "福": "财帛/福德/迁移",
    "耗": "兄弟",
    "荫": "妻妾",
    "贵": "男女",
    "刑": "奴仆",
    "印": "田宅",
    "囚": "疾厄",
    "权": "命宫",
}


def star_for(stem: str, role: str) -> str:
    """Apply the two synchronized ten-position cycles in Zhang Guo Xing Zong ch003."""
    return STARS[(STEMS.index(stem) + ROLES.index(role)) % 10]


def build_rows() -> list[dict[str, str]]:
    return [
        {
            "年干": stem,
            "角色": role,
            "事项宫": TOPICS[role],
            "承担曜": star_for(stem, role),
            "输入键": "年干",
            "运算": "十位同向循环",
            "执行接口": "读取承担曜的宫位/庙旺/顺逆/照命",
            "源": "张果星宗ch003",
        }
        for stem in STEMS
        for role in ROLES
    ]


def validate(rows: list[dict[str, str]]) -> None:
    assert len(rows) == 100
    assert star_for("甲", "禄") == "火"
    assert star_for("甲", "贵") == "月"
    assert star_for("乙", "福") == "金"
    assert star_for("癸", "权") == "计"
    for stem in STEMS:
        group = [row for row in rows if row["年干"] == stem]
        assert {row["角色"] for row in group} == set(ROLES)
        assert {row["承担曜"] for row in group} == set(STARS)
    for role in ROLES:
        group = [row for row in rows if row["角色"] == role]
        assert {row["年干"] for row in group} == set(STEMS)
        assert {row["承担曜"] for row in group} == set(STARS)


def write_tsv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]), delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate and validate the ten-stem transformation-star function table.")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    rows = build_rows()
    validate(rows)
    write_tsv(args.output, rows)
    print(f"rows={len(rows)} output={args.output}")


if __name__ == "__main__":
    main()
