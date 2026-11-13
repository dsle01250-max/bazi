#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J116: sensitivity of unclosed Goryeo 1287 March new moon.
Frozen J115 P100 model; E1 only, not ancient full 53-rate method.
"""
import importlib.util,json
from pathlib import Path
from fractions import Fraction as F
f=Path(__file__).resolve().parent/"历推J115_高丽1287三月速月差与清明二次太阳负控_chatgpt.py"
s=importlib.util.spec_from_file_location("j115",str(f))
j=importlib.util.module_from_spec(s);s.loader.exec_module(j)
def run():
    prev=j.run()
    assert prev["test"]=="J115_FROZEN_MARCH_SIMPLE_SOURCE_AND_SOLAR_QUADRATIC_PASS"
    moon=F(str(prev["new_raw_new_moon_fraction"]))
    D=F(str(prev["interpolated_leak_D"]))
    g=F(3,4)-D/3
    t=F(3,4)-D/5
    gap=(g-moon)*1440
    dneed=3*(F(3,4)-moon)
    extra=(dneed-D)*100
    assert moon<g<t
    assert F(153,10)<gap<F(154,10)
    assert F(318,100)<extra<F(320,100)
    sensitivity=[]
    for k in range(5):
        more=(F(3,4)-(D+F(k,100))/3-moon)*1440
        sensitivity.append({"extra_leak_ke":k,"new_moon_delay_required_min":float(more)})
    rate=F(-6125355,10**6); accel=F(-363372,10**6)
    age=F("13.7385267857142857142857142857")
    def solar(a):
        return (F(1481)+rate*a+accel*a*(a-1)/2)/8400
    shifts={str(h):float((solar(age+F(h,24))-solar(age))*1440) for h in (-2,-1,1,2)}
    assert max(abs(v) for v in shifts.values())<0.17
    x=F("0.2763089285714285714")
    toy=(F(740-628)*x*x/(2*8400))*1440
    return {"check":"J116_FROZEN_THRESHOLD_BUDGET_PASS",
      "julian_candidate":"1287-04-14","historical_Goryeo":"1287-04-15 壬辰",
      "new_moon_fraction":float(moon),"proxy_leak_difference_days":float(D),
      "goryeo_threshold":float(g),"tang_threshold":float(t),
      "extra_new_moon_minutes":float(gap),"D_needed_days":float(dneed),
      "extra_leak_ke":float(extra),
      "joint_condition":"extra new-moon minutes + 4.8*extra leak ke >= 15.311102",
      "cases":sensitivity,"solar_time_shift_only_min":shifts,
      "toy_neighbor_rate_curvature_min_NOT_53_METHOD":float(toy),
      "complete_53_method":"NOT_IMPLEMENTED",
      "ancient_Dingqi_daily_leak":"NOT_IMPLEMENTED",
      "E3_facsimile":"NOT_VERIFIED","CI":"NOT_RUN"}
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
