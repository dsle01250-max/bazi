#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理67：两种文献历首、703空日相位和两地点经度的负控制。

来源：
- 《开元占经》卷104：657显庆二年二月初一，703/11、429与169。
- 《新唐书·历四下》：714“断取近距”、朔虚126。
- 《四库全书总目·开元占经》：指出714、657记载冲突，主张657。
- 李淑浩、钮卫星2026《中国科技史杂志》：不同版本常数可能编码
  657年亚历山大/长安的两个历元时刻，但论文全文尚未得到。
本程序只验证条件性整数算术、民用绝对日期和一个【简化的】
经度差假设，不自称完成对原历元算位的历史复原。
"""
from math import floor

BASE=703
LUNAR_COEF=11
N=21150
EPOCH=(657,3,20)
CHANGAN_LON=108.94
ALEXANDRIA_LON=29.9187

CHINESE_657_OFFICIAL_DAY_OFFSETS=(0,30,59,89,119,148,178,207,237,266,296)
STATES={
    "H1: 126 is direct small remainder":169,
    "H2: 126 is complementary remainder":620,
    "H3: direct +429+169":598,
    "H4: 429 only":429,
    "H5: 160 hypothetical (NOT reading 160加 as confirmed)":160,
}

def jdn_jul(y:int,m:int,d:int)->int:
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def jiuzhi_candidate(n:int,c:int)->tuple[int,int,int]:
    """q=floor((11n+c)/703), remainder r, elapsed ordinary days D=n-q."""
    q,r=divmod(LUNAR_COEF*n+c,BASE)
    return q,r,n-q

def chinese_match_count(c:int)->int:
    pred=[
        jiuzhi_candidate(30*k,c)[2]
        for k in range(len(CHINESE_657_OFFICIAL_DAY_OFFSETS))
    ]
    return sum(a==b for a,b in zip(pred,CHINESE_657_OFFICIAL_DAY_OFFSETS))

def main():
    assert 57*12==684
    assert (7*684+132)//228==21
    assert 30*(684+21)==N
    assert (LUNAR_COEF*N)%BASE==660
    assert (126-660)%BASE==169
    assert (BASE-126-660)%BASE==620

    for name,c in STATES.items():
        q,r,elapsed=jiuzhi_candidate(N,c)
        matching=chinese_match_count(c)
        assert (q,elapsed)==(331,20819)
        print(name,"c=",c,"q=",q,"r=",r,"703-r=",703-r,
              "elapsed=",elapsed,"Chinese-months=",f"{matching}/11")
    assert chinese_match_count(169)==9
    assert chinese_match_count(620)==2
    assert chinese_match_count(598)==2
    assert chinese_match_count(429)==5
    assert chinese_match_count(160)==9

    # Historical Chinese calendar labels must not be silently equated
    # to Jiuzhi's old epoch or a putative new 714 epoch.
    jd0=jdn_jul(*EPOCH)
    assert jd0==1961106
    for name,day,expected in [
        ("714 official 2nd month new-year-like start",(714,2,19),20790),
        ("714 calculated 57-year integer bridge",(714,3,20),20819),
        ("714 official intercalary 2nd month start",(714,3,21),20820),
        ("714 official 3rd month start",(714,4,19),20849),
    ]:
        elapsed=jdn_jul(*day)-jd0
        assert elapsed==expected
        print(name,day,"elapsed from 657 =",elapsed)

    # NEGATIVE CONTROL: If 429 and 169 directly represent two local
    # clock phases in the SAME 703ths-of-a-mean-day register, their
    # difference must agree with the known longitude-time difference.
    # This simplistic hypothesis fails. It does NOT disprove the
    # documented broader multiple-constant / epoch-locality proposal.
    longitude_gap=CHANGAN_LON-ALEXANDRIA_LON
    expected_units=longitude_gap/360*BASE
    observed_units=429-169
    expected_hours=longitude_gap/15
    observed_hours=observed_units/BASE*24
    print("longitude gap degrees",round(longitude_gap,6),
          "expected local solar-time gap hours",round(expected_hours,6),
          "expected units(703/day)",round(expected_units,6),
          "429 minus 169 units",observed_units,
          "apparent gap hours",round(observed_hours,6),
          "mismatch hours",round(observed_hours-expected_hours,6))
    assert 154 < expected_units < 155
    assert observed_units==260
    assert abs(observed_hours-expected_hours)>3
    print("PASS: E1 arithmetic; historical registry and 429算位 remain unknown.")

if __name__=="__main__":
    main()
