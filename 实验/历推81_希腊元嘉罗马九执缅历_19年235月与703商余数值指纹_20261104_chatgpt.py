#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推81：跨希腊/元嘉/印度Romaka/九执/缅历的19年235月、703/692算法指纹。

历史依据
- 《开元占经》卷104《推积日及小余》：七乘、加132、除228；30天、
  十一乘、703除（后续429/169的确切算位未解）
- 《宋书》卷13《元嘉历》：章岁19、章月235、纪法608、纪日222070、
  度分75、度法304、通数22207、日法752；
  "周天111035"或四库传本"111025"异文
- Hipparchus, Dictionary of Scientific Biography (Toomer), 304y/111035d;
  同文“112个十三月年、292个十二月年”有内在计数错误，不能代古原文
- Thibaut (1889), Pañcasiddhāntikā/Romaka, 2850y、1050 leap-months、
  16547 omitted tithis、1040953 elapsed civil days
- Lars Gislén (2018), JAHH 21(1):2-6, Burmese and Romaka 7/228,692/703.

E1=精确有理数与商余周期；E2=同算子模型跨文本复原；
E4=多独立文献报告同一模块组合，需检查依赖；
E3真实天象盲测未做，E5具名传播路线不能从相同数值推得。
"""
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction as F

LUNATION_JIUZHI=F(20760,703)        # 30 mean tithis * 692/703 civil days
MEAN_TITHI=F(692,703)
METONIC_YEARS=19
METONIC_LUNATIONS=235
LEAP_NUM=7
NOMINAL_SOLAR_MONTHS=228

def leap_months(nominal_months, offset=132):
    """Jiuzhi 七乘、恒加132、以228除. This is the UNAMBIGUOUS upstream operator.
    The remainder-phase offset changes WHICH years have intercalations."""
    return (7*nominal_months+offset)//228

def jiuzhi_effective_year():
    return LUNATION_JIUZHI*F(METONIC_LUNATIONS,METONIC_YEARS)

def yuanjia_year():
    return F(222070,608)

def yuanjia_lunation():
    return F(22207,752)

def romaka_year():
    # Varāhamihira/Thibaut: 2850yr,1050 leap months,16547 omitted tithis.
    tithis=(2850*12+1050)*30
    solar_days=tithis-16547
    assert tithis==1057500 and solar_days==1040953
    return F(solar_days,2850)

def round_fraction(frac, dp):
    return (Decimal(frac.numerator)/Decimal(frac.denominator)).quantize(
        Decimal(1).scaleb(-dp), rounding=ROUND_HALF_UP)

def test():
    assert MEAN_TITHI==F(1)-F(11,703)
    assert LUNATION_JIUZHI==30*MEAN_TITHI
    assert F(12*19+7,19)==F(235,19)
    for off in (0,1,132,227):
        for m in range(0,228*2):
            assert leap_months(m+228,off)-leap_months(m,off)==7
            # 19 years = 228 nominal solar months + 7 intercalary moons.
            assert (m+228+leap_months(m+228,off))-(m+leap_months(m,off))==235

    jy=jiuzhi_effective_year()
    assert jy==F(4878600,13357)
    assert round_fraction(jy,7)==Decimal("365.2466871")
    assert round_fraction(jy,5)==Decimal("365.24669")
    assert F(19)*jy==F(235)*LUNATION_JIUZHI

    yy=yuanjia_year()
    ym=yuanjia_lunation()
    assert yy==F(111035,304)==F(365)+F(75,304)
    assert yy*304==111035
    assert yy*19==ym*235
    assert ym*3760==111035
    assert F(111025,304)!=yy  # 四库 textual variant violates internal locks
    assert 365*304+75==111035 and 365*304+65==111025
    # Not independent fingerprints: year and lunar-month comparison covary
    assert yy-jy==(ym-LUNATION_JIUZHI)*F(235,19)

    ry=romaka_year()
    assert ry==F(365)+F(1,4)-F(1,300)==F(54787,150)
    assert (2850*12+1050)==235*150
    assert 2850//19==150
    # Romaka's full yuga and 692/703 are related but NOT exactly same rational:
    full_yuga_by_703=F(1057500)*MEAN_TITHI
    assert full_yuga_by_703!=1040953
    assert 0 < full_yuga_by_703-1040953 < F(1,10)

    # Greek/Chinese 304-year and monthly-cycle link is one dependent structure:
    assert 304==16*19 and 3760==16*235
    assert 112+192==304 and 112*13+192*12==3760
    assert 112+292==404 # explicit editorial error in DSB; not ancient evidence

    sid_candidate=F(324000,887) # 360/(1-13/900)
    assert F(365)<jy<sid_candidate
    assert 42 < float((sid_candidate-jy)*1440) < 43
    # The number below is a CALENDAR-year vs SIDEREAL-solar-period mismatch.
    # It is NOT evidence that any ancient text encoded precession=~105''/year.
    effective_angular_drift=F(360)*(
        1/jy-1/sid_candidate)*F(36525,100)*3600
    assert F(104)<effective_angular_drift<F(106)

    print("Jiuzhi y_syn = 235/19 * (30*692/703) =",jy,float(jy))
    print("Matches historic 365.2466871 through seven decimals:",round_fraction(jy,7))
    print("Yuanjia y =",yy,float(yy),"; m =",ym,float(ym))
    print("Yuanjia 304y=3760m=111035d, exact")
    print("Yuanjia minus Jiuzhi month sec =",
          float((ym-LUNATION_JIUZHI)*86400))
    print("Yuanjia minus Jiuzhi year sec =",
          float((yy-jy)*86400))
    print("Greek Hipparchus 304y/111035d == Yuanjia annual rational:",yy)
    print("DSB count 112+292=404 ERROR; correct 112+192=304")
    print("Romaka 2850y 1040953d =",ry,float(ry))
    print("Romaka vs 692/703-based 2850y total civil-day mismatch:",
          float(full_yuga_by_703-1040953),"days")
    print("Solar k13 period minus Jiuzhi calendar year minutes/year:",
          float((sid_candidate-jy)*1440))
    print("Apparent rate difference NOT historical precession:",
          float(effective_angular_drift),"arcsec/year")
    print("PASS: exact E1 arithmetic. No 657/714 eclipse E3 or named E5 route.")

if __name__=="__main__":
    test()
