from pathlib import Path


STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"


def ganzhi(year: int) -> str:
    # 1984 is 甲子; this is only a calendrical consistency check.
    offset = year - 1984
    return STEMS[offset % 10] + BRANCHES[offset % 12]


FOUR_TRANSFORM_JI = {
    "甲": "太阳",
    "乙": "太阴",
    "丙": "廉贞",
    "丁": "巨门",
    "戊": "天机",
    "己": "文曲",
    "庚": "天同",
    "辛": "文昌",
    "壬": "武曲",
    "癸": "贪狼",
}


birth_year = 1880
traditional_age = 56
event_year = birth_year + traditional_age - 1
event_ganzhi = ganzhi(event_year)
annual_ji = FOUR_TRANSFORM_JI[event_ganzhi[0]]

assert ganzhi(birth_year) == "庚辰"
assert event_year == 1935
assert event_ganzhi == "乙亥"
assert annual_ji == "太阴"

rows = [
    [
        "斗数观测录命例",
        "陶律师庚辰五十六岁",
        str(birth_year),
        str(traditional_age),
        str(event_year),
        event_ganzhi,
        "流年太阴化忌",
        annual_ji,
        "一致",
        "操作见证A-；未明写通则",
    ]
]

out = Path("书籍/_民国流年干四化命例复核_20260830_codex.tsv")
header = [
    "来源",
    "原文年龄锚",
    "推定出生公年",
    "虚岁",
    "事件公年",
    "事件干支",
    "原文流年化曜",
    "乙干四化表应为化忌星",
    "复核",
    "证据边界",
]
out.write_text(
    "\t".join(header) + "\n" + "\n".join("\t".join(row) for row in rows) + "\n",
    encoding="utf-8",
)
print(f"event_year={event_year} ganzhi={event_ganzhi} annual_ji={annual_ji} match=1")
