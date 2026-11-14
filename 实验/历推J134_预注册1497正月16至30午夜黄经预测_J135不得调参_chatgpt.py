#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J134 SEALED J135 HOLDOUT: 1497 lunar month 1 days 16 to 30.
Predictions fixed BEFORE obtaining any day16-30 manuscript position.
No parameter fitting, no cherry-picked days, no comparison to held-out data.
Use the same MIDNIGHT positions as the first 15 days. The manuscript
additionally offers dusk/AM6 positions (depending on half-month); DO NOT mix.
Input parameters inherited unchanged from J134 (source Takesako 2020).
These values are conditional predictions in CHINESE DEGREES (365.25 circle),
NOT verified original historic moon positions and NOT modern JPL ephemeris.
"""
from fractions import Fraction as F
import json

CHINESE_CIRCLE=F("365.25")
INITIAL_LUNAR_DAY=2
INITIAL_A=F("345.5629")
MEAN_DAILY=F("13.37")
INITIAL_E=59
EACH_DAY_LIMIT=9
CORRECTION_DENOMINATOR=700
LIMIT_CYCLE=248

# Six-decimal rounded frozen predictions, not measurements.
EXPECTED_CHINESE_DEG={
 16:"156.524329",17:"169.984329",18:"183.675757",
 19:"197.598614",20:"211.752900",21:"226.138614",
 22:"240.755757",23:"255.604329",24:"270.452900",
 25:"285.070043",26:"299.455757",27:"313.610043",
 28:"327.532900",29:"341.224329",30:"354.684329",
}
def D(e):
    t=e%LIMIT_CYCLE
    if t<=62: return F(t*(124-t),CORRECTION_DENOMINATOR)
    if t<=124: return F((124-t)*t,CORRECTION_DENOMINATOR)
    if t<=186:
        m=t-124
        return -F(m*(124-m),CORRECTION_DENOMINATOR)
    m=248-t
    return -F(m*(124-m),CORRECTION_DENOMINATOR)
def run():
    data=[]
    for day in range(16,31):
        E=INITIAL_E+EACH_DAY_LIMIT*(day-INITIAL_LUNAR_DAY)
        predicted=(INITIAL_A+MEAN_DAILY*(day-INITIAL_LUNAR_DAY)+D(E)-D(INITIAL_E))%CHINESE_CIRCLE
        # expected values are rounded 6 decimal places, check only rounding
        assert abs(predicted-F(EXPECTED_CHINESE_DEG[day]))<F(1,2000000),(day,predicted)
        if E%248 <=62:quadrant="疾初"
        elif E%248<=124:quadrant="疾末"
        elif E%248<=186:quadrant="遅初"
        else:quadrant="遅末"
        data.append({"lunar_day":day,"limits_total_inferred":E,
                     "quadrant":quadrant,
                     "D_chinese_deg":float(D(E)),
                     "predicted_midnight_position_chinese_deg":float(predicted),
                     "rounded_6dp_str":EXPECTED_CHINESE_DEG[day]})
    assert [r["lunar_day"] for r in data]==list(range(16,31))
    assert data[0]["limits_total_inferred"]==185
    assert data[7]["limits_total_inferred"]==248
    assert data[-1]["limits_total_inferred"]==311
    assert data[7]["predicted_midnight_position_chinese_deg"]>255
    return {"study":"J134_precommitted_J135_holdout_full_lunar_month_second_half",
            "anchor_day":2,"mean_daily_motion_chinese_deg":13.37,
            "chinese_circle":365.25,"quadratic_D":"four-quadrant +/-m*(124-m)/700",
            "e_day1":50,"limits_per_day":9,
            "provenance":"E1 extrapolation from J134 reconstructed E2 source parameters",
            "original_1497_days16_30_read":"NO",
            "do_not_compare_against_AM6_dusk_col":"MIDNIGHT ONLY",
            "parameter_adjustment_after_holdout":"FORBIDDEN",
            "future_check":"read every 1497 lunar days16-30 midnight mansion and sexagesimal-centesimal degree and compute A with existing mansion-base table; report failures",
            "data":data,"remote_CI":"NOT_RUN"}
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
