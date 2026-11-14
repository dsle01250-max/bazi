#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J133 independent threshold and lunation-size regression, primary printed
inputs from Takesako 2016 paper Tables 7,8,9 and Ogawa 1942 p.94.
All day fractions are historical/reconstructed PUBLISHED values; no claim
to recompute underlying ancient solar or lunar dynamical equations here.
No modifying the frozen J126/J127 or the J129 twenty-month sample.
"""
from fractions import Fraction as F
import json

# Keys and values: {year, Japanese lunar month, Xuanming small fraction numerator,
# reconstructed Futian small fraction numerator, raw Xuanming/Futian month index}.
# Xuanming denominators 8400 and advancing limit 6300;
# Futian denominators 10000 and hypothetical limit 7500.
D={
  "1039_6":(1039,6,6213,8698,56),
  "1039_10":(1039,10,6143,7771,54),
  "1050_11":(1050,11,5089,7063,20),
  "1093_4":(1093,4,6162,8726,43),
  "1093_9":(1093,9,6224,8404,11),
}
DAY_INDEX_1093={
 "xuan":{3:14,4:43,5:13,8:42,9:11,10:41},
 "futian":{3:14,4:44,5:13,8:42,9:12,10:41},
}
def run():
    table=[]
    for key,(year,month,x,f,base) in D.items():
        x_margin=(F(x,8400)-F(3,4))*1440
        f_margin=(F(f,10000)-F(3,4))*1440
        x_progress=x>=6300
        f_progress=f>=7500
        if year==1050:
            assert not x_progress and not f_progress
        else:
            assert not x_progress and f_progress
        table.append({
           "case":key,"xuanming_small_reconstructed":x,
           "xuanming_denominator":8400,"futian_small_reconstructed":f,
           "futian_denominator":10000,
           "xuanming_minutes_above_18h":float(x_margin),
           "futian_minutes_above_18h":float(f_margin),
           "xuanming_normal_advance":x_progress,
           "futian_normal_advance":f_progress,
           "normal_index_xuanming":(base+int(x_progress))%60,
           "normal_index_futian":(base+int(f_progress))%60,
        })
    sizes={}
    for algo,indices in DAY_INDEX_1093.items():
        lengths={}
        for m in (3,4,8,9):
            n=(indices[m+1]-indices[m])%60
            assert n in (29,30)
            lengths[str(m)]=n
        sizes[algo]=lengths
    assert sizes["xuan"]=={"3":29,"4":30,"8":29,"9":30}
    assert sizes["futian"]=={"3":30,"4":29,"8":30,"9":29}
    assert sum(row["normal_index_xuanming"]!=row["normal_index_futian"] for row in table)==4
    return {
        "J133":"FROZEN_PRINTED_INPUT_THRESHOLD_AND_1093_MONTHSIZE_RECHECK",
        "classification":"E1 arithmetic on E2 scholarly reconstructed inputs; NOT original ancient E3 computation",
        "cases":table,
        "1093_month_lengths_days":sizes,
        "1050_11_calendar_outcome":"both algorithms same regular month start; institutional 朔旦冬至 adjustment separate",
        "1039_astromoon":"春記 moon sightings are diary quotations not independent quantified new-moon solution",
        "1094_nomenclature":"Yale Zhongyouji catalog uses retro 嘉保元寛治八年 for Jan-Mar before Dec renaming",
        "weekday_vs_ephemeris":"七曜暦 denotes Sun Moon and five-planet positions (Kanda 1941), NOT necessarily weekday index",
        "original_Japanese_manuscripts":"NOT_READ",
        "underlying_solar_lunar_algorithms":"NOT_REEXECUTED",
        "remote_CI":"NOT_RUN"
    }
if __name__=="__main__":
    print(json.dumps(run(),ensure_ascii=False,indent=2))
