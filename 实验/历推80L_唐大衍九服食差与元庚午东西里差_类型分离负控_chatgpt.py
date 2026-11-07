#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推80L：一行九服食差与庚午东西里差的【算子类型】负控。
标准库、无网络；只模拟“两个算法的地理自变量能否相同”，
绝不伪称已复原《大衍历》九服逐气食差的全部古率，或真实古里/经度。
作者：ChatGPT-Web，2026-11-07。
"""
from dataclasses import dataclass
from fractions import Fraction
import math

# 由《旧唐书》34《大衍历经》以及《新唐书》志28下：
# 求九服所在食差，先测当地二至与春秋分的日中晷长短，
# 将其与阳城同影日的食差相配，再逐气插值。
# 该【子程序】文本不接收两地的东西里程，不能当作经度时差算子。
TANG_NINE_REGIONS = {
    "type": "local_eclipse_correction",
    "observables": ("local_noon_gnomon_shadow", "solstice_equinox", "Yangcheng_daily_shadow_table"),
    "requires_east_west_distance": False,
    "returns": "regional_eclipse_correction",
}
# 由《元史》56《求朔弦望中日》，日法=5230：
YUAN_GENGWU = {
    "type": "east_west_clock_offset",
    "observables": ("relative_east_west_li", "coefficient_4359_over_100000", "day_method_5230"),
    "requires_east_west_distance": True,
    "returns": "intermediate_lunar_phase_small_remainder",
}
INDIAN_ZODIAC_QUOTE = {
    "type": "attributed_foreign_categorical_rule",
    "attestation": "Jiu Tang Shu 34: 按天竺僧俱摩羅所傳斷日蝕法；天竺所云十二宮即中國十二次；郁車宮即降婁之次",
    "returns": "eclipse_yes_no_ruling",
    "does_not_prove": "coefficient_4359_over_100000_foreign_transfer",
}

def noon_shadow_units(lat_deg, declination_deg):
    """理想球面太阳午中单位圭表影长：cot(h)，对经度无直接自变量。"""
    lat, dec = math.radians(lat_deg), math.radians(declination_deg)
    sin_h = math.sin(lat)*math.sin(dec)+math.cos(lat)*math.cos(dec)
    alt = math.asin(max(-1.0, min(1.0, sin_h)))
    assert alt > 0, "日中太阳需高于地平"
    return 1/math.tan(alt)

def yuan_li_to_minutes(li):
    """历法古分→现代分钟，仅数学换算；古里制/实际两城里程皆未知。"""
    parts = Fraction(li)*Fraction(4359, 100000)
    return parts*Fraction(1440, 5230)

def mean_solar_minutes_for_longitude(lon_difference_deg):
    """现代理想均匀经度钟的几何对照，并非元代确知30度。"""
    return Fraction(lon_difference_deg)*4

def main():
    assert TANG_NINE_REGIONS["requires_east_west_distance"] is False
    assert YUAN_GENGWU["requires_east_west_distance"] is True
    assert TANG_NINE_REGIONS["type"] != YUAN_GENGWU["type"]
    assert INDIAN_ZODIAC_QUOTE["type"] != YUAN_GENGWU["type"]

    # 两座城市纬度与同一季节赤纬相同，东西经度分别0°、30°：
    # 午中晷影相同，但当代简化地方时间差严格为120分钟。
    for lat in (0, 20, 40, 55):
        for dec in (-23.44, 0, 23.44):
            west_shadow = noon_shadow_units(lat, dec)
            east_shadow = noon_shadow_units(lat, dec)
            assert abs(west_shadow - east_shadow) < 1e-14
    assert mean_solar_minutes_for_longitude(30) == 120

    # 《元史》原系数以假设10000古里算，数值碰巧约2小时：
    yuan_10000 = yuan_li_to_minutes(10000)
    assert yuan_10000 == Fraction(4359*1440, 10*5230)
    diff_seconds = (yuan_10000 - mean_solar_minutes_for_longitude(30))*60
    assert 1 < diff_seconds < Fraction(6,5)
    print("PASS: tangent case 4 latitudes x 3 seasons: 9服午中影条件与东西经度差可分离")
    print("PASS: hypothetical 30 degrees -> ideal 120 minutes")
    print("PASS: hypothetical 10000 ancient li ->",float(yuan_10000),"minutes")
    print("PASS: difference is",float(diff_seconds),"seconds")
    print("PROVED: two quoted subroutines do not have the same geographic inputs.")
    print("NOT PROVED: Yixing had no other longitude ideas; Yuan inherited no concept.")
    print("NOT PROVED: native/global priority or transmission of 4359 coefficient.")
    print("OPEN: Kyoto Ming Yuan Shi 56 solar/lunar original glyphs and plate centres 0/2;")
    print("      NLC copper-print 113 vol39 two original glyphs 0/2; downloads blocked.")

if __name__ == "__main__":
    main()
