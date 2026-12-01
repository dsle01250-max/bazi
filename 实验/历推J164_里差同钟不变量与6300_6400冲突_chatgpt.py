#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J164 conditional common-clock shift invariance, J127 FROZEN import.
Historical clock correction is NOT being performed. Source NAOJ Shibukawa
Jyokyo reki p76 footnote, and Takesako 2016 p24 vs 2024 pp55-56.
"""
import importlib.util
from pathlib import Path
from fractions import Fraction as Q
import json

p=Path(__file__).resolve().parent / "历推J127_符天660雨水历元独立定朔计算器及七史例_chatgpt.py"
spec=importlib.util.spec_from_file_location("futian_j127_frozen_for_j164",p)
assert spec and spec.loader
mod=importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
assert mod.run()["selected_cases_matched"]==7
f_x=Q(743,1000)  # Ogawa 1942 modern recomputed fraction, not original manuscript.
f_f=mod.futian(1018,10)["fraction"]
T=Q(6300,8400)
assert T==Q(3,4)
assert Q(6400,8400)!=T
assert T*1440==1080
assert Q(6400,8400)*1440-T*1440==Q(120,7)  # 17.142857 minutes
assert Q(7,100)*1440==Q(504,5)  # 100.8 minutes
assert Q(7,100)*8400==588       # 7 x 84 / 8400 units
assert Q(5,100)*1440==72
assert Q(9,200)*1440==Q(324,5)  # 4.5 koku = 64.8 min
assert (T-f_x)*8400==Q(294,5)   # gap 58.8 of 8400 daily parts

# if same origin, algebraic difference is invariant to common clock shifts.
gap=f_f-f_x
assert Q("0.1007")<gap<Q("0.1009")
lo=T-f_f
hi=T-f_x
assert lo<0<hi
def view(delta):
    assert 0<=f_x+delta<1 and 0<=f_f+delta<1
    return dict(delta_days=float(delta),
       delta_min=float(delta*1440),
       x_fraction=float(f_x+delta),f_fraction=float(f_f+delta),
       x_advance=(f_x+delta>=T),
       f_advance=(f_f+delta>=T),
       gap_minutes=float((f_f+delta-f_x-delta)*1440))
cases=[]
for delta in (Q(0),Q(7,1000),Q(7,100),-Q(7,100),-Q(1,10)):
    cases.append(view(delta))
    assert Q(str(cases[-1]["gap_minutes"])).limit_denominator(100000000) > 0
assert [(a["x_advance"],a["f_advance"]) for a in cases]==[
    (False,True),(True,True),(True,True),(False,True),(False,False)]
assert all((f_f+Q(0))-(f_x+Q(0))==gap for _ in [0])
assert all((f_f+d)-(f_x+d)==gap for d in
           (Q(0),Q(7,1000),Q(7,100),-Q(7,100),-Q(1,10)))
result=dict(
    name="J164_RESTORED_7KOKU_RETROSPECTIVE_AND_INVARIANT",
    sources=[
      "https://eco.mtk.nao.ac.jp/koyomi/wiki/BBFEB9EF2FC6FCCBDCA4CECBDCBDE9BBD2B8E1C0FE.html",
      "https://www.kotenmon.com/dld/papers/223.pdf PDF index24",
      "https://www.kotenmon.com/dld/20241222/謎の暦法_符天暦.pdf PDF index54,55"],
    original_p76_shibukawa_directly_image_read=False,
    used_7_koku_as_1018_historical_correction=False,
    original_j127_changed=False,
    f_x=float(f_x),f_f=float(f_f),
    delta_window_f_advance_x_no_advance=[float(lo),float(hi)],
    difference_minutes=float(gap*1440),
    direct_equation_18hr_in_8400_parts=6300,
    intervals=cases,
    historical_adoption_1018="OPEN",
    same_epoch_time_zero_already_proven=False,
    remote_ci="NOT_RUN"
)
result["2024_presentation_caption_18hr_6400_is_inconsistent"] = True
if __name__=="__main__":
    print(json.dumps(result,ensure_ascii=False,indent=2))
