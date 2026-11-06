#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推44：库什雅尔共误矩阵/种子月相错误与元明朝阴历年误读的可复算控制。

本脚本验证算术与指定的现代批判校勘文字描述(E1/E2)，没有对原古手稿
图像逐字校勘，也没有用277颗恒星实际黄经检验漂移斜率(E3)。
对应：备忘/增量备忘_20261106_历推44_库什雅尔14格两机制_元明朝岁差年单位错_三合六合直译_chatgpt.md
"""
from fractions import Fraction

def julian_jdn(year, month, day):
    a = (14-month)//12
    y = year+4800-a
    m = month+12*a-3
    return day+(153*m+2)//5+365*y+y//4-32083

def row_col(ad_year):
    seleucid_year=ad_year+311  # 仅限书中2/3月纪年映射
    return seleucid_year%28 or 28, (seleucid_year+5)%19 or 19

def kushyar_correct_lent(ad_year):
    row,col=row_col(ad_year)
    x=19*col
    if x>250:
        x-=1
    nominal_feb_day=x%30 or 30
    date=julian_jdn(ad_year,2,1)+nominal_feb_day-1
    monday=date+(-date)%7  # Julian JDN %7: Monday=0
    return monday, row, col

def test_table_faults():
    ten=[]
    four=[]
    for year in range(900,1432):
        correct,row,col=kushyar_correct_lent(year)
        if row in (14,25) and col in (3,6,11,14,19):
            assert julian_jdn(year,3,1)%7==6 # Sunday
            assert julian_jdn(year,3,2)%7==0 # Monday
            assert correct==julian_jdn(year,3,2)
            ten.append((year,row,col))
        if col==10 and julian_jdn(year,2,8)%7==6:
            # Commentator's wrong lunar seed Feb8 vs correct Feb9:
            # wrong output Feb9 Monday, correct output Feb16 Monday.
            assert julian_jdn(year,2,9)%7==0
            assert julian_jdn(year,2,16)%7==0
            assert correct==julian_jdn(year,2,16)
            assert correct-julian_jdn(year,2,9)==7
            four.append((year,row,col))
    assert ten==[
      (963,14,6),(1047,14,14),(1058,25,6),(1131,14,3),
      (1142,25,14),(1215,14,11),(1226,25,3),
      (1299,14,19),(1310,25,11),(1394,25,19)]
    assert four==[
      (929,8,10),(1176,3,10),(1271,14,10),(1366,25,10)]
    # Critical edition printed prose conflicts: "tenth column" vs
    # "horizontal argument 13": only col10 corresponds to Feb9 lunar seed.
    assert 19*10%30==10
    assert 19*13%30==7
    assert 14*19==266  # Corrects modern printed '262'
    assert (14*19-1)%30==25
    # Weekday checksum cannot detect week-long corruption.
    for year,_,_ in four:
        assert (kushyar_correct_lent(year)[0]-7)%7==0
    return ten,four

def test_precession_units():
    # Compare same 4 arcmin / five calendar YEARS with two year-length units.
    lunar_year=Fraction(10631,30)  # 30 Islamic tabular years=10631 civil days
    tropical_solar_year=Fraction(3652422,10000) # 365.2422d assumed benchmark
    lunar_rule_arcsec_per_solar_year=Fraction(4*60,5)*tropical_solar_year/lunar_year
    solar_rule_arcsec_per_solar_year=Fraction(4*60,5)
    delta=lunar_rule_arcsec_per_solar_year-solar_rule_arcsec_per_solar_year
    assert abs(float(lunar_rule_arcsec_per_solar_year)-49.4731227542)<1e-9
    assert abs(float(delta)-1.4731227542)<1e-9
    for years,expected in [(27,39.77431436),(54,79.54862873),
                           (81,119.32294309),(114,167.936),(150,220.968)]:
        assert abs(float(delta*years)-expected)<0.004
    assert delta>0
    # If 1363 (vernal equinox) and 1390 (winter solstice) are different
    # original star epochs, this slope is only a theoretical prediction;
    # a comparable star-coordinate residual needs origin transformation.
    return float(lunar_rule_arcsec_per_solar_year),float(delta)

def test_aspect_geometry():
    # Historical 明译天文书 terminology according to Yano2016
    aspects={"三合":120,"二弦":90,"六合":60,"冲":180}
    # Geometric trines of twelve 30-degree branches: ±4 branches.
    assert 4*30==aspects["三合"]
    assert 2*30==aspects["六合"]
    # Historical 地支六合 is NOT simply all arbitrary two-branch 60deg pairs;
    # geometry does not prove any origin/transmission.
    assert 3*30==aspects["二弦"] and 6*30==aspects["冲"]
    return aspects

def main():
    ten,four=test_table_faults()
    a,b=test_precession_units()
    aspects=test_aspect_geometry()
    print("PASS 10 calendar Table7 March1(Sun)->March2(Mon) faults:",ten)
    print("PASS 4 col10 bad lunar seed Feb8 vs Feb9 => 7-day faults:",four)
    print("PASS commentary col10 vs col13 discrepancy identified; image check HOLD")
    print("PASS lunar-year vs solar-year 4arcmin/5yrs:",round(a,9),
          "vs 48 arcsec/solar-year, delta",round(b,9))
    print("PASS 明译天文书 aspect angle mapping:",aspects)
    print("HOLD no direct 277-star positions tested; 1363 VE vs 1390 WS epoch differences")
    print("HOLD same Kūshyār author wrote al-Madkhal and Jāmiʿ Zīj; no proof Table7 entered China")
    print("HOLD source handwritten error cells, Chinese 429/169 actual register, independent observations")

if __name__=="__main__":
    main()
