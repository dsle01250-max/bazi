#!/usr/bin/env python3
"""P52 量天尺候选：4宫×30列之已发表转录结构 + 条件赤道等弧负控。

NOT original image-verified. Modern secondary transcription:
https://lhttjdr.github.io/calendar/docs/folk/qizheng
Textual printed examples:
图书集成·艺术典卷567《张果星宗》安命度法、定限度法;
《星学大成》卷三 起大限。
Historic red lengths below sourced from P49 frozen 宋史卷79 (1106).
NO inference that a later Zhang Guo edition used exactly 1106 red coordinates.
"""
from decimal import Decimal, ROUND_HALF_UP
import csv
import sys

D=Decimal
UNCERTAIN={("子",1),("子",12),("子",21),("丑",1),("巳",10),("午",15)}

def table(branch, col):
    assert 1 <= col <= 30
    if branch=="子":
        if col<=11: return "危",12-col
        if col<=20: return "虚",21-col
        return "女",32-col
    if branch=="丑":
        if col<=2: return "女",2-col
        if col<=9: return "牛",9-col
        return "斗",33-col
    if branch=="巳":
        if col<=9: return "轸",10-col
        if col<=28: return "翼",29-col
        return "张",45-col
    if branch=="午":
        if col<=14: return "张",15-col
        if col<=20: return "星",21-col
        return "柳",34-col
    raise ValueError(branch)

def locate(branch,lodge,degree):
    return [col for col in range(1,31) if table(branch,col)==(lodge,degree)]

def degree_from_start_red_1106(lodge, degree):
    # Conditional cross-period control using published 1106 赤道宿度,
    # and later Zhang Guo boundary approximate 女2/柳3.
    base=D("11.25")-D(2)
    if lodge=="女": return D(degree)-D(2)
    if lodge=="虚": return base+D(degree)
    if lodge=="危": return base+D("9.2572")+D(degree)
    raise ValueError(lodge)

def degree_into_noon_red_1106(distance):
    # 午宫 start 柳3.0; 柳 red total13.75, 星 total6.75
    rem_liu=D("13.75")-D(3)
    rem_xing=D("6.75")
    if distance < rem_liu:
        return "柳",D(3)+distance
    if distance < rem_liu+rem_xing:
        return "星",distance-rem_liu
    return "张",distance-rem_liu-rem_xing

def half_up(value):
    return int(value.quantize(D(1),rounding=ROUND_HALF_UP))

def compare(sun_lodge, sun_degree):
    source=locate("子",sun_lodge,sun_degree)
    assert len(source)==1,(sun_lodge,sun_degree,source)
    col=source[0]
    same=table("午",col)
    next_col=table("午",col+1) if col<30 else None
    dist=degree_from_start_red_1106(sun_lodge,sun_degree)
    dst,exact=degree_into_noon_red_1106(dist)
    continuous=(dst,half_up(exact))
    return col,same,next_col,(dst,exact),continuous

def age_from_column(col):
    # The printed 30 slots run in reverse from palace end to beginning.
    # Model extracted from second-hand chart, NOT a proven universal age law.
    return 10+(31-col+2)//3

def test():
    cells=[(branch,col,table(branch,col)) for branch in ("子","丑","巳","午") for col in range(1,31)]
    assert len(cells)==120
    assert len(set((b,c) for b,c,_ in cells))==120
    assert len(locate("子","虚",6))==1
    assert table("子",15)==("虚",6) and table("午",15)==("星",6)
    assert table("午",16)==("星",5)
    assert table("子",29)==("女",3) and table("午",29)==("柳",5)
    assert table("午",30)==("柳",4)
    a=compare("虚",6)
    b=compare("女",3)
    # Preserved original answers: 星5 and 柳4
    assert a[1]==("星",6) and a[2]==("星",5)
    assert b[1]==("柳",5) and b[2]==("柳",4)
    assert a[4]==("星",5) and a[3]==("星",D("4.50"))
    assert b[4]==("柳",4) and b[3]==("柳",D("4"))
    # PREREGISTERED discriminator, not a matched manuscript example:
    c=compare("危",10)
    assert c[0]==2 and c[1]==("张",13)
    assert c[2]==("张",12)
    assert c[3]==("张",D("11.0072")) and c[4]==("张",11)
    # Named age controls only; do not silently invent 柳 in phrase "三四五度下".
    age_examples=[
        ("午","星",5,15), ("午","张",11,20), ("午","张",12,20),
        ("午","张",13,20), ("巳","翼",10,13)
    ]
    scored=[]
    for branch,lodge,deg,claimed in age_examples:
        matches=locate(branch,lodge,deg)
        assert len(matches)==1
        col=matches[0]
        got=age_from_column(col)
        scored.append((branch,lodge,deg,col,got,claimed,got==claimed))
    assert sum(int(s[-1]) for s in scored)==3
    return cells,scored

if __name__=="__main__":
    cells,scored=test()
    if "--csv" in sys.argv:
        w=csv.writer(sys.stdout)
        w.writerow(["宫","列号1至30_逆序","宿","宿内整数度","转录疑读","证据性质"])
        for branch,col,(lodge,degree) in cells:
            w.writerow([branch,col,lodge,degree,int((branch,col) in UNCERTAIN),"依据二手分段转录机械展开；非直接古图逐格校验"])
    else:
        print("ALL_ASSERTIONS_PASS")
        for label,source in [("虚6",("虚",6)),("女3",("女",3)),("危10_预登记",("危",10))]:
            col,same,nextcol,exact,rounded=compare(*source)
            print(label, "source_col",col,"same",same,"next",nextcol,
                  "1106_red_conditional",exact,"rounded",rounded)
        print("AGE_EXPLICIT_NAMED",scored)
        print("named_age_matches",sum(int(s[-1]) for s in scored),"/",len(scored))
        print("CAUTION: original 569 engraving not directly visually authenticated; 8 palace rows remain.")
