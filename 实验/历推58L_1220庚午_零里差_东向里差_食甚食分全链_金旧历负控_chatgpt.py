#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推58L：1220元《庚午元历》寻思干/东向里差古食型前向复算。

主要原本：《元史》卷56《庚午元历上》（日躔、月离和里差），卷57《庚午元历下》（交会）；
金历旧京作已独立核过的负控制，参照历推57L与《金史》卷21、22。
E1 = Fraction源常数、原表率与四段卯酉时差。E3物理基准取EclipseWise/ NASA
1220-06-17 N, umbral magnitude -0.10153（独立外部对照，不参与古算法输入）。
20,000里是《西游录》“几二万里”粗约，东向实数是明确条件实验而非历史实测。
"""
from fractions import Fraction as Q

DAY=5230
YEAR=1910224
LUNATION=154445
STEP=26*Q(LUNATION,4)
GW_N=20275270
JIN_N=88639696
GW_TURN=Q(144110)+Q(6020,10000)+Q(60,1000000)
GW_NODE=Q(142319)+Q(9306,10000)+Q(20,1000000)
JIN_TURN=Q(144110)+Q(6066,10000)
JIN_NODE=Q(142319)+Q(9368,10000)
DAY_RATE=Q("19.4864")
DAY_DIFF=Q("0.1900")    # 现存文字“日差十九”，古字位未见原刻
LI_PART=Q(4359,100000)

def registers(epoch, turn, node):
    year_sum=epoch*YEAR
    mean_sum=year_sum-(year_sum%LUNATION)+STEP
    return {
        "year":year_sum, "mean_sum":mean_sum,
        "mean":mean_sum%DAY,
        "anomaly":mean_sum%turn,
        "node":mean_sum%node,
        "summer":mean_sum-year_sum-Q(YEAR,2)
    }

GW=registers(GW_N,GW_TURN,GW_NODE)
JIN=registers(JIN_N,JIN_TURN,JIN_NODE)

def solar_x(summer, diff=DAY_DIFF):
    assert summer//DAY==2
    r0=DAY_RATE
    return r0+(r0-diff)+(summer%DAY)*Q(1,DAY)*(r0-2*diff)

def lunar_lag(anomaly):
    day_index=int(anomaly//DAY)+1
    assert day_index==18, f"第18日表失效，需另表：{day_index}"
    return Q(1479)+Q(309)*(anomaly%DAY)/DAY

def segment(pan):
    t=pan%DAY
    if t <= Q(DAY,4):
        return "卯前",t
    if t <= Q(DAY,2):
        return "卯后",Q(DAY,2)-t
    if t <= Q(3*DAY,4):
        return "酉前",t-Q(DAY,2)
    return "酉后",DAY-t

def predict(base, li=0, delta=DAY_DIFF):
    L=Q(li)*LI_PART
    # 同一地方钟修正L用于冬至和中望，故季节相对时刻不变；
    # 元史另明确入转加全L，入交先半后九除即L/18。
    assert (base["mean_sum"]+L)-(base["year"]+L)-Q(YEAR,2)==base["summer"]
    sun=solar_x(base["summer"],delta)
    mean=base["mean"]+L
    anomaly=base["anomaly"]+L
    node0=base["node"]+L/18
    moon=lunar_lag(anomaly)
    node=node0-sun+moon*Q(10,127)
    assert 1700<node<5100 # 对应古式食分在0—10：月偏食预报
    mag=(5100-node)/340
    pan=mean+(moon-sun)*Q(1337,1258)
    region,seg=segment(pan)
    correction=seg*seg/Q(25000)
    return {"L":L,"sun":sun,"mean":mean,"anomaly":anomaly,
            "node0":node0,"moon":moon,"node":node,"mag":mag,
            "pan":pan,"region":region,"segment":seg,
            "correction":correction,"maximum":pan+correction}

def clock(parts):
    t=Q(parts)*86400/DAY
    n=int(t//86400);t-=86400*n
    h=int(t//3600);t-=3600*h
    m=int(t//60);t-=60*m
    return f"{('+'+str(n)+'天 ') if n else ''}{h:02}:{m:02}:{float(t):06.3f}"

def main():
    assert STEP==Q("1003892.5")
    assert (GW["mean"],GW["anomaly"],GW["node"],GW["summer"])==(
        Q("3072.5"),Q("90147.95288"),Q("4294.8776"),Q("14340.5"))
    assert (JIN["mean"],JIN["anomaly"],JIN["node"],JIN["summer"])==(
        Q("3962.5"),Q("90905.6396"),Q("4341.9368"),Q("14346.5"))
    gw0=predict(GW,0)
    gwe=predict(GW,20000)
    jin=predict(JIN,0)

    assert gw0["region"]=="酉后"
    assert gwe["region"]=="卯前"
    assert jin["region"]=="卯前"
    assert gwe["L"]==Q("871.8")
    assert gwe["node0"]==Q("4294.8776")+Q("871.8")/18

    # 这些断言是前向算式的复算检查，不是以外部数反向调整日差。
    expected=[
      (gw0["sun"],52.95916428298279),
      (gw0["moon"],1552.1410018967495),
      (gw0["node"],4364.134262638021),
      (gw0["mag"],2.1643109922411146),
      (gw0["pan"],4665.827596891579),
      (gw0["correction"],12.731620017165236),
      (gw0["maximum"],4678.559216908744),
      (gwe["moon"],1603.64887953),
      (gwe["node"],4416.62333437),
      (gwe["mag"],2.009931369507813),
      (gwe["maximum"],5597.622553702904),
      (jin["mag"],2.015598793140369),
      (jin["maximum"],5608.957864961747)
    ]
    for value,target in expected:
        assert abs(float(value)-target)<1e-7, (float(value),target)

    # 解析范围：0—20000里第18日月行表不切换；古入交分单调增。
    assert GW["anomaly"]%DAY+gwe["L"]<DAY
    nodal_slope=Q(1,18)+Q(10,127)*Q(309,DAY)
    assert nodal_slope>0
    assert gwe["node"]==gw0["node"]+nodal_slope*gwe["L"]
    assert gw0["mag"]>gwe["mag"]>2
    for d in range(0,20001,500):
        x=predict(GW,d)
        assert gwe["mag"]<=x["mag"]<=gw0["mag"]

    # 仅把最终钟面加L的零假设，不等于原月行/入交多入口计算。
    pure_clock=gw0["maximum"]+gwe["L"]
    extra=gwe["maximum"]-pure_clock
    assert abs(float(extra*86400/DAY/60)-13.01323231044)<1e-8

    # 太阳日差字位轻微异读的敏感性；不使用目标结果拟合。
    for diff in (Q(".18"),Q(".19"),Q(".20")):
        assert 1.99<float(predict(GW,20000,diff)["mag"])<2.03
        assert 2.14<float(predict(GW,0,diff)["mag"])<2.19

    # NASA/EclipseWise：1220真实N、物理umbral=-0.10153；
    # 古式M与现代深度单位不统一，只对照本影食型正负。
    assert Q("-.10153")<0<gwe["mag"]

    # 现代TD17:47:12.4 - ΔT670.1秒 = UT1 17:36:02.3。
    ut=Q(17*3600+36*60)+Q("2.3")
    modern_sam=ut+Q("66.96")*240
    modern_bei=ut+Q("116.40")*240
    assert modern_sam==Q("79432.7")
    assert modern_bei==Q("91298.3")

    print("庚午寻思干d=0: 太阳朓",float(gw0["sun"]),
          "月朒",float(gw0["moon"]),"交定",float(gw0["node"]))
    print("  月食分",float(gw0["mag"]),"食甚",float(gw0["maximum"]),
          "原书形式钟面",clock(gw0["maximum"]))
    print("庚午东向20000里: 月食分",float(gwe["mag"]),
          "食甚",float(gwe["maximum"]),clock(gwe["maximum"]))
    print("金历旧京负控: 月食分",float(jin["mag"]),
          "食甚",float(jin["maximum"]),clock(jin["maximum"]))
    print("东向新−旧金: 食分",float(gwe["mag"]-jin["mag"]),
          "食甚分钟",float((gwe["maximum"]-jin["maximum"])*86400/DAY/60))
    print("真实多入口 − 单纯钟面+L =",float(extra*86400/DAY/60),"分钟")
    print("PASS: 源表原算、太阳日差敏感性、里差单调食型不变、金史负控")
    print("HOLD: 原刻取整、历史日界、地点实距、现代ΔT，及1221跨年盲测")

if __name__=="__main__":
    main()
