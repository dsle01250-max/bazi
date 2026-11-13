#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J83 self-contained P.4071 chronological arithmetic, not planetary ephemeris.
Source E2: Isahaya-Lin 2017 P.4071 930 Julian birth 甲? NO: 庚寅年丙戌月己巳日申时.
Historical month/year and 房宿 are transcribed scholar's assertions, not newly observed glyphs.
2025 Ge Yejing Mars/Jupiter/Venus year-shift cases are researcher's proposed
reconstructions. S5553 original formula E3 unextracted. Python stdlib only.
"""
from math import lcm
import json

STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"

def jdn_julian(year,month,day):
    a=(14-month)//12
    y=year+4800-a
    m=month+12*a-3
    return day+(153*m+2)//5+365*y+y//4-32083

def jdn_gregorian(year,month,day):
    a=(14-month)//12
    y=year+4800-a
    m=month+12*a-3
    return day+(153*m+2)//5+365*y+y//4-y//100+y//400-32045

def ganzhi(index):
    return STEMS[index%10]+BRANCHES[index%12]

def audit():
    # Historical/source datum: J74 prior independent anchor; J83 independent Julian JDN.
    jiuzhi=jdn_julian(657,3,20)
    futian=jdn_julian(660,2,18)
    implicit_870=jdn_julian(870,4,28)
    birth=jdn_julian(930,10,3)
    inscription_candidate=jdn_julian(975,1,25)
    assert jiuzhi==1961106 and futian==1962171
    assert implicit_870==2038943 and birth==2061016
    assert inscription_candidate==2077201
    assert jdn_gregorian(930,10,8)==birth
    assert jdn_gregorian(930,10,3)!=birth
    assert ganzhi(55)=="己未" and ganzhi((55+99910)%60)=="己巳"
    assert (birth-jiuzhi)==99910
    assert (birth-jiuzhi)%60==10
    assert (birth-jiuzhi)%7==6
    # JDN mod7 convention: zero Monday, six Sunday.
    assert jiuzhi%7==0 and birth%7==6
    assert birth-futian==98845
    assert birth-implicit_870==22073
    assert inscription_candidate-birth==16185
    assert (inscription_candidate-birth)-15873==312
    assert lcm(60,28)==420
    proposed=[
      {"planet":"Mars","recorded_year":969,"corrected_year":970},
      {"planet":"Jupiter","recorded_year":979,"corrected_year":980},
      {"planet":"Venus","recorded_year":982,"corrected_year":983},
      {"planet":"Mars","recorded_year":984,"corrected_year":985},
      {"planet":"Mars","recorded_year":987,"corrected_year":988}
    ]
    assert all(x["corrected_year"]-x["recorded_year"]==1 for x in proposed)
    assert [x["recorded_year"]-930+1 for x in proposed]==[40,50,53,55,58]
    return {
      "status":"PASS: local Julian JDN, sexagenary, weekday and epoch separation",
      "JDNs":{"657_03_20_julian_jiuzhi":jiuzhi,
              "660_02_18_julian_futian":futian,
              "870_04_28_julian_only_implicit_arithmetic_epoch":implicit_870,
              "930_10_03_julian_birth":birth,
              "975_01_25_julian_inscription_date_as_candidate":inscription_candidate},
      "930_birth_equivalent_proleptic_gregorian":"930-10-08",
      "930_birth_day_ganzhi":"己巳",
      "930_birth_weekday":"Sunday",
      "from_657_days":birth-jiuzhi,
      "from_657_mod60":(birth-jiuzhi)%60,
      "from_657_mod7":(birth-jiuzhi)%7,
      "from_660_days":birth-futian,
      "manuscript_reported_jiri":22073,
      "manuscript_reported_other_count":15873,
      "22073_implicit_julian_start":"870-04-28 (arithmetic only)",
      "975_candidate_minus_930_birth_days":inscription_candidate-birth,
      "actual_offset_to_manuscript_15873":312,
      "lcm60_28_only_continuous_count":420,
      "2025_paper_proposed_plus_one_year_cases":proposed,
      "S5553_IIIF_manifest":"https://data.idp.bl.uk/iiif/3/manifest/F2F591253299423FBC52611D5C8CE676",
      "S5553_original_palace_formula":"UNREAD",
      "P2482v_original_palace_formula":"UNREAD",
      "ancient_P4071_manuscript_glyphs_autopsied":False,
      "independent_real_ascendant_computation":"PENDING",
      "independent_planetary_ephemeris_check":"PENDING",
      "historical_870_epoch_confirmation":"NOT_PROVEN",
      "E4_historical_direct_transmission":"NOT_PROVEN",
      "E5_global_single_ancestor":"NOT_PROVEN"
    }

if __name__=="__main__":
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
