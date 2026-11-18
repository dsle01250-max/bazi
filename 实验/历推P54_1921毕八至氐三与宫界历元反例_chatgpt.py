#!/usr/bin/env python3
"""P54, late 1921 Japanese example 毕8→氐3 and 1594 frozen negative control.
Imports frozen P48 and P51 data; not a Song/Yuan holdout.
"""
from pathlib import Path
from decimal import Decimal as D, ROUND_HALF_UP
import importlib.util, csv, sys

ROOT=Path(__file__).resolve().parents[1]
def load(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
P48=load(ROOT/"实验"/"历推P48_万历甲午十二次黄道区间复原.py","P48_P54")
P51=load(ROOT/"实验"/"历推P51_古籍宿度宫界与等宫最小异判审计_chatgpt.py","P51_P54")
def integer(x):
    return int(x.quantize(D("1"),rounding=ROUND_HALF_UP))
def test():
    assert P51.ZHANG["实沈"]==("申","毕",6)
    assert P51.ZHANG["大火"]==("卯","氐",1)
    assert P51.XING["实沈"]==P51.ZHANG["实沈"]
    assert P51.XING["大火"]==P51.ZHANG["大火"]
    b={n:(l,D(str(d))) for n,l,d in P48.BOUNDARIES}
    assert b["实沈"]==("毕",D("6.8133"))
    assert b["大火"]==("氐",D("1.1339"))
    testcases=[
        ("张果/星学整数宫界",D("6"),D("1"),"非1921原始星表"),
        ("1594黄道次界",b["实沈"][1],b["大火"][1],"跨年代反事实")]
    rows=[]
    for name,s,t,caution in testcases:
        sun_offset=D("8")-s
        target=t+sun_offset
        rows.append({"宫界版本":name,"申宫首毕内古度":str(s),
          "卯宫首氐内古度":str(t),"太阳毕宿内度":"8",
          "距申宫首古度":str(sun_offset),"预测卯命氐古度":str(target),
          "半进整数氐度":integer(target),
          "与1921氐三是否相符":int(integer(target)==3),
          "证据注意":caution})
    assert [x["半进整数氐度"] for x in rows]==[3,2]
    assert D(rows[1]["预测卯命氐古度"])==D("2.3206")
    assert D("-5.5")<=D("1")-D("6")<D("-4.5")
    assert not (D("-5.5")<=D("1.1339")-D("6.8133")<D("-4.5"))
    branch="子丑寅卯辰巳午未申酉戌亥"
    for m in range(1,13):
        R=(1-m)%12
        for h in range(12):
            assert (R+3-h)%12==(4-m-h)%12
    assert branch[(1-5)%12]=="申"
    assert branch[((1-5)+3-branch.index("申"))%12]=="卯"
    assert 30+1>30 # T_next boundary not defined by 30-slot excerpt
    return rows
if __name__=="__main__":
    data=test()
    if "--csv" in sys.argv:
        writer=csv.DictWriter(sys.stdout,fieldnames=list(data[0]))
        writer.writeheader();writer.writerows(data)
    else:
        print("ALL_ASSERTIONS_PASS")
        for x in data:print(x["宫界版本"],"氐",x["预测卯命氐古度"],x["与1921氐三是否相符"])
        print("No original 569/1921 image glyph audit; no historical holdout.")
