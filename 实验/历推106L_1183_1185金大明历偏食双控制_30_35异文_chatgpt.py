#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推106L：两场预登记月偏食之定朔、定望、交食分、退日正负控制。
1183-12-01：现代中国地方白昼月食，不能强制调用《金史》“夜间月食甚”分支。
1185-10-10(当地次日清晨)：定望不退，条件性初亏早日出触发第二退日规则。
月食定用分 30/35 是传本异文；两路同时保留，不靠NASA选择常数。
历法原值取《金史》21/22四库系电子表，未原叶逐字目校。Python标准库Fraction。
作者 ChatGPT-Web | 2026-11-08
"""
from fractions import Fraction as Q

D=Q(5230); Y=Q(1910224); L=Q(154445); BASE=88639656
TURN=Q(1441106066,10000); NODE=Q(1423199368,10000); QTERM=Y/24
JIN_OBS_LONGITUDE=Q(116*60+20,60)  # ONLY hypothetical city longitude, not ancient observatory
SOLAR={
    18: ("秋分",Q(940),Q(2480,10000),Q(2332,10000)),
    19: ("寒露",Q(911),Q(38576,10000),Q(2245,10000)),
    22: ("小雪",Q(508),Q(138940,10000),Q(19,100)),
    23: ("大雪",Q(276),Q(167852,10000),Q(19,100)),
}
# day: (class, day-start accumulator, daily gain/loss, day speed)
MOON={
     6: ("朓",Q(1968),Q(141),Q(1373)),
    10: ("朓",Q(1921),-Q(258),Q(1271)),
    19: ("朒",Q(1788),Q(219),Q(1281)),
    24: ("朒",Q(1870),-Q(278),Q(1408)),
}
# Bound from original sunrise table, not modern astronomical sunrise:
# 1183 大雪 -> 冬至; 1185 寒露 -> 霜降.
RANGE={1183:(Q("1557.52"),Q("1567.92")),1185:(Q("1366.14"),Q(1434))}
NASA_MAG={1183:Q("0.7013"),1185:Q("0.5038")}
SWISS_MAG={1183:Q("0.7013"),1185:Q("0.5044")}
# Swiss Ephemeris local event date (Julian calendar), UT time at maximum in seconds:
SWISS_PEAK={1183:Q(4*3600+1*60)+Q("14.8"),1185:Q(22*3600+28*60)+Q("50.9")}

def jdn_jul(y,m,d):
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def jul_from_jdn(J):
    c=J+32082; dd=(4*c+3)//1461; e=c-(1461*dd)//4
    mm=(5*e+2)//153
    return (dd-4800+mm//10, mm+3-12*(mm//10), e-(153*mm+2)//5+1)

def sex(i):
    return "甲乙丙丁戊己庚辛壬癸"[i%10]+"子丑寅卯辰巳午未申酉戌亥"[i%12]

# Fixed independently in 97/105L, from 1181-12-23 Julian and ancient indexed 望 day.
anchor_t=(BASE+1)*Y
anchor_m0=anchor_t-anchor_t%L
anchor_w=anchor_m0+13*L+L/2
J_OFFSET=jdn_jul(1181,12,23)-int(anchor_w//D)

def ancient_jdn(z):
    return int(z//D)+J_OFFSET

def clock(x):
    seconds=float((x%D)*86400/D)
    return f"{int(seconds//3600):02d}:{int(seconds%3600//60):02d}:{seconds%60:06.3f}"

def compute_phase(year,n,full):
    t=(BASE+year-1180)*Y
    m0=t-t%L
    z=m0+n*L+(L/2 if full else 0)
    season=int((z-t)//QTERM)%24
    name,acc,rate,diff=SOLAR[season]
    age=(z-t)%QTERM
    nday=int(age//D); rem=age%D
    solar=acc-sum((rate+i*diff for i in range(nday)),Q(0))-(rate+nday*diff)*rem/D
    lunar_day=int((z%TURN)//D)+1
    typ,macc,mrate,speed=MOON[lunar_day]
    x=(z%TURN)%D
    moon=macc+mrate*x/D
    signed_solar=-solar # all four solar cases 朓
    signed_moon=moon if typ=="朒" else -moon
    net=signed_solar+signed_moon
    fixed=z+net
    ingress=(z%NODE+signed_solar+10*signed_moon/127)%NODE
    return locals()

def compute_event(year,month,day):
    t=(BASE+year-1180)*Y
    m0=t-t%L
    target=jdn_jul(year,month,day)
    candidates=[n for n in range(14)
                if abs(ancient_jdn(m0+n*L+L/2)-target)<=2]
    assert len(candidates)==1, (year,candidates)
    n=candidates[0]
    new=compute_phase(year,n,False)
    full=compute_phase(year,n,True)
    assert new["lunar_day"] in (19,10)
    assert full["lunar_day"] in (6,24)
    assert full["typ"] in ("朓","朒")
    Rmin,Rmax=RANGE[year]
    near=min(full["ingress"],abs(full["ingress"]-NODE/2),NODE-full["ingress"])
    assert Q(1700)<near<Q(5100), "not a partial eclipse in the frozen old model"
    magnitude=(Q(5100)-near)/340

    # 朔：秋分後有“日法四分之三”進日規定；有日食在日入前的例外。
    # 本例若需要進日（1185），定朔入交遠離交點，排除該例外。
    new_date=ancient_jdn(new["fixed"])
    new_rest=new["fixed"]%D
    if new_rest>=3*D/4:
        assert year==1185 and new["season"]>=18
        new_node_distance=min(new["ingress"],NODE-new["ingress"])
        assert new_node_distance>Q(5500) # no solar eclipse possible here
        new_date+=1

    physical_full=ancient_jdn(full["fixed"])
    fixed_rest=full["fixed"]%D
    wang_pre_sunrise=fixed_rest<Rmin
    wang_after_sunrise=fixed_rest>Rmax
    assert wang_after_sunrise and not wang_pre_sunrise

    # Conditional extension of nighttime quadratic to a sunrise/daylight crossover.
    # When the historical domain preconditions are not satisfied, this is NOT a
    # sourced ancient definitive peak, only a bounded/proxy check for 初虧.
    fan_total=full["z"]%D+Q(1337)*full["net"]/full["speed"]
    assert int(fan_total//D)==0
    fan=fan_total%D
    assert D/4<fan<D/2
    x=D/2-fan
    qdelta=4*x*x/Q(100000)
    peak_extension=fan+qdelta
    bounds={}
    for thirty_or_35 in (30,35):
        U=magnitude*(thirty_or_35-magnitude)*2100/full["speed"]
        first=peak_extension-U
        last=peak_extension+U
        bounds[thirty_or_35]=(U,first,last)
    assert bounds[30][1]>Rmax and bounds[35][1]>Rmax if year==1183 else (bounds[30][1]<Rmin and bounds[35][1]<Rmin)
    first_before_sunrise=(year==1185) # under BOTH documented parameter variants
    nominal_full=physical_full-1 if first_before_sunrise else physical_full
    nominal_lunar_day=nominal_full-new_date+1
    assert nominal_lunar_day==15, (year,nominal_lunar_day)

    modern_lmt=(SWISS_PEAK[year]+JIN_OBS_LONGITUDE*240)%86400
    old_peak_seconds=peak_extension*86400/D
    time_residual=old_peak_seconds-modern_lmt

    return locals()

def main():
    assert anchor_w%D==Q(2045,2)
    for y,m,d,nexpect in ((1183,12,1,12),(1185,10,10,10)):
        x=compute_event(y,m,d)
        assert x["n"]==nexpect
        assert (y==1183 and (x["full"]["lunar_day"],x["new"]["lunar_day"])==(6,19)) or (
               y==1185 and (x["full"]["lunar_day"],x["new"]["lunar_day"])==(24,10))
        if y==1183:
            assert abs(x["magnitude"]-Q("7.015467804652498"))<Q(1,10**11)
            assert x["new_date"]==jdn_jul(1183,11,17)
            assert x["nominal_full"]==jdn_jul(1183,12,1)
            assert x["bounds"][30][1]>x["Rmax"] and x["bounds"][35][1]>x["Rmax"]
        else:
            assert abs(x["magnitude"]-Q("5.11782926287701"))<Q(1,10**11)
            assert x["new_date"]==jdn_jul(1185,9,26)  # 朔初定退9/25、秋分後進9/26
            assert x["nominal_full"]==jdn_jul(1185,10,10)
            assert x["bounds"][30][1]<x["Rmin"] and x["bounds"][35][1]<x["Rmin"]

        print("\nEVENT",y,m,d,"lunar month n",x["n"])
        for label,o in (("NEW",x["new"]),("FULL",x["full"])):
            print(label,"Gregorian? NO, Julian",jul_from_jdn(ancient_jdn(o["fixed"])),
                  "old clock",clock(o["fixed"]),"solar term",o["name"],"moon day",o["lunar_day"],
                  "solar",float(o["solar"]),"moon",float(o["moon"]),"net",float(o["net"]))
        print("M",float(x["magnitude"]),"modern Swiss",float(SWISS_MAG[y]*10),
              "NASA",float(NASA_MAG[y]*10))
        print("OLD SUNRISE bounds",clock(x["Rmin"]),clock(x["Rmax"]))
        print("WANG actually AFTER sunrise?",x["wang_after_sunrise"])
        print("candidate night-curve peak extension",clock(x["peak_extension"]),
              "Conditional LMT difference seconds",float(x["time_residual"]))
        for choice,(u,first,last) in x["bounds"].items():
            print("FORMULA",choice,"U",float(u),"first",clock(first),"last",clock(last),
                  "first before sunrise:",first<x["Rmin"])
        print("calendar nominal NEW",jul_from_jdn(x["new_date"]),
              "WANG",jul_from_jdn(x["nominal_full"]),"day",x["nominal_lunar_day"])
    print("\nPASS: BOTH historic lunar-duration variants retained; opposite sunrise/retreat branches.")
    print("SOURCE GATE: peak near daylight is conditional EXTRAPOLATION, not documented old night branch.")
    print("E3 GATE: ancient observatory longitude and manuscript witnesses are UNKNOWN.")

if __name__=="__main__":
    main()
