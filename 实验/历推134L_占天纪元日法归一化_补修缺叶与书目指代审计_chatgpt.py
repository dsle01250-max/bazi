#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推134L：书目、原历、清代补修三种证据类型分账；Fraction复算两历周期。
重要：清李锐补修只含部分气朔/发敛，不能当1103《占天历》月纬算法。
《直斋》“此二历”按原始条目更可能指崇天、纪元，但有指代歧义。
"""
from dataclasses import dataclass
from fractions import Fraction as F
from typing import Optional

@dataclass(frozen=True)
class Witness:
    label: str
    document_type: str
    day_law: int
    sexagenary_epoch_years: Optional[int]
    solstice_year: Optional[int]
    mean_lunation: Optional[int]
    lunar_latitude_formula: Optional[str]
    sections_with_full_operations: tuple
    sections_without_full_operations: tuple

YUAN_ZHANTIAN = Witness(
    "元史卷53占天历概表","parameter_table",28080,25501937,None,None,None,(),())
LI_ZHANTIAN = Witness(
    "李锐补修宋占天术","Qing_reconstruction",28080,25501759,10256040,829219,None,
    ("步气朔","步发敛"),("步日躔","步月离","步晷漏","步交会","步五星"))
JY = Witness(
    "宋史卷79-80纪元历","history_full_algorithms",7290,28613466,2662626,215278,
    "two_stage_1_over_500_then_1_over_1375",
    ("步气朔","步交会_求月去黄道度"),())
FY = Witness(
    "李锐补修宋奉元术","Qing_reconstruction",23700,None,8656273,699875,None,
    ("步气朔","步发敛"),("步月离","步交会","步五星"))
YUAN_JY_EPOCH=28613467 # 历年“算内/算外”尚须校，不可直接与宋史的一分之差混作相位误差

assert YUAN_ZHANTIAN.day_law == LI_ZHANTIAN.day_law == 28080
assert YUAN_ZHANTIAN.sexagenary_epoch_years-LI_ZHANTIAN.sexagenary_epoch_years==178
assert YUAN_JY_EPOCH-JY.sexagenary_epoch_years==1
assert JY.day_law==7290 and FY.day_law==23700
assert LI_ZHANTIAN.lunar_latitude_formula is None
assert FY.lunar_latitude_formula is None
assert "步交会" in LI_ZHANTIAN.sections_without_full_operations
assert "步交会" in FY.sections_without_full_operations
assert JY.lunar_latitude_formula=="two_stage_1_over_500_then_1_over_1375"

# 陈振孙目录标题依次列“崇天历一卷”和“纪元历三卷、立成一卷”。
# 占天仅内文提及，不能从“此二历”直接推断秦九韶提供占天独立原卷。
catalogued_calendar_titles=("崇天历","纪元历")
named_in_narrative_only=("占天历",)
assert len(catalogued_calendar_titles)==2
assert named_in_narrative_only[0] not in catalogued_calendar_titles
assert 1103!=1104  # 元史造历年和直斋书录“崇宁三年”都保留
# 此校验是书目布局与歧义警示，不是对所指的绝对语言学证明。

def mean_day(w: Witness):
    return (F(w.solstice_year,w.day_law),F(w.mean_lunation,w.day_law))
for w in (LI_ZHANTIAN,JY,FY):
    yr,lu=mean_day(w)
    assert F(365)<yr<F(366) and F(29)<lu<F(30)
    print(w.label,"year_days=",float(yr),"lunation_days=",float(lu),
          "formula_status=",w.lunar_latitude_formula or "UNRECOVERED")

zy,zl=mean_day(LI_ZHANTIAN)
jy,jl=mean_day(JY)
fy,fl=mean_day(FY)
year_sec=(zy-jy)*86400
synodic_sec=(zl-jl)*86400
assert -F(3)<year_sec<-F(2)
assert 0<synodic_sec<F(1,5)
assert abs(fy-jy)*86400<F(4)
assert abs(fl-jl)*86400<F(1)
assert F(LI_ZHANTIAN.day_law,JY.day_law)==F(104,27)
print("占天补修—纪元 mean-year difference seconds=",float(year_sec))
print("占天补修—纪元 mean-lunation difference seconds=",float(synodic_sec))
print("占天/纪元 daylaw ratio exact=",F(104,27))
print("元史占天积年 / 李锐补修占天积年 delta=",178)
print("元史纪元积年 / 宋史纪元积年 delta=",1)

# Source authorization gate: inferred formulas must be supported by a witnessed input/operation;
# similarity of mean year and lunation, editor's book title or shared author does not supply one.
def can_test_old_lunar_latitude_formula(w):
    return w.lunar_latitude_formula is not None and "步交会" not in w.sections_without_full_operations
assert can_test_old_lunar_latitude_formula(JY)
assert not can_test_old_lunar_latitude_formula(LI_ZHANTIAN)
assert not can_test_old_lunar_latitude_formula(FY)
print("PASS: two independent code modules source gate and Fraction normalization.")
print("QUESTION NOT DECIDABLE from retrieved Zhantian: was 500/1375 present before 1106?")
print("WARNING: 元史 original page, 陈书录 header reading and Qing reconstruction provenance remain to verify.")
