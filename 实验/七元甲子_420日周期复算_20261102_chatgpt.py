#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
七元甲子 420 日周期复算
Source basis:
- Isahaya, B18097 thesis, pp.113-115: P.4071 "己巳日房日兔", 28-lodge table,
  LCM(28,60)=420 and 60-day yuan.
- Peng Xiangqian & Li Xiaoyu (2009), pp.52-56: Xixia 1171 calendar month starts.
- Tang Chen (2020), Digital Humanities: 1350 Shoushi calendar fragment, 甲寅胃 -> 甲子翼.

All indices are zero-based internally; displayed cycle day is one-based.
The first 甲子 of the first yuan is anchored to 虚日鼠.
"""

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
SEXAGENARY = [
    STEMS[i % 10] + BRANCHES[i % 12]
    for i in range(60)
]

# Seven-Yuan table order, a rotation of the canonical 28-lodge sequence
# beginning at 虚. Luminary order repeats 日/月/火/水/木/金/土.
LODGES = [
    "虚", "危", "室", "壁", "奎", "娄", "胃", "昴",
    "毕", "觜", "参", "井", "鬼", "柳", "星", "张",
    "翼", "轸", "角", "亢", "氐", "房", "心", "尾",
    "箕", "斗", "牛", "女",
]
LUMINARIES = ["日", "月", "火", "水", "木", "金", "土"] * 4
ANIMALS = [
    "鼠", "燕", "猪", "猿", "狼", "狗", "雉", "鸡",
    "鸦", "猴", "猿", "犴", "羊", "獐", "马", "鹿",
    "蛇", "蚯蚓", "蛟", "龙", "貉", "兔", "狐", "虎",
    "豹", "獬", "牛", "蝠",
]

assert len(SEXAGENARY) == 60
assert len(LODGES) == len(LUMINARIES) == len(ANIMALS) == 28
assert LODGES[21] == "房" and LUMINARIES[21] == "日" and ANIMALS[21] == "兔"


def day_at(n: int) -> dict:
    """Return the combined 420-day state at zero-based cycle index n."""
    n %= 420
    lodge_i = n % 28
    sex_i = n % 60
    return {
        "n0": n,
        "cycle_day": n + 1,
        "yuan": n // 60 + 1,
        "day_in_yuan": n % 60 + 1,
        "ganzhi": SEXAGENARY[sex_i],
        "lodge": LODGES[lodge_i],
        "luminary": LUMINARIES[lodge_i],
        "animal": ANIMALS[lodge_i],
    }


def solve_pair(ganzhi: str, lodge: str) -> dict:
    """
    Solve n (mod 420) from:
        n = sexagenary_index (mod 60)
        n = lodge_index (mod 28)

    Since gcd(60,28)=4, a valid pair must satisfy
        (lodge_index - sexagenary_index) % 4 == 0.
    With n=a+60k and 60 == 4 (mod 28), k is uniquely fixed mod 7.
    """
    a = SEXAGENARY.index(ganzhi)
    b = LODGES.index(lodge)
    if (b - a) % 4:
        raise ValueError(
            f"incompatible 60/28 phase: {ganzhi} + {lodge} "
            f"(indices {a}, {b}; difference not divisible by 4)"
        )
    k = ((b - a) // 4) % 7
    n = (a + 60 * k) % 420
    result = day_at(n)
    assert result["ganzhi"] == ganzhi
    assert result["lodge"] == lodge
    return result


def yuan_starts() -> list[dict]:
    return [day_at(60 * i) for i in range(7)]


def verify_xixia_1171() -> list[dict]:
    # Peng & Li 2009, pp.52-54. June's lodge is reconstructed by the authors
    # from July's 參宿 and the 30-day big month; it is not a clear preserved glyph.
    rows = [
        ("六月", "甲辰", "毕", 30, "inferred"),
        ("七月", "甲戌", "参", 29, "direct"),
        ("八月", "癸卯", "井", 29, "direct"),
        ("九月", "壬申", "鬼", 30, "direct"),
        ("十月", "壬寅", "星", 29, "direct"),
        ("十一月", "辛未", "张", 30, "direct"),
        ("腊月", "辛丑", "轸", None, "direct"),
    ]
    out = []
    for i, (month, gz, lodge, length, status) in enumerate(rows):
        state = solve_pair(gz, lodge)
        out.append({
            "month": month,
            "ganzhi": gz,
            "lodge": lodge,
            "month_length_to_next": length,
            "source_status": status,
            **state,
        })
        if i and rows[i - 1][3] is not None:
            prev = out[i - 1]
            assert (state["n0"] - prev["n0"]) % 420 == prev["month_length_to_next"]
    return out


def verify_p4071() -> dict:
    # P.4071: 庚寅年丙戌月己巳日房日兔申时生
    state = solve_pair("己巳", "房")
    assert state["n0"] == 245
    assert state["yuan"] == 5 and state["day_in_yuan"] == 6
    return state


def verify_yuan_1350() -> tuple[dict, dict]:
    # Tang Chen 2020 reports a Shoushi-calendar fragment:
    # 1350-06-05 甲寅日值胃宿; ten days later is 甲子翼宿.
    start = solve_pair("甲寅", "胃")
    after_ten = day_at(start["n0"] + 10)
    assert start["n0"] == 230
    assert after_ten["ganzhi"] == "甲子"
    assert after_ten["lodge"] == "翼"
    assert after_ten["yuan"] == 5 and after_ten["day_in_yuan"] == 1
    return start, after_ten


def jdn_gregorian(y: int, m: int, d: int) -> int:
    """Integer Julian Day Number for a proleptic Gregorian date."""
    a = (14 - m) // 12
    y2 = y + 4800 - a
    m2 = m + 12 * a - 3
    return d + (153 * m2 + 2) // 5 + 365 * y2 + y2 // 4 - y2 // 100 + y2 // 400 - 32045


def jdn_julian(y: int, m: int, d: int) -> int:
    """Integer Julian Day Number for a Julian-calendar date label."""
    a = (14 - m) // 12
    y2 = y + 4800 - a
    m2 = m + 12 * a - 3
    return d + (153 * m2 + 2) // 5 + 365 * y2 + y2 // 4 - 32083


def julian_from_jdn(jdn: int) -> tuple[int, int, int]:
    """Convert integer JDN to a Julian-calendar date."""
    c = jdn + 32082
    d = (4 * c + 3) // 1461
    e = c - (1461 * d) // 4
    m = (5 * e + 2) // 153
    day = e - (153 * m + 2) // 5 + 1
    month = m + 3 - 12 * (m // 10)
    year = d - 4800 + (m // 10)
    return year, month, day


def sexagenary_day_from_jdn(jdn: int) -> str:
    """
    Sexagenary day from JDN. Anchor: 2000-01-07 Gregorian is 甲子;
    therefore the zero-based index is (JDN + 49) mod 60.
    """
    return SEXAGENARY[(jdn + 49) % 60]


def verify_fu_tian_epoch() -> dict:
    # The Japanese manuscripts agree on the epoch year (Gengshen / 660),
    # but their day counts differ by one day after checking original day pillars:
    # 1113 record implies 660-02-14 Julian; 1268 record implies 660-02-15.
    # Use the 1268-derived date as a working anchor only, not as a settled fact.
    # Neither exact day has yet been read directly from a surviving Fu Tian li original.
    epoch_1268_anchor = jdn_julian(660, 2, 15)
    assert epoch_1268_anchor == jdn_gregorian(660, 2, 18)

    # Niu (2015), pp.413-414 transcribes the 1113 horoscope as:
    # 天永三年壬辰十二月廿五日戊申时丑...
    # Its day pillar 戊申 matches 1113-01-14 Julian, not 01-15.
    first_niu_date = jdn_julian(1113, 1, 14)
    first_kotyk_yano_date = jdn_julian(1113, 1, 15)

    # Niu (2015) transcribes the 1268 horoscope as:
    # 文永五年戊辰六月己未廿六日丙午时亥...
    # 己未 is the month stem-branch; 丙午 is the day pillar.
    second_niu_date = jdn_julian(1268, 8, 6)

    first_niu_elapsed = first_niu_date - epoch_1268_anchor
    first_kotyk_yano_elapsed = first_kotyk_yano_date - epoch_1268_anchor
    second_niu_elapsed = second_niu_date - epoch_1268_anchor

    # Back-solve the epoch from each manuscript's reported accumulated days.
    epoch_implied_1113 = first_niu_date - 165428
    epoch_implied_1268 = second_niu_date - 222245

    # The 1094-01-19 date is a proleptic-Gregorian new-moon date in the
    # Song-Liao-Jin-Yuan comparison table. It is only a conditional candidate
    # for Isahaya's reported 1094 Xia-calendar date, not the manuscript value.
    xixia_1094_candidate_feb15 = jdn_gregorian(1094, 1, 19) - jdn_gregorian(660, 2, 18)
    xixia_1094_candidate_feb14 = jdn_gregorian(1094, 1, 19) - jdn_gregorian(660, 2, 17)

    assert sexagenary_day_from_jdn(first_niu_date) == "戊申"
    assert sexagenary_day_from_jdn(first_kotyk_yano_date) == "己酉"
    assert sexagenary_day_from_jdn(second_niu_date) == "丙午"
    assert first_niu_elapsed == 165427  # 1 short of the transcribed 165,428
    assert first_kotyk_yano_elapsed == 165428  # but day pillar is wrong
    assert second_niu_elapsed == 222245
    assert julian_from_jdn(epoch_implied_1113) == (660, 2, 14)
    assert julian_from_jdn(epoch_implied_1268) == (660, 2, 15)
    assert xixia_1094_candidate_feb15 == 158486
    assert xixia_1094_candidate_feb14 == 158487

    return {
        "epoch_working_anchor_from_1268": "660-02-15 Julian == 660-02-18 proleptic Gregorian",
        "1113-01-14 Julian day pillar": sexagenary_day_from_jdn(first_niu_date),
        "1113-01-14 elapsed vs working anchor": first_niu_elapsed,
        "1113-01-15 Julian day pillar (Kotyk/Yano)": sexagenary_day_from_jdn(first_kotyk_yano_date),
        "1113-01-15 elapsed vs working anchor": first_kotyk_yano_elapsed,
        "1113 implied epoch from original 戊申 date + 165,428": julian_from_jdn(epoch_implied_1113),
        "1268-08-06 Julian day pillar": sexagenary_day_from_jdn(second_niu_date),
        "1268-08-06 elapsed vs working anchor": second_niu_elapsed,
        "1268 implied epoch from 丙午 date + 222,245": julian_from_jdn(epoch_implied_1268),
        "1094-01-19 Gregorian candidate if epoch is 660-02-15 Julian": xixia_1094_candidate_feb15,
        "1094-01-19 Gregorian candidate if epoch is 660-02-14 Julian": xixia_1094_candidate_feb14,
    }


def main() -> None:
    print("Seven-Yuan starts:")
    for s in yuan_starts():
        print(s)
    print("\nP.4071:")
    print(verify_p4071())
    print("\nXixia 1171 month-starts:")
    for row in verify_xixia_1171():
        print(row)
    print("\nYuan 1350:")
    for row in verify_yuan_1350():
        print(row)
    print("\nFu Tian epoch cross-checks:")
    print(verify_fu_tian_epoch())
    print("\nPASS")


if __name__ == "__main__":
    main()
