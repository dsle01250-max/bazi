"""Audit the missing Rahu/Ketu epoch tables in Qizheng Tuibu."""

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BOOK = ROOT / "书籍" / "七政推步"
TABLE_VOLUMES = [BOOK / f"ch00{i}.txt" for i in range(4, 10)]
NODE_PATTERN = re.compile(r"(?:罗计|羅計|计都|計都).{0,8}立成|立成.{0,8}(?:罗计|羅計|计都|計都)")


def table_titles(text: str) -> list[str]:
    return [line.strip() for line in text.splitlines() if "立成" in line]


def main() -> None:
    counts = []
    for path in TABLE_VOLUMES:
        titles = table_titles(path.read_text(encoding="utf-8"))
        counts.append(len(titles))
        assert not any(NODE_PATTERN.search(title) for title in titles)
    assert counts == [16, 14, 16, 18, 15, 5]
    assert sum(counts) == 84

    algorithm = (BOOK / "ch003.txt").read_text(encoding="utf-8")
    required = "总年零年月日下罗计中心行度"
    assert required in algorithm
    assert "计都日行度三分一十一秒" in algorithm
    assert "计都行度内加六宫" in algorithm

    daily_arcsec = 3 * 60 + 11
    rounded_period_days = 360 * 60 * 60 / daily_arcsec
    assert 6785 < rounded_period_days < 6786

    # Canary: the same detector catches an injected missing-table title.
    assert NODE_PATTERN.search("罗计中心行总年立成")
    assert not NODE_PATTERN.search("日五星中行总年立成")
    print(f"PASS titles=84 node_titles=0 dependency=present rate_arcsec={daily_arcsec} rounded_period_days={rounded_period_days:.3f}")


if __name__ == "__main__":
    main()

