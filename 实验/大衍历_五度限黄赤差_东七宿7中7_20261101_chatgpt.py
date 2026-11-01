#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理23：《大衍历》东七宿赤道→黄道5古度分段黄赤差。
Python 3 stdlib only. Outputs are historical ancient du, NOT 360-degree units.
Historical inputs: 舊唐書34 赤道东七宿12/9/15/5/5/18/11;
舊唐書35 一行游仪「冬至……今在斗十度」;
舊唐書34/新唐書28上 五度限、率十二至四、百二十除、
二至减/二分加; 黄道13/9半/15太/5/4太/17/10少.
This is source-conditional arithmetic reconstruction, not a claim about
actual Tang instrument accuracy or uniquely recovered measurement dates.
"""
from __future__ import annotations

PERIOD = 365 + (779 + 3/4)/3040
ORDER = [
    "斗","牛","女","虚","危","室","壁",
    "奎","娄","胃","昴","毕","觜","参",
    "井","鬼","柳","星","张","翼","轸",
    "角","亢","氐","房","心","尾","箕",
]
RED = [26,8,12,10,17,16,9,16,12,14,11,17,1,10,
       33,3,15,7,18,18,17,12,9,15,5,5,18,11]
EAST = ORDER.index("角")
TARGET = [13,9.5,15.75,5,4.75,17,10.25]
RATES = tuple(range(12,3,-1))
assert len(ORDER) == len(RED) == 28 and sum(RED) == 365


def signed_correction(ancient_red_from_winter: float) -> float:
    t = ancient_red_from_winter % PERIOD
    sector_width = PERIOD/4
    quadrant = int(t//sector_width)
    x = t % sector_width
    d = min(x, sector_width-x, 45.0)
    whole = min(int(d//5),9)
    numerator = sum(RATES[:whole])*5
    if whole < 9:
        numerator += RATES[whole]*(d-5*whole)
    size = numerator/120
    return size if quadrant%2 == 0 else -size


def east_prediction(winter_within_dou: float,
                    run_red: list[float] | None = None) -> list[float]:
    widths = list(RED if run_red is None else run_red)
    # Red mansion widths accumulated from Dou start to Jiao start.
    t = sum(widths[:EAST]) - winter_within_dou
    result = []
    for width in widths[EAST:EAST+7]:
        result.append(width - (signed_correction(t+width)-signed_correction(t)))
        t += width
    return result


def stats(pred: list[float]) -> tuple[float,int,float]:
    errors = [p-r for p,r in zip(pred,TARGET)]
    return (sum(map(abs,errors))/7,
            sum(round(p*4)/4 == r for p,r in zip(pred,TARGET)),
            max(map(abs,errors)))


def main() -> None:
    print("Ancient circle:",round(PERIOD,9),"ancient du")
    for note,dou in [("Tang instrument contemporaneous",10),
                     ("Yuan historic retrospective",9.5)]:
        predicted=east_prediction(dou)
        print(note,"winter Dou",dou)
        for label,r,y,p in zip(ORDER[EAST:EAST+7],RED[EAST:EAST+7],
                               TARGET,predicted):
            print(" ",label,"red",r,"target",y,"computed",round(p,6),
                  "rounded",round(p*4)/4)
        print("  MAE / exact_quarter / MAX:",stats(predicted))
    p=east_prediction(10)
    mae,n,maximum=stats(p)
    assert n == 7 and mae < .064 and maximum < .125
    assert stats(east_prediction(9.5))[1] == 7
    plain=sum(abs(RED[EAST+i]-TARGET[i]) for i in range(7))/7
    assert abs(plain-0.6071428571428571)<1e-10
    print("No conversion baseline MAE:",round(plain,6))
    # Wrong static Xu 9 solstice: Jiao start sum from Xu to Jiao minus 9
    wrong_jiao = sum(RED[ORDER.index("虚"):EAST]) - 9
    assert wrong_jiao == 235
    wrong=east_prediction(sum(RED[:EAST])-wrong_jiao)
    print("Negative control: static Xu9",stats(wrong))
    assert stats(wrong)[1] == 1
    # Source mixing: observational report Di16 overwrites only operating Di15
    mixed=list(RED)
    mixed[ORDER.index("氐")]=16
    print("Negative control: Di16 spliced",stats(east_prediction(10,mixed)))
    assert stats(east_prediction(10,mixed))[1] < 7
    # Independent of the historically selected phase, sample alternatives
    valid=[]
    for k in range(int(PERIOD*10)+1):
        # Vary the winter-solstice phase tJiao on the circle at 0.1 du.
        # A phase tJiao implies Dou offset = 290-tJiao in the fixed red table.
        t=k/10
        sample=east_prediction(sum(RED[:EAST])-t)
        if stats(sample)[1]==7: valid.append(t)
    print("All-phase 0.1-du controls:",len(valid),"of",int(PERIOD*10)+1,
          "matches; includes true phase 280 in a narrow interval")
    assert 280.0 in valid and len(valid)<50
    print("PASS: historical algorithm + historical Dou10 -> 7/7 rounded widths.")

if __name__ == "__main__":
    main()
