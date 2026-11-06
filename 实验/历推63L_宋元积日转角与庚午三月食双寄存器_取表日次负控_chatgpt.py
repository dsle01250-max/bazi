#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推63L：宋《纪元历》及庚午入交日法→角度桥，三月食两寄存器测试。

古表：元史56（转定分/疾迟度/月平行度）、元史57（入交积度/月去黄道度/
      入交常日→交前后分）；宋史80（月行入交积度、日法反求）。
源入口：
 https://zh.wikisource.org/wiki/元史/卷056
 https://zh.wikisource.org/wiki/元史/卷057
 https://zh.wikisource.org/wiki/宋史/卷080

依赖同目录61L完整望日扫描（*冻结*，本轮不调任何原历参数）。
B geometry 从 RAW + S + A 的“定朔望加时入交汎日”计算，
绝不把食分路径的 D=nearest(RAW+S+10*A/127) 冒充几何输入。

**仍未确定**古法“定朔望加时入转迟疾度”究竟应在均值入转时
取表还是用S+A转换后的入转时取表；均值与修正后两个版本并行展示，
且角度日率分段线性插值仅为与原表端点一致的连续化候选，非已核
逐步舍位原算法。特别警惕1297由第6日退回第5日。
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util

def import_61():
    path=Path(__file__).with_name("历推61L_1201至1300百年望月_古交距临界阈值反证_chatgpt.py")
    if not path.is_file():
        raise FileNotFoundError("需要仓库同目录的61L程序，不能默默降级为虚假PASS")
    spec=importlib.util.spec_from_file_location("prev61_l",path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

DAY=5230
BASE_MOON=F("13.36875") # 元史卷56 月平行度十三度三十六分八十七秒半
Q=F("90.9484")           # 元史卷57 交象度
H=2*Q
ANGLE_PERIOD=4*Q
ANGLE_RATE_OLDSONG=F(10*7290,5453)
ANGLE_RATE_GENGWU=F(100*5230,39121)
# 入转日次 -> (疾/迟有符号的起点度数、当日日月相对平均运动日率)
# 元史56“转定分”按除百转换为每日古度；疾+、迟-。
# 仅三历史事件及1297日界移动需要的行；不假装有完整28日角度表校勘。
ANGLE_ROWS={
 3:(F("2.51"),F("14.42")),
 4:(F("3.56"),F("14.22")),
 5:(F("4.41"),F("13.99")),
 6:(F("5.03"),F("13.73")),
 7:(F("5.39"),F("13.47")),
 12:(F("3.35"),F("12.28")),
 13:(F("2.26"),F("12.14")),
}
EVENTS={
 (1221,5,8):dict(label="modern N deep penumbral",old_D=F("4136.739655403487"),row_mean=12,row_corrected=12,
                 B_mean=1.093217061721881,B_corrected=1.0818480361666487),
 (1268,4,28):dict(label="modern P",old_D=F("4198.115013450139"),row_mean=3,row_corrected=3,
                 B_mean=1.1110396307898158,B_corrected=1.1182064980429323),
 (1297,10,2):dict(label="modern P",old_D=F("4263.780018773857"),row_mean=6,row_corrected=5,
                 B_mean=1.1093726840329339,B_corrected=1.1439204478822107),
}

def fold_to_minor_quadrant(angle):
    angle%=ANGLE_PERIOD
    half=angle if angle<=H else angle-H
    return half if half<=Q else H-half

def beta(x):
    assert 0<=x<=Q
    u=x-x*(Q-x)/500
    return u*(H-u)/1375

def angular_anomaly(phase):
    """用元史56的疾度起点+当日转定分减月平行度，按日内比例内插。
    独立负控：与相邻两日疾度起点作线性端点内插比较，不应差>0.002°。
    """
    d=int(phase//DAY)+1
    if d not in ANGLE_ROWS or d+1 not in ANGLE_ROWS:
        raise ValueError(f"缺原行角度数据 {d}")
    frac=(phase%DAY)/DAY
    start,rate=ANGLE_ROWS[d]
    candidate=start+(rate-BASE_MOON)*frac
    endpoint=start+(ANGLE_ROWS[d+1][0]-start)*frac
    assert abs(candidate-endpoint)<F("0.002")
    return d,frac,candidate,endpoint

def run():
    prev=import_61()
    full,rows,raw_near,corrected_near,window=prev.scan()
    assert (len(full),len(rows),len(raw_near),len(corrected_near),len(window))==(1237,215,29,35,26)
    bydate={r["date"]:r for r in rows}
    mean_bydate={date:m for m,date in full}
    assert F(0)<ANGLE_RATE_OLDSONG-ANGLE_RATE_GENGWU<F(".00001")
    # 原史交终分=198377.88=27*7290+1547.88: 宋日法不是任选。
    assert F("198377.88")==27*7290+F("1547.88")
    print("宋日法7290×10/5453:",float(ANGLE_RATE_OLDSONG))
    print("庚午日法5230×100/39121:",float(ANGLE_RATE_GENGWU))
    print("每日两历换角差:",float(ANGLE_RATE_OLDSONG-ANGLE_RATE_GENGWU))
    all_results={}
    for date,canary in EVENTS.items():
        row=bydate[date]
        mean=mean_bydate[date]
        raw=mean%prev.NODE
        S,A=row["S"],row["A"]
        # Eclipse branch: raw+S+(10/127)*A, then closest of TWO nodes.
        D=prev.nearest_node((raw+S+F(10,127)*A)%prev.NODE)
        assert abs(float(D-canary["old_D"]))<1e-9
        # GEOMETRY branch: full S+A at fixed moment, not the eclipse D variable.
        geotime=(raw+S+A)%prev.NODE
        geometric_mean_angle=F(100)*geotime/39121
        event={}
        for name,phase in [("mean",mean%prev.TURN),
                           ("corrected",(mean+S+A)%prev.TURN)]:
            d,frac,anom,endpoint=angular_anomaly(phase)
            assert d==canary["row_"+name],(date,name,d)
            physical_angle=(geometric_mean_angle+anom)%ANGLE_PERIOD
            x=fold_to_minor_quadrant(physical_angle)
            B=beta(x)
            assert abs(float(B)-canary["B_"+name])<1e-9,(date,name,float(B))
            B_endpoint=beta(fold_to_minor_quadrant(geometric_mean_angle+endpoint))
            assert abs(float(B-B_endpoint))<F(".00007")
            event[name]=B
            print(date, name, "row",d,"inner_frac",round(float(frac),9),
                  "angular_anomaly",round(float(anom),9),
                  "mean_angle",round(float(geometric_mean_angle),9),
                  "folded_x",round(float(x),9),"B_geometry",round(float(B),9),
                  "B_endpoint_negativecontrol",round(float(B_endpoint),9))
        event["D_eclipse"]=D
        event["M_eclipse"]=(F(5100)-D)/340
        all_results[date]=event
    # Both timing conventions leave the 1221 modern-N old B smaller than 1268 & 1297 modern-P B.
    # Thus a fixed rule "B < constant => modern umbral eclipse" fails in this 3-case dataset.
    for name in ("mean","corrected"):
        a=all_results[(1221,5,8)][name]
        assert a<all_results[(1268,4,28)][name]
        assert a<all_results[(1297,10,2)][name]
    # A genuine negative test: 1297 is at moon day6 just past boundary but
    # S+A pushes it back across row boundary to day5. Do not silently retain day6.
    r=bydate[(1297,10,2)]
    m=mean_bydate[(1297,10,2)]
    assert int((m%prev.TURN)//DAY)+1==6
    assert int(((m+r["S"]+r["A"])%prev.TURN)//DAY)+1==5
    print("PASS: day-boundary change in 1297; both input conventions kept separate.")
    print("PASS: ancient angular and eclipse registers computed without merging D with x.")
    print("HOLD: original angular interpolation/rounding, precise usage of corrected-turn phase.")
    print("HOLD: modern lunar beta, shadow size, eclipse visibility and route of transmission.")
    return all_results

if __name__=="__main__":
    run()
