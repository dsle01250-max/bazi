"""Recompute the Hongwu-Jiazi solar apogee from Qizheng Tuibu table 2."""

import csv
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TABLE = ROOT / "书籍" / "七政推步" / "最高行度最小转录_20260831_codex.tsv"
UNITS_PER_SECOND = 60
SECONDS_PER_DEGREE = 60 * 60
DEGREES_PER_PALACE = 30


@dataclass(frozen=True)
class Sexagesimal:
    palace: int
    degree: int
    minute: int
    second: int
    micro: int = 0

    def scalar_micro(self) -> int:
        return (((self.palace * DEGREES_PER_PALACE + self.degree) * 60 + self.minute) * 60 + self.second) * 60 + self.micro

    @classmethod
    def from_scalar_micro(cls, value: int) -> "Sexagesimal":
        seconds, micro = divmod(value, 60)
        degrees, second = divmod(seconds, 60)
        total_degrees, minute = divmod(degrees, 60)
        palace, degree = divmod(total_degrees, DEGREES_PER_PALACE)
        return cls(palace % 12, degree, minute, second, micro)

    def __add__(self, other: "Sexagesimal") -> "Sexagesimal":
        return self.from_scalar_micro(self.scalar_micro() + other.scalar_micro())


def load_table() -> dict[tuple[str, int], Sexagesimal]:
    result = {}
    with TABLE.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            key = (row["分表"], int(row["键"]))
            assert key not in result
            result[key] = Sexagesimal(*(int(row[field]) for field in ("宫", "度", "分", "秒", "微")))
    return result


def main() -> None:
    table = load_table()
    assert len(table) == 60
    assert len([key for key in table if key[0] == "总年"]) == 30
    assert len([key for key in table if key[0] == "零年"]) == 30

    # The prose says 786 accumulated years minus one gives 785 full years.
    total = table[("总年", 780)] + table[("零年", 5)]
    assert total == Sexagesimal(0, 2, 1, 18, 0)

    measured_solar_apogee = Sexagesimal(2, 29, 21, 0, 0)
    hongwu_jiazi_aries_day1 = measured_solar_apogee + total
    assert hongwu_jiazi_aries_day1 == Sexagesimal(3, 1, 22, 18, 0)

    # Canary uses the same arithmetic path and must flip if the zero-year key is wrong.
    wrong = measured_solar_apogee + table[("总年", 780)] + table[("零年", 6)]
    assert wrong != hongwu_jiazi_aries_day1
    print("PASS rows=60 full_years=785 total=(0,2,1,18,0) result=(3,1,22,18,0)")


if __name__ == "__main__":
    main()
