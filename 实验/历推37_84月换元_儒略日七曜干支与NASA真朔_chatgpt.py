#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推37：84普通月换元的朔望、季节与七曜/干支三钟约束。
纯标准库；仅算E1与NASA发布表列时刻的条件性差，绝非E3盲测。
资料见 ../备忘/增量备忘_20261106_历推37_84月换元的朔望季节七曜三重约束_chatgpt.md
"""
from fractions import Fraction
from math import floor

def julian_jdn(year, month, day):
    """前1582年的传统Julian历日期 -> JDN；JDN%7: Mon=0...Sun=6。"""
    a=(14-month)//12
    y=year+4800-a
    m=month+12*a-3
    return day+(153*m+2)//5+365*y+y//4-32083

def leap_r(m):
    return (7*m)//228

def leap_c(m):
    return (7*m+132)//228

def month_tithi(m, leap_func, t=0):
    return 30*(m+leap_func(m))+t

def avama(n,c):
    return divmod(11*n+c,703)

def civil_days(n,c):
    return n-avama(n,c)[0]

def weekday(jdn):
    return ("Mon","Tue","Wed","Thu","Fri","Sat","Sun")[jdn%7]

def local_clock(ut_hour, ut_minute, longitude):
    # UT统一当格林尼治时，地理经度仅换地方平太阳时。这里只做时角近似；
    # 未做eq-of-time真太阳时及日出界变化，不是史书记日方案。
    total=60*ut_hour+ut_minute+4*longitude
    shift=floor(total/1440)
    return shift, total-1440*shift

def main():
    k=[x for x in range(228) if (7*x)%228==132]
    assert k==[84]
    n0=month_tithi(84,leap_r)
    assert (leap_r(84),n0)==(2,2580)
    assert avama(n0,169)==(40,429)
    assert avama(n0,165)==(40,425)
    for m in range(10000):
        assert leap_c(m)==leap_r(m+84)-2
        for t in (0,1,5,29):
            nr=month_tithi(m+84,leap_r,t)
            nc=month_tithi(m,leap_c,t)
            assert nr-nc==2580
            qr,rr=avama(nr,169)
            qc,rc=avama(nc,429)
            assert (qr-qc, rr-rc, civil_days(nr,169)-civil_days(nc,429))==(40,0,2540)

    j650=julian_jdn(650,4,6)
    j657=julian_jdn(657,3,20)
    j505=julian_jdn(505,3,20)
    assert (j650,j657,j505)==(1958566,1961106,1905588)
    assert j657-j650==2540
    assert julian_jdn(657,3,20)-julian_jdn(650,3,20)==2557
    assert (2557-2540)==17
    assert (weekday(j650),weekday(j657))==("Tue","Mon")
    assert (2540%7,2540%60,2540%420)==(6,20,20)
    lunar_mean=86*(30-Fraction(330,703))
    true_delta=Fraction(2540)+Fraction(104,1440)
    assert Fraction(2539) < lunar_mean < Fraction(2540)
    assert (true_delta-Fraction(2540))==Fraction(13,180)

    # 地方平太阳时：650 4/6 19:04UT，657 3/20 20:48UT。
    alex=29.9187
    chang=108.958
    al650=local_clock(19,4,alex)
    al657=local_clock(20,48,alex)
    ch650=local_clock(19,4,chang)
    ch657=local_clock(20,48,chang)
    assert al650[0]==0 and al657[0]==0  # 亚历山大均为UT当天
    assert ch650[0]==1 and ch657[0]==1  # 长安均为UT次日
    assert 7*365+2==2557


    # 657->714：月策和空日公式给20819民日；外部NASA714-03-20真朔
    # 在亚历山大午夜历日可对上，但长安从657-03-21起算相距20818日。
    n57=month_tithi(57*12,leap_c)
    q169,r169=avama(n57,169)
    q429,r429=avama(n57,429)
    j714=julian_jdn(714,3,20)
    assert (n57,q169,r169,q429,r429)==(21150,331,126,331,386)
    assert civil_days(n57,169)==20819
    assert j714-j657==20819
    assert j714-julian_jdn(657,3,21)==20818
    assert (20819%7,20818%7)==(1,0)
    assert weekday(j714)=="Tue"
    al714=local_clock(13,42,alex)
    ch714=local_clock(13,42,chang)
    assert al714[0]==0 and ch714[0]==0

    # 505→657的另一个未解决的形式历元桥（不要称历史计算失败）
    n152=month_tithi(152*12,leap_r)
    q152,r152=avama(n152,514)
    assert (n152,q152,r152,n152-q152)==(56400,883,165,55517)
    assert j657-j505==55518

    print("PASS 132→k84月→N2580→169余变429，4万条等式与q差40/D差2540")
    print("PASS NASA 650-04-06 19:04→657-03-20 20:48：2540日+1h44m（表列UT条件）")
    print("PASS 七个儒略太阳年2557日，换元2540日，相差17天")
    print("PASS 2540 mod7=6, mod60=20, mod420=20；前元Tue后元Mon")
    print("PASS 657→714九执空日商331余126积日20819；NASA真朔亚历山大日期差20819、长安20818")
    print("PASS 亚历山大两次真朔为当地日期650-04-06/657-03-20；长安均晚一当地日期")
    print("HOLD 505→657儒略名义日期差55518，与Romaka民日55517有1日接口差；不以此定错")
    print("HOLD 前元650实际存在与否、两元日界/月名、余零对应、429寄存器、历史传承E5")

if __name__=="__main__":
    main()
