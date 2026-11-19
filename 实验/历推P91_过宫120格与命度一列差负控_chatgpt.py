#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P91 local 120-cell 量天尺 hypothesis, NOT original image transcription.
Data are taken from a modern researcher's *partial* transcription of four
palaces in 清《古今图书集成》卷569《钦天监校正授时过宫度图》:
https://lhttjdr.github.io/calendar/docs/folk/qizheng
Only book-internal examples are used; no E3 blind historical validation.
"""
from math import ceil

def run(lodge, highest, lowest):
    return [(lodge, n) for n in range(highest,lowest-1,-1)]

TABLE = {
    "子":run("危",11,1) + run("虚",9,1) + run("女",11,2),
    "丑":[("女",1),("女",0)] + run("牛",6,0) + run("斗",23,3),
    "巳":run("轸",9,1) + run("翼",19,1) + run("张",16,15),
    "午":run("张",14,1) + run("星",6,1) + run("柳",13,4),
}
# Caution: "翼十九" and some "初" or combined glyphs are disputed.
BOOK_ANNMING = [
    ("子",("虚",6),"午",("星",5)),
    ("子",("女",3),"午",("柳",4)),
]
BOOK_YOUTH_PERIOD = [
    ("星",5,15),("柳",4,11),("柳",5,11),
    ("张",11,20),("张",12,20),("张",13,20),
]

def where(palace, symbol):
    try:
        return TABLE[palace].index(symbol)+1
    except ValueError as ex:
        raise ValueError(f"outside partial table: {palace},{symbol}") from ex

def at(palace, col):
    if not 1<=col<=30:
        raise IndexError(f"no column {col} in {palace}")
    return TABLE[palace][col-1]

def relative_age(col):
    # Tentative "three columns per age" convention from cited researcher.
    return 10 + ceil((31-col)/3)

def main():
    assert set(TABLE)=={"子","丑","巳","午"}
    assert sum(len(row) for row in TABLE.values())==120
    assert all(len(row)==30 for row in TABLE.values())
    assert len({v for row in TABLE.values() for v in row})>=0 # no claim unique
    for palace,row in TABLE.items():
        print("partial palace",palace,"first",row[0],"last",row[-1])
    for source,symbol,target,expected in BOOK_ANNMING:
        sourcecol=where(source,symbol)
        direct=at(target,sourcecol)
        targetcol=where(target,expected)
        shifted=at(target,sourcecol+1)
        print("book",source,symbol,"sourcecol",sourcecol,
              "direct",direct,"target",target,expected,
              "targetcol",targetcol,"shifted",shifted)
        assert direct != expected
        assert shifted == expected
        assert targetcol-sourcecol == 1
    good=0
    for lodge,degree,bookage in BOOK_YOUTH_PERIOD:
        col=where("午",(lodge,degree))
        pred=relative_age(col)
        good += pred==bookage
        print("youth",lodge,degree,"col",col,"age",pred,
              "text",bookage,"PASS" if pred==bookage else "FAIL")
    assert good==5 and len(BOOK_YOUTH_PERIOD)==6
    assert where("子",("女",2))==30
    try:
        at("午",where("子",("女",2))+1)
    except IndexError:
        print("UNDEFINED: global +1 offset would require column31/cross-palace rule")
    else:
        raise AssertionError("global +1 must NOT wrap silently")
    print("PASS 120-cell 4-palace lookup, two +1 textual differences,")
    print("5/6 age text checks; 1/6 negative result retained.")
    print("NOT_VERIFIED original copper-print row glyphs, house bounds,")
    print("ancient fractional degrees, birth time, E3–E5, remote CI.")
if __name__ == "__main__":
    main()
