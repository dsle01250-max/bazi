#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推149L：卷77春后晨昏阈值符号负控。
仅验证明确写出的数学候选：并非宋廷原始计算全算法。
"""
from fractions import Fraction as F

D = F(12030)
THREE_QUARTERS = 3 * D / 4
H_PRINT_1116 = F("9720.025020")  # 148L全年H1的近似输出；非史证天象时刻
H_MATH_1790 = H_PRINT_1116 - 674

def message(x):
    """卷77晷漏消息数的有条件量纲展开：x为百进位日及分。"""
    a = 7 * x * x * 100 / F(9703)
    return a + a * (F(1203, 2) - a) / 2670

def sunrise_spring_plus(x):
    # 卷77: 春分后加2100又1/4、昏明分300又3/4
    return F(8401, 4) + message(x) + F(1203, 4)

def sunrise_autumn_sub(x):
    # 对原文另一季节支“减3308又1/4”的方向作条件解释
    return F(13233, 4) - message(x) + F(1203, 4)

def threshold(delta):
    # 以“春分日出分-当日日出分”为差的候选释义
    return THREE_QUARTERS - delta / 3

def advances(h, delta):
    return h >= threshold(delta)

def test():
    assert THREE_QUARTERS == F(18045, 2)
    assert H_PRINT_1116 > H_MATH_1790 > THREE_QUARTERS
    # 要1116进、1790不进，差额的严格数学区间（上端开）
    delta_low = 3 * (THREE_QUARTERS - H_PRINT_1116)
    delta_high = 3 * (THREE_QUARTERS - H_MATH_1790)
    assert delta_low == F("-2092.575060")
    assert delta_high == F("-70.575060")
    assert delta_low < delta_high < 0
    spring_x = F(9131, 100)  # 春分附近的一象91日31分：示意量纲展开
    for summer_x in (F(0), F("1.586"), F(3), F(10)):
        summer_rise = sunrise_spring_plus(summer_x)
        # 两种春分边界支解释均不改变晨分差的正号
        for spring_rise in (sunrise_spring_plus(spring_x),
                            sunrise_autumn_sub(spring_x)):
            delta = spring_rise - summer_rise
            assert delta > 0
            assert advances(H_PRINT_1116, delta)
            assert advances(H_MATH_1790, delta)
    delta = sunrise_spring_plus(spring_x) - sunrise_spring_plus(F("1.586"))
    assert F(600) < delta < F(602)
    print("PASS: delta_flip_interval =", float(delta_low), float(delta_high))
    print("PASS: illustrated delta =", float(delta),
          "spring_threshold =", float(threshold(delta)))
    print("PASS: both 1116/1790 advance under the stated conditional semantics")
    print("CAUTION: x=1.586 is illustrative; daily 定积日/舍位/古本字未复原")

if __name__ == "__main__":
    test()
