#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理80：12/900与13/900太阳平行率跨657—714春分的独立星历负控。

证据边界：
  E1 太阳有理数率、365日/57年差、太阳中心差最大134角分的保守上下界。
  E2 657春分只校准共同相位一次，逐年用独立现代太阳星历检验累计漂移。
  E3* 仅“固定参考框架下的太阳平均率独立天文对照”；
      未实现古文本真正657与714历元日界、太阳定黄经/中心差完整程序，
      不得写成《九执历》古天象预报已验证。
  古文：《开元占经》卷104推中日 12/900；《新唐书》历志 13/900，
      两者并非已证同一版本的异文；《新唐书》另有714改历首。
  回归 vs 恒星坐标都以同一地心太阳求值，岁差仅在零点转换时计入，
      不把地心运动自身当作“无岁差”的证据。

环境：pip install pyswisseph （自带Moshier天体历表，无星历数据文件）。
若缺依赖，只能运行纯数学周期控制，不能虚报657/714日历星历已算。
"""
from fractions import Fraction
from math import floor

MEAN_SUN_LOSS_VALUES=(12,13)
SOLAR_MANDA_MAX_ARCMIN=134
MAX_CHANGE_DEG=2*SOLAR_MANDA_MAX_ARCMIN/60  # +/-134' at each endpoint
SECONDARY_TROPICAL_YEAR=365.24669 # secondary history, NOT yet derived from ancient text
BASE_YEAR=657
FOLLOWUP_YEARS=(657,658,675,695,714)

def year_length(k):
    return Fraction(360*900,900-k)
def solar_velocity(k):
    return Fraction(900-k,900) # degrees per civil day
def solar_text_integer(D,k):
    """Conditional continuation: same quotient/remainder program for 12 or 13.
    Only the k=12 full program is printed in 《开元占经》. 13 is a MODEL, not
    an attested version of identical full operating instructions."""
    q,r=divmod(k*D,900)
    return 60*(D-q)+30-r//15

def pure_arithmetic_checks():
    assert solar_velocity(12)==Fraction(74,75)
    assert solar_velocity(13)==Fraction(887,900)
    assert abs(float(year_length(12))-364.8648648649)<1e-8
    assert abs(float(year_length(13))-365.2762119504)<1e-8
    assert solar_text_integer(365,12)-solar_text_integer(0,12)==21608
    assert solar_text_integer(365,13)-solar_text_integer(0,13)==21584
    assert solar_text_integer(20818,12)-solar_text_integer(20818,13)==1388
    assert MAX_CHANGE_DEG==268/60
    print("Primary textual alternatives: k=12 vs k=13, loss=k/900 degree/day")
    for k in MEAN_SUN_LOSS_VALUES:
        print("k=",k,"solar degrees/day=",float(solar_velocity(k)),
              "mean solar year days=",float(year_length(k)))
    print("365-day text-program differential = 24 arcmin")
    print("20818-day integer text-program differential = 1388' (23deg08')")
    print("maximum two-epoch solar-center correction difference =",
          MAX_CHANGE_DEG,"degrees")
    print("Secondary-reported tropical year, NOT verified ancient algorithm:",
          SECONDARY_TROPICAL_YEAR)

def norm180(x):
    return (x+180.0)%360.0-180.0

def main_ephemeris():
    try:
        import swisseph as swe
    except ImportError:
        print("NO pyswisseph available: ephemeris comparison NOT run.")
        print("Install: python -m pip install pyswisseph")
        return False

    flags=swe.FLG_MOSEPH|swe.FLG_SPEED
    swe.set_sid_mode(swe.SIDM_FAGAN_BRADLEY,0,0)
    def longitude(jd, sidereal=False):
        useflags=flags|(swe.FLG_SIDEREAL if sidereal else 0)
        x,ret=swe.calc_ut(jd,swe.SUN,useflags)
        assert ret&swe.FLG_MOSEPH, "Not Moshier mode"
        return x[0]

    def tropical_zero(jd):
        return norm180(longitude(jd))

    def equinox(year):
        # Moshier sun near the Julian March 18. Avoid Gregorian/Julian
        # confusion: JD is continuous, civil date is for display only.
        center=swe.julday(year,3,18,0,swe.JUL_CAL)
        lo,hi=center-3,center+4
        assert tropical_zero(lo)<0<tropical_zero(hi)
        for i in range(65):
            mid=(lo+hi)/2.0
            if tropical_zero(mid)<0:lo=mid
            else:hi=mid
        return (lo+hi)/2.0

    base=equinox(BASE_YEAR)
    sid_base=longitude(base,True)
    table=[]
    for y in FOLLOWUP_YEARS:
        jde=equinox(y)
        interval=jde-base
        sid_shift=norm180(longitude(jde,True)-sid_base)
        trop={}
        sid={}
        for k in MEAN_SUN_LOSS_VALUES:
            model_unwrapped=float(solar_velocity(k))*interval-360*(y-BASE_YEAR)
            trop[k]=model_unwrapped
            sid[k]=model_unwrapped-sid_shift
        print("YEAR",y,"JD-UT",format(jde,'.8f'),
              "Julian",swe.revjul(jde,swe.JUL_CAL),
              "proleptic Gregorian",swe.revjul(jde,swe.GREG_CAL),
              "days since 657",round(interval,9),
              "sidereal equinox displacement degrees",round(sid_shift,9),
              "tropical rate errors 12/13",
              round(trop[12],9),round(trop[13],9),
              "sidereal errors 12/13",
              round(sid[12],9),round(sid[13],9))
        table.append((y,interval,sid_shift,trop,sid))
    last=table[-1]
    assert 20818.80<last[1]<20818.84
    assert 21.22<last[3][12]<21.25
    assert -1.92<last[3][13]<-1.88
    assert -0.81<last[2]<-0.77
    assert 22.00<last[4][12]<22.05
    assert -1.13<last[4][13]<-1.08
    assert abs(last[3][12])>MAX_CHANGE_DEG
    assert abs(last[4][12])>MAX_CHANGE_DEG
    assert abs(last[3][13])<MAX_CHANGE_DEG
    assert abs(last[4][13])<MAX_CHANGE_DEG
    # A historical study reports a distinct tropical-year estimate:
    # This is a third published candidate, not derived from the k=13 operator.
    years=y-BASE_YEAR
    h3=last[1]*360.0/SECONDARY_TROPICAL_YEAR-360.0*(714-BASE_YEAR)
    assert -0.27<h3<-0.21
    print("SECONDARY H3 tropical-year 365.24669 days -> 714 equinox drift:",
          round(h3,9),"degrees (not primary source reconstruction)")
    print("BOUND: 12-as-complete-rate cannot be rescued by ±134' center alone",
          "in either tropical or sidereal single-epoch model.")
    print("E2/E3-partial only; no full ancient prediction verified.")
    return True

if __name__=="__main__":
    pure_arithmetic_checks()
    main_ephemeris()
