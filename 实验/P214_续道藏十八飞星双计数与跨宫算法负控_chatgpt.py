#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P214 E1 conditional tests: Daozang Ziwei eighteen flying stars.
The text is E2 electronic transcription; successful numerical assertions do
not authenticate original manuscript glyphs or historical user charts.
"""
import json
import math
BRANCH=['子','丑','寅','卯','辰','巳','午','未','申','酉','戌','亥']
SIGNS=['白羊','金牛','陰陽','巨蟹','獅子','雙女','天秤','天蠍','人馬','磨蝎','寶瓶','雙魚']
YEAR12=['紫微','天虛','天貴','天印','天壽','天空','紅鸞','天庫','天貫','文昌','天福','天祿']
MONTH4=['天杖','天異','毛頭','天刃']
YANG9=['紫微','文昌','天福','天祿','天印','天壽','天杖','天庫','天姚']
YIN9=['天貴','紅鸞','天異','毛頭','天虛','天貫','天刑','天刃','天哭']
CORE18=set(YEAR12+MONTH4+['天刑','天哭'])
YINYANG18=set(YANG9+YIN9)
def pos(n): return BRANCH[n%12]
def annual(y,name): return (7+y-YEAR12.index(name))%12
def monthly(m,name): return (1-m-MONTH4.index(name))%12
def xing(m): return (8+m)%12
def yao(m): return m%12
LIUHE={0:1,1:0,2:11,11:2,3:10,10:3,4:9,9:4,5:8,8:5,6:7,7:6}
def m18(m,h): return (4-m-h)%12
def m14(m,h): return (m+1-h)%12
def shift(d,t): return math.floor((d-1+t)/2.5)
MAP={'白羊':'戌','金牛':'酉','陰陽':'申','巨蟹':'未','獅子':'午','雙女':'巳','天秤':'辰','天蠍':'卯','人馬':'寅','磨蝎':'丑','寶瓶':'子','雙魚':'亥'}
def run():
    assert len(YEAR12)==12 and len(MONTH4)==4
    assert len(CORE18)==18 and len(YINYANG18)==18
    assert CORE18-YINYANG18=={'天空'} and YINYANG18-CORE18=={'天姚'}
    assert len(CORE18|YINYANG18)==19 and len(CORE18&YINYANG18)==17
    assert pos(annual(2,'紫微'))=='酉'
    assert [pos(monthly(1,s)) for s in MONTH4]==['子','亥','戌','酉']
    assert pos(xing(1))=='酉' and pos(yao(1))=='丑'
    assert pos(LIUHE[0])=='丑'
    assert pos(m18(1,8))=='未' and pos(m18(1,0))=='卯'
    assert pos(m14(1,0))=='寅'
    mh=[(m,h) for m in range(1,13) for h in range(12)]
    assert sum(m18(m,h)==m14(m,h) for m,h in mh)==0
    assert sum(annual(y,'文昌')==(10-h)%12 for y in range(12) for h in range(12))==12
    assert all((annual(y,'文昌')==(10-h)%12)==((y+h)%12==0) for y in range(12) for h in range(12))
    assert all(len({annual(y,s) for s in YEAR12})==12 for y in range(12))
    boundary=[3,8,13,18,23,28]
    assert all(shift(d,.49)+1==shift(d,.55) for d in boundary)
    assert all(shift(d,.49)==shift(d,.55) for d in range(1,31) if d not in boundary)
    assert shift(1,0)==0 and shift(30,.99)==11
    assert all(BRANCH[(10-k)%12]==MAP[sign] for k,sign in enumerate(SIGNS))
    return {
       "result":"PASS_E1_CONDITIONAL",
       "year_module":12,"month_module":4,"core_eighteen":18,
       "yin_yang_eighteen":18,"union":19,"intersection":17,
       "only_core":sorted(CORE18-YINYANG18),"only_yinyang":sorted(YINYANG18-CORE18),
       "ming14_ming18_equal":0,"ming_test_inputs":144,
       "wenchang18_wenchang7_equal":12,"wenchang_test_inputs":144,
       "birth_boundary_days":boundary,"zodiac_to_branch":MAP,
       "ancient_glyph_double_read":"NOT_DONE","independent_historical_births":0}
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
