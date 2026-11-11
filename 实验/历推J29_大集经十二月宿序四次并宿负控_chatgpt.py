#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J29: test twelve-month 大集经42 lodge-value DAY table (360 day cells,
four same-day DOUBLE lodges, 364 emitted mansion labels).
Source: https://zh.wikisource.org/zh-hans/大方等大集經/卷42
PDF parallel: Yang Gang 2019 paper p135 reports June WHITE day 13 versus
the electronic sutra's June WHITE day 12. This variant is UNDECIDED.
NO absolute epoch/calendar-conversion for this 360-cell idealized template.
"""
from collections import Counter
from math import floor
LODGES="昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 辟 奎 娄 胃".split()
MONTHS=(8,9,10,11,12,1,2,3,4,5,6,7)
DOUBLES=frozenset({(10,"白",3),(5,"黑",2),(6,"白",12),(7,"白",9)})
MONTH_STARTS={8:"胃",9:"毕",10:"参",11:"柳",12:"张",
              1:"轸",2:"亢",3:"房",4:"尾",5:"斗",6:"虚",7:"辟"}
OBSERVED={  # explicit transcription controls, not 360 independent manuscripts
 (8,"黑",1):("胃",),(8,"白",1):("房",),(8,"白",15):("昴",),
 (9,"黑",1):("毕",),(9,"黑",9):("翼",),
 (9,"白",1):("尾",),(9,"白",9):("辟",),(9,"白",15):("觜",),
 (10,"黑",1):("参",),(10,"白",3):("女","虚"),
 (5,"黑",2):("牛","女"),
 (6,"白",12):("牛","女"),(6,"白",13):("虚",),
 (7,"白",9):("牛","女"),(7,"白",15):("娄",),
}
def generate(doubles=DOUBLES):
    current=LODGES.index("胃")
    rows=[]
    for month in MONTHS:
        for half in ("黑","白"):
            for day in range(1,16):
                names=[LODGES[current]]
                current=(current+1)%28
                if (month,half,day) in doubles:
                    names.append(LODGES[current])
                    current=(current+1)%28
                rows.append((month,half,day,tuple(names)))
    return rows,LODGES[current]
def lookup(rows,month,half,day):
    return next(row[3] for row in rows if row[:3]==(month,half,day))
def lunar_tithi_instant(sun_lon, moon_lon):
    elong=(moon_lon-sun_lon)%360
    return (int(floor(elong/12))+1,elong)
def tests():
    assert len(LODGES)==28 and len(set(LODGES))==28
    assert MONTHS[0]==8
    rows,next_first=generate()
    assert len(rows)==360 and len(DOUBLES)==4
    assert Counter(len(row[3]) for row in rows)=={1:356,2:4}
    assert sum(len(row[3]) for row in rows)==364 == 13*28
    assert next_first=="胃" and rows[-1]==(7,"白",15,("娄",))
    for m,expect in MONTH_STARTS.items():
        assert lookup(rows,m,"黑",1)==(expect,),(m,lookup(rows,m,"黑",1))
    for (m,h,d),expect in OBSERVED.items():
        assert lookup(rows,m,h,d)==expect,(m,h,d,lookup(rows,m,h,d),expect)
    assert lookup(rows,9,"black" if False else "黑",9)==("翼",)
    assert lookup(rows,9,"白",9)==("辟",)
    # Fixed initial 胃 anchor: uncorrected 28-day sequence.
    anch=LODGES.index("胃")
    exact=sum(len(names)==1 and names[0]==LODGES[(anch+i)%28]
              for i,(_,_,_,names) in enumerate(rows))
    includes=sum(LODGES[(anch+i)%28] in names
                 for i,(_,_,_,names) in enumerate(rows))
    assert (exact,includes)==(77,78)
    max_fit=max(sum(len(names)==1 and names[0]==LODGES[(phase+i)%28]
                    for i,(_,_,_,names) in enumerate(rows)) for phase in range(28))
    assert max_fit==193 # even after fitting one free initial phase
    # Competing thesis variant: shift June WHITE 12 -> 13, leaving annual total.
    candidate=(DOUBLES-{(6,"白",12)})|{(6,"白",13)}
    rival,other_next=generate(candidate)
    assert other_next==next_first
    assert lookup(rival,6,"白",12)==("牛",)
    assert lookup(rival,6,"白",13)==("女","虚")
    assert lookup(rows,6,"白",12)==("牛","女")
    assert lookup(rows,6,"白",13)==("虚",)
    # 930-10-03 Julian, 09UT, Swiss Moshier J28 stored regression values.
    t,e=lunar_tithi_instant(194.6875403437467,294.8749825684261)
    assert t==9 and 100<e<101
    assert [lookup(rows,m,"白",9)[0] for m in (8,9,10)]==["危","辟","胃"]
    assert "翼" not in [lookup(rows,m,"白",9)[0] for m in (8,9,10)]
    assert lookup(rows,3,"白",9)==("翼",) # blind month-number fitting makes fake match
    try:
        import swisseph as swe
    except ImportError:
        print("SKIP optional Swiss Ephemeris historic transition regression")
    else:
        def elong(day,hour):
            jd=swe.julday(930,10,day,hour,swe.JUL_CAL)
            sun=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH)[0][0]
            moon=swe.calc_ut(jd,swe.MOON,swe.FLG_MOSEPH)[0][0]
            return (moon-sun)%360
        assert elong(2,23+44/60)<96<elong(2,23+45/60)
        assert 100<elong(3,9)<101
    print("PASS J29: 12 months x 30 day cells = 360; 4 double cells => 364 mansion labels")
    print("PASS J29: 12 black-1 starts and 15 source spot checks; year closes 胃")
    print("NEGATIVE fixed 胃 28-day no-jump exact %d/360, includes %d/360" % (exact,includes))
    print("NEGATIVE even one fitted 28-day phase max exact %d/360" % max_fit)
    print("VARIANT: scholar June white-13 vs scripture white-12 differs 2 day labels")
    print("930 birth instant waxing tithi9; local sunrise tithi requires location/dayboundary")
    print("UNRESOLVED: P4058v original characters, 唐六典月之宿 typing, P4071 實仇")
if __name__=="__main__":
    tests()
