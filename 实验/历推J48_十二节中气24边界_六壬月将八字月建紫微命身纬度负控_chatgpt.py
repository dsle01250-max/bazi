#!/usr/bin/env python3
"""J48: three Chinese calendrical operator signatures vs modern true Asc.

Data provenance: Liuren Zhinan, vol 1, month-general changes at mid-qi;
Yuanhai Ziping, Jiehou Ge + Sanming Tonghui v2, month-branch changes at jie;
Ziwei Doushu Quanshu, Anshen Mingli, lunar month and hour-branch formula.
No real ancient natal divination is sampled. This models only the listed
modules, NOT each system's full natal chart. Chinese historical pingqi use
calendar-supplied jie/zhong crossing times; modern true λ is a CONDITIONAL
normalization, not pre-1645 actual calendar phase.
"""
from math import acos, asin, atan2, cos, degrees, floor, radians, sin, tan

BRANCHES="子丑寅卯辰巳午未申酉戌亥"
def branch(i): return BRANCHES[i%12]
def bazi_month(longitude):
    """Modern dingqi reference: jie at 315,345,... degrees, NOT ancient pingqi."""
    return branch(2+floor(((longitude-315)%360)/30))
def liuren_general(longitude):
    """Modern dingqi reference: yu-shui 330deg -> Hai; chunfen 0deg -> Xu."""
    return branch(11-floor(((longitude-330)%360)/30))
def sky_branch_on_earth(heaven_general,earth_branch,hour_branch):
    """'Yuejiang jia zhan shi' aligned rotating Liuren disk."""
    return branch(BRANCHES.index(heaven_general)
                  +BRANCHES.index(earth_branch)-BRANCHES.index(hour_branch))
def ziwei_ming_shen(lunar_month,hour_branch):
    """Standard non-leap-month Anshen Mingli; NOT all schools' leap methods."""
    assert 1<=lunar_month<=12
    start=(2+lunar_month-1)%12
    h=BRANCHES.index(hour_branch)
    return branch(start-h),branch(start+h)

def ideal_true_asc_two_hours_after_sunrise(phi,sun,eps=23.5):
    """Modern theoretical geometry, independent of Chinese hour-branch."""
    p,l,e=map(radians,(phi,sun,eps))
    ra=atan2(cos(e)*sin(l),cos(l))
    dec=asin(sin(e)*sin(l))
    H=-acos(-tan(p)*tan(dec))
    theta=(degrees(ra+H)+360*2/23.9344696)%360
    th=radians(theta)
    A=cos(p)*cos(th)
    B=cos(p)*sin(th)*cos(e)+sin(p)*sin(e)
    initial=degrees(atan2(-A,B))%360
    for longitude in (initial,(initial+180)%360):
        alpha=atan2(cos(e)*sin(radians(longitude)),cos(radians(longitude)))
        if sin(th-alpha)<0: return longitude
    raise ArithmeticError("eastern horizon missing")

def main():
    moon_month=1
    hour="卯"
    expected=[
       (314.9,"丑","子","酉"),(315.1,"寅","子","酉"),
       (329.9,"寅","子","酉"),(330.1,"寅","亥","申"),
       (344.9,"寅","亥","申"),(345.1,"卯","亥","申")
    ]
    assert ziwei_ming_shen(moon_month,hour)==("亥","巳")
    print("THRESHOLD_TABLE: lon bazi_month liuren_general sky_at_earth_Zi ziwei_Ming ziwei_Shen")
    for lon,bazi,liuren,at_zi in expected:
        val=(bazi_month(lon),liuren_general(lon),
             sky_branch_on_earth(liuren_general(lon),"子",hour))
        assert val==(bazi,liuren,at_zi), (lon,val)
        print(lon,*val,*ziwei_ming_shen(moon_month,hour))
    jie=[(315+30*k)%360 for k in range(12)]
    zhong=[(330+30*k)%360 for k in range(12)]
    assert not set(jie).intersection(zhong)
    def responses(boundaries,operator):
        return sum(operator((x-.01)%360)!=operator((x+.01)%360)
                   for x in boundaries)
    assert (responses(jie,bazi_month),responses(jie,liuren_general))==(12,0)
    assert (responses(zhong,bazi_month),responses(zhong,liuren_general))==(0,12)
    print("TWELVE_JIE: bazi_changes",responses(jie,bazi_month),
          "liuren_changes",responses(jie,liuren_general))
    print("TWELVE_ZHONG: bazi_changes",responses(zhong,bazi_month),
          "liuren_changes",responses(zhong,liuren_general))
    # Pure hypothetical offset of 'archival calendar phase' for sensitivity,
    # NOT an inferred real dynasty's flat qi error.
    assert bazi_month(315.5)=="寅" and bazi_month(315.5-1)=="丑"
    assert liuren_general(330.5)=="亥" and liuren_general(330.5-1)=="子"
    print("HYPOTHETICAL_PHASE_LAG_ONE_DEGREE: true315.5 jie",bazi_month(315.5),
          "virtual314.5 jie",bazi_month(314.5),
          "true330.5 zhong",liuren_general(330.5),
          "virtual329.5 zhong",liuren_general(329.5))
    a=ideal_true_asc_two_hours_after_sunrise(20,330.1)
    b=ideal_true_asc_two_hours_after_sunrise(55,330.1)
    assert abs(a-8.420946263780365)<1e-8
    assert abs(b-47.79130148278074)<1e-8
    print("IDEAL_ASC_INDEPENDENT_GEOMETRY: lat20",round(a,9),
          "lat55",round(b,9),"difference_deg",round(b-a,9))
    print("HISTORICAL_LIMIT: theoretical sunrise+2h is NOT 卯时; no E3")
    print("HISTORICAL_LIMIT: no real ancient calendar phase was estimated by -1deg")
    print("GLOBAL_SCOPE: module comparison, not complete 8-system charts or genealogy")
if __name__=="__main__": main()
