#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P220 unit and label/epoch negative control from Yano 1997 Table 5.
No original manuscript glyph test and no independently computed AD1245/1247 ephemeris.
"""
from math import sqrt
import json
INNER={"Saturn":180,"Jupiter":150,"Mars":269,"Sun":355,"Venus":315,"Mercury":340,"Moon":151,"Rahu":105,"Ketu":285}
REF_1245={"Saturn":182+48/60,"Jupiter":154+45/60,"Mars":270+3/60,
          "Sun":359+11/60,"Venus":313+10/60,"Mercury":339+19/60,
          "Moon":150+25/60,"Rahu":323,"Ketu":143}
SEVEN=("Saturn","Jupiter","Mars","Sun","Venus","Mercury","Moon")
def signed_circular(a,b):return ((a-b+180)%360)-180
def run():
    assert 360/15==24 and 360/30==12
    assert 30/15==2
    residual={k:signed_circular(INNER[k],REF_1245[k]) for k in SEVEN}
    rms=sqrt(sum(v*v for v in residual.values())/len(residual))
    raw={k:signed_circular(INNER[k],REF_1245[k]) for k in ("Rahu","Ketu")}
    swapped={"Rahu_minus_desc":signed_circular(INNER["Rahu"],REF_1245["Ketu"]),
             "Ketu_minus_asc":signed_circular(INNER["Ketu"],REF_1245["Rahu"])}
    period=18.61
    rate=360/period
    asc1247=(REF_1245["Rahu"]-2*rate)%360
    desc1247=(REF_1245["Ketu"]-2*rate)%360
    gap={"Ketu_minus_predicted_asc_1247":signed_circular(INNER["Ketu"],asc1247),
         "Rahu_minus_predicted_desc_1247":signed_circular(INNER["Rahu"],desc1247)}
    assert raw=={"Rahu":142,"Ketu":142}
    assert swapped=={"Rahu_minus_desc":-38,"Ketu_minus_asc":-38}
    assert all(abs(x)<1 for x in gap.values())
    assert abs(rms-2.7561245)<0.0001
    rawsec=54*392
    assert rawsec==21168
    assert (rawsec//3600,(rawsec%3600)//60,rawsec%60)==(5,52,48)
    assert 6*3600+9*60+18-rawsec==990
    return {"status":"PASS_E1_CONDITIONAL","time_units_15deg_vs_30deg":"24 hours vs 12 double hours",
      "seven_planet_residuals_deg":residual,"seven_planet_rms_deg":rms,
      "nodal_raw_residual_deg":raw,"nodal_label_swapped_residual_deg":swapped,
      "mean_nodal_period_years":period,"nodal_motion_degrees_per_year":rate,
      "hypothetical_1247_ascending_deg":asc1247,
      "hypothetical_1247_descending_deg":desc1247,
      "1247_swapped_candidate_residuals_deg":gap,
      "editorial_precession_arithmetic_54arcsec_392yr":"5deg52min48sec",
      "editorial_machine_text_discordance_arcsec":990,
      "independent_real_historic_ephemeris":"NOT_RUN",
      "original_book_double_read":"NOT_DONE",
      "historical_natal_E3_E4":"NOT_PROVED"}
if __name__=="__main__":print(json.dumps(run(),ensure_ascii=False,indent=2))
