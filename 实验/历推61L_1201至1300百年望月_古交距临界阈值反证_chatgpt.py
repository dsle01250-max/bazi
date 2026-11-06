#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推61L / 历法推理17: 庚午元历1201—1300平均望日近界扫描。

严格冻结60L参数，按古历生成全部平均望→双交点保守上界→
原日躔24气／月行28日修正→古食分；现代标签仅最后对照。
庚午历1220年代后方才成历，1201—1219都是反事实回算。
1220-06-17 JDN2166831仅供绝对日期单锚，并非遮蔽盲测。
在线《元史》表中字位、特殊日第7/14/21插值尚需影印校勘。
"""
from fractions import Fraction as Q

DAY,YEAR,SYNODIC=5230,1910224,154445
EPOCH=20275270
TURN=Q("144110.60206")
NODE=Q("142319.93062")
STEP=26*Q(SYNODIC,4)
JDN_ANCHOR=2166831
NODE_BOUND=Q(5100+940)+Q(2148)*Q(10,127)

# (节气,初日率,日差,节气初累计绝对值,累计上升/下降)
# 旧本“日差”小数解读沿用59/60L，未经原刻影印对照。
SUN=[
("冬至","19.4864",".1900",0,1),("小寒","16.6874",".2029",276,1),
("大寒","13.6911",".2159",508,1),("立春","10.4670",".2245",693,1),
("雨水","7.1114",".2332",828,1),("惊蛰","3.5631",".2332",911,1),
("春分","0.2480",".2332",940,-1),("清明","3.8576",".2245",911,-1),
("谷雨","7.3359",".2159",828,-1),("立夏","10.7136",".2029",693,-1),
("小满","13.8940",".1900",508,-1),("芒种","16.7852",".1900",276,-1),
("夏至","19.4864",".1900",0,1),("小暑","16.6874",".2029",276,1),
("大暑","13.6911",".2159",508,1),("立秋","10.4670",".2245",693,1),
("处暑","7.1114",".2332",828,1),("白露","3.5631",".2332",911,1),
("秋分","0.2480",".2332",940,-1),("寒露","3.8576",".2245",911,-1),
("霜降","7.2559",".2159",828,-1),("立冬","10.7136",".2029",693,-1),
("小雪","13.8940",".1900",508,-1),("大雪","16.7852",".1900",276,-1)]
# 28月行日次：(日初绝对朓朒,日率,月行修正正负号)
# 第7/14/21日不按普通线性行率计算。
MOON=[
(0,513,-1),(513,469,-1),(982,411,-1),(1393,332,-1),
(1725,243,-1),(1968,141,-1),(2109,None,-1),(2148,-63,-1),
(2085,-164,-1),(1921,-258,-1),(1663,-352,-1),(1311,-427,-1),
(884,-481,-1),(403,None,-1),(117,505,1),(622,462,1),
(1084,395,1),(1479,309,1),(1788,219,1),(2007,117,1),
(2124,None,1),(2140,-86,1),(2054,-184,1),(1870,-278,1),
(1592,-368,1),(1224,-438,1),(786,-493,1),(293,-293,1)]

def julian_from_jdn(j):
    a=j+32082
    b=(4*a+3)//1461
    c=a-(1461*b)//4
    d=(5*c+2)//153
    return b-4800+d//10,d+3-12*(d//10),c-(153*d+2)//5+1

def nearest_node(x):
    return min(x,NODE-x,abs(x-NODE/2))

def all_mean_full_moons():
    root=EPOCH*YEAR
    ref=root-root%SYNODIC+STEP
    found={}
    for year in range(1199,1303):
        t=(EPOCH+year-1220)*YEAR
        base=t-t%SYNODIC
        for k in range(-2,18):
            integral=base+(4*k+2)*Q(SYNODIC,4)
            date=julian_from_jdn(JDN_ANCHOR+integral//DAY-ref//DAY)
            if 1201<=date[0]<=1300:
                found[integral]=date
    return sorted(found.items())

def solar_correction(integral,year):
    phase=(integral-(EPOCH+year-1220)*YEAR)%YEAR
    term=Q(YEAR,24)
    qi=int(phase//term)
    title,r0,delta,start,trend=SUN[qi]
    r0,delta=Q(r0),Q(delta)
    t=phase-qi*term
    n=int(t//DAY)
    frac=(t%DAY)/DAY
    sign_change=-1 if trend==1 else 1
    acc=Q(start)+trend*(n*r0+sign_change*delta*n*(n-1)/2+
                         frac*(r0+sign_change*delta*n))
    assert 0<=acc<=940,(year,qi,acc)
    return (acc if qi<12 else -acc),qi

def lunar_correction(integral):
    phase=integral%TURN
    d=int(phase//DAY)+1
    frac=phase%DAY
    start,rate,sign=MOON[d-1]
    if d==7:
        # 初数4648/末数582，初益43末损4；需原影印核校
        acc=Q(2109)+(Q(43)*frac/4648 if frac<=4648
                      else Q(43)-Q(4)*(frac-4648)/582)
        corr=-acc
    elif d==14:
        # 初数4065/末数1165，初损403末益117
        corr=(-Q(403)*(1-frac/Q(4065)) if frac<=4065
              else Q(117)*(frac-Q(4065))/Q(1165))
    elif d==21:
        # 初数3483/末数1747，初益27末损11；需原影印核校
        corr=Q(2124)+(Q(27)*frac/3483 if frac<=3483
                       else Q(27)-Q(11)*(frac-3483)/1747)
    else:
        corr=sign*(Q(start)+Q(rate)*frac/DAY)
    return corr,d

def scan():
    full_moons=all_mean_full_moons()
    raw_near=[]
    out=[]
    for integral,date in full_moons:
        raw=nearest_node(integral%NODE)
        if Q(3500)<=raw<=Q(4400):
            raw_near.append(date)
        if raw>NODE_BOUND:
            continue
        sun,qi=solar_correction(integral,date[0])
        moon,d=lunar_correction(integral)
        corrected=nearest_node((integral%NODE+sun+moon*Q(10,127))%NODE)
        mag=(Q(5100)-corrected)/340
        out.append(dict(date=date,D=corrected,M=mag,qi=qi,lunar_day=d,
                        raw=raw,S=sun,A=moon))
    assert len(full_moons)==1237
    assert len(out)==215
    assert len(raw_near)==29
    corrected_near=[r for r in out if Q(3500)<=r["D"]<=Q(4400)]
    window=[r for r in out if Q("3582.82")<=r["D"]<=Q("4136.74")]
    assert len(corrected_near)==35
    assert len(window)==26
    return full_moons,out,raw_near,corrected_near,window

def verify():
    full,out,raw,near,window=scan()
    by_date={r["date"]:r for r in out}
    canaries={
      (1221,5,8):("4136.739655403487","2.8331186605779797",9,12,"N",-0.0329),
      (1268,4,28):("4198.115013450139","2.652602901617239",8,3,"P",0.2224),
      (1297,10,2):("4263.780018773857","2.459470533018069",19,6,"P",0.1566),
    }
    for date,(dist,mag,qi,day,modern_type,modern_umbral) in canaries.items():
        r=by_date[date]
        assert abs(float(r["D"])-float(dist))<1e-9,date
        assert abs(float(r["M"])-float(mag))<1e-9,date
        assert (r["qi"],r["lunar_day"])==(qi,day)
        print(date,"D",float(r["D"]),"old-M",float(r["M"]),
              "modern catalogue",modern_type,modern_umbral,
              "qi",qi,"moon-day",day)
    # The N must be on the non-eclipse side of any putative D<L cutoff,
    # while the P at larger D must be on its eclipse side: impossible.
    n=by_date[(1221,5,8)]["D"]
    p=by_date[(1297,10,2)]["D"]
    assert n<p
    print("DISPROVED: a single constant L with (D<L)=modern umbral eclipse.")
    print("Gap P@1297 minus N@1221:",float(p-n),"ancient parts")
    print("1237 unique mean moons; 215 screened; 29 raw 3500-4400;")
    print("35 corrected 3500-4400; 26 in earlier post-hoc 3582.82-4136.74.")
    print("LIMIT: modern labels known in advance, not blinded.")
    print("LIMIT: old almanac observational visibility != modern global umbral type.")
    print("LIMIT: source tables and time anchor not visually collated.")
    return True

if __name__=="__main__":
    verify()
