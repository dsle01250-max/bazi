#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推75L：庚午元历里差系数的等效距离尺度；明史九万里负控。
只复算比例关系，不把古代道路里数冒充球面经度或具体历史测量。
作者：ChatGPT-Web (2026-11-07)
"""
from fractions import Fraction

DAY = Fraction(5230)
LI_TO_ANCIENT_DAY_PARTS = Fraction(4359, 100000)
GREGORIAN_MINUTES_PER_DAY = Fraction(1440)
MING_LI_PER_DEGREE = Fraction(250)  # 明史25：西洋说，非1220年庚午历参数


def old_parts(distance_li):
    return Fraction(distance_li) * LI_TO_ANCIENT_DAY_PARTS


def to_modern_minutes(old_day_parts):
    return old_day_parts * GREGORIAN_MINUTES_PER_DAY / DAY


def old_model_minutes(distance_li):
    return to_modern_minutes(old_parts(distance_li))


def old_implied_circle_li():
    """数学外推：使全昼夜恰等于1日的等效古里数。不是经实测的地球周长。"""
    return DAY / LI_TO_ANCIENT_DAY_PARTS


def degrees_to_longitude_minutes(degrees):
    return Fraction(degrees) * 4


def old_li_from_longitude_degrees(degrees):
    return degrees_to_longitude_minutes(degrees) / old_model_minutes(1)


def main():
    circle = old_implied_circle_li()
    assert circle == Fraction(523000000, 4359)
    assert abs(float(circle) - 119981.64716678137) < 1e-8

    assert abs(float(old_model_minutes(10000)) - 120.01835564053537) < 1e-9
    assert abs(float(old_model_minutes(20000)) - 240.03671128107075) < 1e-9
    assert abs(float(old_model_minutes(700)) - 8.401284894837476) < 1e-10
    assert abs(float(old_model_minutes(20000) / 18) - 13.335372848948375) < 1e-10

    # 1230年代庚午公式与后期《明史》“西洋说”：古里口径/地理假设均未证明同一。
    assert MING_LI_PER_DEGREE * 360 == 90000
    old_li_per_degree = circle / 360
    assert abs(float(old_li_per_degree) - 333.28235324105935) < 1e-10
    assert old_li_per_degree != MING_LI_PER_DEGREE

    city_angle = Fraction(2291, 1000)  # 今撒马尔罕—塔什干示例经度差；仅条件对照
    assert degrees_to_longitude_minutes(city_angle) == Fraction(2291, 250)
    hypothetical_li = old_li_from_longitude_degrees(city_angle)
    assert abs(float(hypothetical_li) - 763.549871275267) < 1e-9
    # 地点实际陆路里程、古里制和子午线模型不可由此反算为历史事实。

    print("E1 PASS | 庚午等效一日里数:", float(circle))
    print("E1 PASS | 庚午每现代经度等效古里:", float(old_li_per_degree))
    print("E1 PASS | 12万古里折算全日额外秒:", float((old_parts(120000) / DAY - 1) * 86400))
    print("E1 PASS | 1万/2万/700里对应分钟:",
          *(float(old_model_minutes(i)) for i in (10000, 20000, 700)))
    print("E1 PASS | 2万里入交输入里差/18的等效分钟:",
          float(old_model_minutes(20000) / 18))
    print("E1 PASS | 明史25西洋模型周长里:", MING_LI_PER_DEGREE * 360)
    print("E1 PASS | 现代两地2.291经度差折算古里(条件):", float(hypothetical_li))


if __name__ == "__main__":
    main()
