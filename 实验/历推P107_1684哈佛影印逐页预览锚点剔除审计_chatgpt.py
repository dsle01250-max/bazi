#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P107: source-gated spot collation of Qing 1684 historical-star-table parameters.

This is NOT a new stellar observation or independently verified natal-degree method.
The P106 23-row machine-only score is retained as a descriptive baseline.
Page-preview readings are separate historical-witness evidence and must not be
counted as independent 1684 measurements.
"""
import json
import unittest

STARS = '角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 参 觜 井 鬼 柳 星 张 翼 轸'.split()
FROZEN_1628_WIDTHS = '10:35 10:40 17:54 4:46 7:33 15:36 9:20 23:51 7:41 11:39 9:59 20:07 15:41 13:16 11:29 13:00 13:01 8:29 13:58 1:21 11:33 30:25 5:30 16:06 8:23 18:04 17:00 13:03'.split()
PDF='https://commons.wikimedia.org/wiki/File:Harvard_drs_428542013_%E5%BE%A1%E8%A3%BD%E5%BE%8B%E6%9B%86%E6%B7%B5%E6%BA%90_v.37.pdf'

def minutes(pair):
    a,b = map(int,pair.split(':'))
    if a<0 or not 0<=b<60: raise ValueError(pair)
    return 60*a+b

WIDTH = dict(zip(STARS,map(minutes,FROZEN_1628_WIDTHS)))
FULL=360*60
# Several apparent characters are omitted until zoom/parallel witness settles them.
# The assigned values were read in the per-page public 1920px preview during P107.
# They are not a second independent source from the same historic Qing table.
PREVIEW_READINGS = {
 '斗': {'page':5,'house':0,'degree_min':'5:50'},
 '女': {'page':6,'house':1,'degree_min':'7:23'},
 '虚': {'page':6,'house':1,'degree_min':'19:01'},
 '室': {'page':6,'house':2,'degree_min':'19:07'},
 '壁': {'page':7,'house':3,'degree_min':'4:48'},
}
READING_STATUS='PUBLIC_1920PX_PAGE_PREVIEW_SPOT_READ_NOT_FULL_GLYPH_COLLATION'
P106_MACHINE={'count':23,'exact_including_anchor':17,'within_one_minute_including_anchor':18}
CROSS_VERSION_CONFLICTS=['奎','胃','张','翼']

def absolute_min(star,anchor=minutes('5:50')):
    if star not in WIDTH:raise ValueError(star)
    k=STARS.index('斗'); j=STARS.index(star)
    return (anchor+sum(WIDTH[STARS[(k+i)%28]] for i in range((j-k)%28)))%FULL

def as_label(val):
    v=val%FULL
    return f'{v//1800}:{(v%1800)//60:02d}:{v%60:02d}'

def collate():
    out={}
    for star,rec in PREVIEW_READINGS.items():
        x=rec['house']*1800+minutes(rec['degree_min'])
        if minutes(rec['degree_min'])>=1800:raise ValueError('house overflow')
        pred=absolute_min(star)
        out[star]={'page':rec['page'],'page_url':PDF+'?page='+str(rec['page']),
                   'read':as_label(x),'from_1628_frozen_widths':as_label(pred),
                   'reading_minus_model_arcmin':x-pred,'status':READING_STATUS}
    return out

def score():
    r=collate()
    non={name:d for name,d in r.items() if name!='斗'}
    return {'preview_spot_records':len(r),
            'provisional_preview_exact_including_fitted_anchor':sum(v['reading_minus_model_arcmin']==0 for v in r.values()),
            'non_anchor_preview_records':len(non),
            'non_anchor_exact':sum(v['reading_minus_model_arcmin']==0 for v in non.values()),
            'non_anchor_within_one_arcmin':sum(abs(v['reading_minus_model_arcmin'])<=1 for v in non.values()),
            'p106_machine_nonanchor_records':P106_MACHINE['count']-1,
            'p106_machine_nonanchor_exact':P106_MACHINE['exact_including_anchor']-1,
            'p106_machine_nonanchor_within_one_arcmin':P106_MACHINE['within_one_minute_including_anchor']-1,
            'independent_observations':0,'full_28_star_collation_complete':False,
            'human_birth_chart_degree_validation':False,'source_status':READING_STATUS}

class P107Tests(unittest.TestCase):
    def test_28_stars(self):self.assertEqual(len(STARS),28)
    def test_unique_star_names(self):self.assertEqual(len(set(STARS)),28)
    def test_28_widths(self):self.assertEqual(len(FROZEN_1628_WIDTHS),28)
    def test_360_cycle(self):self.assertEqual(sum(WIDTH.values()),FULL)
    def test_dou_anchor(self):self.assertEqual(as_label(absolute_min('斗')),'0:05:50')
    def test_nu_preview(self):self.assertEqual(collate()['女']['read'],'1:07:23')
    def test_nu_prediction(self):self.assertEqual(collate()['女']['from_1628_frozen_widths'],'1:07:22')
    def test_nu_delta(self):self.assertEqual(collate()['女']['reading_minus_model_arcmin'],1)
    def test_xu_prediction(self):self.assertEqual(collate()['虚']['from_1628_frozen_widths'],'1:19:01')
    def test_shi_prediction(self):self.assertEqual(collate()['室']['from_1628_frozen_widths'],'2:19:07')
    def test_bi_prediction(self):self.assertEqual(collate()['壁']['from_1628_frozen_widths'],'3:04:48')
    def test_dou_zero_residual_is_fitted(self):self.assertEqual(collate()['斗']['reading_minus_model_arcmin'],0)
    def test_spot_sample_count(self):self.assertEqual(score()['preview_spot_records'],5)
    def test_spot_exact_includes_anchor(self):self.assertEqual(score()['provisional_preview_exact_including_fitted_anchor'],4)
    def test_spot_nonanchor_count(self):self.assertEqual(score()['non_anchor_preview_records'],4)
    def test_spot_nonanchor_exact(self):self.assertEqual(score()['non_anchor_exact'],3)
    def test_spot_nonanchor_all_within_one(self):self.assertEqual(score()['non_anchor_within_one_arcmin'],4)
    def test_machine_nonanchor_count(self):self.assertEqual(score()['p106_machine_nonanchor_records'],22)
    def test_machine_nonanchor_exact(self):self.assertEqual(score()['p106_machine_nonanchor_exact'],16)
    def test_machine_nonanchor_within_one(self):self.assertEqual(score()['p106_machine_nonanchor_within_one_arcmin'],17)
    def test_nonindependence(self):self.assertEqual(score()['independent_observations'],0)
    def test_no_full_original_table(self):self.assertFalse(score()['full_28_star_collation_complete'])
    def test_no_natal_degree(self):self.assertFalse(score()['human_birth_chart_degree_validation'])
    def test_record_status(self):self.assertTrue(all(v['status']==READING_STATUS for v in collate().values()))
    def test_pages(self):self.assertEqual({x['page'] for x in collate().values()},{5,6,7})
    def test_unresolved_conflicts(self):self.assertEqual(len(CROSS_VERSION_CONFLICTS),4)
    def test_bad_star(self):
        with self.assertRaises(ValueError):absolute_min('不存在')
    def test_bad_minutes(self):
        with self.assertRaises(ValueError):minutes('4:60')
    def test_p104_not_modified(self):self.assertEqual(WIDTH['斗'],23*60+51)

if __name__=='__main__':
    import sys
    if '--test' in sys.argv: unittest.main(argv=[sys.argv[0]],verbosity=1)
    else: print(json.dumps({'summary':score(),'rows':collate()},ensure_ascii=False,indent=2))
