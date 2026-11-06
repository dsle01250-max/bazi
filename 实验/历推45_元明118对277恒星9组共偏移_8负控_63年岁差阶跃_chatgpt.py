#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推45：元Sanjufīnī118星→汉回回历277星中9条近+21′配对及8条负控；
Sanjufīnī63阴历年岁差累计表的第21年+1′阶跃；共同祖表年代反演的病态性。

输入手抄自日本竹迫忍2018古书数字转录，两份HTML直接复录同一论文附表，
并非独立古本影像校勘；选择的9星是论文先验标注组，并非随机样本。
来源：https://www.kotenmon.com/star/catalog/sanjufini.html
https://www.kotenmon.com/star/catalog/kaikaireki.html
https://www.kotenmon.com/cal/arabe/nu06/number06.html
"""
from collections import Counter
from statistics import mean, pstdev

# SA编号、H编号、恒星名称、SA宫度分、H宫度分、SA黄纬、H黄纬、组。
# 黄纬"N07:30"北正，"S05:20"南负。宫记数0..11，每宫30度。
PAIRS=[
(24,109,"lambda Leo","4:9:13","4:9:34","N7:30","N7:30","flag"),
(73,52,"alpha Tau","2:0:30","2:0:51","S5:20","S5:20","flag"),
(81,75,"eta Gem","2:23:58","2:24:19","S1:20","S1:20","flag"),
(83,81,"gamma Gem","2:29:53","3:0:14","S7:15","S7:15","flag"),
(85,90,"alpha Gem","3:11:12","3:11:33","N9:52","N9:52","flag"),
(86,95,"beta Gem","3:14:23","3:14:44","N6:17","N6:17","flag"),
(92,116,"alpha Leo","4:20:31","4:20:52","N0:10","N0:10","flag"),
(95,148,"alpha Vir","6:14:20","6:14:40","S2:19","S2:19","flag"),
(100,187,"alpha Sco","8:0:38","8:0:59","S4:36","S4:36","flag"),
# 主动反向控制：未标记为+21组、均来自28宿附近的SA星，
# 数字同取两份公开HTML表，故不能解释成真正随机样本。
(1,13,"gamma2 Ari","0:24:38","0:24:24","N7:20","N7:50","control"),
(2,15,"beta Ari","0:25:38","0:25:6","N8:20","N8:46","control"),
(3,27,"epsilon Ari","1:9:18","1:8:43","N4:50","N4:32","control"),
(4,28,"delta Ari","1:11:38","1:11:6","N1:40","N1:50","control"),
(6,33,"Taurus 19","1:19:58","1:19:59","N4:30","N4:30","control"),
(7,34,"Taurus 23","1:20:8","1:20:24","N3:40","N3:30","control"),
(8,35,"Taurus 27","1:21:48","1:21:29","N3:20","N3:15","control"),
(9,36,"Taurus star","1:20:48","1:21:31","N5:0","N3:48","control"),
]

# 第45页由竹迫忍转录的63阴历年岁差表中的有限断点；
# 仅用于跃变测验，不假装复制了全部63行，也不外推为现代真岁差。
PRECESSION_SAMPLES_SECONDS={
1:49,7:333,10:480,20:960,21:1069,22:1118,
30:1500,40:1979,50:2462,56:2758,60:2955,63:3103
}

def longitude_minutes(raw):
    sign,deg,minute=map(int,raw.split(":"))
    assert 0<=sign<=11 and 0<=deg<30 and 0<=minute<60
    return sign*1800+deg*60+minute

def latitude_minutes(raw):
    direction=raw[0]
    deg,minute=map(int,raw[1:].split(":"))
    assert direction in "NS" and 0<=minute<60
    return (1 if direction=="N" else -1)*(deg*60+minute)

def one_pair(rec):
    sa,h,name,sa_lon,h_lon,sa_lat,h_lat,group=rec
    delta=(longitude_minutes(h_lon)-longitude_minutes(sa_lon)+10800)%21600-10800
    lat_delta=latitude_minutes(h_lat)-latitude_minutes(sa_lat)
    return sa,h,name,delta,lat_delta,group

def base_year(huihui_year, shared_shift_minutes=21,
              sanjufini_epoch_year=1363,
              sanjufini_rate_solar_arcsec=48*365.2422/(10631/30),
              chinese_rate_solar_arcsec=48):
    # Conditional same-original-star-table with no independent star corrections.
    # Δ=chineseRate*(H−T)−sanjufiniRate*(1363−T).
    d=sanjufini_rate_solar_arcsec-chinese_rate_solar_arcsec
    assert d>0
    return sanjufini_epoch_year-(
        (huihui_year-sanjufini_epoch_year)*chinese_rate_solar_arcsec
        -shared_shift_minutes*60
    )/d

def main():
    out=[one_pair(x) for x in PAIRS]
    flag=[x for x in out if x[-1]=="flag"]
    control=[x for x in out if x[-1]=="control"]
    assert len(flag)==9 and len(control)==8
    assert Counter(x[3] for x in flag)==Counter({21:8,20:1})
    assert all(x[4]==0 for x in flag)
    assert abs(mean(x[3] for x in flag)-20.88888888888889)<1e-12
    assert abs(pstdev(x[3] for x in flag)-0.31426968052735443)<1e-12
    assert {x[0]:x[3] for x in control} == {
        1:-14,2:-32,3:-35,4:-32,6:1,7:16,8:-19,9:43}
    assert len({x[3] for x in control})>4
    assert any(x[4]!=0 for x in control)
    # 宫末换宫：SA83 2宫29;53到H81 3宫00;14，仅+21角分。
    assert one_pair(next(x for x in PAIRS if x[0]==83))[3:5]==(21,0)

    v=PRECESSION_SAMPLES_SECONDS
    assert v[20]==960 and v[21]==1069
    assert v[21]-v[20]==109 # 典型49″，附加60″的异常阶跃
    assert (v[20]-20*48,v[21]-21*48,v[30]-30*48)==(0,61,60)
    assert v[40]-40*48==59 and v[50]-50*48==62
    assert v[60]-60*48==75 and v[63]-63*48==79
    # 其中样本有额外离散校正，不能强制后续每年斜率48。
    assert v[22]-v[21]==49

    rateshift=48*365.2422/(10631/30)-48
    assert abs(rateshift-1.4731227542)<1e-8
    assert abs(base_year(1390)-1338.562118)<1e-5
    assert abs(base_year(1391)-1305.978275)<1e-5
    assert abs(base_year(1396)-1143.059062)<1e-5
    assert abs(60/rateshift-40.72980328934)<1e-8
    assert abs(30/rateshift-20.36490164467)<1e-8
    # 1363→1390的平均年率差仅≈40″，原表一个阶跃=60″；
    # 但未证中国是否继承元历第21年原表阶跃，不能简单相加。
    assert 60>27*rateshift

    print("PASS premarked9 pairs:",[ (x[0],x[1],x[3],x[4]) for x in flag])
    print("PASS negative-control8 longitude shifts:",[x[3] for x in control])
    print("PASS 63 lunar-year table n20->21 960->1069sec, +109 instead of ~49")
    print("PASS common source-year conditional H1390/1391/1396:",
          *(round(base_year(h),2) for h in (1390,1391,1396)))
    print("PASS denominator sensitivity 1 arcmin shift≈40.73 source years")
    print("HOLD 118/277 full matched-set not transcribed in machine-readable raw here")
    print("HOLD original Arabic/Han dynasty photographic manuscript pages not independently inspected")
    print("HOLD nine selected samples not independent holdout; only source-text consistency")
    print("HOLD star cross-section cannot determine 1.473arcsec/year drift slope; need third epoch")
    print("HOLD year21 step not proven transmitted to Chinese tables")

if __name__=="__main__":
    main()
