#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推J2：九执历原文的中日→日藏→六段校正→定日（精确分数）。

文献：
开元占经卷104 推中日/推日藏/推定日/叙三相已下藏例/叙三相已上藏例。
https://zh.wikisource.org/wiki/唐開元占經_(四庫全書本)/卷104
卷104中日：12*N/900；新唐书卷28下太阳每日没13/900，只把12替为13做消融，
绝不假装卷104古刻已经读作十三，或新唐书全部舍位流程与卷104相同。
民用历：儒略历657-03-20为零点条件；所有观测时刻用UTC 12:00 UT。
独立天文：Swiss Ephemeris Moshier (optional installed 'swisseph')，
地心回归黄经；未经历史日界/章闰/观测者地方时最终裁定。
"""
from fractions import Fraction as F
from math import sin, pi
from statistics import mean

JDN_657_JULIAN=1961106
SEGMENTS=(35,32,27,22,13,5)  # 每15度的一段改正量，单位角分
TOTAL_ARCMIN=sum(SEGMENTS)     # 134'
MEAN_STAGE_OFFSET=F(80)       # 日藏=中日-二相二十度
DAYS_WINDOW=365

def jdn_julian(y,m,d):
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def from_jdn(J):
    c=J+32082
    d=(4*c+3)//1461
    e=c-(1461*d)//4
    m=(5*e+2)//153
    return d-4800+m//10,m+3-12*(m//10),e-(153*m+2)//5+1

def accum(y,month_offset=0,day_offset=0,short_constant=429):
    """卷104积年→7/228闰月→11/703欠夜；C=429/169仍文本待裁."""
    months0=12*y+month_offset
    extra=(7*months0+132)//228
    totalmonths=months0+extra
    theoretical_days=30*totalmonths+day_offset
    short=(11*theoretical_days+short_constant)//703
    return theoretical_days-short

def middle_sun(N,k=12):
    """逐步整商算子；小余以十五再除的整数部分+三十角分。
    k=13仅替换k这一处而不重新拟合原点/均速/角度界。
    """
    q,r=divmod(k*N,900)
    minutes=r//15+30
    return (F(N)-q-F(minutes,60))%360

def folded_anomaly(L):
    """《推日藏》距二相20度(80度)，前六相羖首减，后六相称首加."""
    a=(F(L)-MEAN_STAGE_OFFSET)%360
    if a<=90:return a,-1
    if a<=180:return 180-a,-1
    if a<=270:return a-180,+1
    return 360-a,+1

def six_segment_minutes(theta,rounding="exact"):
    """《叙三相已下藏例》累加完整15度系数，加下一段*(余角)/15。
    这里exact保留精确分数；floor-minute为古文'除得分'的一种舍位候选。
    不擅自声称古法保留小数角分或最终舍位顺序已经被判定。
    """
    theta=F(theta)
    assert 0<=theta<=90
    segment=min(int(theta//15),5)
    whole=F(sum(SEGMENTS[:segment]))
    fractional=F(SEGMENTS[segment])*(theta-15*segment)/15
    if rounding=="floor-minute":
        fractional=F(fractional.numerator//fractional.denominator)
    elif rounding!="exact":
        raise ValueError(rounding)
    return whole+fractional

def fixed_sun(N,k=12,rounding="exact"):
    middle=middle_sun(N,k)
    theta,sign=folded_anomaly(middle)
    correction=six_segment_minutes(theta,rounding)/60
    result=(middle+sign*correction)%360
    return result,middle,theta,sign,correction

def chinese_solar_month(lon):
    """现代定气的月建抽象，0寅、1卯，非唐代平气行用历原算."""
    return int(((F(lon)-315)%360)//30)

def angular_residual(a,b):
    return (float(a)-float(b)+180)%360-180

def self_tests():
    assert jdn_julian(657,3,20)==JDN_657_JULIAN
    assert from_jdn(JDN_657_JULIAN)==(657,3,20)
    assert accum(57)==20819 and accum(143)==52239
    assert accum(57,short_constant=169)==20819
    assert middle_sun(20819,12)==F(1255,60)
    assert middle_sun(20819,13)==F(21467,60)
    # 原文六段边界：0,35,67,94,116,129,134角分。
    assert [six_segment_minutes(15*j) for j in range(7)]==[0,35,67,94,116,129,134]
    assert sum(SEGMENTS)==134
    for phi in (F(0),F(1,100),F(15),F(30),F(45),F(60),F(75),F(90)):
        for a in (phi,180-phi,180+phi,360-phi):
            theta,sgn=folded_anomaly(F(80)+a)
            assert theta==phi
            assert sgn in (-1,1)
    for N in (0,20819,20829,20844,52239):
        for k in (12,13):
            true,mean_s,theta,sgn,corr=fixed_sun(N,k)
            assert 0<=true<360
            assert 0<=corr<=F(134,60)
            # 只在末段舍去不足一角分，相对于精确分数差必须<1角分。
            approx=fixed_sun(N,k,"floor-minute")[0]
            assert abs(angular_residual(true,approx))<1/60+1e-10
    t12=fixed_sun(20829,12)[0]
    t13=fixed_sun(20829,13)[0]
    assert abs(float(t12)-32.453074074074074)<1e-10
    assert abs(float(t13)-9.761722222222222)<1e-10
    assert chinese_solar_month(t12)==2     # 辰
    assert chinese_solar_month(t13)==1     # 卯
    # 六段累计值与134' sin(theta)相近，不据此断古算法必以三角函数构造。
    node_err=[abs(sum(SEGMENTS[:j])-134*sin(j*15*pi/180)) for j in range(7)]
    assert max(node_err)<F(4,5)  # 节点最大<0.8角分
    print("PASS exact six-stage arithmetic; quarter-end=134 arcminutes")
    print("PASS all quadrant folds/signs and 12/13 branches; floor-minute alt within 1 arcminute")
    print("SINE-LIKE max node residual (arcminutes)",max(node_err))
    print("N=20829 Julian714-03-30:",
          "k12 fixed",float(t12),"month辰",
          "k13 fixed",float(t13),"month卯")

def validation_swiss():
    try:
        import swisseph as swe
    except ImportError:
        print("NO_SWISSEPH: ephemeris test skipped, exact Fraction tests done")
        return
    print("SWISSEPH VERSION",getattr(swe,"version","unknown"),
          "Moshier geocentric tropical Sun, 12:00 UT at Julian JDN")
    for y in (0,57,143):   # no post-hoc tuning, all 365 consecutive days each
        n0=accum(y)
        err={12:[],13:[]}
        matches={12:0,13:0}
        for offset in range(DAYS_WINDOW):
            N=n0+offset
            obs=swe.calc_ut(float(JDN_657_JULIAN+N),swe.SUN,swe.FLG_MOSEPH)[0][0]
            for k in (12,13):
                t=fixed_sun(N,k)[0]
                err[k].append(abs(angular_residual(t,obs)))
                matches[k]+=int(chinese_solar_month(t)==chinese_solar_month(F(str(obs))))
        jd=JDN_657_JULIAN+n0
        print(f"PERIOD {657+y} start={from_jdn(jd)} N={n0}: "
              f"MAE_deg_12={mean(err[12]):.6f} MAE_deg_13={mean(err[13]):.6f}; "
              f"月建same_12={matches[12]}/{DAYS_WINDOW} "
              f"月建same_13={matches[13]}/{DAYS_WINDOW}")
        if y>=57:
            assert mean(err[13])<mean(err[12])/3
            assert matches[13]>matches[12]
    obs714=swe.calc_ut(float(jdn_julian(714,3,30)),swe.SUN,swe.FLG_MOSEPH)[0][0]
    print("714-03-30 independent solar longitude =",obs714,
          "k12_error =",angular_residual(fixed_sun(20829,12)[0],obs714),
          "k13_error =",angular_residual(fixed_sun(20829,13)[0],obs714))
    # Correction to J1 loose '657-03-20=actual spring equinox' language:
    obs657=swe.calc_ut(float(jdn_julian(657,3,20)),swe.SUN,swe.FLG_MOSEPH)[0][0]
    print("CAUTION 657-03-20 solar longitude =",obs657,
          "NOT exactly 0° vernal equinox; epoch anchor is a CALENDAR convention")
    print("DO_NOT_INFER: text '十三' is original巻104 printed glyph; "
          "or Jiuzhi used the modern Chinese 定气 month-entry rule")

if __name__=="__main__":
    self_tests()
    validation_swiss()
