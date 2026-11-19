#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P90: two textual palace examples from Shilin Guangji plus one from
the Qing Gujin Tushu Jicheng quotation of Zhangguo Xingzong.
This is E1 in-text regression, NOT pre-registered E3 historical holdout.
Solar-palace numbers are earthly branch slots, NOT modern western signs.
"""
BRANCH="子丑寅卯辰巳午未申酉戌亥"
CASES=[
    ("Shilin_起安命例", "卯", "子", "午"),
    ("Shilin_推命宫", "戌", "巳", "申"),
    ("Gujin_Zhangguo_安命度法", "子", "酉", "午"),
]
STAR_DEGREE_CASES=[
    (("虚",6),("星",5)),
    (("女",3),("柳",4)),
]

def num(s: str)->int:
    return BRANCH.index(s)

def install_sun_and_count_to_mao(sun_index:int, hour_index:int)->int:
    """Place birth time h at sun palace; count forward until 卯=3."""
    palace=sun_index
    branch=hour_index
    for _ in range(12):
        if branch==3:
            return palace
        branch=(branch+1)%12
        palace=(palace+1)%12
    raise AssertionError("12-cycle should always reach Mao")

def closed(sun_index:int,hour_index:int)->int:
    return (sun_index+3-hour_index)%12

def month_proxy(month_index:int,hour_index:int)->int:
    """Strictly conditional A=1-m; month boundary is not proven."""
    return (4-month_index-hour_index)%12

def test():
    for source,sun,hour,expected in CASES:
        a,h,exp=num(sun),num(hour),num(expected)
        got=install_sun_and_count_to_mao(a,h)
        assert got==exp==closed(a,h)
        print(source,sun,hour,"=>",BRANCH[got])
    for a in range(12):
        for h in range(12):
            m=closed(a,h)
            assert install_sun_and_count_to_mao(a,h)==m
            assert closed((a+1)%12,(h+1)%12)==m
            assert closed((a+1)%12,h)==(m+1)%12
            assert closed(a,(h+1)%12)==(m-1)%12
    for mon in range(1,13):
        for h in range(12):
            hypothetical_sun=(1-mon)%12
            assert closed(hypothetical_sun,h)==month_proxy(mon,h)
    assert BRANCH[month_proxy(3,num("巳"))]=="申"
    wrong=sum(BRANCH[(num(a)+3+num(h))%12]==expected
              for _,a,h,expected in CASES)
    assert wrong==1  # wrong sign fits first example only
    copied=sum(solar[1]==natal[1] for solar,natal in STAR_DEGREE_CASES)
    assert copied==0  # naive "copy numbered lunar-mansion degree" fails
    print("PASS 3/3 historical in-text palace examples,")
    print("144/144 ring-count/closed-form; three 144-case symmetries;")
    print("144/144 month-proxy conditional bridge.")
    print("FAIL negative control: plus-time sign 1/3;",
          "literal stellar-degree number copy",copied,"/2.")
    print("NOT_TESTED: old degree units, source manuscript image,")
    print("actual palace-depth-to-lunar-mansion crosswalk and E3.")
if __name__=="__main__":
    test()
