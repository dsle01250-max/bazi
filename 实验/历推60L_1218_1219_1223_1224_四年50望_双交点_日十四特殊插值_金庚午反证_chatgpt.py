#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推60L | 金《重修大明历》及《庚午元历》四个留出年份比较。

Target years: 1218,1219,1223,1224 (Julian calendar).
Original cycles: 金史卷21/22、元史卷56/57; no retuning on modern labels.
JDN anchor: 1220-06-17 JDN2166831 (from prior research).
NASA/EclipseWise types in 'compare' are read ONLY after computing ancient
predictions. Since those modern types were researched in advance, this is
NOT a blinded test. No historical visibility or source rounding claims.

Source transcription caveat:
 - Solar 日差 values are normalized as decimal dayparts based on available
   四庫/元史 online text; original printed tables not independently inspected.
 - Lunar day 14 is a special piecewise formula: 初數4065,末數1165,
   初損403,末益117. Its early segment is used for 1218-01-13.
"""
from fractions import Fraction as Q

DAY=5230
YEAR=1910224
SYNODIC=154445
TERM=Q(YEAR,24)
STEP=26*Q(SYNODIC,4)
NODE_BOUND=Q(5100+940)+Q(2148)*Q(10,127)
JDN_ANCHOR=2166831
TARGET_YEARS={1218,1219,1223,1224}
MODELS={
 "金旧京":(88639696,Q("144110.6066"),Q("142319.9368")),
 "庚午":(20275270,Q("144110.60206"),Q("142319.93062")),
}
# Indexed from winter solstice. Values shown only for terms encountered
# by candidate moons. Format: (name, initial_daily_rate, daily_delta,
#                       starting_accumulation, +1 increases accumulation).
SUN={
 0:("冬至","19.4864",".1900",0,1),
 1:("小寒","16.6874",".2029",276,1),
 7:("清明","3.8576",".2245",911,-1),
 8:("谷雨","7.3359",".2159",828,-1),
 9:("立夏","10.7136",".2029",693,-1),
12:("夏至","19.4864",".1900",0,1),
13:("小暑","16.6874",".2029",276,1),
17:("白露","3.5631",".2332",911,1),
19:("寒露","3.8576",".2245",911,-1),
20:("霜降","7.2559",".2159",828,-1),
21:("立冬","10.7136",".2029",693,-1),
}
# Index: (absolute accumulation, signed daily rate, sign of correction).
# 朓 gives negative correction, 朒 positive correction.
MOON={
 1:(0,513,-1), 4:(1393,332,-1),6:(1968,141,-1),
 8:(2148,-63,-1),10:(1921,-258,-1),12:(1311,-427,-1),
 14:(403,None,-1),16:(622,462,+1),18:(1479,309,+1),
 20:(2007,117,+1),22:(2140,-86,+1),24:(1870,-278,+1),
 25:(1592,-368,+1),26:(1224,-438,+1),28:(293,-293,+1),
}

def jdn_to_julian(j):
    a=j+32082
    b=(4*a+3)//1461
    c=a-(1461*b)//4
    d=(5*c+2)//153
    return b-4800+d//10,d+3-12*(d//10),c-(153*d+2)//5+1

def julian_to_jdn(y,m,d):
    a=(14-m)//12;y+=4800-a;m+=12*a-3
    return d+(153*m+2)//5+365*y+y//4-32083

def closest_node(x,period):
    """Nearest of two opposite nodal crossings in one full nodal cycle."""
    return min(x,period-x,abs(x-period/2))

def all_full_moons(epoch,years):
    root=epoch*YEAR
    ref=root-root%SYNODIC+STEP
    found={}
    for year in range(min(years)-2,max(years)+3):
        t=(epoch+year-1220)*YEAR
        initial=t-t%SYNODIC
        for k in range(-2,18):
            integral=initial+(4*k+2)*Q(SYNODIC,4)
            jdn=JDN_ANCHOR+integral//DAY-ref//DAY
            date=jdn_to_julian(jdn)
            if date[0] in years:
                found[integral]=date
    return sorted(found.items()),ref

def solar_correction(integral,annual_epoch):
    phase=(integral-annual_epoch*YEAR)%YEAR
    qi=int(phase//TERM)
    name,r0,delta,start,trend=SUN[qi]
    r0=Q(r0);delta=Q(delta)
    t=phase-qi*TERM
    whole=int(t//DAY)
    frac=(t%DAY)/DAY
    # At increase seasons the daily increment decreases; at decrease
    # seasons the magnitude of daily loss increases.
    change=(-1 if trend==+1 else +1)
    acc=Q(start)+trend*(
        whole*r0+change*delta*whole*(whole-1)/2+
        frac*(r0+change*delta*whole))
    assert 0<=acc<=940,(name,acc)
    signed=acc if qi<12 else -acc
    return signed,name,qi

def lunar_correction(integral,turn):
    phase=integral%turn
    idx=int(phase//DAY)+1
    frac=phase%DAY
    start,rate,sgn=MOON[idx]
    if idx==14:
        # 金史特殊行：初損403/初數4065，末益117/末數1165。
        # At 4065 the transition is at zero. Early branch only is exercised
        # by this four-year test; late branch retained as source rule.
        lag=(-Q(403)*(1-frac/Q(4065)) if frac<=4065
             else Q(117)*(frac-Q(4065))/Q(1165))
    else:
        lag=sgn*(Q(start)+Q(rate)*frac/DAY)
    return lag,idx,frac

def scan(model,li=0,years=TARGET_YEARS):
    epoch,turn,node=MODELS[model]
    allmonths,ref=all_full_moons(epoch,years)
    L=Q(li)*Q(4359,100000)
    results=[]
    for integral,mean_date in allmonths:
        raw=integral%node
        # Rigorous safe screening BEFORE invoking partial solar/lunar table.
        if closest_node(raw,node)>NODE_BOUND:
            continue
        annual_ep=epoch+mean_date[0]-1220
        sun,sun_term,qi=solar_correction(integral,annual_ep)
        lunar,lunar_day,within=lunar_correction(integral+L,turn)
        point=(raw+L/Q(18)+sun+lunar*Q(10,127))%node
        dist=closest_node(point,node)
        mag=(Q(5100)-dist)/340
        kind="不食" if mag<=0 else "全食" if mag>=10 else "偏食"
        true_integral=integral+L+sun+lunar
        true_date=jdn_to_julian(JDN_ANCHOR+true_integral//DAY-ref//DAY)
        results.append(dict(mean_date=mean_date,date=true_date,
                            solar_term=sun_term,lunar_day=lunar_day,
                            special=(lunar_day==14),kind=kind,mag=mag,
                            dist=dist,raw=raw))
    return allmonths,results

def verify():
    assert julian_to_jdn(1220,6,17)==JDN_ANCHOR
    assert NODE_BOUND>Q(6209) and NODE_BOUND<Q(6210)
    assert STEP==Q("1003892.5")
    groups={}
    for name,model,li in (
        ("金旧京","金旧京",0),
        ("庚午寻思干","庚午",0),
        ("庚午东向二万里","庚午",20000)):
        months,rows=scan(model,li)
        assert len(months)==50
        assert len(rows)==9
        assert [r["kind"] for r in rows]==[
            "偏食","偏食","全食","全食","偏食",
            "偏食","偏食","不食","不食"]
        groups[name]=rows
        print(name, "50 mean moons, 9 conservative candidates:")
        for r in rows:
            print("  mean",r["mean_date"],"corrected",r["date"],
                  "sun",r["solar_term"],"moon-day",r["lunar_day"],
                  "old mag",f"{float(r['mag']):.6f}","class",r["kind"])

    old=groups["金旧京"];east=groups["庚午东向二万里"]
    diffs=[e["mag"]-j["mag"] for j,e in zip(old,east)]
    bound_max=max(abs(x) for x in diffs)
    assert Q(".007")<bound_max<Q(".008")
    assert abs(float(diffs[6])-(-0.007167659094498521))<1e-11
    assert abs(float(diffs[1])-0.0014081876919389126)<1e-11
    assert all((x["mag"]>0)==(y["mag"]>0) for x,y in zip(old,east))
    print("  max |Jin-Gengwu East M| =",float(bound_max))
    print("  old claimed universal <0.007: REJECTED by 1223-10-11")
    print("  broader <0.008: survives nine candidates (not a proved universal bound)")

    # A held-out-from-scan catalogue comparison: NASA/EclipseWise global
    # type, not historic location-specific observation, and not blinded.
    modern=("P","P","T","T","P","P","P","N","N")
    ancient=tuple(
        "N" if r["kind"]=="不食" else
        "T" if r["kind"]=="全食" else "P"
        for r in groups["庚午寻思干"])
    assert ancient==modern
    # Extra 1224 faint penumbral events do not even survive conservative screen.
    gwmonths,_=scan("庚午",0,{1224})
    for date in ((1224,3,6),(1224,9,29)):
        options=[(abs(julian_to_jdn(*d)-julian_to_jdn(*date)),m)
                 for m,d in gwmonths]
        _,integral=min(options)
        _,_,node=MODELS["庚午"]
        assert closest_node(integral%node,node)>NODE_BOUND
    # Lunar-day 14 early-branch is genuinely exercised.
    for name in groups:
        jan=groups[name][0]
        assert jan["special"]
    print("PASS: 50 mean moons, two nodes, 9 candidates, no new wrong umbral types")
    print("HOLD: early/late lunar day14 source images, fractional rate notation,")
    print("      ancient visibility vs modern umbral magnitude, JDN anchor,")
    print("      strict obscured-data blind test (not performed).")

if __name__=="__main__":
    verify()
