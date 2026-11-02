#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Reproducible date-label bridge between:
  A. Jiuzhi li epoch: Xianqing 2, second month day 1 = 657-03-20 Julian.
  B. Futian li external date anchor: Xianqing 5, 660-02-16 Julian,
     JDN 1962169, reported as Sunday by Nakayama via Yiengpruksawan 2018 p.392.

This script deliberately does NOT convert either calendar's native accumulated
day counter into the other's. It only bridges the normalized civil-date labels
through JDN, then checks relative 60-day and 7-day residues.

No third-party dependencies.
"""

from __future__ import annotations

import json
from dataclasses import dataclass


STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
SEXAGENARY = [
    STEMS[i % 10] + BRANCHES[i % 12]
    for i in range(60)
]

# The Jiuzhi order specified for remainders 1..6, with 0 wrapping to Moon.
SEVEN_LUMINARY_BY_REMAINDER = {
    0: "月",
    1: "火",
    2: "水",
    3: "木",
    4: "金",
    5: "土",
    6: "日",
}

WEEKDAYS_MONDAY_ZERO = (
    "星期一", "星期二", "星期三", "星期四", "星期五", "星期六", "星期日"
)


@dataclass(frozen=True)
class EpochDate:
    name: str
    calendar: str
    year: int
    month: int
    day: int
    source_role: str


def jdn_from_julian_date(year: int, month: int, day: int) -> int:
    """Integer JDN for a Julian-calendar date label."""
    a = (14 - month) // 12
    y = year + 4800 - a
    m = month + 12 * a - 3
    return day + (153 * m + 2) // 5 + 365 * y + y // 4 - 32083


def jdn_from_gregorian_date(year: int, month: int, day: int) -> int:
    """Integer JDN for a proleptic Gregorian date label."""
    a = (14 - month) // 12
    y = year + 4800 - a
    m = month + 12 * a - 3
    return (
        day + (153 * m + 2) // 5 + 365 * y + y // 4
        - y // 100 + y // 400 - 32045
    )


def gregorian_date_from_jdn(jdn: int) -> tuple[int, int, int]:
    """Convert integer JDN to a proleptic Gregorian date."""
    a = jdn + 32044
    b = (4 * a + 3) // 146097
    c = a - (146097 * b) // 4
    d = (4 * c + 3) // 1461
    e = c - (1461 * d) // 4
    m = (5 * e + 2) // 153
    day = e - (153 * m + 2) // 5 + 1
    month = m + 3 - 12 * (m // 10)
    year = 100 * b + d - 4800 + m // 10
    return year, month, day


def julian_date_from_jdn(jdn: int) -> tuple[int, int, int]:
    """Convert integer JDN to a Julian-calendar date."""
    c = jdn + 32082
    d = (4 * c + 3) // 1461
    e = c - (1461 * d) // 4
    m = (5 * e + 2) // 153
    day = e - (153 * m + 2) // 5 + 1
    month = m + 3 - 12 * (m // 10)
    year = d - 4800 + m // 10
    return year, month, day


def sexagenary_day_index_from_jdn(jdn: int) -> int:
    """
    External civil-date sexagenary check.
    Anchor: 2000-01-07 Gregorian is 甲子; index=(JDN+49) mod 60.
    This is NOT the native Jiuzhi accumulator's baseline formula.
    """
    return (jdn + 49) % 60


def sexagenary_day_from_jdn(jdn: int) -> str:
    return SEXAGENARY[sexagenary_day_index_from_jdn(jdn)]


def weekday_index_from_jdn(jdn: int) -> int:
    """Monday=0 ... Sunday=6."""
    return jdn % 7


def weekday_from_jdn(jdn: int) -> str:
    return WEEKDAYS_MONDAY_ZERO[weekday_index_from_jdn(jdn)]


def seven_luminary_from_elapsed_days(elapsed_days: int) -> str:
    """
    Relative seven-day sequence:
      0=Moon, 1=Mars, 2=Mercury, 3=Jupiter,
      4=Venus, 5=Saturn, 6=Sun.
    This checks the Jiuzhi relative sequence only; it does not assign a
    Futian-native accumulated-day counter.
    """
    return SEVEN_LUMINARY_BY_REMAINDER[elapsed_days % 7]


JIUZHI_657 = EpochDate(
    name="Jiuzhi li: Xianqing 2, second month day 1",
    calendar="Julian",
    year=657,
    month=3,
    day=20,
    source_role="primary-text epoch date label; dual Alexandria/Chang'an local-time reconstructions remain separate",
)

FUTIAN_660 = EpochDate(
    name="Futian li: Xianqing 5, Yushui epoch external date anchor",
    calendar="Julian",
    year=660,
    month=2,
    day=16,
    source_role="secondary absolute-date/JDN anchor; New History gives year + Yushui, not an exact instant",
)


def date_jdn(epoch: EpochDate) -> int:
    if epoch.calendar == "Julian":
        return jdn_from_julian_date(epoch.year, epoch.month, epoch.day)
    if epoch.calendar == "Gregorian":
        return jdn_from_gregorian_date(epoch.year, epoch.month, epoch.day)
    raise ValueError(f"Unsupported calendar: {epoch.calendar}")


def meeus_sun_mean_longitude(jd: float) -> float:
    """Meeus ch.25 mean geometric longitude of the Sun, degrees."""
    T = (jd - 2451545.0) / 36525.0
    return (280.46645 + 36000.76983 * T + 0.0003032 * T * T) % 360


def meeus_moon_mean_longitude(jd: float) -> float:
    """Meeus ch.47 mean longitude of the Moon, degrees."""
    T = (jd - 2451545.0) / 36525.0
    return (
        218.3164477
        + 481267.88123421 * T
        - 0.0015786 * T * T
        + T**3 / 538841
        - T**4 / 65194000
    ) % 360


def meeus_mean_elongation_wrapped(jd: float) -> float:
    return (
        meeus_moon_mean_longitude(jd)
        - meeus_sun_mean_longitude(jd)
        + 180
    ) % 360 - 180


def bisect_root(function, lower: float, upper: float, iterations: int = 100) -> float:
    f_lower = function(lower)
    f_upper = function(upper)
    if f_lower * f_upper >= 0:
        raise ValueError("Root is not bracketed")
    for _ in range(iterations):
        middle = (lower + upper) / 2
        f_middle = function(middle)
        if f_lower * f_middle <= 0:
            upper = middle
            f_upper = f_middle
        else:
            lower = middle
            f_lower = f_middle
    return (lower + upper) / 2


def jd_clock_hms(jd: float) -> tuple[int, int, float]:
    seconds = ((jd + 0.5) % 1) * 86400
    hour = int(seconds // 3600)
    minute = int((seconds % 3600) // 60)
    second = seconds - hour * 3600 - minute * 60
    return hour, minute, second


def meeus_mean_conjunction_657() -> tuple[float, tuple[int, int, float]]:
    """Mean-longitude conjunction near 657-03-20 Julian.

    The JD time scale remains unlabelled: the paper footnote does not state
    whether its displayed clock is TT, UT, or local mean time.
    """
    jd_midnight = jdn_from_julian_date(657, 3, 20) - 0.5
    jd_root = bisect_root(
        meeus_mean_elongation_wrapped,
        jd_midnight,
        jd_midnight + 1.0,
    )
    return jd_root, jd_clock_hms(jd_root)


def build_bridge_report() -> dict:
    jz_jdn = date_jdn(JIUZHI_657)
    ft_jdn = date_jdn(FUTIAN_660)

    elapsed = ft_jdn - jz_jdn
    inclusive_ordinal = elapsed + 1

    jz_gregorian = gregorian_date_from_jdn(jz_jdn)
    ft_gregorian = gregorian_date_from_jdn(ft_jdn)

    jz_ganzhi_index = sexagenary_day_index_from_jdn(jz_jdn)
    ft_ganzhi_index = sexagenary_day_index_from_jdn(ft_jdn)
    ganzhi_delta = (ft_ganzhi_index - jz_ganzhi_index) % 60

    mod60 = elapsed % 60
    mod7 = elapsed % 7

    report = {
        "jiuzhi_657": {
            "calendar_date": "657-03-20 Julian",
            "proleptic_gregorian": "-".join(map(str, jz_gregorian)),
            "jdn": jz_jdn,
            "external_sexagenary_day": SEXAGENARY[jz_ganzhi_index],
            "weekday": weekday_from_jdn(jz_jdn),
            "role": JIUZHI_657.source_role,
        },
        "futian_660": {
            "calendar_date": "660-02-16 Julian",
            "proleptic_gregorian": "-".join(map(str, ft_gregorian)),
            "jdn": ft_jdn,
            "external_sexagenary_day": SEXAGENARY[ft_ganzhi_index],
            "weekday": weekday_from_jdn(ft_jdn),
            "role": FUTIAN_660.source_role,
        },
        "absolute_date_label_bridge": {
            "elapsed_days": elapsed,
            "inclusive_ordinal_count": inclusive_ordinal,
            "elapsed_mod_60": mod60,
            "elapsed_mod_7": mod7,
            "seven_luminary_at_target_if_jz_epoch_is_zero": seven_luminary_from_elapsed_days(elapsed),
            "sexagenary_day_difference": ganzhi_delta,
            "warning": "JDN date-label bridge only; do not subtract native Jiuzhi and Futian accumulated counters.",
        },
        "meeus_657_mean_conjunction": {
            "jd": meeus_mean_conjunction_657()[0],
            "clock_hms": list(meeus_mean_conjunction_657()[1]),
            "time_scale": "unassigned JD input scale; not automatically UT, TT, or local mean time",
            "interpretation": "mean-longitude theoretical conjunction; not true DE431/Moshier conjunction",
        },
        "tests": "PASS",
    }

    # Date-label and calendar conversion canaries.
    assert jz_jdn == 1961106
    assert ft_jdn == 1962169
    assert jz_gregorian == (657, 3, 23)
    assert ft_gregorian == (660, 2, 19)
    assert julian_date_from_jdn(jz_jdn) == (657, 3, 20)
    assert julian_date_from_jdn(ft_jdn) == (660, 2, 16)

    # Relative date difference: 1063 elapsed, 1064 inclusive.
    assert elapsed == 1063
    assert inclusive_ordinal == 1064

    # Two modular checks.
    assert mod60 == 43
    assert mod7 == 6
    assert ganzhi_delta == mod60

    # Independent external date-label checks.
    assert SEXAGENARY[jz_ganzhi_index] == "己未"
    assert SEXAGENARY[ft_ganzhi_index] == "壬寅"
    assert weekday_from_jdn(jz_jdn) == "星期一"
    assert weekday_from_jdn(ft_jdn) == "星期日"

    # Independent reproduction of paper footnote 14:33:28 using Meeus ch.25/47.
    mean_jd, mean_clock = meeus_mean_conjunction_657()
    mean_seconds = mean_clock[0] * 3600 + mean_clock[1] * 60 + mean_clock[2]
    target_seconds = 14 * 3600 + 33 * 60 + 28
    assert abs(mean_jd - 1961106.106572995) < 1e-9
    assert abs(mean_seconds - target_seconds) < 0.2

    # User-specified Jiuzhi seven-luminary order.
    assert seven_luminary_from_elapsed_days(0) == "月"
    assert seven_luminary_from_elapsed_days(1) == "火"
    assert seven_luminary_from_elapsed_days(2) == "水"
    assert seven_luminary_from_elapsed_days(3) == "木"
    assert seven_luminary_from_elapsed_days(4) == "金"
    assert seven_luminary_from_elapsed_days(5) == "土"
    assert seven_luminary_from_elapsed_days(6) == "日"
    assert seven_luminary_from_elapsed_days(elapsed) == "日"

    return report


def main() -> None:
    print(json.dumps(build_bridge_report(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
