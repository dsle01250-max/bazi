from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"

COMPONENTS = {
    "子": ("癸",), "丑": ("己", "癸", "辛"), "寅": ("甲", "丙", "戊"),
    "卯": ("乙",), "辰": ("戊", "乙", "癸"), "巳": ("丙", "戊", "庚"),
    "午": ("丁", "己"), "未": ("己", "丁", "乙"), "申": ("庚", "壬", "戊"),
    "酉": ("辛",), "戌": ("戊", "辛", "丁"), "亥": ("壬", "甲"),
}

# B臂：渊海ch061。每月必须严格闭合30日。
B_SEGMENTS = {
    "子": ((10, "壬"), (20, "癸")),
    "丑": ((9, "癸"), (3, "辛"), (18, "己")),
    "寅": ((7, "戊"), (7, "丙"), (16, "甲")),
    "卯": ((10, "甲"), (20, "乙")),
    "辰": ((9, "乙"), (3, "癸"), (18, "戊")),
    "巳": ((5, "戊"), (9, "庚"), (16, "丙")),
    "午": ((10, "丙"), (9, "己"), (11, "丁")),
    "未": ((9, "丁"), (3, "乙"), (18, "己")),
    "申": ((7, "己"), (3, "戊"), (3, "壬"), (17, "庚")),
    "酉": ((10, "庚"), (20, "辛")),
    "戌": ((9, "辛"), (3, "丁"), (18, "戊")),
    "亥": ((7, "戊"), (5, "甲"), (18, "壬")),
}

# C臂：渊海ch060。只录当前文本可不补字、不补日数而闭合30日者。
C_SEGMENTS = {
    "寅": ((23, "丙"), (7, "甲")),
    "戌": ((7, "辛"), (8, "丁"), (15, "己")),
    "亥": ((7, "癸"), (15, "壬"), (8, "甲")),
}

C_GAPS = {
    "子": "冬至后癸水未给日数",
    "丑": "7癸+8辛+10己仅25日",
    "卯": "惊蛰句‘乙木未用事’无替代主气与日数",
    "辰": "10乙+8癸后戊土段边界不闭合",
    "巳": "立夏戊、小满丙均未给完整日数",
    "午": "芒种/夏至火土角色与日数不闭合",
    "未": "10丁+3乙+3己+10己仅26日",
    "申": "10壬+15庚仅25日",
    "酉": "7庚+8辛仅覆盖白露半月，秋分半月缺句",
}


def expand(segments: tuple[tuple[int, str], ...]) -> list[str]:
    assert sum(days for days, _ in segments) == 30
    return [stem for days, stem in segments for _ in range(days)]


def validate_sources() -> None:
    ch060 = (ROOT / "书籍/渊海子平（全本）/ch060.txt").read_text(encoding="utf-8")
    ch061 = (ROOT / "书籍/渊海子平（全本）/ch061.txt").read_text(encoding="utf-8")
    for needle in ("立春念三丙火用", "寒露七日辛金管", "立冬七日癸水旺"):
        assert needle in ch060
    for needle in ("寅宫戊丙各七朝", "戌宫九日辛金盛", "亥宫七戊五日甲"):
        assert needle in ch061


def main() -> None:
    validate_sources()
    assert set(C_SEGMENTS) | set(C_GAPS) == set(BRANCHES)
    assert set(C_SEGMENTS).isdisjoint(C_GAPS)
    for segments in B_SEGMENTS.values():
        assert len(expand(segments)) == 30
    for segments in C_SEGMENTS.values():
        assert len(expand(segments)) == 30

    rows = []
    comparable = disagreements = 0
    month_summary = []
    for branch in BRANCHES:
        b = expand(B_SEGMENTS[branch])
        c = expand(C_SEGMENTS[branch]) if branch in C_SEGMENTS else [""] * 30
        month_disagree = 0
        for day in range(1, 31):
            if c[day - 1]:
                comparable += 1
                different = b[day - 1] != c[day - 1]
                disagreements += int(different)
                month_disagree += int(different)
                verdict = "different" if different else "same"
                c_status = "executable"
            else:
                verdict = "not_comparable"
                c_status = C_GAPS[branch]
            rows.append((branch, day, "|".join(COMPONENTS[branch]), "no_forced_leader", b[day - 1], c[day - 1], c_status, verdict))
        month_summary.append((branch, "yes" if branch in C_SEGMENTS else "no", 30 if branch in C_SEGMENTS else 0, month_disagree if branch in C_SEGMENTS else "", f"{month_disagree / 30:.6f}" if branch in C_SEGMENTS else "", C_GAPS.get(branch, "")))

    assert comparable == 90
    assert disagreements == 56
    assert rows[60 + 6][4:6] == ("戊", "丙")  # 寅第7日：B戊/C丙
    assert rows[60 + 7][4:6] == ("丙", "丙")  # 寅第8日：两表同为丙

    detail = ROOT / "书籍/_司令分日三臂360格_20260830_codex.tsv"
    with detail.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(("月支", "节后日序", "A不分日_成分集合", "A主气", "B节气歌主气", "C暗藏总诀主气", "C可执行状态", "B_C比较"))
        writer.writerows(rows)

    summary = ROOT / "书籍/_司令分日三臂月级摘要_20260830_codex.tsv"
    with summary.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(("月支", "C可闭合", "B_C可比格", "B_C不同格", "不同率", "不可闭合原因"))
        writer.writerows(month_summary)
        writer.writerow(("合计", "3/12", comparable, disagreements, f"{disagreements / comparable:.6f}", "描述统计；不外推到不可执行月份"))
    print(f"grid=360 C_executable_months=3 comparable={comparable} different={disagreements} rate={disagreements/comparable:.3%}")


if __name__ == "__main__":
    main()
