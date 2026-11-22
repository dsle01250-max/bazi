#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P216 E1 source-unit sensitivity, not original glyph verification."""
from fractions import Fraction
from math import floor
import json
D_zhang=Fraction(36525,100)
D_huang=Fraction(3652575,10000)
W=Fraction(934,100)
K=Fraction(17363,10000)
SPRING=Fraction(31468,10000)
BRANCH="子丑寅卯辰巳午未申酉戌亥"
ZG=["女二","斗四","尾三","氐一","轸十","张十五","柳三","井八","毕六","胃三","奎一","危十二"]
XD=["女一","斗三","尾三","氐一","轸九","张十四","柳三","井八","毕六","胃三","奎一","危十二"]
TERMS=[("立春",315,"子"),("雨水",330,"子"),("惊蛰",345,"亥"),("春分",0,"亥"),("清明",15,"戌"),("谷雨",30,"戌"),("立夏",45,"酉"),("小满",60,"酉"),("芒种",75,"申"),("夏至",90,"申"),("小暑",105,"未"),("大暑",120,"未"),("立秋",135,"午"),("处暑",150,"午"),("白露",165,"巳"),("秋分",180,"巳"),("寒露",195,"辰"),("霜降",210,"辰"),("立冬",225,"卯"),("小雪",240,"卯"),("大雪",255,"寅"),("冬至",270,"寅"),("小寒",285,"丑"),("大寒",300,"丑")]
def palace(lam,d):
    return BRANCH[(10-floor(((lam-float(d))%360)/30))%12]
def audit():
    delta_old=W+K-SPRING
    assert delta_old==Fraction(15859,2000)
    delta=360*delta_old/D_huang
    transfer=W+K-3
    rough=Fraction(7,1)
    diffs=[{"palace":BRANCH[i],"zhang":a,"dacheng":b} for i,(a,b) in enumerate(zip(ZG,XD)) if a!=b]
    assert {z["palace"] for z in diffs}=={"子","丑","辰","巳"}
    tests={str(x):sum(palace(lam,x)==b for _,lam,b in TERMS) for x in (0,.000001,float(delta),15,15.000001)}
    assert list(tests.values())==[12,24,24,24,12]
    assert palace(0,delta)=="亥"
    return {"status":"PASS_E1_CONDITIONAL","huang_old_circle":float(D_huang),"zhang_old_circle":float(D_zhang),"wall_old":float(W),"kui_old":float(K),"spring_old":float(SPRING),"huang_delta_old":float(delta_old),"huang_delta_modern":round(float(delta),9),"transfer_delta_old":float(transfer),"transfer_delta_modern":round(float(360*transfer/D_huang),9),"coarse_delta_modern":round(float(360*rough/D_zhang),9),"one_old_degree_modern":round(float(360/D_huang),9),"four_edge_variants":diffs,"24_term_model":tests,"ancient_glyph_verified":False,"historic_independent_births":0,"historical_lineage":"OPEN"}
if __name__=="__main__":print(json.dumps(audit(),ensure_ascii=False,indent=2))
