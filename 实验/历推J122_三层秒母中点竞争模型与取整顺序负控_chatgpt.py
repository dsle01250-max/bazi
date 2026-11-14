#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J122: countermodels for Xuānming solar '百乘' vs Goryeo '日分'.
E1 exact Fraction arithmetic only. Separates qi/shuo seconds=8,
solar seconds=300, lunar seconds=100; their registers are NOT interchangeable.
Curves are J120 conditional rate skeleton, NOT restored ancient daily operation.
"""
from fractions import Fraction as F
import json

T=F(8400)
SECONDS_BY_MODULE={"qi_shuo":8,"solar":300,"lunar_partial":100}
SOLAR_DIVISOR=T*SECONDS_BY_MODULE["solar"]
assert SOLAR_DIVISOR==2520000
q=[F(15)+(F(k)+F(5,300))/T for k in (2435,3635,4835)]
nodes=[F(204),F(198),F(180),F(150)]

def quant(x,g,method):
    z=x/g
    if method=="floor":
        n=z.numerator//z.denominator
    elif method=="nearest_half_up":
        n=(2*z.numerator+z.denominator)//(2*z.denominator)
    else:
        raise ValueError(method)
    return n*g

def piece(i):
    duration, following=q[i:i+2]
    s=nodes[i]-nodes[i+1]
    following_s=nodes[i+1]-nodes[i+2]
    r=s/duration
    next_r=following_s/following
    c=duration*(r-next_r)/(duration+following)
    h=-2*c/duration
    models={}
    for label,multiplier in (("base_100",F(1)),("counter_84",F(84,100))):
        step=h*multiplier
        initial=r-step*duration/2
        curve=lambda t:initial*t+step*t*t/2
        assert curve(0)==0 and curve(duration)==s
        models[label]={"step":float(step),
                       "midpoint":float(curve(duration/2)),
                       "endpoint":float(curve(duration))}
    N=int(duration)
    alpha=duration-N
    base=r+c
    exact_daily=[base+h*(F(i)+F(1,2)) for i in range(N)]
    tail=alpha*(base+h*(N+alpha/2))
    assert sum(exact_daily,F(0))+tail==s
    rounding={}
    for grid in (F(1,84),F(1,8400),F(1,2520000)):
        entries={}
        for method in ("floor","nearest_half_up"):
            per_day=sum((quant(x,grid,method) for x in exact_daily),F(0))+tail
            init=quant(exact_daily[0],grid,method)
            step=quant(h,grid,method)
            recurred=sum((init+step*i for i in range(N)),F(0))+tail
            entries[method]={
                "round_daily_error":float(per_day-s),
                "round_first_and_step_error":float(recurred-s),
                "ordering_difference":float(recurred-per_day)
            }
        rounding[str(grid)]=entries
    return {"days":float(duration),"source_interval_total":int(s),
            "models":models,
            "midpoint_alternative_minus_base":models["counter_84"]["midpoint"]-models["base_100"]["midpoint"],
            "candidate_rate_error_if_scaled_into_solar_fentong_minutes":
                float((s/2-F(str(models["base_100"]["midpoint"])))*100*1440/SOLAR_DIVISOR),
            "rounding_alternatives":rounding}

def run():
    scales={}
    for secondary in (1,8,100,300):
        minutes=F(204)*100*1440/(T*secondary)
        scales[str(secondary)]={"minutes":float(minutes),
                                "days":float(minutes/1440)}
    assert scales["1"]["minutes"]>3400
    assert 11<scales["300"]["minutes"]<12
    results={"spring_equinox":piece(0),"qingming":piece(1)}
    assert abs(results["spring_equinox"]["models"]["base_100"]["midpoint"]-1.5277057100)<1e-8
    assert abs(results["spring_equinox"]["models"]["counter_84"]["midpoint"]-1.7632727964)<1e-8
    assert abs(results["qingming"]["models"]["counter_84"]["midpoint"]-7.7745631344)<1e-8
    assert abs(results["spring_equinox"]["rounding_alternatives"]["1/84"]["floor"]["ordering_difference"]+F(9,28))<1e-10
    return {"check":"J122_MULTIPLE_SECOND_DENOMINATORS_AND_ENDPOINT_NON_IDENTIFIABILITY_PASS",
            "transcription":"Goryeosa 50 and Xin Tangshu 30a E2, no source facsimile",
            "seconds_by_module":SECONDS_BY_MODULE,
            "spring_source_xianhou":204,
            "conditional_correction_scales":scales,
            "solar_divisor":int(SOLAR_DIVISOR),
            "segments":results,
            "interpretation":"E1 countermodels only; no historical day-fen register or 1287 month date computed",
            "historical_daily_rate":"NOT_RESTORED",
            "historical_1287_march":"OPEN",
            "independent_E3_holdout":"NOT_TESTED",
            "remote_CI":"NOT_RUN"}
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
