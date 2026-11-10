#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推J3：复核J2九执太阳定日三项独立因子：
(1) 回归黄经/预先指定Lahiri恒星黄经比较；
(2) 历元±1个日数与小月常数429/169；
(3) 六段整分舍位/原电子转录“十乘”机械读法的交界不连续。

E1条件数学；E2卷104和新唐书28下的双k文本。
历史原刻和原梵历的零点/舍位/洛马历双历元均未定。
2026年李淑浩、钮卫星《九执历》历元常数的构造原理及意义指出：
657历元涉及亚历山大和长安两种时刻，不可把日期=绝对同一观测时刻。
原文：https://zh.wikisource.org/wiki/唐開元占經_(四庫全書本)/卷104
文献：https://zgks.cbpt.cnki.net/portal/journal/portal/client/paper/f37028440ae01a5375a8b2c50a5ad64a
坐标：https://www.astro.com/swisseph/swisseph.htm
"""
from fractions import Fraction as F
from statistics import mean

DAYS=365
EPOCH_JDN=1961106    # 儒略历657-03-20 12:00 UT的JDN整数；非真实春分瞬时
SEGS=(35,32,27,22,13,5)

def accum_year(y, c=429, mo=0):
    nmo=12*y+mo
    nmo+=(7*nmo+132)//228
    ideal=nmo*30
    return ideal-(11*ideal+c)//703

def mean_sun(N,k):
    q,r=divmod(k*N,900)
    return (F(N)-q-F(r//15+30,60))%360

def fold(L):
    z=(L-80)%360
    if z<=90:return z,-1
    if z<=180:return 180-z,-1
    if z<=270:return z-180,1
    return 360-z,1

def stage_minutes(theta,variant="fraction"):
    """fraction：连续数学值；
    floor60：每段末余数按六十进位算并舍不足一角分；
    literal10：原文首段六十，后二段“十乘”按字面改倍率
                的刻意反事实读法，不是已证历史算术。
    """
    theta=F(theta)
    assert 0<=theta<=90
    if theta==90:
        # 原文明定“三相更无度分”全六段累计，不能用常段余数覆盖。
        return F(sum(SEGS))
    i=min(int(theta//15),5)
    base=sum(SEGS[:i])
    rest=theta-F(15*i)
    if variant=="fraction":
        return F(base)+F(SEGS[i])*rest/15
    if variant=="floor60":
        return F(base)+(F(SEGS[i])*rest*60//900)
    if variant=="literal10":
        multiplier=60 if i==0 else 10
        return F(base)+(F(SEGS[i])*rest*multiplier//900)
    raise ValueError(variant)

def fixed(N,k,variant="fraction"):
    L=mean_sun(N,k)
    theta,s=fold(L)
    return float((L+s*stage_minutes(theta,variant)/60)%360)

def angular(a,b):
    return (float(a)-float(b)+180)%360-180

def month_index(lon):
    return int(((float(lon)-315)%360)//30)

def verify():
    assert [stage_minutes(F(15*i)) for i in range(7)]==[0,35,67,94,116,129,134]
    for mode in ('fraction','floor60','literal10'):
        assert stage_minutes(F(90),mode)==134
    assert accum_year(0,429)==accum_year(0,169)==0
    assert accum_year(57,429)==accum_year(57,169)==20819
    assert accum_year(143,429)==52239 and accum_year(143,169)==52240
    assert accum_year(0,429,mo=1)==29 and accum_year(0,169,mo=1)==30
    # 在29°59'处，按六十分转换可连续累加至67'；按“十乘”逐字另读
    # 则到30°边界产生约27角分突跳。留为古文字/单位证伪候选。
    theta=F(29)+F(59,60)
    assert stage_minutes(theta,"floor60")==66
    assert stage_minutes(theta,"literal10")==40
    assert stage_minutes(30,"floor60")==stage_minutes(30,"literal10")==67
    assert abs(angular(fixed(20829,13),9.761722222222222))<1e-9
    assert abs(angular(fixed(20829,12),32.453074074074074))<1e-9
    for y in (0,57,143):
        n0=accum_year(y)
        for k in (12,13):
            flips=0
            for i in range(DAYS):
                N=n0+i
                a=fixed(N,k); b=fixed(N,k,"floor60")
                assert abs(angular(a,b))<1/60+1e-10
                flips+=month_index(a)!=month_index(b)
            assert flips==0
    print("PASS: 12/13 fixed branches, 429/169 divergence, 6-stage floor-minute no month flip")
    print("TEXT CONFLICT: at 29d59m slope60 yields 66', literal10 yields 40', while at 30d both 67'")

def ephemeris():
    try:
        import swisseph as swe
    except ImportError:
        print("NO_SWISSEPH: mathematical checks only, not ephemeris claims")
        return
    swe.set_sid_mode(swe.SIDM_LAHIRI) # explicitly named modern control, not ancient standard
    summaries={}
    for y in (0,57,143):
        n0=accum_year(y,429)
        residuals={k:{"trop":[],"sid":[]} for k in (12,13)}
        offsets={k:[] for k in (12,13)}
        change={k:{"floor":0,"literal10":0} for k in (12,13)}
        first_ayan=None
        for i in range(DAYS):
            N=n0+i
            jd=float(EPOCH_JDN+N)
            tropical=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH)[0][0]
            sidereal=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH|swe.FLG_SIDEREAL)[0][0]
            if first_ayan is None:first_ayan=swe.get_ayanamsa_ut(jd)
            for k in (12,13):
                p=fixed(N,k)
                residuals[k]["trop"].append(angular(p,tropical))
                residuals[k]["sid"].append(angular(p,sidereal))
                change[k]["floor"]+=(month_index(p)!=month_index(fixed(N,k,"floor60")))
                change[k]["literal10"]+=(month_index(p)!=month_index(fixed(N,k,"literal10")))
                if k==13:
                    offsets[k].append([angular(fixed(N+d,k),tropical) for d in (-1,0,1)])
        summaries[y]={k:{basis:mean(residuals[k][basis]) for basis in ("trop","sid")}
                      for k in (12,13)}
        print("PERIOD",657+y,"epoch N",n0,"ayanamsa Lahiri",round(first_ayan,6))
        for k in (12,13):
            print(" k",k,"mean signed residual(degrees)",
                  {basis:round(summaries[y][k][basis],6) for basis in ("trop","sid")},
                  "month flips floor/literal10",change[k])
        print(" k13 mean residual tropical at N phase -1,0,+1",
              [round(mean([z[j] for z in offsets[13]]),6) for j in range(3)])
    for k in (12,13):
        drift_t=summaries[143][k]["trop"]-summaries[0][k]["trop"]
        drift_s=summaries[143][k]["sid"]-summaries[0][k]["sid"]
        print("DRIFT 657->800 k",k,"tropical",round(drift_t,6),"Lahiri sidereal",round(drift_s,6))
    assert -5.1<summaries[143][13]["trop"]-summaries[0][13]["trop"]<-4.5
    assert -3.1<summaries[143][13]["sid"]-summaries[0][13]["sid"]<-2.5
    # 纯理论速度差：一个日长量级的年代漂移不能抹平k12的数十度。
    sid_yr=365.256363
    trop_yr=365.24219
    period13=360/(1-13/900)
    print("SIDEREAL-year interpretation: 13/900 period",round(period13,6),
          "modern sidereal",sid_yr,"modern tropical",trop_yr)
    print("NOTE: Lahiri is a MODERN fiducial; ancient rāśi zero is NOT established.")
    print("NOTE: 657 day/month and new-moon epoch has Alexandria/Chang'an ambiguity.")

if __name__=="__main__":
    verify()
    ephemeris()
