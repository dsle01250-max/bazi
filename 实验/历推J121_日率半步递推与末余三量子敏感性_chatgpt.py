#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J121: exact-rational daily midpoint recurrence / fractional qi tail.
Input transcriptions from Goryeosa 50 and Tangshu 30a; original integer
日分／百, truncation/rounding, and civil date boundary NOT reconstructed.
Only the abstract J120 candidate rate function is being discretized.
"""
from fractions import Fraction as F
import json
T=F(8400)
QI=[F(15)+(F(k)+F(5,300))/T for k in (2435,3635,4835,5835)]
TABLES={
    "solar_xianhou":tuple(map(F,(204,198,180,150))),
    "qushen":tuple(map(F,(665,585,485,365))),
}
GRIDS=[F(1,84),F(1,8400),F(1,8400*300)]

def quantize_positive(x, grid, mode):
    z=x/grid
    if mode=="truncate":
        n=int(z)  # positive numbers, toward 0
    elif mode=="nearest_half_up":
        n=(2*z.numerator+z.denominator)//(2*z.denominator)
    else:
        raise ValueError(mode)
    return n*grid

def segment(q, q_next, s, next_s):
    """Integral A(t)=(r+c)t-c*t²/q; exact midpoint R_i on each unit day."""
    r=s/q
    r_next=next_s/q_next
    c=q*(r-r_next)/(q+q_next)
    h=-2*c/q
    base=r+c
    A=lambda t: base*t-c*t*t/q
    N=int(q)
    alpha=q-N
    R=lambda i:base+h*(F(i)+F(1,2))
    full=sum((R(i) for i in range(N)),F(0))
    last=alpha*(base+h*(N+alpha/2))
    assert full==A(N)
    assert full+last==A(q)==s
    start_sum=sum((base+h*i for i in range(N)),F(0))
    end_sum=sum((base+h*(i+1) for i in range(N)),F(0))
    assert start_sum-full==-N*h/2
    assert end_sum-full==N*h/2
    assert full-s==-last
    grid_cases={}
    for unit in GRIDS:
        cases={}
        for mode in ("truncate","nearest_half_up"):
            result=sum((quantize_positive(R(i),unit,mode) for i in range(N)),F(0))
            err=result+last-s
            assert abs(err)<=N*unit
            cases[mode]=float(err)
        grid_cases[str(unit)]=cases
    return {
      "duration_days":float(q),
      "integer_day_intervals_from_qi_instant":N,
      "remaining_fractional_day":float(alpha),
      "first_full_day_midpoint_rate":float(R(0)),
      "daily_step":float(h),
      "sum_integer_days":float(full),
      "last_partial_day_contribution":float(last),
      "sum_with_partial_day":float(full+last),
      "no_half_day_error_in_integer_summation":float(start_sum-full),
      "no_partial_day_error":float(full-s),
      "midpoint_vs_constant_half_qi":float(A(q/2)-s/2),
      "hypothetical_quantized_daily_rate_error":grid_cases
    }

def run():
    sectors={}
    for key,vals in TABLES.items():
        sectors[key]={}
        for i,name in ((0,"spring_equinox"),(1,"qingming")):
            s=vals[i]-vals[i+1]
            s_next=vals[i+1]-vals[i+2]
            v=segment(QI[i],QI[i+1],s,s_next)
            assert abs(v["sum_with_partial_day"]-float(s))<1e-12
            assert v["no_half_day_error_in_integer_summation"]<0
            assert v["no_partial_day_error"]<0
            sectors[key][name]=v
    assert sectors["solar_xianhou"]["spring_equinox"]["sum_with_partial_day"]==6.
    assert sectors["solar_xianhou"]["qingming"]["sum_with_partial_day"]==18.
    assert sectors["qushen"]["spring_equinox"]["sum_with_partial_day"]==80.
    assert sectors["qushen"]["qingming"]["sum_with_partial_day"]==100.
    return {
      "check":"J121_EXACT_MIDPOINT_DAILY_RECURRENCE_AND_TAIL_PASS",
      "evidence":"E1 exact rational conditional J120 model; E2 source formulas",
      "qi_source_seconds_parse":"15+(remainder+5/300)/8400, E3 unverified",
      "units":"source-table differential units; not minutes/ke",
      "sectors":sectors,
      "full_ancient_integer_day_fen":"NOT_IMPLEMENTED",
      "civil_midnight_alignment":"NOT_IMPLEMENTED",
      "daily_leak_and_1287_month_day":"NOT_IMPLEMENTED",
      "remote_CI":"NOT_RUN",
      "E3_facsimile":"NOT_VERIFIED"
    }
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
