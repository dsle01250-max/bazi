#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J135 historical date-mask for the SEALED J134 1497 lunar ephemeris.
First lunar month was small (29 days), so the sealed row 'month 1 day 30'
is not a real civil date. No deletion or adjustment of the sealed rows.
This is an audit, NOT a comparison to newly acquired manuscript values.
Sources: Takesako 2020 printed p3, University of Tokyo 2015 index p5,
Japan month-length chart and Julian starts 1497 Feb3/Mar4.
"""
from pathlib import Path
import importlib.util
from fractions import Fraction as F
import json

SEALED="历推J134_预注册1497正月16至30午夜黄经预测_J135不得调参_chatgpt.py"
def jdn(y,m,d):
    a=(14-m)//12
    Y=y+4800-a
    M=m+12*a-3
    return d+(153*M+2)//5+365*Y+Y//4-32083
def run():
    p=Path(__file__).resolve().parent/SEALED
    if not p.exists():
        raise FileNotFoundError("J134 seal is mandatory; refuse to reconstruct it")
    sp=importlib.util.spec_from_file_location("sealed_j134_j135",p)
    mod=importlib.util.module_from_spec(sp)
    sp.loader.exec_module(mod)
    frozen=mod.run()
    assert mod.CHINESE_CIRCLE==F("365.25")
    assert mod.MEAN_DAILY==F("13.37")
    assert mod.EACH_DAY_LIMIT==9
    assert mod.INITIAL_A==F("345.5629") and mod.INITIAL_E==59
    before=jdn(1497,2,3)
    after=jdn(1497,3,4)
    assert after-before==29
    rows=frozen["data"]
    assert [x["lunar_day"] for x in rows]==list(range(16,31))
    assert len(rows)==15
    sentinels={16:"156.524329",23:"255.604329",
               29:"341.224329",30:"354.684329"}
    for day,expected in sentinels.items():
        assert rows[day-16]["rounded_6dp_str"]==expected
    records=[]
    for item in rows:
        day=item["lunar_day"]
        records.append({
            "sealed_continuous_day_index":day,
            "civil_lunar_month":1 if day<=29 else 2,
            "civil_day_in_month":day if day<=29 else day-29,
            "valid_for_1497_first_month_test":day<=29,
            "sealed_position_chinese_degrees":item["rounded_6dp_str"],
            "manuscript_position":None,"residual":None,
            "J134_seal_modified":False
        })
    assert sum(x["valid_for_1497_first_month_test"] for x in records)==14
    assert records[-1]["civil_lunar_month"]==2
    assert records[-1]["civil_day_in_month"]==1
    gan="甲乙丙丁戊己庚辛壬癸"
    zhi="子丑寅卯辰巳午未申酉戌亥"
    ganzhi=lambda n:gan[(40+n-1)%10]+zhi[(40+n-1)%12]
    assert [ganzhi(d) for d in (1,16,29,30)]==[
      "甲辰","己未","壬申","癸酉"]
    return {
      "study":"J135_1497_lunar_month_eligibility_audit",
      "sealed_J134_commit":"85da0f565c31977fe1e00daa00b27b3b34c74236",
      "first_month_julian_start":"1497-02-03",
      "next_month_julian_start":"1497-03-04",
      "historical_month_length":29,
      "sealed_rows":15,"valid_first_month_rows":14,
      "cross_month_rows":1,"cross_month_is_day_30":True,
      "original_day16_to29_ink_obtained":False,
      "new_residuals_computed":False,
      "digital_manuscript_catalog":"University of Tokyo 104-111; Web release 2022",
      "remote_CI":"NOT_RUN","rows":records
    }
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
