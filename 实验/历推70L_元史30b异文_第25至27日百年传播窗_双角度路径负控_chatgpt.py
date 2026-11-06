#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推70L：元史56第30b叶日26、27旧转积度的影响域，而非虚报原叶读字。

材料状态：当前仍只有《元史》点校记“原作/今改”字段：
  26日 C26 331.11（旧）/331.12（今）;
  27日 C27 345.81（旧）/345.61（今）。
文渊阁四库《元史》卷56第30b页 WYG0293-0146b 未取得清晰原图；
不得提升二数至“清代抄本亲验”、更不得称明洪武初刻原字。
底本索引：https://hhl.cnkgraph.com/Book/2440/KR2a0036_056
点校异文：https://zh.wikisource.org/wiki/元史/卷056

本实验使用两个明示的算法模型：
 A. 疾迟度直接读取 Δ_n（65L表内率）: 修改C26/C27不会影响δ，因为Δ列未变。
 B. 转积度C_n按相邻起点线性插值再扣掉13.37(n-1+f): 修改C的影响
    传播到第25/26/27日。该 B 是反事实消融，不可冒称元人正式采用的
    “定朔望加时入转迟疾度”完整历史计算法。

冻结61L世纪望/初筛及S,A，需同目录61L、65L原脚本才能重算。
Fraction全精度，禁止把古代逐阶段截位假作已经重建。
"""
from fractions import Fraction as F
from pathlib import Path
import importlib.util

def sibling(name):
    p=Path(__file__).with_name(name)
    if not p.is_file():
        raise FileNotFoundError("缺研究基线脚本: "+str(p))
    spec=importlib.util.spec_from_file_location("module_"+str(abs(hash(name))),p)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def run():
    old=sibling("历推61L_1201至1300百年望月_古交距临界阈值反证_chatgpt.py")
    tab=sibling("历推65L_庚午月行28日双精度基准_全表恒等与三月食内插负控_chatgpt.py")
    tab.source_checks()
    full,screened,r29,c35,w26=old.scan()
    assert (len(full),len(screened),len(r29),len(c35),len(w26))==(1237,215,29,35,26)
    means={date:m for m,date in full}
    reference=tab.ACC[:]
    raw=reference[:]
    raw[25]=F("331.11") # day26, untouched tab Δ and r
    raw[26]=F("345.81") # day27
    assert reference[25]==F("331.12") and reference[26]==F("345.61")
    assert [raw[i]-reference[i] for i in (24,25,26,27)]==[
      F(0),-F("0.01"),F("0.20"),F(0)]
    Q=tab.Q
    H=2*Q
    def beta(angle):
        a=angle%(4*Q)
        if a>H: a-=H
        if a>Q: a=H-a
        u=a-a*(Q-a)/500
        return u*(H-u)/1375
    def delta_from_acc(C,day,f):
        i=day-1
        if day==28:
            # 源表只有28个日初转积度，无第29日起点；不可以把
            # C29默默猜成下一周期或用缺失行硬外推。
            # 本轮编辑的C26/C27不会进入第28日，故两臂均用固定
            # 原生疾迟度/当日转定分，且不对其作第28日积度重构。
            return tab.model_delta(day,f,"table")
        return (1-f)*C[i]+f*C[i+1]-tab.TABLE_MEAN*(i+f)
    def err_expected(day,f):
        if day==25:return -F("0.01")*f
        if day==26:return -F("0.01")+F("0.21")*f
        if day==27:return F("0.20")*(1-f)
        return F(0)
    # global Lipschitz bound for beta after quadrant fold.
    lipschitz=(H/F(1375))*(1+Q/F(500))
    assert F(0)<lipschitz<F("0.157")
    affected=[]
    for row in screened:
        date=row["date"]
        m=means[date]
        S,A=row["S"],row["A"]
        phase=(m+S+A)%old.TURN
        day=int(phase//old.DAY)+1
        f=(phase%old.DAY)/old.DAY
        R=m%old.NODE
        g=F(100)*((R+S+A)%old.NODE)/39121
        dr=delta_from_acc(raw,day,f)
        dc=delta_from_acc(reference,day,f)
        dangle=dr-dc
        assert dangle==err_expected(day,f),(date,day,dangle)
        # Table's signed-delta based algorithm does not use edited C.
        # This checks separate intervention routes, not historical provenance.
        direct_delta=tab.SIGNED[day-1]+(F(tab.RATES[day-1],100)-tab.TABLE_MEAN)*f
        assert direct_delta==tab.model_delta(day,f,"table")
        braw=beta(g+dr); bc=beta(g+dc)
        assert abs(braw-bc)<=lipschitz*abs(dangle)
        if dangle:
            affected.append(dict(date=date,day=day,f=f,angle=dangle,
                                 dB=braw-bc,origB=bc,rawB=braw,D=row["D"]))
        else:
            assert braw==bc
    assert len(affected)==22
    assert [sum(r["day"]==day for r in affected) for day in (25,26,27)]==[9,6,7]
    biggest=max(affected,key=lambda r: abs(r["dB"]))
    assert biggest["date"]==(1287,4,29)
    assert abs(float(biggest["dB"])-(-0.020698033541752456))<1e-11
    near=[r for r in affected if F(3500)<=r["D"]<=F(4400)]
    assert {r["date"] for r in near}=={(1209,7,18),(1290,8,22)}
    assert abs(float(next(r for r in near if r["date"]==(1209,7,18))["dB"])-0.01931707)<1e-7
    for date,expected in [
        ((1221,5,8),12),((1268,4,28),3),((1297,10,2),5)]:
        r=next(x for x in screened if x["date"]==date)
        m=means[date];phase=(m+r["S"]+r["A"])%old.TURN
        day=int(phase//old.DAY)+1
        assert day==expected
        assert err_expected(day,F(0))==0
        print("CANARY_UNAFFECTED_BY_C26_C27",date,"定望入转第",day,"日")
    print("PASS FROZEN 1237 mean full moons / 215 ancient screened events")
    print("PASS C26/C27 raw-old edition conditional arc interpolation affected",len(affected),"/215")
    print("PASS day counts 25:9 26:6 27:7")
    print("MAX_ABS_OLD_MINUS_CRITICAL_B",biggest["date"],
          "day",biggest["day"],"delta_angle",float(biggest["angle"]),
          "delta_B",float(biggest["dB"]))
    for r in near:
        print("NEAR_CRITICAL",r["date"],"D",float(r["D"]),
              "day",r["day"],"dB",float(r["dB"]))
    print("RIGOROUS_ALL_INPUT_B_BOUND_IF_ABS_DC_LE_0.20",float(lipschitz*F("0.20")))
    print("NEGATIVE: directly reading unaltered signed Δ + rate changes 0;")
    print("           source's actual δ interface requires textual collation.")
    print("HOLD: Qing 30b and all early Ming leaf glyphs NOT checked.")
    return affected

if __name__=="__main__":
    run()
