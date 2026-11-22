#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P218 reproducible conditional arithmetic from Xing Yunlu book 43/65 E2 text."""
from decimal import Decimal, getcontext
import json
getcontext().prec=50
BRANCH="子丑寅卯辰巳午未申酉戌亥"
def main():
    boundary=Decimal("10.0599")
    midnight=Decimal("9.41244979")
    speed=Decimal("1.006979")
    observed_in_book=Decimal("64.2962")
    calculated=(boundary-midnight)/speed*Decimal(100)
    residual=abs(calculated-observed_in_book)
    assert Decimal("64.2962") < calculated < Decimal("64.2964")
    assert residual<Decimal("0.0001")
    def asc_proxy(general,hour):
        return (3+general-hour)%12
    assert BRANCH[asc_proxy(5,6)]=="寅"
    assert BRANCH[asc_proxy(4,6)]=="丑"
    assert sum(asc_proxy(g,h)!=asc_proxy((g-1)%12,h) for g in range(12) for h in range(12))==144
    out={"test":"PASS_E1_INTERNAL_ONLY",
        "calculated_ingress_ke":str(calculated),
        "text_recorded_ingress_ke":str(observed_in_book),
        "residual_ke":str(residual),
        "equal_time_seconds_per_ke":864,
        "residual_equivalent_seconds":str(residual*Decimal(864)),
        "cases":[{"general":"巳","time":"午","eastern_palace":"寅","house_ruler":"木星"},
                 {"general":"辰","time":"午","eastern_palace":"丑","house_ruler":"土星"}],
        "144_general_hour_comparisons":"PASS",
        "historical_role_marked_author_example":True,
        "independent_real_ancient_births":0,
        "real_historical_natal_charts_verified":0,
        "independent_rival_calendar_verified":False,
        "original_text_ink_double_read":False,
        "remote_ci":"NOT_RUN"}
    print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
