#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理33: Song Ji-yuan double year clocks & 28-mansion rounding holdout.
Only Fraction, standard library. No modern ephemeris, no fitting to targets.
Passage: Song Shi juan79 步氣朔/步日躔, 周天分, 期實, 歲差, 象限,
求二十八宿黃道度: 進位滿百為分，積度相減，最後其分就近約為太半少。
"""
from fractions import Fraction as F
from math import floor

DAY_LAW=7290
TROPICAL_N=2662626
SIDEREAL_N=213018017
PRECESS_N=7937
N=28613466
P=F('365.2572')   # Red/yellow 28-mansion source-table circumference
TROPICAL=F(TROPICAL_N,DAY_LAW)
SIDEREAL=F(SIDEREAL_N,80*DAY_LAW)
PRECESS=F(PRECESS_N,80*DAY_LAW)
Q_TEXT=F('91.3109')
Q_TROPICAL=TROPICAL/4
Q_SIDEREAL_TABLE=P/4
ORDER=list("斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕")
RED=list(map(F,["25","7.25","11.25","9.2572","15.5","17","8.75",
"16.5","12","15","11.25","17.25",".5","10.5","33.25","2.5",
"13.75","6.75","17.25","18.75","17","12","9.25","16","5.75",
"6.25","19.25","10.5"]))
YELLOW=list(map(F,["23","7","11","9.2572","16","18","9.5","18",
"12.75","15.5","11","16.5",".5","9.75","30.5","2.5","13.25",
"6.75","17.75","20","18.5","12.75","9.75","16.25","5.75","6",
"18.25","9.5"]))
XU_SEC=F('0.0072')

def solstice_epoch():
    leftover=SIDEREAL_N-(N*PRECESS_N)%SIDEREAL_N
    return (sum(RED[:3])+7+F(leftover,80*DAY_LAW))%P

def number_round(x,unit,rule):
    if rule=="floor":return floor(x/unit)*unit
    if rule=="near":return floor(x/unit+F(1,2))*unit
    raise ValueError(rule)

def calc_diff(t,quarter,input_rule=None,input_unit=None,
              output_rule=None,output_unit=None):
    # A provisional seasonal-quadrant rendering with a sidereal mansion ring.
    pos=t%P
    i=min(int(pos//quarter),3)
    rel=min(pos-i*quarter,quarter)
    d=min(rel,quarter-rel)
    if input_rule is not None:
        d=number_round(d,input_unit,input_rule)
    magnitude=d*(101-d)/1000
    if output_rule is not None:
        magnitude=number_round(magnitude,output_unit,output_rule)
    return magnitude if i%2==0 else -magnitude

def evaluated(quarter,input_rule=None,input_unit=None,
              output_rule=None,output_unit=None,winter=None):
    winter=solstice_epoch() if winter is None else winter
    loc=-winter
    values=[]
    mismatches=[]
    for i,(mansion,width,target) in enumerate(zip(ORDER,RED,YELLOW)):
        start=calc_diff(loc,quarter,input_rule,input_unit,
                        output_rule,output_unit)
        end=calc_diff(loc+width,quarter,input_rule,input_unit,
                      output_rule,output_unit)
        original=width+start-end
        published_base=original-(XU_SEC if i==3 else 0)
        displayed=F(floor(4*published_base+F(1,2)),4)
        if i==3:displayed+=XU_SEC
        values.append((mansion,original,displayed))
        if displayed!=target:
            mismatches.append(mansion)
        loc+=width
    return values,mismatches

def room_raw(winter,quarter):
    vals,_=evaluated(quarter,winter=winter)
    return vals[ORDER.index("室")][1]

def main():
    assert SIDEREAL_N-80*TROPICAL_N==PRECESS_N
    assert SIDEREAL-TROPICAL==PRECESS
    assert sum(RED)==sum(YELLOW)==P
    assert abs(Q_TEXT-Q_TROPICAL)<F(1,100000)
    assert abs(Q_TEXT-Q_SIDEREAL_TABLE)>F(1,1000)
    winter=solstice_epoch()
    assert abs(float(winter)-2.7059292866941016)<1e-10
    print("TROPICAL",float(TROPICAL),
          "SIDEREAL",float(SIDEREAL),
          "PRECESS annual phase",float(PRECESS),
          "tropical quarter",float(Q_TROPICAL),
          "original quartet",float(Q_TEXT),
          "wrong P/4",float(Q_SIDEREAL_TABLE))
    print("SIDEREAL - 80-scaled TROPICAL = PRECESS",PRECESS_N)
    tested=0
    for q in (Q_TEXT,Q_TROPICAL,Q_SIDEREAL_TABLE):
        values,bad=evaluated(q)
        assert bad==["室"],(q,bad)
        room=values[ORDER.index("室")][1]
        print("QUARTER",float(q),"raw 室",float(room),
              "above 18.125",float(room-F(145,8)),
              "match",28-len(bad),"/28")
        for stage in ("input","output"):
            for unit in (F(1,100),F(1,10000)):
                for rule in ("floor","near"):
                    params={"input_rule":rule,"input_unit":unit} if stage=="input" else {
                        "output_rule":rule,"output_unit":unit}
                    _,bad=evaluated(q,**params)
                    assert bad==["室"],(q,stage,unit,rule,bad)
                    tested+=1
    assert tested==24
    print("PASS 24 fine-unit controls: every scenario mismatch only 室.")
    lo,hi=F('2.70'),F('3.10')
    for _ in range(72):
        middle=(lo+hi)/2
        if room_raw(middle,Q_TEXT)>F(145,8):
            lo=middle
        else:hi=middle
    crossing=(lo+hi)/2
    assert abs(float(crossing)-2.858064705882353)<1e-11
    shift=crossing-winter
    print("Threshold for room to round down at historic quarter",
          float(crossing),"shift",float(shift),
          "equivalent years",float(shift/PRECESS))
    assert 11<shift/PRECESS<12
    print("PASS: seasonal quarter not sidereal quarter; historical display method still open.")
if __name__=="__main__":
    main()
