#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理39：宋84本历周天余秒解开11宫统一3秒残差；黄道同比例接口负控。
文本输入：宋史84 周天分4383090、策法12000、历策15.2191、
赤道过宫11条、黄道过宫12条；宋史79 28宿赤/黄宽为明确标注的跨历对照。
Python标准库Fraction；red Xu秒75是由宋84周天与宋79表差额引出的条件性配置，
不是已经找到绍熙当年完整28赤宿表。没有依据黄道目标调公式。
"""
from fractions import Fraction as F
from math import floor

NAMES=list("斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕")
RED79=list(map(F,"25 7.25 11.25 9.2572 15.5 17 8.75 16.5 12 15 11.25 17.25 .5 10.5 33.25 2.5 13.75 6.75 17.25 18.75 17 12 9.25 16 5.75 6.25 19.25 10.5".split()))
YELLOW79=list(map(F,"23 7 11 9.2572 16 18 9.5 18 12.75 15.5 11 16.5 .5 9.75 30.5 2.5 13.25 6.75 17.75 20 18.5 12.75 9.75 16.25 5.75 6 18.25 9.5".split()))
RED39=RED79[:]
RED39[NAMES.index("虚")]=F("9.2575") # 由本历周天余秒75所需差额+3秒，非原始当年完整宿表
L=F("15.2191")
P79=sum(RED79)
P39=sum(RED39)
START=sum(RED39[:3])+7
REPORTED_RED={
0:("危",F("12.9616")),1:("奎",F("2.1498")),
2:("胃",F("4.0880")),3:("毕",F("8.2762")),
4:("井",F("10.4644")),5:("柳",F("5.1526")),
7:("轸",F("9.5290")),8:("氐",F("1.7172")),
9:("尾",F("4.1554")),10:("斗",F("4.8436")),
11:("女",F("3.0318"))}
REPORTED_YELLOW=list(map(F,"13.4717 1.3725 4.1915 7.8204 9.4289 5.0027 15.6244 9.6500 1.7451 3.8664 4.3592 2.9507".split()))
# 宋84普通电子本“井九度四十二分八十九秒”；四库电子本
# 井九度四十一分八十九秒（两种版本未据影印裁决）。
YELLOW84_VARIANT_JING=F("9.4189")

def mansion(global_position,widths):
    v=global_position%sum(widths)
    for name,w in zip(NAMES,widths):
        if v<w: return (name,v)
        v-=w
    raise AssertionError("outside red circle")

def model_red(j,widths=RED39):
    return mansion(START+(2*j+1)*L,widths)

def red_at(j):
    if j==6:
        return model_red(6) # 张宿红表在现行电子文本中缺行
    return REPORTED_RED[j]

def nearest_second(value):
    return F(floor(value*10000+F(1,2)),10000)

def main():
    assert len(NAMES)==len(RED39)==len(YELLOW79)==28
    assert len(REPORTED_RED)==11 and len(REPORTED_YELLOW)==12
    assert P79==F("365.2572")
    assert P39==F(4383090,12000)==F("365.2575")
    assert F(4382910,12000)==F("365.2425")
    assert (F(4383090)-F(4382910))/12000==F("0.015")
    assert 24*L-P39==F("0.0009") # 24个四位历策不严格闭合
    # 比对两个确定文本条件，第一步完全不看黄道表。
    for j,(expected_name,printed) in REPORTED_RED.items():
        assert model_red(j,RED39)==(expected_name,printed),(j,model_red(j,RED39))
        old=model_red(j,RED79)
        assert old==(expected_name,printed+F("0.0003")),(j,old)
    assert model_red(6)==("张",F("15.0908"))
    print("11/11 red mansions exact with Song84 P=365.2575; old P=365.2572 residual +3秒")
    print("missing 张 red prediction",model_red(6))
    print("24L-P =",24*L-P39,"古度；year delta",P39-F("365.2425"))

    # 卷84的“黄全宽/赤全宽”是一个比例接口；缺同年完整28宿宽。
    # 用宋79宿宽“直接迁移”作负控，不可冒充绍熙原数据。
    ratios=[]
    matches=0
    for j,target in enumerate(REPORTED_YELLOW):
        host,red_inner=red_at(j)
        i=NAMES.index(host)
        ratio=target/red_inner
        ratios.append((host,ratio))
        prediction=nearest_second(red_inner*YELLOW79[i]/RED79[i])
        if prediction==target:matches+=1
        print(f"{j:2d} {host} red={float(red_inner):.4f}"
              f" yellow84={float(target):.4f}"
              f" implied_H/R={float(ratio):.6f}"
              f" yellow79_cross_year={float(prediction):.4f}"
              f" delta={float(prediction-target):+.4f}")
    assert matches==0
    assert ratios[1][0]=="奎" and ratios[1][1]<F(".65")
    assert min(r for name,r in ratios if name!="奎")>F(".89")
    assert max(r for name,r in ratios if name!="奎")<F("1.05")
    # 同一四库电子版“井九度四十一”会把井比例下移0.000955...
    assert REPORTED_YELLOW[4]-YELLOW84_VARIANT_JING==F(".01")
    print("Cross-year Song79 red/yellow ratios reproduce",matches,"/12 Song84 yellow entries.")
    print("Important: ratio of 奎 entry is outlier",float(ratios[1][1]),
          "; no manuscript emendation inferred.")
    print("PASS. Same-year 28 Huang widths are missing; no 12/12 claim.")

if __name__=="__main__":
    main()
