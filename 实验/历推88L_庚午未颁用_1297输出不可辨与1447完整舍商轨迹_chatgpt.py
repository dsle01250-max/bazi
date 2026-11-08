#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推88L：庚午未颁用导致官方历日归属负控；1297舍位政策的可观察性；
1447《交食推步法·假令下》完整“入转→迟疾→加减差→定望”正例。

标准库 Fraction；模型年1297是61L的【条件反事实】而非有档案证明的官历。
作者：ChatGPT-Web，2026-11-08。source/claims：同轮研究备忘。
该脚本不能证明元庚午朓朒除商的历史舍位规则。
"""
from fractions import Fraction as F

DAY = 5230
MEAN_1297 = F(77460911958705, 2)    # 冻结61L：1297-10-02儒略条件均望
TURN_YUAN = F("144110.60206")
SOLAR_61L = F("-895.5708116220522") # 仅截到旧61L显示数位；不得重拟合
X_MEAN = F("50.84138")               # 中望入转第6日的日内古分

def floor_f(x):
    return x.numerator // x.denominator

def nearest_f(x):
    return floor_f(x + F(1, 2))

def quantize_positive(x, scale, policy):
    assert x >= 0 and scale > 0
    scaled = x*scale
    return F((floor_f if policy == "floor" else nearest_f)(scaled), scale)

def one_moon_c(scale=None, policy="floor"):
    # 该轮只量化【第6日每日益141乘小余/5230】，其它古率不变。
    q=F(141)*X_MEAN/DAY
    return F(1968) + (q if scale is None else quantize_positive(q, scale, policy))

def time_part(c):
    return (MEAN_1297 + SOLAR_61L - c) % DAY

def output_bin(v, subdivisions):
    """只作均匀时间网格的数学观测箱，不对应经原籍核实的元代时制。"""
    return floor_f(F(v)*subdivisions / DAY)

def boundary_margin(v, subdivisions):
    width=F(DAY, subdivisions)
    index=floor_f(v/width)
    return min(v-index*width, (index+1)*width-v)

def test_non_identifiability():
    assert MEAN_1297 % TURN_YUAN == F("26200.84138")
    exact_c=one_moon_c()
    assert abs(float(exact_c)-1969.3706758279159)<1e-12
    options={
        "EXACT": exact_c,
        "INT_FLOOR": one_moon_c(1,"floor"),
        "INT_NEAREST": one_moon_c(1,"nearest"),
        "SEC_FLOOR": one_moon_c(10000,"floor"),
        "SEC_NEAREST": one_moon_c(10000,"nearest"),
        "MICRO_FLOOR": one_moon_c(1000000,"floor"),
        "MICRO_NEAREST": one_moon_c(1000000,"nearest")
    }
    assert options["INT_FLOOR"]==options["INT_NEAREST"]==1969
    expected=F("1497.558512550032")
    reference=time_part(exact_c)
    assert abs(float(reference-expected))<1e-11
    daily_indices={floor_f((MEAN_1297 + SOLAR_61L - c)/DAY) for c in options.values()}
    assert len(daily_indices)==1

    for subdivisions,expected_bin in ((12,3),(100,28)):
        bins={output_bin(time_part(c),subdivisions) for c in options.values()}
        assert bins=={expected_bin}
        margin=boundary_margin(reference,subdivisions)
        assert margin > F(1)  # 高于每一步 ≤1 古分的政策差
        print(f"OUTPUT GRID {subdivisions}: same bin={expected_bin};",
              "margin ancient parts",float(margin),
              "modern minutes",float(margin*F(1440,DAY)))
    day_margin=boundary_margin(reference,1)
    assert day_margin>F(1)
    assert abs(float(day_margin)-1497.558512550032)<1e-10
    assert {floor_f(time_part(c)) for c in options.values()}=={1497}
    assert {nearest_f(time_part(c)) for c in options.values()}=={1498}
    print("OUTPUT same arithmetic date; floor-to-one-ancient-part=1497; nearest=1498.")
    print("OUTPUT arithmetic midnight margin:",float(day_margin),"ancient parts")
    for name,c in options.items():
        t=time_part(c)
        diff=(exact_c-c)*F(86400,DAY)
        print("MODEL",name,"moon_朓朒",float(c),"time-part",float(t),
              "one-step seconds difference",float(diff))

    # 一个纯合成的近边界负控：并不移动真实历元或史料地理零点。
    # 29/100天处小余=1516.7，冻结真实小余离此仍19.141...古分。
    artificial_shift=F(19)
    boundary=F(29*DAY,100)
    assert reference+artificial_shift<boundary
    assert time_part(options["INT_FLOOR"])+artificial_shift>boundary
    assert output_bin(reference+artificial_shift,100)==28
    assert output_bin(time_part(options["INT_FLOOR"])+artificial_shift,100)==29
    print("NEGATIVE CONTROL: +19 synthetic ancient parts causes ke-bin flip",
          "28→29. This is NOT a historical longitude or calendar correction.")
    print("NOT PROVED: Sunrise/sunset-dependent ancient calendar day or any real 1297 official time.")
    print("NOT PROVED: single stage quantum identifies all subsequent classical rounding.")

def test_1447_trace():
    """另一授时/大统相关15世纪传统的史书阳性中间轨迹，不能代元初算法。"""
    # 原文〈缩加分20.5320、缩积23670.9991〉；万约为度，输出六位
    angular_raw = (F("20.5320")+F("23670.9991"))/10000
    assert angular_raw == F("2.36915311")
    angular_stage=quantize_positive(angular_raw,1000000,"floor")
    assert angular_stage==F("2.369153")

    # 1447入转→迟疾差是另一运算链，实际文献列出逐级值：
    anomaly_input=F("5.9735555")
    moon_late_early=F("5.345510")
    assert anomaly_input<F("13.7773")
    combined=angular_stage+moon_late_early
    assert combined==F("7.714663")
    factor=F("820.08")
    divisor=F("1.115446")-F("0.082008")
    assert divisor==F("1.033438")
    numerator=combined*factor
    assert numerator==F("6326.64083304")
    unrounded_adjustment=numerator/divisor
    ancient_quoted_adjustment=F("6121.93")
    assert ancient_quoted_adjustment < unrounded_adjustment < F("6121.94")
    assert quantize_positive(unrounded_adjustment,100,"floor")==ancient_quoted_adjustment
    assert quantize_positive(unrounded_adjustment,100,"nearest")==F("6121.94")
    mean_full=F("11.2336555")
    precise_event=mean_full-ancient_quoted_adjustment/10000
    assert precise_event==F("10.6214625")
    directly_rounded=mean_full-unrounded_adjustment/10000
    print("1447 HISTORICAL trace angular =",angular_raw,"→",angular_stage)
    print("1447 HISTORICAL trace 经望入转=",anomaly_input,
          "疾差=",moon_late_early)
    print("1447 HISTORICAL trace unrounded 加减差=",float(unrounded_adjustment),
          "quoted=",ancient_quoted_adjustment,
          "not nearest",F("6121.94"))
    print("1447 HISTORICAL trace 经望=",mean_full,
          "→定望=",precise_event)
    print("1447 conditional accumulated truncation imprint on final time (SI sec)=",
          float((precise_event-directly_rounded)*86400))
    # Hypothesis controls: modifying precisely this 1447 step changes output
    # by one 1/10000 day fraction = 0.0864 modern seconds.
    if_nearest=mean_full-F("6121.94")/10000
    assert if_nearest==F("10.6214615")
    assert precise_event-if_nearest==F("0.000001")
    print("CAUTION: 1447 uses day method=10000, not Yuan 5230,");
    print("and angular-degree precision does NOT license Yuan lunar correction precision.")

if __name__=="__main__":
    test_non_identifiability()
    test_1447_trace()
    print("PASS mathematical observability and 1447 worked trace")
    print("OPEN: Yuan Gengwu 1220 朓朒 merchant original full stage quotient / archaic imprint")
