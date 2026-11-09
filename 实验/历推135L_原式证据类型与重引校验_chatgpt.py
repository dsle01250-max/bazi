#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推135L：人工校订见证表的证据类型测试，不模拟失传的月纬公式。"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Witness:
    code: str
    work: str
    type: str
    family: str
    latitude_formula: bool
    note: str

W = [
    Witness('SS80','纪元历','algorithm','Songshi80',True,'月去黄道度500/1375'),
    Witness('YS53','占天历','calendar_parameters','Yuanshi53',False,'元史占天日法28080'),
    Witness('ZZ12','占天历','bibliographic_narrative','ChenZhensun',False,'此二历尚不确定'),
    Witness('WX219','占天历','quotation','ChenZhensun',False,'陈氏曰转引'),
    Witness('YH10','占天历','institutional_narrative','official_prior_records_unknown',False,'私家未考验'),
    Witness('CYZZ','占天历','institutional_narrative','official_prior_records_unknown',False,'建炎以来朝野杂记'),
    Witness('LR','占天历','qing_partial_reconstruction','LiRui',False,'只有气朔发敛'),
    Witness('LRT','占天历','qing_colophon','LiRui',False,'李锐言占天术数散亡'),
    Witness('CRZ','占天历','later_biography','QingLater',False,'电子本日法22080异文'),
    Witness('NAOJ','占天历','modern_calendar_guide','NAOJ',False,'只列为纪元的前历'),
    Witness('YH_catalog','观天历经+纪元历经','catalog_list','official_prior_records_unknown',False,'书目两种各一卷'),
]

assert [w.code for w in W if w.latitude_formula] == ['SS80']
assert not any(w.work=='占天历' and w.latitude_formula for w in W)
assert len({w.family for w in W if w.code in ('ZZ12','WX219')})==1
assert len({w.family for w in W if w.code in ('YH10','CYZZ')})==1  # 未证独立
assert 25501937-25501759==178
assert 28080!=22080
# 三个候选指代并存，现有文字尚不足以唯一挑选一项。
possible_pairs=[('崇天历','纪元历'),('占天历','纪元历'),('观天历经','纪元历经')]
assert len(possible_pairs)==3
stems='甲乙丙丁戊己庚辛壬癸'
branches='子丑寅卯辰巳午未申酉戌亥'
cycle=[stems[i%10]+branches[i%12] for i in range(60)]
assert cycle.index('丁丑')-cycle.index('丙子') == 1
assert ['占天历'==w.work for w in W].count(True)>4

if __name__=='__main__':
    for w in W:
        print(w.code, w.type, w.work, 'FORMULA' if w.latitude_formula else 'NO FORMULA IN THIS SOURCE')
    print('PASS: 135L provenance guards; ORIGINAL_ZHANTIAN_LATITUDE=UNRECOVERED')
