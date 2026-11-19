#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P103: Historical ruler types, dated Qing winter-solstice exemplars,
and three-cell natal-child-limit phase negative controls.

Primary textual witnesses (still not independent observations):
Yao Ying, 識小錄卷六「量天尺乙」「太陽躔次」:
 https://www.shidianguji.com/zh/book/TCP012/chapter/1mdcl25zdv11i
Zhangguo child-limit rules in 《古今圖書集成·藝術典》567:
 https://hhl.cnkgraph.com/Book/子部/類書類/欽定古今圖書集成.博物彙編.藝術典/14367/KR7a0017_567
P93/P102 FOUR partial rows are a SECONDARY table, not a scan-verified 360-slot original.
NO modern sky ephemeris was run and no original scan characters were corrected.
"""
from fractions import Fraction as F
from dataclasses import dataclass
import json
import unittest

STEMS='甲乙丙丁戊己庚辛壬癸'
BRANCHES='子丑寅卯辰巳午未申酉戌亥'
CYCLE=tuple(STEMS[i%10]+BRANCHES[i%12] for i in range(60))

@dataclass(frozen=True)
class Winter:
    year: int
    sexagenary_year: str
    reign: str
    month: int
    lunar_day: int
    shichen: str | None
    sun_lodge: str
    sun_integer_degree: int
    public_chou_degree: int | None
    public_ruler_version: str | None

WINTERS=(
    Winter(1716,'丙申','康熙五十五',11,8,'亥','箕',3,3,'牛二尺'),
    Winter(1740,'庚申','乾隆五',11,22,'午','箕',2,None,None),
    Winter(1760,'庚辰','乾隆二十五',11,15,'未','箕',2,1,'斗廿二尺'),
    Winter(1781,'辛丑','乾隆四十六',11,7,None,'箕',1,None,None),
)

# The source explicitly states "張十一、十二、十三" -> age 20 and
# "星五" -> 15. "三四五度下" has NO lodge written, so '柳三'
# should NOT be passed off as a verbatim example. 柳四/五 are
# the conditional P102 classification and P93 secondary row.
LIMIT_TESTS = (
    ('张十三',2,20,'EXPLICIT_TEXT'),
    ('张十二',3,20,'EXPLICIT_TEXT'),
    ('张十一',4,20,'EXPLICIT_TEXT'),
    ('星五',16,15,'EXPLICIT_TEXT'),
    ('柳五',29,11,'CONTEXTUAL_INFERENCE_NOT_LITERAL_TEXT'),
    ('柳四',30,11,'CONTEXTUAL_INFERENCE_NOT_LITERAL_TEXT'),
)

def ganzhi(year):
    return CYCLE[(year-1984)%60]

def historical_year_gate():
    return {str(x.year): {'year_sexagenary_consistent':ganzhi(x.year)==x.sexagenary_year,
             'source_winter_hour':x.shichen,'source_lodge':f'{x.sun_lodge}{x.sun_integer_degree}',
             'public_ruler':x.public_ruler_version,'public_chou':x.public_chou_degree}
            for x in WINTERS}

def same_year_public_vs_sun(year):
    matching=[x for x in WINTERS if x.year==year]
    if not matching: return {'status':'NO_TEXTUAL_WINTER'}
    x=matching[0]
    if x.public_chou_degree is None: return {'status':'PUBLIC_SCALE_NOT_ATTESTED_SAME_YEAR'}
    if x.sun_lodge!='箕': return {'status':'LODGING_FRAME_NOT_COMPARABLE'}
    diff=x.public_chou_degree-x.sun_integer_degree
    return {'status':'TEXTUAL_INTEGER_LABEL_COMPARISON_NOT_ANGULAR_RESIDUAL',
      'year':year,'nominal_public':x.public_chou_degree,'winter_sun':x.sun_integer_degree,
      'nominal_label_delta':diff,'is_same_integer_label':diff==0}

def quantized_linear_phase_interval(drift):
    """Hypothetical arithmetic only: label=floor(x1716-(year-1716)*v).
    This is NOT a historical precession model; fractional old degrees,
    lodge epoch, and rounding convention are unobserved.
    """
    drift=F(drift)
    if drift<=0: raise ValueError('positive drift required')
    lower=max(F(x.sun_integer_degree)+drift*(x.year-1716) for x in WINTERS)
    upper=min(F(x.sun_integer_degree+1)+drift*(x.year-1716) for x in WINTERS)
    return {'status':'TOY_INTERVAL_FEASIBLE' if lower<upper else 'TOY_INTERVAL_EMPTY',
            'lower':lower,'upper':upper}

def one_toy_realization(drift):
    bounds=quantized_linear_phase_interval(drift)
    if bounds['status']!='TOY_INTERVAL_FEASIBLE':
        return {'status':'TOY_INTERVAL_EMPTY'}
    x0=(bounds['lower']+bounds['upper'])/2
    values=[x0-F(drift)*(w.year-1716) for w in WINTERS]
    ints=[v.numerator//v.denominator for v in values]
    return {'status':'TOY_NOT_HISTORICAL','drift':str(F(drift)),
        'initial_phase':str(x0),'integers':ints,
        'source_labels':[w.sun_integer_degree for w in WINTERS],
        'fits':ints==[w.sun_integer_degree for w in WINTERS]}

def age_at_column(column, phase=0):
    if not 1<=column<=30: raise ValueError('column out of 30-slot subset')
    if phase not in (-1,0,1): raise ValueError('only three preregistered phases')
    return 20-(column-1+phase)//3

def child_limit_phase_score(phase):
    results=[{'case':name,'printed_or_conditional_age':expected,
              'predicted_age':age_at_column(c,phase),'matches':age_at_column(c,phase)==expected,
              'witness_type':kind} for name,c,expected,kind in LIMIT_TESTS]
    return {'phase':phase,'matches':sum(r['matches'] for r in results),'total':len(results),
            'results':results}

def all_phase_scores():
    return {str(p):child_limit_phase_score(p) for p in (-1,0,1)}

def frames_mixing_gate(source_frame, target_frame):
    if source_frame!=target_frame:
        return {'status':'DIFFERENT_ERA_REFERENCE_FRAMES_BLOCKED',
           'reason':'Ming 1599 datong 365.25 old-degree boundaries cannot be silently substituted by Qing western-method published rulers'}
    return {'status':'FRAME_MATCHED_NOT_ASTRONOMY_VALIDATED'}

def evidence_gate():
    return {
      'text_authored_by':'姚瑩 Qing, source 識小錄卷六',
      'public_integer_ruler_vs_inner_fraction_claim':'AUTHOR_REPORT_NOT_OFFICIAL_ARCHIVE_VERIFIED',
      'annual_live_ruler':'AUTHOR_PROPOSAL_NOT_ATTESTED_OFFICIAL_IMPLEMENTATION',
      '1716_1781_sky_true_ephemeris':'NOT_RUN',
      'ming_qing_same_frame':'NO',
      'three_column_simplification':'FALSIFIED_ON_CONDITIONAL_SIX_CASE_SET',
      'full_historical_natal_degree_E3':'BLOCKED',
      'song_1134_1211_independent_astro':'NOT_RUN'
    }

def report():
    return {'winter_years':historical_year_gate(),
      '1760':same_year_public_vs_sun(1760),
      'drift_toy_rate_1_per_30':one_toy_realization(F(1,30)),
      'drift_toy_rate_1_per_50':one_toy_realization(F(1,50)),
      'child_limits':all_phase_scores(), 'gates':evidence_gate()}

class P103Tests(unittest.TestCase):
    def test_year_ganzhi(self): self.assertTrue(all(ganzhi(x.year)==x.sexagenary_year for x in WINTERS))
    def test_years(self): self.assertEqual([x.year for x in WINTERS],[1716,1740,1760,1781])
    def test_same_lodge(self): self.assertEqual({w.sun_lodge for w in WINTERS},{'箕'})
    def test_1760_mismatch(self): self.assertEqual(same_year_public_vs_sun(1760)['nominal_label_delta'],-1)
    def test_1716_match(self): self.assertEqual(same_year_public_vs_sun(1716)['nominal_label_delta'],0)
    def test_1740_no_public(self): self.assertEqual(same_year_public_vs_sun(1740)['status'],'PUBLIC_SCALE_NOT_ATTESTED_SAME_YEAR')
    def test_1781_no_public(self): self.assertEqual(same_year_public_vs_sun(1781)['status'],'PUBLIC_SCALE_NOT_ATTESTED_SAME_YEAR')
    def test_intervals_fit_1_over_30(self): self.assertTrue(one_toy_realization(F(1,30))['fits'])
    def test_intervals_fit_1_over_50(self): self.assertTrue(one_toy_realization(F(1,50))['fits'])
    def test_two_rates_not_identified(self): self.assertNotEqual(one_toy_realization(F(1,30))['drift'],one_toy_realization(F(1,50))['drift'])
    def test_1_over_72_excluded_by_this_toy(self): self.assertEqual(quantized_linear_phase_interval(F(1,72))['status'],'TOY_INTERVAL_EMPTY')
    def test_invalid_rate(self):
        with self.assertRaises(ValueError): quantized_linear_phase_interval(F(0))
    def test_literal_star_cases(self): self.assertEqual(sum(r[-1]=='EXPLICIT_TEXT' for r in LIMIT_TESTS),4)
    def test_dont_call_liu_three_literal(self): self.assertNotIn('柳三',[r[0] for r in LIMIT_TESTS])
    def test_zero_phase_5_6(self):self.assertEqual(child_limit_phase_score(0)['matches'],5)
    def test_minus_one_phase_5_6(self):self.assertEqual(child_limit_phase_score(-1)['matches'],5)
    def test_plus_one_phase_3_6(self):self.assertEqual(child_limit_phase_score(1)['matches'],3)
    def test_z11_negative(self):self.assertEqual(age_at_column(4,0),19)
    def test_z11_shift_resolves_star5_fails(self):
        self.assertEqual(age_at_column(4,-1),20)
        self.assertEqual(age_at_column(16,-1),16)
    def test_no_phase_all_six(self):self.assertTrue(all(x['matches']<6 for x in all_phase_scores().values()))
    def test_no_row_wrap(self):
        with self.assertRaises(ValueError):age_at_column(31)
    def test_ming_qing_blocked(self):self.assertEqual(frames_mixing_gate('MING1599','QING1760')['status'],'DIFFERENT_ERA_REFERENCE_FRAMES_BLOCKED')
    def test_same_frame_not_verified(self):self.assertIn('NOT_ASTRONOMY_VALIDATED',frames_mixing_gate('QING1760','QING1760')['status'])
    def test_not_claim_internal_implementation(self):self.assertIn('AUTHOR_REPORT',evidence_gate()['public_integer_ruler_vs_inner_fraction_claim'])
    def test_no_e3(self):self.assertEqual(evidence_gate()['full_historical_natal_degree_E3'],'BLOCKED')

if __name__=='__main__':
    import sys
    if '--test' in sys.argv: unittest.main(argv=[sys.argv[0]],verbosity=2)
    else: print(json.dumps(report(),ensure_ascii=False,indent=2))
