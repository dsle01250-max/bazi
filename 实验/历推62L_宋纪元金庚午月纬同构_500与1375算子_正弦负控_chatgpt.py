#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推62L | 宋《纪元历》—金—庚午《月去黄道度》算法指纹。

原文:
  《宋史》卷80  https://zh.wikisource.org/wiki/宋史/卷080
  《金史》卷22  https://zh.wikisource.org/wiki/金史/卷22
  《元史》卷57  https://zh.wikisource.org/wiki/元史/卷057
  《元史》卷56  https://zh.wikisource.org/wiki/元史/卷056

先对几何算子做Fraction精确代数证明，不混入历日/JDN。
宋: u=x-x(Q-x)/500; B=u(H-u)/1375.
金/元: u=x-2x(Q-x)/1000; B=8u(H-u)/11000.
两者在同Q/H/无舍位的数学表达式恒等，非后验拟合。
原生参数宋Q90.9486/H181.8972, 庚午Q90.9484/H181.8968
造成极小但非0的具体数值差。古刻中间退位/取整差仍未证明。
检查两个负控: /100 近交点出现负月纬；直接D映射到B的单调变换
仍不能救61L已被现代P/N反证的固定D<L阈值。
后者 x=100D/39121 仅是人为反事实映射，不是史书完整月纬路径。
"""
from fractions import Fraction as F
import math
from pathlib import Path
import importlib.util

Q_SONG=F("90.9486")
H_SONG=F("181.8972")
Q_YUAN=F("90.9484")
H_YUAN=F("181.8968")
PERIOD_YUAN=F("142319.93062")
ANGULAR_DIVISOR=39121
DAY_PARTS=5230
CANARIES={
    "1221-05-08 N":F("4136.739655403487"),
    "1268-04-28 P":F("4198.115013450139"),
    "1297-10-02 P":F("4263.780018773857"),
}

def song_beta(x,q=Q_SONG,h=H_SONG):
    u=x-x*(q-x)/500
    return u*(h-u)/1375

def yuan_beta(x,q=Q_YUAN,h=H_YUAN):
    # 源“倍之退位为分”：若退位视为*1/10分(1分=0.01度),
    # 则折成以度为单位的 2*x*(q-x)/1000；
    # 宋“五百而一”的完全同构是数位释法的独立文本证据。
    u=x-2*x*(q-x)/1000
    return 8*u*(h-u)/11000

def wrong_hundred_beta(x,q=Q_YUAN,h=H_YUAN):
    # 错译“退位为分”为 /100度：靠近交点显负，属阴性对照。
    u=x-2*x*(q-x)/100
    return 8*u*(h-u)/11000

def compare_curves():
    assert Q_YUAN*2==H_YUAN
    assert Q_SONG*2==H_SONG
    assert F(2,1000)==F(1,500)
    assert F(8,11000)==F(1,1375)
    grid=[Q_YUAN*i/1000 for i in range(1001)]
    # 1001个全域输入，同一Q/H，必须Fraction严格等号。
    assert all(song_beta(x,Q_YUAN,H_YUAN)==yuan_beta(x,Q_YUAN,H_YUAN)
               for x in grid)
    # 两书原生Q/H并非完全相等：不能谎报全套具体数值相等。
    native_diff=[abs(song_beta(x)-yuan_beta(x)) for x in grid]
    assert max(native_diff)<F("0.000027")
    assert max(native_diff)>F("0.000026")
    assert yuan_beta(Q_YUAN)>6 and yuan_beta(Q_YUAN)<F("6.016")
    # 首段月纬应非负，/100错误口径在近交点出现负值。
    assert wrong_hundred_beta(F(1))<0
    assert yuan_beta(F(1))>0
    # 正弦参照基于后世“月道出入黄道六度”，仅形状比较。
    errors=[float(yuan_beta(x))-6*math.sin(math.pi*float(x)/(2*float(Q_YUAN)))
            for x in grid]
    mae=sum(abs(e) for e in errors)/len(errors)
    mx=max(abs(e) for e in errors)
    assert 0.015<mae<0.016
    assert 0.028<mx<0.029
    print("PASS: same Q,H Song and Yuan algebraic polynomial EXACT in Fraction")
    print("Native parameter q discrepancy max:",float(max(native_diff)))
    print("Ancient maximal latitude:",float(yuan_beta(Q_YUAN)))
    print("Reference sine6 MAE/MAX:",mae,mx)
    print("Negative control /100: FAIL near node (negative distance)")
    for i in (0,100,300,500,700,900,1000):
        x=grid[i]
        print(" x=",float(x),"Song",float(song_beta(x)),
              "Yuan",float(yuan_beta(x)))
    return grid

def monotonic_counterfactual():
    # d/dx u = 1-2Q/1000+4x/1000 >= 0.818; B'(u)>=0 for u<=H/2.
    derivative_min=1-2*Q_YUAN/1000
    assert derivative_min>0
    # Any monotonically increasing x(D) *alone* preserves the ordering:
    # modern N at smaller D, P at greater D cannot be split by a single threshold.
    labels=list(CANARIES)
    ds=list(CANARIES.values())
    bs=[yuan_beta(F(100)*d/ANGULAR_DIVISOR) for d in ds]
    assert ds[0]<ds[1]<ds[2]
    assert bs[0]<bs[1]<bs[2]
    print("D->B counterfactual, NOT the original historical moon-latitude pipeline:")
    for key,d,b in zip(labels,ds,bs):
        print(" ",key,"old D",float(d),"angle",float(F(100)*d/ANGULAR_DIVISOR),
              "proxy B",float(b))
    print("PASS: fixed threshold remains disproved after monotone remapping.")
    return bs

def previous_round_canaries():
    # Optional live cross-check of 61L: import code only from this repo.
    p=Path(__file__).with_name("历推61L_1201至1300百年望月_古交距临界阈值反证_chatgpt.py")
    if not p.exists():
        print("HOLD: 61L adjacent source not mounted; 62L algebraic tests independent.")
        return
    spec=importlib.util.spec_from_file_location("research_61l",p)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    _,rows,*_=module.scan()
    bydate={r["date"]:r for r in rows}
    for date,key in (((1221,5,8),"1221-05-08 N"),
                     ((1268,4,28),"1268-04-28 P"),
                     ((1297,10,2),"1297-10-02 P")):
        assert abs(float(bydate[date]["D"])-float(CANARIES[key]))<1e-9
    print("PASS: 61L actual unmodified ancient source canaries checked.")

def verify():
    compare_curves()
    monotonic_counterfactual()
    previous_round_canaries()
    # 宋《纪元历》交终度363.7944, 庚午363.7936 -> 两原生
    # 周期和天文参数不能被“算法恒等”抹除。
    print("HOLD: historical integer rounding at each operation; degree corrections")
    print("HOLD: actual β uses anomaly angular-degree register, not bare D.")
    print("HOLD: source-era chronology/linkage and origin beyond documented texts.")

if __name__=="__main__":
    verify()
