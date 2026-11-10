#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推150L：卷77晷漏分段/日出差约分与1102六月正负符号反事实。
E1条件算子；不能冒充元祐历局已复原的真历史排日。
输入来源：宋史77步晷漏、宋史79/元史56注历；H1/h来自148L旧冻结候选。
"""
from fractions import Fraction as F

D=F(12030)
Q=F(9131,100)              # 卷77步晷漏 一象 = 91日31分, 日分按百进位
SOLSTICE_GNOMON=2*Q        # 182.62，与日躔182+7480/12030并非严格同数
SOLSTICE_SUN=F(182)+F(7480,D)
A=F(88)+F(10958,D)
B=F(93)+F(8552,D)
SPRING_BASE=F(8401,4)     # 2100.25 春分后加
WINTER_BASE=F(13233,4)    # 3308.25 秋分后减，作常数减消息的候选
TWILIGHT=F(1203,4)        # 300.75 固定
H_PRINT=F("9720.025020")  # 148L H1 全年扩展近似;非历史官算
H_REPAIRED=H_PRINT-674

def m(x):
    assert 0<=x<=Q
    a=F(700)*x*x/9703
    return a+a*(F(1203,2)-a)/2670

def morning_summer(x):
    return SPRING_BASE+m(x)

def morning_winter(x):
    return WINTER_BASE-m(x)

def sunrise(morning):
    return morning+TWILIGHT

def gate(delta):
    # 宋卷77三约差，用减3/4日；delta 目前假定为非负差额
    return 3*D/4-delta/3

def advances(h,delta):
    return h>=gate(delta)

def two_subtraction_orientations(x):
    actual=sunrise(morning_summer(x))
    spring_summer=sunrise(morning_summer(Q))
    spring_winter=sunrise(morning_winter(Q))
    return spring_summer-actual,spring_winter-actual

def audit():
    assert SOLSTICE_GNOMON != SOLSTICE_SUN
    assert m(0)==0
    assert 600<m(Q)<F(1203,2)
    assert abs(float(m(Q))-601.4925561787799)<1e-11
    assert TWILIGHT == F("300.75")
    assert sunrise(morning_summer(0))==F(2401)
    assert abs(float(sunrise(morning_summer(Q))-F("3002.4925561787799")))<1e-11
    assert abs(float(sunrise(morning_winter(Q))-F("3007.5074438212201")))<1e-11
    # d(m)/da=1+(601.5-2a)/2670>=1-601.5/2670>0 for 0<=a<=601.5
    assert 1-F(1203,2)/2670>0
    for x in [F(0),F("0.01"),F(1),F(10),F(45),Q]:
        dp,dw=two_subtraction_orientations(x)
        assert dp>=0 and dw>0
        assert dp == morning_summer(Q)-morning_summer(x) # constant cancels exactly
        assert advances(H_PRINT,dp) and advances(H_REPAIRED,dp)
    # 148L冻结1102周期经朔平均时刻;本轮只用于建立一个可明确追踪的午中日距候选。
    year,k=1102,-6
    winter=(5944808+(year-1092)+1)*4393880
    mean=winter-winter%355253+k*355253
    x_mean=F(mean-winter,D)+SOLSTICE_SUN
    x_noon=F(mean//D,1)+F(1,2)-F(winter,D)+SOLSTICE_SUN
    # 为匹配“盈加缩减”的一种日度≈日数桥接，采用143L日躔缩初
    # 角度修正模型，不是古式全部寄存器/定积日的史证。
    correction=x_noon*(2*B-x_noon)/3659
    x_cond=x_noon-correction
    dplus,dprev=two_subtraction_orientations(x_cond)
    assert F(1)<x_cond<F(2)
    assert F(601)<dplus<F(602)
    assert advances(H_PRINT,dplus) and advances(H_REPAIRED,dplus)
    # 故意反转差额符号：同样的候选会变成两个不同的注历日；
    # 证明符号史料门禁不可省略。
    assert advances(H_PRINT,-dplus) and not advances(H_REPAIRED,-dplus)
    assert F("9046.025020")<gate(-dplus)<F("9720.025020")
    print("PASS | Q=", float(Q), "sun_half=",float(SOLSTICE_SUN))
    print("PASS | sunrise spring-side/winter-side=",float(sunrise(morning_summer(Q))),
          float(sunrise(morning_winter(Q))))
    print("PASS | mean-relative 1102 summer days=",float(x_mean),
          "noon=",float(x_noon),"conditional corrected=",float(x_cond))
    print("PASS | delta spring+ / prior branch=",float(dplus),float(dprev))
    print("PASS | unsigned gate / reversed signed gate=",float(gate(dplus)),
          float(gate(-dplus)))
    print("PASS | unsigned difference: two candidate new-moon days SAME")
    print("PASS | negative signed difference: dates DIFFER; historical sign NOT proven")
    print("NOT_PROVEN | exact historical noon input, source register, truncation, stem-day")

if __name__=="__main__":
    audit()
