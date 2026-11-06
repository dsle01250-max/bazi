#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推64L：核元史56/57 '定朔望加時入轉遲疾度'，1297 第6->第5日边界。

不假装“经望取表”和“定望取表”是两个等价的历史方案。
上轮63L所谓 B_mean，实际是 [定望入交角+经望取表迟疾度] 的 HYBRID，
并不是时点自洽的经望月纬。三条反事实在此明确分账:
  raw-consistent: theta(R)+delta(mean_turn)       (全平均，非史书目标)
  hybrid-63L:     theta(R+S+A)+delta(mean_turn)   (前轮混合输入，勘误)
  corrected:      theta(R+S+A)+delta(mean_turn+S+A) (定望口径优先)
保留原先61L原算S/A与两个交点筛法，零新拟合参数。
不进行逐步四舍/截位，也不冒充原刻影印已校。源码必须和61L同目录运行。
原典：元史卷56 月离/日次表，卷57 步交会；
宋史卷80、金史卷22 月去黄道度同名步骤；
卷56校注 [50] 一千(七)[三]百七十三，仅作为第6日异文负控。
"""
from fractions import Fraction as F
import importlib.util
from pathlib import Path

DAY=5230
TURN=F("144110.60206")
Q=F("90.9484")
H=2*Q
CIRCLE=4*Q
MOON_AVERAGE=F("13.36875")
# day: (cumulative signed difference in ancient degrees, daily actual rate)
ROWS={
 3:(F("2.51"),F("14.42")),
 4:(F("3.56"),F("14.22")),
 5:(F("4.41"),F("13.99")),
 6:(F("5.03"),F("13.73")),
 7:(F("5.39"),F("13.47")),
 12:(F("3.35"),F("12.28")),
 13:(F("2.26"),F("12.14")),
}
CANARY={
 (1221,5,8):{"D":"4136.739655403487","raw":"0.9531189863556824",
             "hybrid":"1.093217061721881","corrected":"1.0818480361666487",
             "mean_day":12,"corrected_day":12},
 (1268,4,28):{"D":"4198.115013450139","raw":"1.0196460411890451",
              "hybrid":"1.1110396307898158","corrected":"1.1182064980429323",
              "mean_day":3,"corrected_day":3},
 (1297,10,2):{"D":"4263.780018773857","raw":"0.34178354550197476",
              "hybrid":"1.1093726840329339","corrected":"1.1439204478822107",
              "mean_day":6,"corrected_day":5},
}

def prev61():
    p=Path(__file__).with_name("历推61L_1201至1300百年望月_古交距临界阈值反证_chatgpt.py")
    if not p.is_file():
        raise FileNotFoundError("缺61L原脚本：不允许虚假单文件PASS")
    spec=importlib.util.spec_from_file_location("prev61L",p)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

def turn_anomaly(phase,day6_transcription=None):
    phase%=TURN
    day=int(phase//DAY)+1
    if day not in ROWS:
        raise ValueError(f"月行表第{day}日缺行：不可硬造")
    frac=(phase%DAY)/DAY
    start,rate=ROWS[day]
    if day==6 and day6_transcription is not None:
        rate=F(day6_transcription)
    return day,frac,start+(rate-MOON_AVERAGE)*frac

def reduce_quadrant(angle):
    a=angle%CIRCLE
    semicircle=a if a<=H else a-H
    return semicircle if semicircle<=Q else H-semicircle

def beta(theta,delta):
    x=reduce_quadrant(theta+delta)
    u=x-x*(Q-x)/500
    return u*(H-u)/1375

def run():
    prev=prev61()
    moons,screened,raw29,corrected35,window26=prev.scan()
    assert (len(moons),len(screened),len(raw29),len(corrected35),len(window26))==(1237,215,29,35,26)
    maps={r["date"]:r for r in screened}
    means={date:m for m,date in moons}
    report={}
    for date,c in CANARY.items():
        m=means[date];r=maps[date]
        R=m%prev.NODE
        S,A=r["S"],r["A"]
        eclipse=(R+S+F(10,127)*A)%prev.NODE
        distance=prev.nearest_node(eclipse)
        assert abs(float(distance-F(c["D"])))<1e-9
        G=(R+S+A)%prev.NODE
        mean_theta=100*R/F(39121)
        corrected_theta=100*G/F(39121)
        dm,fm,am=turn_anomaly(m%TURN)
        dc,fc,ac=turn_anomaly((m+S+A)%TURN)
        assert (dm,dc)==(c["mean_day"],c["corrected_day"])
        values={
            "raw":beta(mean_theta,am),
            "hybrid":beta(corrected_theta,am),
            "corrected":beta(corrected_theta,ac)
        }
        for key,v in values.items():
            assert abs(float(v-F(c[key])))<1e-9,(date,key,float(v))
        report[date]=values
        print(date,"S",float(S),"A",float(A),"mean day",dm,"corrected day",dc)
        print("  raw-consistent",float(values["raw"]),
              "hybrid-63L",float(values["hybrid"]),
              "corrected-priority",float(values["corrected"]))
        print("  correction (hybrid->corrected)",float(values["corrected"]-values["hybrid"]))
        if date==(1297,10,2):
            # Mean day6 begins 50.84138 parts past boundary.
            assert abs(float((m%TURN)%DAY)-50.84138)<1e-9
            # Corrected day5 starts 2415.89989255 parts from its boundary.
            assert abs(float(((m+S+A)%TURN)%DAY)-2415.899892550032)<1e-9
            # Transfer stays within day5 under +/-2000 ancient parts around mean correction:
            for perturb in (-2000,-1000,-60,-1,0,1,60,1000,2000):
                d,_,_=turn_anomaly((m+S+A+perturb)%TURN)
                assert d==5,(perturb,d)
            assert (S+A)<-F("50.84138")
            # Source witness [50] has (七)〔三〕: day6 rate 17.33 vs 13.73.
            # Corrected day5 branch does not sample day6 rate at all.
            _,_,old_rate=turn_anomaly(m%TURN,day6_transcription="17.33")
            hybrid_uncorrected=beta(corrected_theta,old_rate)
            corrected_uncorrected=beta(corrected_theta,ac)
            assert corrected_uncorrected==values["corrected"]
            assert abs(float(hybrid_uncorrected-values["hybrid"]))>0.003
            print("  day6 uncorrected '1733' would change hybrid to",
                  float(hybrid_uncorrected), "but corrected day5 remains",
                  float(corrected_uncorrected))
    assert report[(1221,5,8)]["corrected"]<report[(1268,4,28)]["corrected"]
    assert report[(1221,5,8)]["corrected"]<report[(1297,10,2)]["corrected"]
    print("PASS 1297 corrected-day5 robust; day6 edition variant does not enter it.")
    print("PASS prior 63L 'mean' was HYBRID; original results preserved as counterfactual.")
    print("HOLD source ancient rounding, post-1220 historical use, original engraved table.")
    return report

if __name__=="__main__":
    run()
