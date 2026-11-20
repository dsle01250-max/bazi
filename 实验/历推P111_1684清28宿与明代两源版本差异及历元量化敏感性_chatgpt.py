#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P111: explicit 28-mansion catalogue/model audit.

SOURCES:
QING: 《五禮通考》(四庫全書本)卷195, quoted 1684 甲子黃道經緯度鈐.
MING_NOW: 《新法算書》(四庫全書本)卷057, 黃道宿今積度,
  relative to spring equinox, exact epoch not independently confirmed.
MINGSHI: 《明史》卷25 1628-recorded 黃道宿寬, frozen in project P104.

The 1628->1684 56-year alignment of MING_NOW is a CONDITIONAL model;
never identify the original '今' epoch, glyph accuracy or true astrometric
precision by the alignment alone. Test both quantization and epoch choices.
No independent modern sky validation or true natal-degree claim.
"""
import json
import unittest

NAMES='角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 参 觜 井 鬼 柳 星 张 翼 轸'.split()
QING_VALUES='9/19:26 10/0:03 10/10:41 10/28:31 11/3:21 11/10:54 11/26:50 0/5:50 0/29:27 1/7:23 1/19:01 1/29:00 2/19:07 3/4:48 3/17:54 3/29:33 4/12:33 4/24:48 5/4:03 5/18:01 5/19:22 6/0:55 7/1:20 7/5:52 7/22:56 8/1:19 8/19:23 9/6:23'.split()
MING_NOW_SPRING='198:39 209:14 219:54 237:48 242:34 250:07 265:43 275:03 298:54 306:35 318:14 328:13 348:20 4:01 15:32 28:46 41:46 53:37 63:16 77:14 78:35 90:08 120:33 125:09 142:09 150:32 168:36 185:36'.split()
MINGSHI_P104_WIDTHS='10:35 10:40 17:54 4:46 7:33 15:36 9:20 23:51 7:41 11:39 9:59 20:07 15:41 13:16 11:29 13:00 13:01 8:29 13:58 1:21 11:33 30:25 5:30 16:06 8:23 18:04 17:00 13:03'.split()
MIN_CIRCLE=21600
HOUR_SHIFT=90*60  # spring 0° -> 1684 series winter zero (spring longitude-270°)
DRIFT_PER_YEAR=51 # arcseconds in the conditional 1628 model

def dm(s):
    d,m=map(int,s.split(':'))
    if not 0<=d<=360 or not 0<=m<60: raise ValueError(s)
    return d*60+m

def parse_houses(s):
    h,x=s.split('/')
    h=int(h)
    val=dm(x)
    if not 0<=h<12 or val>=1800: raise ValueError(s)
    return h*1800+val

QING=dict(zip(NAMES,map(parse_houses,QING_VALUES)))
MING_NOW=dict(zip(NAMES,map(dm,MING_NOW_SPRING)))
MINGSHI_WIDTH=dict(zip(NAMES,map(dm,MINGSHI_P104_WIDTHS)))

def widths(starts):
    return {s:(starts[NAMES[(i+1)%28]]-starts[s])%MIN_CIRCLE
            for i,s in enumerate(NAMES)}

def table_model(original_epoch=1628,quantization='floor'):
    if quantization not in ('floor','nearest'):raise ValueError(quantization)
    drift=(1684-original_epoch)*DRIFT_PER_YEAR
    if drift<0:raise ValueError('reverse year')
    fudge=0 if quantization=='floor' else 30
    return {s:(((((v+HOUR_SHIFT)%MIN_CIRCLE)*60+drift+fudge)//60)%MIN_CIRCLE)
            for s,v in MING_NOW.items()}

def anchored_mingshi_model():
    j=NAMES.index('斗');cur=QING['斗'];result={}
    for k in range(28):
        s=NAMES[(j+k)%28];result[s]=cur
        cur=(cur+MINGSHI_WIDTH[s])%MIN_CIRCLE
    return result

def signed_diff(a,b):
    return ((a-b+MIN_CIRCLE//2)%MIN_CIRCLE)-MIN_CIRCLE//2

def score(model):
    residuals={s:signed_diff(QING[s],model[s]) for s in NAMES}
    return {'exact':sum(v==0 for v in residuals.values()),
            'within_one_arcminute':sum(abs(v)<=1 for v in residuals.values()),
            'residual_arcminutes':residuals}

def diagnostics():
    source_width=widths(MING_NOW); qing_width=widths(QING)
    other_width={s:source_width[s]-MINGSHI_WIDTH[s] for s in NAMES if source_width[s]!=MINGSHI_WIDTH[s]}
    qing_delta={s:qing_width[s]-source_width[s] for s in NAMES if qing_width[s]!=source_width[s]}
    return {
      'qing_28_text_rows':len(QING),'missing':sorted(set(NAMES)-set(QING)),
      'qing_di':QING['氐'],'ming_now_width_sum':sum(source_width.values()),
      'qing_width_sum':sum(qing_width.values()),'mingshi_width_sum':sum(MINGSHI_WIDTH.values()),
      'source_vs_mingshi_changed_widths':other_width,
      'qing_vs_ming_changed_widths':qing_delta,
      'primary_model_1628_floor':score(table_model()),
      'mingshi_anchor_model':score(anchored_mingshi_model()),
      'quantization_epoch_sensitivity':{
        f'{year}_{rounding}':score(table_model(year,rounding))['exact']
        for year in (1627,1628,1629) for rounding in ('floor','nearest')},
      'caveats':{
        'precise_epoch_MING_NOW':'NOT_LOCKED',
        'Qing_1684_text':'LATER_COMPILATION_NOT_ORIGINAL_PRINT_GLYPHS',
        '28_independent_measurements':False,
        'independent_astro_E3':'OPEN',
        'ancient_natal_degree_E3':'OPEN',
        'remote_CI':'NOT_RUN'
      }
    }

class P111Tests(unittest.TestCase):
    def test_28(self):self.assertEqual(len(NAMES),28)
    def test_unique(self):self.assertEqual(len(set(NAMES)),28)
    def test_qing_complete(self):self.assertEqual(len(QING),28)
    def test_no_missing(self):self.assertEqual(diagnostics()['missing'],[])
    def test_di_resolved(self):self.assertEqual(QING['氐'],10*1800+10*60+41)
    def test_qing_wei(self):self.assertEqual(QING['尾'],11*1800+10*60+54)
    def test_qing_ji(self):self.assertEqual(QING['箕'],11*1800+26*60+50)
    def test_qing_dou(self):self.assertEqual(QING['斗'],5*60+50)
    def test_ming_now_dou(self):self.assertEqual(MING_NOW['斗'],275*60+3)
    def test_ming_now_ji(self):self.assertEqual(MING_NOW['箕'],265*60+43)
    def test_ming_width_total(self):self.assertEqual(sum(widths(MING_NOW).values()),MIN_CIRCLE)
    def test_qing_width_total(self):self.assertEqual(sum(widths(QING).values()),MIN_CIRCLE)
    def test_mingshi_width_total(self):self.assertEqual(sum(MINGSHI_WIDTH.values()),MIN_CIRCLE)
    def test_ming_now_wei_ji_width(self):self.assertEqual(widths(MING_NOW)['尾'],15*60+36)
    def test_qing_wei_ji_width(self):self.assertEqual(widths(QING)['尾'],15*60+56)
    def test_ming_now_ji_dou(self):self.assertEqual(widths(MING_NOW)['箕'],9*60+20)
    def test_qing_ji_dou(self):self.assertEqual(widths(QING)['箕'],9*60)
    def test_compensated_delta(self):self.assertEqual(sum(diagnostics()['qing_vs_ming_changed_widths'][x] for x in ('尾','箕')),0)
    def test_ming_now_vs_mingshi_six_widths(self):self.assertEqual(len(diagnostics()['source_vs_mingshi_changed_widths']),6)
    def test_ming_now_vs_mingshi_walls(self):self.assertEqual(diagnostics()['source_vs_mingshi_changed_widths']['壁'],-105)
    def test_ming_now_vs_mingshi_kui(self):self.assertEqual(diagnostics()['source_vs_mingshi_changed_widths']['奎'],105)
    def test_ming_now_vs_mingshi_wei(self):self.assertEqual(diagnostics()['source_vs_mingshi_changed_widths']['胃'],-70)
    def test_ming_now_vs_mingshi_mao(self):self.assertEqual(diagnostics()['source_vs_mingshi_changed_widths']['昴'],70)
    def test_ming_now_vs_mingshi_gui(self):self.assertEqual(diagnostics()['source_vs_mingshi_changed_widths']['鬼'],-54)
    def test_ming_now_vs_mingshi_liu(self):self.assertEqual(diagnostics()['source_vs_mingshi_changed_widths']['柳'],54)
    def test_main_exact(self):self.assertEqual(score(table_model())['exact'],20)
    def test_main_within_one(self):self.assertEqual(score(table_model())['within_one_arcminute'],21)
    def test_mingshi_exact(self):self.assertEqual(score(anchored_mingshi_model())['exact'],20)
    def test_mingshi_within_one(self):self.assertEqual(score(anchored_mingshi_model())['within_one_arcminute'],21)
    def test_main_ji20(self):self.assertEqual(score(table_model())['residual_arcminutes']['箕'],20)
    def test_main_kui95(self):self.assertEqual(score(table_model())['residual_arcminutes']['奎'],95)
    def test_main_mao24(self):self.assertEqual(score(table_model())['residual_arcminutes']['昴'],24)
    def test_main_niu_minus14(self):self.assertEqual(score(table_model())['residual_arcminutes']['牛'],-14)
    def test_main_liu_minus4(self):self.assertEqual(score(table_model())['residual_arcminutes']['柳'],-4)
    def test_main_fang_minus4(self):self.assertEqual(score(table_model())['residual_arcminutes']['房'],-4)
    def test_main_kang_plus2(self):self.assertEqual(score(table_model())['residual_arcminutes']['亢'],2)
    def test_main_nv_plus1(self):self.assertEqual(score(table_model())['residual_arcminutes']['女'],1)
    def test_only_eight_points_changed(self):self.assertEqual(sum(bool(x) for x in score(table_model())['residual_arcminutes'].values()),8)
    def test_widths_changed_15(self):self.assertEqual(len(diagnostics()['qing_vs_ming_changed_widths']),15)
    def test_width_delta_sums_zero(self):self.assertEqual(sum(diagnostics()['qing_vs_ming_changed_widths'].values()),0)
    def test_1628_nearest_fails_exact(self):self.assertEqual(score(table_model(1628,'nearest'))['exact'],1)
    def test_1629_nearest_ambiguity(self):self.assertEqual(score(table_model(1629,'nearest'))['exact'],20)
    def test_1627_floor_alternative(self):self.assertEqual(score(table_model(1627,'floor'))['exact'],1)
    def test_qing_catalogue_not_E3(self):self.assertFalse(diagnostics()['caveats']['28_independent_measurements'])
    def test_epoch_unlocked(self):self.assertEqual(diagnostics()['caveats']['precise_epoch_MING_NOW'],'NOT_LOCKED')
    def test_bad_house(self):
        with self.assertRaises(ValueError):parse_houses('12/0:01')
    def test_bad_minute(self):
        with self.assertRaises(ValueError):dm('6:60')
    def test_bad_rounding(self):
        with self.assertRaises(ValueError):table_model(1628,'arbitrary')
    def test_reverse_epoch(self):
        with self.assertRaises(ValueError):table_model(1700)

if __name__=='__main__':
    import sys
    if '--test' in sys.argv:unittest.main(argv=[sys.argv[0]],verbosity=2)
    else:print(json.dumps(diagnostics(),ensure_ascii=False,indent=2))
