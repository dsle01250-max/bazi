#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理32：以原宋积日法复算1098/1104/1105冬至，再检验宿度零点和守恒归整。
Python 3.9+ standard library only. Fraction exact ancient calendar arithmetic.
DO NOT treat textual recorded hour as independent observational accuracy.
Source: 宋史卷79；元史卷52；古今图书集成历法典卷44；梅文鼎历算全书卷14。
"""
from fractions import Fraction as F
from math import floor

N_1105 = 28613466  # Song79, Kaiyun 1106 nominal calendar, preceding winter 1105
YEAR_PART = 2662626  # 期实
DAY_LAW = 7290
SIXTY = 60 * DAY_LAW
CIRCLE_SMALL = 213018017
PRECESSION = 7937
DU_SMALL = 583200
P = F("365.2572")  # 28 mansion red and yellow source-table summed circumference
SEC = F("0.0072")
STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
ORDER = list("斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕")
RED = list(map(F, ["25","7.25","11.25","9.2572","15.5","17","8.75",
    "16.5","12","15","11.25","17.25",".5","10.5","33.25","2.5",
    "13.75","6.75","17.25","18.75","17","12","9.25","16","5.75",
    "6.25","19.25","10.5"]))
YELLOW = list(map(F, ["23","7","11","9.2572","16","18","9.5","18",
    "12.75","15.5","11","16.5",".5","9.75","30.5","2.5","13.25",
    "6.75","17.75","20","18.5","12.75","9.75","16.25","5.75","6",
    "18.25","9.5"]))
assert DAY_LAW*60==SIXTY
assert len(ORDER)==len(RED)==len(YELLOW)==28
assert sum(RED)==sum(YELLOW)==P
assert RED[3]==F(37,4)+SEC and YELLOW[3]==F(37,4)+SEC

def solstice_clock(year):
    n=N_1105+year-1105
    total=(n*YEAR_PART)%SIXTY
    day,small=divmod(total,DAY_LAW)
    index=(15+day)%60  # 己卯=sexagenary index 15; q counts days from that anchor
    return (STEMS[index%10]+BRANCHES[index%12], F(100*small,DAY_LAW), day, small)

def winter_dou(year):
    n=N_1105+year-1105
    rem=(n*PRECESSION)%CIRCLE_SMALL
    # 虚宿七度：斗25+牛7.25+女11.25+虚7 = 50.5 from Dou start
    return (sum(RED[:3])+7+F(CIRCLE_SMALL-rem,DU_SMALL))%P

def correction(t):
    t%=P
    quadrant=P/4
    sector=min(int(t//quadrant),3)
    x=t-sector*quadrant
    d=min(x,quadrant-x)
    size=d*(101-d)/1000
    return size if sector%2==0 else -size

def raw_mansions(dou):
    t=-dou
    out=[]
    for w in RED:
        out.append(w-correction(t+w)+correction(t))
        t+=w
    assert sum(out)==P
    return out

def round_q(x):
    return F(floor(4*x+F(1,2)),4)

def normalize(raw):
    # Keep the separately documented 虚宿秒72 in all models.
    return [x-(SEC if i==3 else 0) for i,x in enumerate(raw)]

def independent(raw):
    return [round_q(x)+(SEC if i==3 else 0)
            for i,x in enumerate(normalize(raw))]

def quota(raw,groups):
    a=normalize(raw)
    out=[None]*28
    for group in groups:
        base={i:floor(4*a[i]) for i in group}
        needed=floor(4*sum(a[i] for i in group)+F(1,2))-sum(base.values())
        ranked=sorted(group,key=lambda i:(4*a[i]-base[i],-i),reverse=True)
        for i in group:
            out[i]=F(base[i]+int(i in ranked[:needed]),4)+(SEC if i==3 else 0)
    assert len(out)==28 and all(v is not None for v in out)
    return out

def cumulative(raw,dou):
    # Independently round yellow cumulative boundaries then take differences.
    t=-dou
    boundaries=[t-correction(t)]
    for w in RED:
        t+=w
        boundaries.append(t-correction(t))
    b=[round_q(x-(SEC if i>3 else 0)) for i,x in enumerate(boundaries)]
    return [b[i+1]-b[i]+(SEC if i==3 else 0) for i in range(28)]

def bad(model):
    return [ORDER[i] for i in range(28) if model[i]!=YELLOW[i]]

def main():
    observed={1098:("甲子",91),1104:("丙申",37),1105:("辛丑",62)}
    for y,(day,刻) in observed.items():
        actual,fractional,_,_ = solstice_clock(y)
        assert actual==day and floor(fractional)==刻
        print("WINTER",y,"积日干支",actual,"原刻",float(fractional),
              "原文整数刻",刻)
    # Rounding to nearest whole 刻 would fail first two historic reports.
    assert floor(solstice_clock(1098)[1]+F(1,2))==92
    assert floor(solstice_clock(1104)[1]+F(1,2))==38
    assert solstice_clock(1106)[0]=="丙午"

    z=winter_dou(1105)
    assert abs(float(z)-2.7059292866941016)<1e-10
    annual=F(PRECESSION,DU_SMALL)
    shift=F(3)-z
    assert 21<F(shift/annual)<22
    print("SONG79 winter Dou",float(z),
          "Dou3 needs",float(shift),"ancient du, equivalent",
          float(shift/annual),"years of precession")
    assert winter_dou(1104)!=z!=winter_dou(1106)
    assert abs(float(F(CIRCLE_SMALL,DU_SMALL)-P))<0.0001

    raw=raw_mansions(z)
    scenarios=[
        ("separate nearest",independent(raw),27,["室"]),
        ("one-circle Hamilton",quota(raw,[list(range(28))]),26,["室","鬼"]),
        ("seven-mansion group quota",quota(raw,[list(range(j,j+7))
              for j in range(0,28,7)]),26,["奎","箕"]),
        ("quarter-rounded cumulative boundaries",cumulative(raw,z),
              20,["女","室","娄","昴","毕","井","鬼","轸"]),
    ]
    for label,values,hits,wrong in scenarios:
        actual=bad(values)
        assert len(actual)==28-hits and actual==wrong,(label,actual)
        print("DISPLAY",label,"hits",hits,"/28","mismatch",actual,
              "total",float(sum(values)))
    assert sum(scenarios[0][1])==P+F(1,4)
    assert all(sum(scenarios[i][1])==P for i in (1,2,3))
    hypothetical=raw_mansions(F(3))
    assert not bad(independent(hypothetical))
    assert not bad(quota(hypothetical,[list(range(28))]))
    print("DOU3 28/28 only under an UNVERIFIED editorial zero shift.")
    print("PASS: cross-era time phase, documented integer 刻, and nonfitted Song table negatives.")

if __name__=="__main__":
    main()
