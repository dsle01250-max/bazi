#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P105: historical Ming-1628 / Qing-1684 star anchor test, with failure controls.

MingShi vol 25 (retroactive record of 1628): https://zh.wikisource.org/zh-hans/明史/卷25
Yuzhi Lixiang Kaocheng tabular vol 14 (1684 worked example):
 https://zh.wikisource.org/zh-hans/御製曆象考成_(四庫全書本)/表卷14
Yuzhi Lixiang Kaocheng top vol16 (yearly +51 arcseconds):
 https://zh.wikisource.org/zh-hans/御製曆象考成_(四庫全書本)/上編卷16
Qingshigao Shixianzhi 4 (epoch winter solstice Kangxi23 jiazi):
 https://www.shidianguji.com/book/QS1961GFYJY/chapter/1mhuqk1rrufc9
Yao Ying Shixiaolu vol6 (dated WINTER records that require separate frame):
 https://www.shidianguji.com/zh/book/TCP012/chapter/1mdcl25zdv11i

Only one lodge's 1684 base longitude is present in the printed worked example;
this program MUST NOT synthesize missing 27 other stellar origins.
Text family/epoch and sources remain recorded. 1628 source is Qing-compiled
Ming history, not the original 1628 telescope observations. The year 1684
worked example is NOT a birth chart or a dated planetary sky measurement.
"""
from dataclasses import dataclass
from fractions import Fraction
import json
import unittest

ARCSECOND=1
ARCMIN=60
DEGREE=3600
CIRCLE=360*DEGREE
EPOCH=1684
ANNUAL_PRECESSION=51

@dataclass(frozen=True)
class StarOrigin:
    star: str
    epoch: int
    initial_palace: str
    arcseconds: int
    source_frame: str

QING_1684_DOU=StarOrigin('斗宿第一星',1684,'初宫',5*DEGREE+50*ARCMIN,
                        'QING_1684_360_60_60_YELLOW_TROPICAL')

def sec(d,m=0,s=0):
    if any(not isinstance(x,int) for x in (d,m,s)):
        raise ValueError('integers required')
    if d<0 or not 0<=m<60 or not 0<=s<60:
        raise ValueError('sexagesimal DMS required')
    return d*DEGREE+m*ARCMIN+s

def dms(n):
    if not isinstance(n,int) or not 0<=n<CIRCLE:
        raise ValueError('nonnegative arcseconds within circle')
    d,r=divmod(n,DEGREE); m,s=divmod(r,ARCMIN)
    return f'{d}°{m:02d}′{s:02d}″'

def western_1628_dou_origin_from_mingshi():
    """From WINTER 星纪 start 箕4°17′ + complete 箕 width 9°20′."""
    return sec(9,20)-sec(4,17)

def mingshi_1628_dou_red_origin():
    """Counterfactual red/equatorial 1628: 箕8°46′ minus 箕3°07′."""
    return sec(8,46)-sec(3,7)

def red_vs_yellow_holdout():
    observed=QING_1684_DOU.arcseconds
    drift=(1684-1628)*ANNUAL_PRECESSION
    yellow=western_1628_dou_origin_from_mingshi()+drift
    red=mingshi_1628_dou_red_origin()+drift
    return {'yellow_predicted':dms(yellow),
            'red_predicted_counterfactual':dms(red),
            'yellow_residual_arcsec':observed-yellow,
            'red_residual_arcsec':observed-red,
            'red_over_yellow_absolute_error_ratio':Fraction(abs(observed-red),abs(observed-yellow)),
            'interpretation':'RED_IS_DIFFERENT_COORDINATE_AXIS_NOT_QING_YELLOW'}

def qing_precession(star,year):
    if star.source_frame!='QING_1684_360_60_60_YELLOW_TROPICAL':
        raise ValueError('frame mismatch')
    if year<star.epoch:
        raise ValueError('Qing model validated for epoch and subsequent years only')
    return (star.arcseconds+(year-star.epoch)*ANNUAL_PRECESSION)%CIRCLE

def inverse_lodge_degree(solar_abs_arcsec,first_star_abs_arcsec):
    """Do NOT falsely classify solar before star: previous star anchor required."""
    if not (0<=solar_abs_arcsec<CIRCLE and 0<=first_star_abs_arcsec<CIRCLE):
        raise ValueError('not absolute 360 deg angles')
    diff=(solar_abs_arcsec-first_star_abs_arcsec)%CIRCLE
    if solar_abs_arcsec<first_star_abs_arcsec or diff>=DEGREE*30:
        return {'status':'OTHER_LODGE_REQUIRES_COMPLETE_28_STAR_TABLE'}
    return {'status':'CANDIDATE_RESIDUAL_NEXT_LODGE_UNVERIFIED','arcseconds':diff,'degree':dms(diff)}

def source_example_1684():
    return inverse_lodge_degree(sec(8,0),qing_precession(QING_1684_DOU,1684))

def cross_epoch_dou():
    t0=western_1628_dou_origin_from_mingshi()
    y_pred=t0+(1684-1628)*ANNUAL_PRECESSION
    other=QING_1684_DOU.arcseconds
    return {'1628_boundary':dms(t0),'years':56,'precession_arcsec':56*51,
            '1684_predicted':dms(y_pred),'1684_printed':dms(other),
            'signed_residual_arcsec':other-y_pred,
            'absolute_residual_arcsec':abs(other-y_pred),
            'compares_two_source_eras':True,
            'modern_independent_true_sky':'NOT_RUN'}

def qing_synthetic_example_for_year(year,solar_first_palace=sec(8)):
    base=qing_precession(QING_1684_DOU,year)
    out=inverse_lodge_degree(solar_first_palace,base)
    out.update({'year':year,'star_position':dms(base),
                'solar_input':dms(solar_first_palace),
                'solar_is_HYPOTHETICAL_same_at_each_year':True})
    return out

YAO_LABELS=((1716,3),(1740,2),(1760,2),(1781,1))

def quantized_drift_possible(drift,labels=YAO_LABELS):
    """Floor-to-integer whole-degree model with fixed zero, same determined star.
    Tests a *conditional* hypothesis, not ancient astronomical truth.
    x(year)=x1716 - (year-1716)*drift, in sexagesimal arcseconds.
    """
    if drift<=0:raise ValueError('positive drift required')
    first=labels[0][0]
    lo=max(v*DEGREE+(y-first)*drift for y,v in labels)
    hi=min((v+1)*DEGREE+(y-first)*drift for y,v in labels)
    return {'status':'FEASIBLE_SAME_FRAME' if lo<hi else 'INCOMPATIBLE_FIXED_FRAME',
            'lower':str(lo),'upper':str(hi),
            'gap_arcsec':str(max(0,lo-hi)),
            'assumptions':'SAME_XI_ZERO_SINGLE_FLOOR_CONVENTION_LINEAR_PRECESSION'}

def minimum_drift_endpoints():
    """Two degree-label steps need strictly >1 whole degree change in 65 years."""
    return {'years':1781-1716,
            'lowest_required_arcsec_per_year_strict':str(Fraction(DEGREE,65)),
            'qing_precession':ANNUAL_PRECESSION,
            '65yr_drift_arcsec':65*ANNUAL_PRECESSION,
            'one_degree_minus_drift':DEGREE-65*ANNUAL_PRECESSION}

def evidence_gate():
    return {'1628_mingshi':'RETROSPECTIVE_OLD_DATA_NOT_ORIGINAL_OBSERVATION',
            '1684_qing':'PRINTED_EPHEMERIS_METHOD_AND_SINGLE_DOU_ORIGIN',
            'cross_epoch_36arcsec':'TEXTUAL_HISTORICAL_PREDICTION_HOLDOUT_NOT_MODERN_SKY_E3',
            'same_canonical_source':'MING_WESTERN_AND_QING_WESTERN_MAY_SHARE_TECHNICAL_LINEAGE',
            'yao_xi_jump':'SAME_FRAME_INTEGER_QUANTIZATION_FAILS_NOT_PRECESSION_FALSIFICATION',
            'original_28_star_qing_catalog':'INCOMPLETE_IN_TEXT_EXAMPLE',
            'ancient_true_natal_degree':'NOT_VERIFIED',
            'independent_modern_astrometry':'NOT_RUN',
            'song_1134_1211':'NOT_RUN'}

def report():
    return {'official_example_1684':source_example_1684(),
            'cross_axis_negative':red_vs_yellow_holdout(),
            'cross_epoch_1628_1684':cross_epoch_dou(),
            'synthetic_1760':qing_synthetic_example_for_year(1760),
            'yao_51arcsec_fixed_frame':quantized_drift_possible(51),
            'yao_1over50degree_per_year_toy':quantized_drift_possible(Fraction(3600,50)),
            'drift_threshold':minimum_drift_endpoints(),
            'provenance':evidence_gate()}

class P105Tests(unittest.TestCase):
    def test_syntax_dms(self): self.assertEqual(sec(5,50),21000)
    def test_label(self): self.assertEqual(dms(21036),'5°50′36″')
    def test_bad_degree(self):
        with self.assertRaises(ValueError):sec(4,60)
    def test_bad_second(self):
        with self.assertRaises(ValueError):sec(4,10,60)
    def test_bad_dms_negative(self):
        with self.assertRaises(ValueError):dms(-1)
    def test_1628_303min(self):self.assertEqual(western_1628_dou_origin_from_mingshi(),sec(5,3))
    def test_qing_1684_source(self):self.assertEqual(qing_precession(QING_1684_DOU,1684),sec(5,50))
    def test_1684_example(self):self.assertEqual(source_example_1684()['degree'],'2°10′00″')
    def test_1684_label(self):self.assertEqual(source_example_1684()['status'],'CANDIDATE_RESIDUAL_NEXT_LODGE_UNVERIFIED')
    def test_qing_1760(self):self.assertEqual(dms(qing_precession(QING_1684_DOU,1760)),'6°54′36″')
    def test_qing_1760_sun_demo(self):self.assertEqual(qing_synthetic_example_for_year(1760)['degree'],'1°05′24″')
    def test_qing_1716_demo(self):self.assertEqual(qing_synthetic_example_for_year(1716)['degree'],'1°42′48″')
    def test_qing_1781_demo(self):self.assertEqual(qing_synthetic_example_for_year(1781)['degree'],'0°47′33″')
    def test_pre_1684_forbidden(self):
        with self.assertRaises(ValueError):qing_precession(QING_1684_DOU,1628)
    def test_frame_forbidden(self):
        bad=StarOrigin('斗宿第一星',1684,'初宫',sec(5,50),'MING_1599_OLD_DEGREE')
        with self.assertRaises(ValueError):qing_precession(bad,1760)
    def test_unknown_previous_star(self):
        self.assertEqual(inverse_lodge_degree(sec(4),sec(5,50))['status'],'OTHER_LODGE_REQUIRES_COMPLETE_28_STAR_TABLE')
    def test_far_future_star_not_all_28(self):
        self.assertEqual(inverse_lodge_degree(sec(40),sec(5,50))['status'],'OTHER_LODGE_REQUIRES_COMPLETE_28_STAR_TABLE')
    def test_cross_year_count(self):self.assertEqual(cross_epoch_dou()['years'],56)
    def test_cross_precession(self):self.assertEqual(cross_epoch_dou()['precession_arcsec'],2856)
    def test_cross_predicted(self):self.assertEqual(cross_epoch_dou()['1684_predicted'],'5°50′36″')
    def test_cross_residual(self):self.assertEqual(cross_epoch_dou()['signed_residual_arcsec'],-36)
    def test_red_1628_origin(self):self.assertEqual(mingshi_1628_dou_red_origin(),sec(5,39))
    def test_red_counterfactual_pred(self):self.assertEqual(red_vs_yellow_holdout()['red_predicted_counterfactual'],'6°26′36″')
    def test_red_yellow_residual_ratio(self):self.assertEqual(red_vs_yellow_holdout()['red_over_yellow_absolute_error_ratio'],61)
    def test_cross_minute_tolerance(self):self.assertLess(cross_epoch_dou()['absolute_residual_arcsec'],60)
    def test_yao_51_fails(self):self.assertEqual(quantized_drift_possible(51)['status'],'INCOMPATIBLE_FIXED_FRAME')
    def test_yao_endpoint_55_15(self):self.assertEqual(minimum_drift_endpoints()['65yr_drift_arcsec'],3315)
    def test_yao_gap(self):self.assertGreater(int(quantized_drift_possible(51)['gap_arcsec']),0)
    def test_yao_alternative_rate_fits(self):self.assertEqual(quantized_drift_possible(Fraction(3600,50))['status'],'FEASIBLE_SAME_FRAME')
    def test_yao_min_rate(self):self.assertGreater(Fraction(DEGREE,65),51)
    def test_yao_as_different_convention_not_falsification(self):self.assertIn('NOT_PRECESSION_FALSIFICATION',evidence_gate()['yao_xi_jump'])
    def test_true_e3_not_run(self):self.assertEqual(evidence_gate()['independent_modern_astrometry'],'NOT_RUN')
    def test_28_catalog_is_missing(self):self.assertEqual(evidence_gate()['original_28_star_qing_catalog'],'INCOMPLETE_IN_TEXT_EXAMPLE')

if __name__=='__main__':
    import sys
    if '--test' in sys.argv: unittest.main(argv=[sys.argv[0]],verbosity=2)
    else:print(json.dumps(report(),ensure_ascii=False,indent=2))
