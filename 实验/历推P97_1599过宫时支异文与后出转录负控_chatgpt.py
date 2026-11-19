#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P97: negative textual controls for Xing Yunlu's 1599 solar ingress.

Evidence families: (1) Qing Siku-derived electronic editions of Gujin Luli Kao,
vols 43 and 65; (2) 1919 Guanxiang Congbao excerpt (derivative, NOT an
independent solar observation). No transfer of Wanli-1594 lodge boundaries,
no conversion to absolute UTC, no independent natal E3 test.

Wikisource vol 43:
https://zh.wikisource.org/wiki/古今律厯考_(四庫全書本)/卷43
Wikisource vol 65:
https://zh.wikisource.org/wiki/古今律厯考_(四庫全書本)/卷65
1919 printed excerpt, pages 19, 21-22 (PDF indices 21,23,24):
https://upload.wikimedia.org/wikipedia/commons/3/33/NLC404-01J000146-6407_觀象叢報_1919年4卷12期.pdf
"""
from decimal import Decimal, getcontext
from dataclasses import dataclass
import json
import unittest

getcontext().prec = 34
D = Decimal
FRAME = 'XING_YUNLU_1599_SHOUSHI_DERIVED_YELLOW_LODGE'
STEMS = '甲乙丙丁戊己庚辛壬癸'
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'

@dataclass(frozen=True)
class Witness:
    source: str
    location: str
    time_label: str
    family: str
    status: str

# Textual readings, explicitly NOT five independent observations.
READINGS = (
    Witness('《古今律历考》卷43','1599秋正后10日入辰','申初一刻','XING_SIKU','late-print/derived'),
    Witness('《古今律历考》卷65','太阳交宫论','申初一刻','XING_SIKU','late-print/derived'),
    Witness('《觀象叢報》1919','p19 (PDF zero-based 21)','卯初一刻','EXCERPT_1919','derivative_excerpt'),
    Witness('《觀象叢報》1919','p21 (PDF zero-based 23)','申初一刻','EXCERPT_1919','derivative_excerpt'),
    Witness('《觀象叢報》1919','p22 (PDF zero-based 24)','申初一刻','EXCERPT_1919','derivative_excerpt'),
)


def ingress_ke(boundary='10.0599', midnight='9.41244979', speed='1.006979'):
    """P96's formula, independently re-evaluated with all three source inputs."""
    b, n, v = map(D, (boundary, midnight, speed))
    if v <= 0 or b <= n:
        raise ValueError('source input out of domain')
    return D(100) * (b-n) / v


def conditional_hour(ke):
    """Uniform 100-ke day interpreted as 24 equal mean hours, as a negative control.

    This is NOT a proof of historical mean-solar day zero or ancient watches.
    """
    k = D(ke)
    if k < 0 or k >= 100:
        return {'status':'OUTSIDE_CIVIL_DAY'}
    hour = k * D(24) / D(100)
    # Conventional double-hour branch, assuming 子=23:00-01:00.
    index = (int((hour + D(1))//D(2)))%12
    branch = BRANCHES[index]
    return {'status':'CONDITIONAL_EVEN_100_KE_MAPPING',
            'equivalent_hours':str(hour),'hour_branch':branch,
            'source_calibration':'NOT_INDEPENDENTLY_LOCKED'}


def audit_time_variants():
    k=ingress_ke()
    approx=conditional_hour(k)
    source_tokens={x.time_label for x in READINGS}
    return {'status':'WITNESS_INTERNAL_CONFLICT',
            'date':'1599 己亥 秋正后十日 壬辰',
            'calculated_ke':str(k),
            'printed_ke':'64.2962',
            'printed_error_ke':str(k-D('64.2962')),
            'conditional_hour':approx,
            'witnesses':[dict(source=w.source,location=w.location,
                              time_label=w.time_label,family=w.family,
                              status=w.status) for w in READINGS],
            'distinct_hour_tokens':sorted(source_tokens),
            'historical_status':'TEXTUAL_IN_BOOK_AND_DERIVATIVE_EXCERPT_NOT_E3'}


def ganzhi(i):
    return STEMS[i%10]+BRANCHES[i%12]


def audit_day_variant():
    """Volume 65 later prints 壬申 at one position; its earlier paragraphs 壬辰.
    Date anchor and sexagenary recurrence falsify treating 壬申 as the same day.
    """
    a = (18+10)%60
    b = (18+70)%60
    wrong = next(i for i in range(60) if ganzhi(i)=='壬申')
    return {'book_anchor':'秋正大余18','after_10_index':a,'after_10_day':ganzhi(a),
            'after_70_index':b,'after_70_day':ganzhi(b),
            'later_vol65_variant':'壬申','later_variant_index':wrong,
            'status':'SEXAGENARY_NEGATIVE_CONTROL_LATER_VARIANT_REJECTED',
            'independent_calendar_verification':'NOT_PERFORMED'}


def first_boundary_controls():
    """P96 variants reproduced to prevent time-token emendation hiding number errors."""
    midnight = D('3.37954868')
    speed = D('1.047082')
    printed = D('39.9922')
    return {boundary: {'calc_ke':str(D(100)*(D(boundary)-midnight)/speed),
                       'error_vs_printed_ke':str(D(100)*(D(boundary)-midnight)/speed-printed)}
            for boundary in ('3.7985','3.7983','3.8043')}


def conditional_palace(solar_branch, hour_branch):
    """Reused P93 conditional formula; not a true astronomical ascendant."""
    if solar_branch not in BRANCHES or hour_branch not in BRANCHES:
        return None
    return BRANCHES[(BRANCHES.index(solar_branch)+3-BRANCHES.index(hour_branch))%12]


class P97Tests(unittest.TestCase):
    def test_ingress_book_number(self):
        self.assertLess(abs(ingress_ke()-D('64.2962')),D('0.0001'))

    def test_time_uniform_mapping(self):
        self.assertEqual(conditional_hour(ingress_ke())['hour_branch'],'申')

    def test_contradictory_1919_readings(self):
        v=[x.time_label for x in READINGS if x.family=='EXCERPT_1919']
        self.assertIn('卯初一刻',v)
        self.assertIn('申初一刻',v)

    def test_1919_not_independent_astronomy(self):
        self.assertEqual(len(set(x.family for x in READINGS)),2)
        self.assertTrue(all('E3' not in x.status for x in READINGS))

    def test_renshen_variant_fails_ganzhi(self):
        a=audit_day_variant()
        self.assertEqual((a['after_10_day'],a['after_70_day']),('壬辰','壬辰'))
        self.assertEqual((a['later_vol65_variant'],a['later_variant_index']),('壬申',8))

    def test_p96_39_9922_variant(self):
        a=first_boundary_controls()
        self.assertGreater(abs(D(a['3.7985']['error_vs_printed_ke'])), D('0.019'))
        self.assertLess(abs(D(a['3.7983']['error_vs_printed_ke'])), D('0.0001'))
        self.assertGreater(abs(D(a['3.8043']['error_vs_printed_ke'])), D('0.5'))

    def test_status_not_e3(self):
        self.assertIn('NOT_E3',audit_time_variants()['historical_status'])

    def test_hour_outside_domain(self):
        self.assertEqual(conditional_hour(-1)['status'],'OUTSIDE_CIVIL_DAY')
        self.assertEqual(conditional_hour(100)['status'],'OUTSIDE_CIVIL_DAY')

    def test_source_inputs_reject_bad_rate(self):
        with self.assertRaises(ValueError): ingress_ke(speed='0')
        with self.assertRaises(ValueError): ingress_ke(boundary='0')

    def test_conditional_natal_legs(self):
        self.assertEqual(conditional_palace('巳','午'),'寅')
        self.assertEqual(conditional_palace('辰','午'),'丑')
        self.assertIsNone(conditional_palace('?', '午'))


if __name__=='__main__':
    import sys
    if '--test' in sys.argv:
        unittest.main(argv=[sys.argv[0]],verbosity=2)
    else:
        print(json.dumps({'time':audit_time_variants(),
                          'day':audit_day_variant(),
                          'boundaries':first_boundary_controls(),
                          'conditional_palaces':{'author':'寅','rival':'丑'}},
                         ensure_ascii=False,indent=2))
