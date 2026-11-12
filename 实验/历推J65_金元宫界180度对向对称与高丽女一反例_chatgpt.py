#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J65: no-free-phase antipodal tests on Jin/Yuan/Koryo 12 divisions.
Input: transmitted Jinshi 21, Yuanshi 54 and official Korean Goryeosa 51
electronic texts. Original Ming/Yuan/Korean woodblock folios not collated.
NO historical authorship inference, NO remote CI claim.
Runs with Python 3 standard library only.
"""
import json
from fractions import Fraction as F
from math import sqrt

MANSIONS="角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸".split()
HOST="危 奎 胃 毕 井 柳 张 轸 氐 尾 斗 女".split()
JIN_LEN="12.75 9.75 16.25 5.75 6 18.25 9.5 23 7 11 9.2568 16 18.25 9.5 17.75 12.75 15.5 11 16.5 .5 9.75 30.5 2.5 13.25 6.75 17.75 20 18.5"
YUAN_LEN="12.87 9.56 16.4 5.48 6.27 17.95 9.59 23.47 6.9 11.12 9.0075 15.95 18.32 9.34 17.87 12.36 15.81 11.08 16.5 .05 10.28 31.03 2.11 13 6.31 17.79 20.09 18.75"
JIN_CUSP="13.3959 2.3585 4.2433 7.9606 9.4710 4.9526 15.5635 10.4405 1.7777 3.9792 4.3662 2.9191"
YUAN2_NU2="12.6491 1.7363 3.7456 6.8805 8.3494 3.8680 15.2606 10.0797 1.1452 3.0115 2.7685 2.0638"
def nums(text):
    return [F(x) for x in text.split()]
def rms(x):
    return sqrt(sum(float(v*v) for v in x)/len(x))
def model(mansion_lengths, cusp_values):
    total=sum(mansion_lengths, F(0))
    start={}
    cursor=F(0)
    for name,length in zip(MANSIONS,mansion_lengths):
        start[name]=cursor
        cursor+=length
    assert cursor==total
    bound=[start[h]+c for h,c in zip(HOST,cusp_values)]
    width=[(bound[(i+1)%12]-bound[i])%total for i in range(12)]
    assert sum(width,F(0))==total
    opposite_width=[width[i]-width[i+6] for i in range(6)]
    opposite_cusp=[(bound[i+6]-bound[i])%total-total/2 for i in range(6)]
    return {
        "full_circle_old_degrees":float(total),
        "twelve_segment_widths":[float(v) for v in width],
        "six_width_differences":[float(v) for v in opposite_width],
        "six_cusp_half_circle_residuals":[float(v) for v in opposite_cusp],
        "opposite_width_RMSE_old_degrees":rms(opposite_width),
        "opposite_cusp_RMSE_old_degrees":rms(opposite_cusp),
        "max_abs_width_difference_old_degrees":float(max(map(abs,opposite_width))),
    }
def main():
    yuan=nums(YUAN_LEN); jin=nums(JIN_LEN)
    y2=nums(YUAN2_NU2)
    y3=y2.copy();y3[10]+=1
    korea=y3.copy();korea[11]-=1
    hybrid=y2.copy();hybrid[11]-=1
    variants={
        "Jin":model(jin,nums(JIN_CUSP)),
        "Yuan_Dou2_Nu2":model(yuan,y2),
        "Yuan_Dou3_Nu2":model(yuan,y3),
        "Goryeosa_Dou3_Nu1":model(yuan,korea),
        "hybrid_Dou2_Nu1_negative_control":model(yuan,hybrid),
    }
    assert variants["Jin"]["full_circle_old_degrees"]==365.2568
    assert variants["Yuan_Dou3_Nu2"]["full_circle_old_degrees"]==365.2575
    checks={"Jin":(0.08680370575808,0.13239806770997),
            "Yuan_Dou2_Nu2":(0.57986615553361,0.41221834727888),
            "Yuan_Dou3_Nu2":(0.00669016691372,0.00637436271324),
            "Goryeosa_Dou3_Nu1":(0.57839844254054,0.40950046703269),
            "hybrid_Dou2_Nu1_negative_control":(0.58087126370650,0.58101115809709)}
    for key,(w,c) in checks.items():
        assert abs(variants[key]["opposite_width_RMSE_old_degrees"]-w)<1e-9
        assert abs(variants[key]["opposite_cusp_RMSE_old_degrees"]-c)<1e-9
    assert max(abs(v) for v in variants["Yuan_Dou3_Nu2"]["six_width_differences"])<0.011
    assert max(abs(v) for v in variants["Goryeosa_Dou3_Nu1"]["six_width_differences"])>1
    print(json.dumps({
        "status":"E1 arithmetic on E2 transmitted/digital tables; no early-imprint E3",
        "model":"For equatorial equal-12 divisions then ecliptic projection, cusp(i+6)-cusp(i) = half a full circle; hence w(i) = w(i+6). Necessary but NOT sufficient condition; no RA phase or obliquity fitted.",
        "source_urls":[
            "https://zh.wikisource.org/wiki/金史/卷21",
            "https://zh.wikisource.org/wiki/元史/卷054",
            "https://db.history.go.kr/goryeo/itemLevelKrList.do?parentId=kr_051_0010_0010_0040&types=o",
            "https://zh.wikisource.org/zh/古今律厯考_(四庫全書本)/卷65"
        ],
        "variants":variants,
        "historical_limits":[
            "Korean electronic edition says 斗三 and 女一; the currently accessed Yuan Wikisource text says 斗三 and 女二. Earlier compiled witness ≠ earlier surviving imprinted page.",
            "The Korean test uses the same copied Yuan 28-mansion lengths; check the entire Korean printed source before historical transmission claims.",
            "Jin and Yuan recorded cusp tables, if independently constructed, differ in calendar epoch; do not mix year bases.",
            "This symmetry is also predicted by any antipodally symmetric construction, not solely equal-RA houses. Equal-ecliptic houses are symmetric too but fail the observed unequal width profiles.",
            "No direct 1370 Yuan woodblock or original Korean woodblock read; no remote CI run.",
            "No proof of any global common origin of horoscopic systems."
        ]
    },ensure_ascii=False,indent=2))
if __name__=="__main__":
    main()
