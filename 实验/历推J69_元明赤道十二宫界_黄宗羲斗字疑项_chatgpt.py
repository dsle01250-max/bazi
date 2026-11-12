#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J69: Huang Zongxi Yuan and Xing Yunlu Ming equal-equator house arithmetic.
Historical print glyphs, lineage, and daily ephemeris use are NOT proven.
"""
from fractions import Fraction as Q
import json
def main():
    yuan=Q("365.2575")
    ming=Q("365.2578")
    center=Q("11.35")+Q(6)
    yu_start=center-yuan/24
    mi_start=center-ming/24
    assert yuan/12==Q("30.438125")
    assert yuan/24==Q("15.2190625")
    assert ming/12==Q("30.43815")
    assert ming/24==Q("15.219075")
    assert yu_start==Q("2.1309375")
    assert mi_start==Q("2.130925")
    assert yu_start-mi_start==Q("0.0000125")
    spring=Q("4.8831")-Q("3.1468")
    assert spring==Q("1.7363")
    winter=Q("3.9685")+Q("9.59")
    assert winter==Q("13.5585")
    assert Q("3.7685")+Q("9.59")==Q("13.3585")
    assert Q("2.7685")+Q("9.59")==Q("12.3585")
    assert Q(14)/2==7 # illustrative rate only, not a real lunar observation
    print(json.dumps({
      "evidence":"E1 rational arithmetic over E2 late digitized texts",
      "Yuan_old_circle":str(yuan),"Yuan_house":str(yuan/12),
      "Yuan_Zi_start_in_Nu":str(yu_start),
      "Ming_old_circle":str(ming),"Ming_house":str(ming/12),
      "Ming_Zi_start_in_Nu":str(mi_start),
      "Yuan_minus_Ming_Zi_boundary_old_degree":str(yu_start-mi_start),
      "Huang_spring_Kui_result":str(spring),
      "Huang_winter_uncertain_OCR_local_sum":str(winter),
      "Dou2_transcript":"2.7685","Dou3_other_transcript":"3.7685",
      "not_proven":[
        "The two works share words and algorithm; not independent Yuan authorship witnesses",
        "Huang 1923 original print folio not inspected, OCR may be wrong",
        "Huang 3.9685 local subtotal may not share a reference frame with 2.7685/3.7685 list",
        "Huang Lu-ming critique is not a claim about all older Na-yin or Bazi methods",
        "No 1370 Yuan woodblock folio read; no remote CI"]
    },ensure_ascii=False,indent=2))
if __name__=="__main__":main()
