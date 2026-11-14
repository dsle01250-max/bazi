#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J131: Pure integer discriminants for hypothetical 27/28 DAILY host cycles.
The 987 manuscript has NOT been transcribed to establish a daily ordinal
host advance. Do NOT use this to claim 27 stars actually form a daily cycle.
Source for provenance: https://emuseum.nich.go.jp/iiifapi/100162068/manifest.json
"""
from math import lcm
import json
DATA={
"weekday_and_27":((7,27),189),
"weekday_and_28":((7,28),28),
"sexagenary_and_27":((60,27),540),
"sexagenary_and_28":((60,28),420),
"weekday_sexagenary_27":((7,60,27),3780),
"weekday_sexagenary_28":((7,60,28),420)}
def run():
    observed={}
    for key,(periods,expected) in DATA.items():
        observed[key]=lcm(*periods)
        assert observed[key]==expected
    assert all((i%27)==(i%28) for i in range(27))
    assert (27%27,27%28)==(0,27)
    assert (28%27,28%28)==(1,0)
    return {"check":"J131_CONDITIONAL_27_28_HOST_MATH_PASS",
      "cycles":observed,"first_differing_day_1based":28,
      "day28_aligned_phase_27_vs_28":[0,27],
      "historical_daily_27_advance":"NOT_PROVEN",
      "987_original_inscription":"NOT_READ",
      "NAOJ_20_direct":"NOT_DONE","remote_CI":"NOT_RUN"}
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
