#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J120 - Exact-rational reconstruction of the *rate skeleton* of 宣明历.
Uses transcribed Goryeosa 50 solar/shadow qi tables and Tangshu 30a
rate operator. No full ancient daily Dinglou, no 1287 historical result.
E1 rational identity; E2 textual transcription; E3 facsimile OPEN.
"""
from fractions import Fraction as Q
import json

T = Q(8400)
SECONDS = Q(300)
KE = Q(84)
DAY_KE = Q(100)

def qi_days(day, remainder, seconds=5):
    """Parse '十五〈二千四百三十五五〉' as 15+2435/8400+5/(300*8400).
    This manuscript parse remains E2 conditional until old edition collation.
    """
    return Q(day) + (Q(remainder) + Q(seconds)/SECONDS)/T

QI = {
    "spring_equinox": qi_days(15, 2435),
    "qingming": qi_days(15, 3635),
    "grain_rain": qi_days(15, 4835),
    "beginning_summer": qi_days(15, 5835)
}
SOLAR_NUM = (Q(204), Q(198), Q(180), Q(150))
SHADOW_NUM = (Q(665), Q(585), Q(485), Q(365))

def quadratic_piece(duration, next_duration, drop, next_drop, *, solar=False):
    """Normalized rate-stage model before ancient integer floor/round.
    q-rate midpoint delta/q; c=q*(r-r_next)/(q+q_next).
    Integral of linear daily rate: v(t)=(r+c)t-c*t*t/q.
    NOTE: This is an algebraic *candidate* for 以日差累加減,
    not a proven ancient rounding and time-boundary implementation.
    """
    r = drop/duration
    rn = next_drop/next_duration
    c = duration*(r-rn)/(duration+next_duration)
    def integrated(t):
        return (r+c)*t-c*t*t/duration
    assert integrated(Q(0)) == 0
    assert integrated(duration) == drop
    assert r+c > 0 and r-c > 0
    out = {
        "duration_days": float(duration),
        "mean_rate_unit_per_day": float(r),
        "first_rate_unit_per_day": float(r+c),
        "last_rate_unit_per_day": float(r-c),
        "integrated_midpoint": float(integrated(duration/2)),
        "linear_midpoint": float(drop/2),
        "integrated_endpoint": float(integrated(duration)),
        "_f": integrated,
        "_first": r+c,
        "_last": r-c
    }
    if solar:
        out["halfway_time_shift_if_100x_先后数_minutes"] = float(
            (drop/2-integrated(duration/2))*Q(100,8400)*Q(1440))
    return out

def run():
    solar, shadow = {}, {}
    names = list(QI)
    for i in (0,1):
        q0,q1=QI[names[i]],QI[names[i+1]]
        s0=SOLAR_NUM[i]-SOLAR_NUM[i+1]
        s1=SOLAR_NUM[i+1]-SOLAR_NUM[i+2]
        h0=SHADOW_NUM[i]-SHADOW_NUM[i+1]
        h1=SHADOW_NUM[i+1]-SHADOW_NUM[i+2]
        assert s0 in (6,18) and s1 in (18,30)
        assert h0 in (80,100) and h1 in (100,120)
        solar[names[i]] = quadratic_piece(q0,q1,s0,s1,solar=True)
        shadow[names[i]] = quadratic_piece(q0,q1,h0,h1)
        assert SOLAR_NUM[i]-solar[names[i]]["_f"](q0)==SOLAR_NUM[i+1]
        assert SHADOW_NUM[i]-shadow[names[i]]["_f"](q0)==SHADOW_NUM[i+1]
    # The 16% literal coefficient gap vanishes if two registers use
    # different native unit systems (conditional historical hypothesis).
    ratio=Q(21,25)
    assert ratio == KE/DAY_KE
    assert T == KE*DAY_KE
    x100 = Q(100)
    x84 = x100*KE/DAY_KE
    literal_tang = x100*Q(5,24)
    literal_goryeo = x84*Q(5,24)
    normalized_goryeo = literal_goryeo*(DAY_KE/KE)
    assert literal_goryeo/literal_tang==Q(21,25)
    assert normalized_goryeo==literal_tang
    assert solar["spring_equinox"]["_last"] != solar["qingming"]["_first"]
    # Do not impose invented exact C1-continuity across adjacent qi.
    continuity_residual=solar["qingming"]["_first"]-solar["spring_equinox"]["_last"]
    for rows in (solar,shadow):
        for v in rows.values():
            for k in list(v):
                if k.startswith("_"): del v[k]
    return {
        "check":"J120_QI_RATE_SKELETON_AND_UNIT_HYPOTHESIS_PASS",
        "qi_source":"Goryeosa 50 日躔術, E2, 秒母300 interpretation pending E3",
        "qi_lengths_days":{k:float(v) for k,v in QI.items()},
        "solar_node_numbers":[int(x) for x in SOLAR_NUM],
        "shadow_node_numbers":[int(x) for x in SHADOW_NUM],
        "solar_segments":solar, "shadow_segments":shadow,
        "solar_rate_join_residual_units_per_day":float(continuity_residual),
        "ratio_21_25_equals_84_100":True,
        "literal_coefficient_tang":float(Q(5,24)),
        "literal_coefficient_goryeo":float(ratio*Q(5,24)),
        "conditional_common_unit_outputs_equal":normalized_goryeo==literal_tang,
        "historical_actual_register_units":"NOT_VERIFIED",
        "ancient_integer_rounding":"NOT_IMPLEMENTED",
        "ancient_full_daily_Dinglou":"NOT_IMPLEMENTED",
        "historical_1287_month_day":"OPEN",
        "E3_facsimile":"NOT_VERIFIED",
        "remote_CI":"NOT_RUN"
    }

if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
