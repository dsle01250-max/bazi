#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推40：Ptolemy旧埃及、Brahmagupta KK、Yazdgird波斯及算术Hijri同日复核。
仅Python标准库。E1整数、E2原文算法，非E3历史盲测。
各历史民用/天文日界不完全一致；JDN用于现代事后对照，不假称古人用了JDN。
"""

LEAP_HIJRI={2,5,7,10,13,16,18,21,24,26,29}
WEEK=("Mon","Tue","Wed","Thu","Fri","Sat","Sun")

def julian_jdn(y,m,d):
    # Astronomical year numbering: 1 BCE =0, 747 BCE=-746
    a=(14-m)//12
    Y=y+4800-a
    M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-32083

def jdn_julian(j):
    c=j+32082
    d=(4*c+3)//1461
    e=c-(1461*d)//4
    m=(5*e+2)//153
    day=e-(153*m+2)//5+1
    month=m+3-12*(m//10)
    year=d-4800+m//10
    return year,month,day

def kk(complete_saka_years, solar_months, tithi):
    S=360*complete_saka_years+30*solar_months+tithi
    p=S+5
    I=(p-p//14945)//976
    N=S+30*I
    Q=11*N+497
    H=Q//111573
    q,r=divmod(Q-H,703)
    naive=Q//703
    return dict(S=S,I=I,N=N,Q=Q,H=H,q=q,r=r,D=N-q,naive_q=naive)

def persian_offset(y,m,d,after_8=True):
    # 0-based days from Persian year 1, 12×30d plus 5 epag.
    assert 1<=m<=12 and 1<=d<=30 and y>=1
    return (y-1)*365+(m-1)*30+(d-1)+(5 if after_8 and m>8 else 0)

def islamic_year_len(y):
    return 355 if (y-1)%30+1 in LEAP_HIJRI else 354

def islamic_month_len(y,m):
    assert 1<=m<=12
    return (30 if m%2==1 else 29)+(1 if m==12 and islamic_year_len(y)==355 else 0)

def civil_hijri_from_jdn(j, epoch):
    remaining=j-epoch
    assert remaining>=0
    y=1
    while remaining>=islamic_year_len(y):
        remaining-=islamic_year_len(y)
        y+=1
    m=1
    while remaining>=islamic_month_len(y,m):
        remaining-=islamic_month_len(y,m)
        m+=1
    return y,m,remaining+1

def main():
    E_N=julian_jdn(-746,2,26)
    E_P=julian_jdn(632,6,16)
    E_I=julian_jdn(665,3,23)
    E_H=julian_jdn(622,7,16)
    E_H_a=julian_jdn(622,7,15)
    J=julian_jdn(1031,2,24)
    assert (E_N,E_P,E_I,E_H,E_H_a,J)==(
        1448638,1952063,1964031,1948440,1948439,2097685)
    assert [WEEK[n%7] for n in [E_N,E_P,E_I,E_H,E_H_a,J]]==[
        "Wed","Tue","Sun","Fri","Thu","Wed"]

    # 比鲁尼Khaṇḍakhādyaka例：塞迦953年、减587=366。
    z=kk(366,0,0)
    assert z=={
        "S":131760,"I":134,"N":135780,"Q":1494077,
        "H":13,"q":2125,"r":189,"D":133655,"naive_q":2125}
    assert E_I+z["D"]-1==J
    assert z["D"]%7==4
    # conditional: if KK epoch Sunday is day 1, r=4 => Wednesday
    assert WEEK[(E_I+(z["D"]-1))%7]=="Wed"

    # Yazdgird epoch 11968 days earlier. 399 Esfand 18 with epag after Aban.
    assert E_I-E_P==11968
    persian_inclusive=z["D"]+11968
    assert persian_inclusive==145623
    old_offset=persian_offset(399,12,18,True)
    new_offset=persian_offset(399,12,18,False)
    assert (old_offset+1,new_offset+1)==(145623,145618)
    assert E_P+old_offset==J
    assert E_P+new_offset==J-5
    assert jdn_julian(E_P+new_offset)==(1031,2,19)
    assert jdn_julian(J)==(1031,2,24)

    # Ptolemy 365-day Egyptian year with 5 epag at the end.
    egypt=J-E_N
    yrs,day_in_year=divmod(egypt,365)
    assert (egypt,yrs,day_in_year)==(649047,1778,77)
    assert (yrs+1,day_in_year//30+1,day_in_year%30+1)==(1779,3,18)
    assert egypt%7==0
    assert julian_jdn(714,2,26)-E_N==1461*365==533265
    assert julian_jdn(714,3,20)-(E_N+1461*365)==22

    # Independent Muslim arithmetical 30-year/11-leap tabular model;
    # do not confuse with historical observed crescent moon dates.
    assert sum(islamic_year_len(y) for y in range(1,31))==10631
    assert civil_hijri_from_jdn(J,E_H)==(422,2,28)
    assert civil_hijri_from_jdn(J,E_H_a)==(422,2,29)

    # Earliest discrete sensitivity to omitting the KK second correction H.
    sentinel=kk(27,11,22)
    assert (sentinel["S"],sentinel["I"],sentinel["N"],sentinel["Q"],
            sentinel["H"],sentinel["q"],sentinel["r"],sentinel["D"],
            sentinel["naive_q"])==(10072,10,10372,114589,1,162,702,10210,163)
    hits=0
    first=None
    for y in range(367):
        for m in range(12):
            for t in range(30):
                out=kk(y,m,t)
                if out["q"]!=out["naive_q"]:
                    hits+=1
                    if first is None:
                        first=(y,m,t)
    assert first==(27,11,22)
    assert hits==1169

    print("PASS 4 native epochs: Nabonassar, Yazdgird, Khandakhādyaka, arithmetic Hijri")
    print("PASS 1031-02-24 Julian JDN2097685 Wednesday in all retrospective models")
    print("PASS KK: S131760,I134,N135780,Q1494077,H13,q2125,r189,D133655")
    print("PASS 11968d India-Persia gap, Persia399 Esfand18 under after-Aban epag")
    print("PASS Persian after-year vs after-8 epag changes named date by 5 civil days")
    print("PASS Ptolemy 649047=1778*365+77, Egyptian1779 Athyr18")
    print("PASS civil Hijri422 Safar28 vs astronomical epoch Safar29 (tabular only)")
    print("PASS KK second correction needed: first early one-day split Y27 m11 t22, 1169/132120")
    print("HOLD astronomical/observed date, 632+1 competing era origin, local noon/sunrise boundaries")
    print("HOLD 703 remainder189 vs possible OCR180; original printed numeral awaits facsimile")

if __name__=="__main__":
    main()
