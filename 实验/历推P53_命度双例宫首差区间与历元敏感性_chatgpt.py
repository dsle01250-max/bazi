#!/usr/bin/env python3
"""P53: 1921 Japanese independent rotation testimony, historical-epoch
sensitivity, exact algebraic identifiability, and T_next boundary negative
control. Only Python stdlib. Cross-period conditional comparisons are NOT
reconstructions of a dated Song birth chart.

Sources of frozen constants (do not tune):
  实验/历推P49_统天赤道过宫缺行与黄赤跨历元审计.py
    RED_1106 / YELLOW_1106 (宋史卷79)
  实验/历推P48_万历甲午十二次黄道区间复原.py
    LODGE_LENGTHS / BOUNDARIES (1594)
Printed text references:
  《图书集成》艺术典567 《张果星宗·安命度法》:
    子女3 -> 午柳4; 子虚6 -> 午星5.
  山岸乾顺《天命理数造化之枢机》1921 vol1 pp97-99:
    五月申时, 太阳毕8, 读卯位命氐3.
  THIS IS A TWENTIETH-CENTURY JAPANESE SOURCE, NOT A SONG HOLDOUT.
"""
from decimal import Decimal as D, ROUND_HALF_UP
import csv
import sys

DATA = (
    ("宋1106赤道+后世近似界_CONDITIONAL", "11.25","9.2572","13.75","6.75","2","3"),
    ("宋1106黄道+后世近似界_CONDITIONAL", "11","9.2572","13.25","6.75","2","3"),
    ("明1594黄道+当年十二次界", "11.25","9.10","13.15","6.38","2.0884","3.9167"),
)
# f=女宿全宽; xu=虚全宽; liu=柳全宽; xing=星全宽;
# s=子宫首女宿内度; n=午宫首柳宿内度.
# Two original examples are integer labels, NOT measured decimal arc targets.
def round_half_up(value):
    return int(value.quantize(D(1),rounding=ROUND_HALF_UP))

def calculate(spec):
    label, *digits=spec
    f,xu,liu,xing,s,n=map(D,digits)
    delta=n-s
    width_difference=f-liu
    # 女3→柳, 虚6→星, 危10→张 under indicated sectors.
    val_liu = n + D(3) - s
    val_xing = f - liu + delta + D(6)
    val_zhang= f - s + xu + D(10) -(liu-n+xing)
    assert D(0)<val_liu<liu
    assert D(0)<val_xing<xing
    assert D(0)<val_zhang
    outputs=(("柳",val_liu),("星",val_xing),("张",val_zhang))
    rounded=[round_half_up(v) for _,v in outputs]
    fit_liu = D("0.5") <= delta < D("1.5")
    fit_xing = D("-1.5") <= width_difference+delta < D("-0.5")
    assert fit_liu == (rounded[0]==4)
    assert fit_xing == (rounded[1]==5)
    return {
        "输入层":label, "女全度古度":f, "虚全度古度":xu,
        "柳全度古度":liu,"星全度古度":xing,
        "子首女内古度":s,"午首柳内古度":n,
        "宫首差n减s":delta,"女柳宽差F减L":width_difference,
        "古例女3到午柳_精确古度":val_liu,
        "古例女3整数命度":f"柳{rounded[0]}",
        "古例虚6到午星_精确古度":val_xing,
        "古例虚6整数命度":f"星{rounded[1]}",
        "冻结危10到午张_精确古度":val_zhang,
        "冻结危10整数命度":f"张{rounded[2]}",
        "女3古例匹配":int(fit_liu),"虚6古例匹配":int(fit_xing),
        "两古例匹配数":int(fit_liu)+int(fit_xing),
        "证据类型":"跨历元条件计算/非同年古盘"
    }

def tests():
    out=[calculate(data) for data in DATA]
    assert [r["两古例匹配数"] for r in out]==[2,2,0]
    assert [r["古例女3整数命度"] for r in out]==["柳4","柳4","柳5"]
    assert [r["古例虚6整数命度"] for r in out]==["星5","星5","星6"]
    assert [r["冻结危10整数命度"] for r in out]==["张11","张11","张13"]
    assert out[0]["古例虚6到午星_精确古度"]==D("4.50")
    # 1106 赤道正好在half-up取整阈值; half-even would differ
    assert round_half_up(D("4.50"))==5
    assert int(D("4.50").quantize(D(1)))==4  # half-even
    assert out[1]["古例虚6到午星_精确古度"]==D("4.75")
    assert out[2]["古例虚6到午星_精确古度"]==D("5.9283")
    # source 女2 (start-of-palace boundary in Zhang Guo) is table 子列30.
    assert 32-2==30
    # A universally defined T_next(col+1) lacks col31 under this 30-cell
    # representation; without an explicit carry convention T_next is partial.
    assert not (1<=30+1<=30)
    # 1921 text: 五月太阳的申宫 + 地盘卯3 - 申时8 = 卯3
    # Structural check only. Text does not furnish a separately audited JD.
    earth={"子":0,"丑":1,"寅":2,"卯":3,"辰":4,"巳":5,
           "午":6,"未":7,"申":8,"酉":9,"戌":10,"亥":11}
    assert (earth["申"]+earth["卯"]-earth["申"])%12==earth["卯"]
    return out

if __name__=="__main__":
    out=tests()
    if "--csv" in sys.argv:
        w=csv.DictWriter(sys.stdout,fieldnames=list(out[0]))
        w.writeheader()
        for row in out:w.writerow({k:str(v) for k,v in row.items()})
    else:
        print("ALL_ASSERTIONS_PASS")
        for row in out:
            print(row["输入层"],"女3→",row["古例女3整数命度"],
                  "虚6→",row["古例虚6整数命度"],
                  "危10→",row["冻结危10整数命度"],
                  "MATCH",row["两古例匹配数"],"/2")
        print("IDENTIFIABILITY_CONSTRAINTS: 0.5<=n-s<1.5, -1.5<=F-L+n-s<-0.5")
        print("1106_RED_HALF_UP_TIE: 4.50 -> 5; HALF_EVEN -> 4")
        print("T_NEXT_UNDEFINED_AT_COLUMN30; ANCIENT_CARRY_RULE_OPEN")
        print("1921_JAPAN: 申+卯-申=卯; LATE_SOURCE_ONLY")
        print("ORIGINAL_1726_GRID_DIRECT_IMAGE_VERIFICATION_OPEN")
