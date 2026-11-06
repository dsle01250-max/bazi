#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推65L | 元史56庚午月行28行数表的双精度基准/分段内插反证。

不拟合NASA。首先仅由校勘本原表执行28/28、27/27两组Fraction恒等。
发现：转积度C_n=(n-1)*13.37 + 疾迟度Delta_n,
而条文同时明列月平行度=13.36875。
表的"转定分"/100为C_n->C_(n+1)的真实每日角行率。

接64L取定望相位；三种解读:
  table: Delta_n+(r_n-13.37)*f          (与全表数据结构完全相容)
  old:   Delta_n+(r_n-13.36875)*f       (前63/64L输入混入高精度基准)
  arc:   C_n+r_n*f-13.36875*(n-1+f)    (从转积度的高精度均行重建)
不声明哪种是完整古史逐次舍位执行结果；必须校原刻和源程序。

资料:
 元史卷56 https://zh.wikisource.org/wiki/元史/卷056
 元史卷57 https://zh.wikisource.org/wiki/元史/卷057
 金史卷22 https://donglishuzhai.net/chapter/6114.html
 网页校勘本的第6/26/27行订正对完整恒等式至关重要。
 依赖同目录61L.py，进行完整冻结历算数据的三月食canary。
"""
from fractions import Fraction as F
import importlib.util
from pathlib import Path

DAY=5230
TURN=F("144110.60206")
NODE=F("142319.93062")
Q=F("90.9484")
H=2*Q
TABLE_MEAN=F("13.37")
TEXT_MEAN=F("13.36875")
# 元史卷56 28日原表。疾正、迟负；使用校勘本订正后的字段。
ACC=list(map(F,[
 "0","14.68","29.25","43.67","57.89","71.88","85.61",
 "99.08","112.29","125.24","137.95","150.42","162.70",
 "174.84","186.88","198.96","211.15","223.51","236.09",
 "248.90","261.97","275.30","288.89","302.73","316.81",
 "331.12","345.61","360.24"]))
SIGNED=list(map(F,[
 "0","1.31","2.51","3.56","4.41","5.03","5.39",
 "5.49","5.33","4.91","4.25","3.35","2.26",
 "1.03","-0.30","-1.59","-2.77","-3.78","-4.57",
 "-5.13","-5.43","-5.47","-5.25","-4.78","-4.07",
 "-3.13","-2.01","-0.75"]))
RATES=[1468,1457,1442,1422,1399,1373,1347,1321,1295,1271,
       1247,1228,1214,1204,1208,1219,1236,1258,1281,1307,
       1333,1359,1384,1408,1431,1449,1463,1472]
SAMPLES={
 (1221,5,8):("1.0818480361666487","1.0818887431947537","1.0804328690579377",12),
 (1268,4,28):("1.1182064980429323","1.1182199636344494","1.117949730925844",3),
 (1297,10,2):("1.1439204478822107","1.143979664714171","1.1434076632056882",5)
}

def source_checks():
    assert len(ACC)==len(SIGNED)==len(RATES)==28
    # Identity is exact in Fraction, including all original printed centidegree values.
    assert all(ACC[i]==F(i)*TABLE_MEAN+SIGNED[i] for i in range(28))
    assert all(ACC[i+1]-ACC[i]==F(RATES[i],100) for i in range(27))
    assert TABLE_MEAN-TEXT_MEAN==F("0.00125")
    assert all(ACC[i]!=F(i)*TEXT_MEAN+SIGNED[i] for i in range(1,28))
    # Negative control: uncorrected Sixth-day "1733" breaks the adjacent accumulation.
    assert ACC[6]-ACC[5]==F("13.73")
    assert ACC[6]-ACC[5]!=F(1733,100)
    # A palaeographic/collation warning: other edited numerals include 26,27.
    assert ACC[26]-F(26)*TABLE_MEAN==F("-2.01")
    assert F(27)*TABLE_MEAN+SIGNED[27]==F("360.24")
    print("PASS source 28/28 centidegree baseline C_n=(n-1)*13.37+Delta_n")
    print("PASS source 27/27 C_(n+1)-C_n=轉定分/100")
    print("NEGATIVE: explicit 13.36875 fails 27/27 nonzero index baseline tests")
    print("NEGATIVE: day6 old transcription 1733 instead of 1373 violates adjacency")
    print("Source-precision discrepancy/day:",float(TABLE_MEAN-TEXT_MEAN))
    print("27-day accumulated difference:",float(F(27)*(TABLE_MEAN-TEXT_MEAN)))

def model_delta(day,f,mode):
    i=day-1
    c=SIGNED[i];rate=F(RATES[i],100)
    if mode=="table":
        return c+(rate-TABLE_MEAN)*f
    if mode=="old":
        return c+(rate-TEXT_MEAN)*f
    if mode=="arc":
        return ACC[i]+rate*f-TEXT_MEAN*(i+f)
    raise ValueError(mode)

def beta(angle,delta):
    angle=(angle+delta)%(4*Q)
    if angle>H:
        angle-=H
    if angle>Q:
        angle=H-angle
    x=angle
    u=x-x*(Q-x)/500
    return u*(H-u)/1375

def import_61l():
    p=Path(__file__).with_name("历推61L_1201至1300百年望月_古交距临界阈值反证_chatgpt.py")
    if not p.is_file():
        raise FileNotFoundError("缺少61L冻结输入程序，不可伪报回归PASS")
    spec=importlib.util.spec_from_file_location("prev61L",p)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

def triple_event_checks():
    prev=import_61l()
    moons,rows,r29,c35,w26=prev.scan()
    assert (len(moons),len(rows),len(r29),len(c35),len(w26))==(1237,215,29,35,26)
    dates={date:m for m,date in moons}
    moonrows={r["date"]:r for r in rows}
    observed={}
    for date,(old_val,table_val,arc_val,want_day) in SAMPLES.items():
        m=dates[date];r=moonrows[date]
        S,A=r["S"],r["A"]
        phase=(m+S+A)%TURN
        day=int(phase//DAY)+1
        f=(phase%DAY)/DAY
        assert day==want_day
        R=m%NODE
        geometric_angle=F(100)*((R+S+A)%NODE)/39121
        result={mode:beta(geometric_angle,model_delta(day,f,mode))
                for mode in ("old","table","arc")}
        for mode,canary in zip(("old","table","arc"),(old_val,table_val,arc_val)):
            assert abs(float(result[mode]-F(canary)))<1e-11,(date,mode)
        assert model_delta(day,f,"table")-model_delta(day,f,"old")==-(TABLE_MEAN-TEXT_MEAN)*f
        assert model_delta(day,f,"arc")-model_delta(day,f,"table")==(TABLE_MEAN-TEXT_MEAN)*(day-1+f)
        observed[date]=result
        print(date,"day",day,"f",float(f),
              "B_old",float(result["old"]),
              "B_table",float(result["table"]),
              "B_arc",float(result["arc"]),
              "range",float(max(result.values())-min(result.values())))
    assert all(observed[(1221,5,8)][mode]<
               observed[(1268,4,28)][mode] and
               observed[(1221,5,8)][mode]<
               observed[(1297,10,2)][mode]
               for mode in ("old","table","arc"))
    print("PASS table-precision decomposition; unchanged 1297 day5 and P/N ordering.")
    print("LIMIT models NOT identified with an original historical intermediate rounding recipe.")
    return observed

if __name__=="__main__":
    source_checks()
    triple_event_checks()
