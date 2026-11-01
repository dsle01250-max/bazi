#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理29：黄赤道差正负对称性独立检验；不据28宿表选舍入规则。
Python 3 standard library (fractions) only.
Source: 新唐书卷28上 "命曰黄赤道差数，二至...减，二分...加"；
旧唐书卷34 "月行与黄道差数" 正交/半交按方位加减。
The exact half-quarter convention in the historical published table remains unresolved.
"""
from fractions import Fraction as F
from math import floor,ceil
P=F(4441519,12160)
XU=F(3119,12160)
ORDER=list("斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕")
RED=list(map(F,[26,8,12,10,17,16,9,16,12,14,11,17,1,10,
                33,3,15,7,18,18,17,12,9,15,5,5,18,11]))
RED[3]+=XU
TARGET=list(map(F,["23.5","7.5","11.25","10","17.75","17.25","9.75",
 "17.5","12.75","14.75","11","16.25","1","9.25","30","2.75",
 "14.25","6.75","18.75","19.25","18.75","13","9.5","15.75",
 "5","4.75","17","10.25"]))
assert len(ORDER)==len(RED)==len(TARGET)==28 and sum(RED)==P

def difference(t):
    t%=P
    q=P/4
    sector=int(t//q)
    r=t-sector*q
    d=min(r,q-r,F(45))
    completed=min(9,int(d//5))
    weighted=sum(5*(12-i) for i in range(completed))
    if completed<9:weighted+=(12-completed)*(d-5*completed)
    value=F(weighted,120)
    return value if sector%2==0 else -value

def quant(value,mode):
    if mode=="exact": return value
    unit=F(1,12) if mode.startswith("12_") else F(1,120)
    if mode.endswith("signedfloor"): return floor(value/unit)*unit
    if mode.endswith("magnitude"):return (F(1) if value>=0 else F(-1))*floor(abs(value)/unit)*unit
    if mode.endswith("nearest"):return (F(1) if value>=0 else F(-1))*floor(abs(value)/unit+F(1,2))*unit
    raise ValueError(mode)

def encode_quarter(value,tie="up"):
    v=4*value
    if tie=="up":return F(floor(v+F(1,2)),4)
    return F(ceil(v-F(1,2)),4)

def score(winter=F(10),mode="exact",tie="up"):
    t=-winter
    errors=[]
    values=[]
    for name,red,target in zip(ORDER,RED,TARGET):
        width=red-(quant(difference(t+red),mode)-quant(difference(t),mode))
        if encode_quarter(width,tie)!=target:errors.append(name)
        values.append(width)
        t+=red
    return 28-len(errors),errors,values

def test_symmetry(mode,unit,points=450):
    failures=0
    for j in range(1,points+1):
        t=F(j,10)
        plus=difference(t)
        minus=difference(-t)
        assert plus+minus==0
        if quant(plus,mode)+quant(minus,mode)!=0:failures+=1
    return failures

def main():
    assert difference(F(1))==F(1,10)
    assert quant(F(1,10),"12_signedfloor")==F(1,12)
    assert quant(F(-1,10),"12_signedfloor")==F(-1,6)
    assert quant(F(1,10),"12_magnitude")==F(1,12)
    assert quant(F(-1,10),"12_magnitude")==F(-1,12)
    checks=[
        ("exact","up",27,["娄"]),
        ("12_signedfloor","up",28,[]),
        ("12_magnitude","up",25,["斗","井","轸"]),
        ("12_nearest","up",22,["室","娄","昴","毕","轸","亢"]),
        ("120_signedfloor","up",27,["娄"]),
        ("120_signedfloor","low",28,[]),
    ]
    for mode,tie,n,bad in checks:
        got,wrong,values=score(mode=mode,tie=tie)
        assert (got,wrong)==(n,bad),(mode,got,wrong)
        print("MODEL",mode,tie,"matched",n,"bad",bad)
    signed12=test_symmetry("12_signedfloor",F(1,12))
    mag12=test_symmetry("12_magnitude",F(1,12))
    signed120=test_symmetry("120_signedfloor",F(1,120))
    assert (signed12,mag12,signed120)==(434,0,320)
    print("INDEPENDENT 450 +t/-t pairs symmetry violations:",
          "12_signed_floor",signed12,"12_magnitude",mag12,
          "120_signed_floor",signed120)
    l=score()[2][ORDER.index("娄")]
    excess=l-F(103,8)
    assert 0<excess<F(1,1000)
    print("LOU exact",format(float(l),".12f"),
          "threshold excess",format(float(excess),".12f"),
          "small units",format(float(excess*3040),".8f"))
    assert score(F(19,2))[0]==28
    print("PASS; matched target is not independent proof of rounding rule")
if __name__=="__main__":main()
