#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P96: dated 1599 Sun-ingress arithmetic and its natal-palace consequence.

Historical witness (NOT independent blind data): Xing Yunlu, Gujin Lüli Kao,
vol.43 (12 worked ingress examples), vol.65 (one natal-palace comparison).
Wikisource vol.43:
https://zh.wikisource.org/wiki/古今律厯考_(四庫全書本)/卷43
Wikisource vol.65:
https://zh.wikisource.org/wiki/古今律厯考_(四庫全書本)/卷65
A scanned printed reprint (vol.43, pages ca. 721-730) is at
https://upload.wikimedia.org/wikipedia/commons/1/18/NLC511-023031404025843-33789_古今律歷考_八.pdf

All old degrees and solar speeds were copied from the 1599 text and must NOT
be replaced by the separately frozen P48 Wanli 1594 boundaries. This program
reproduces IN-BOOK arithmetic, not absolute astronomical E3 verification.
"""

from dataclasses import dataclass
from decimal import Decimal, getcontext
import json
import sys
import unittest

getcontext().prec = 34
D = Decimal
FRAME = 'XING_YUNLU_1599_SHOUSHI_DERIVED_YELLOW_LODGE'
BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
STEMS = '甲乙丙丁戊己庚辛壬癸'
BOOK_ARITHMETIC_TOLERANCE_KE = D('0.0001')


@dataclass(frozen=True)
class BookIngress:
    section: str
    new_branch: str
    lodge: str
    boundary_old_du: str
    midnight_old_du: str
    fixed_daily_speed_old_du: str
    printed_ke: str
    source_ganzhi: str
    anchor: str
    anchor_day_index: int
    days_after_anchor: int
    printed_hour_label: str


# Boundary, midnight solar lodge-degree, 1-day fixed solar motion, and printed
# 100-ke time as stated in vol.43. Raw numbers are intentionally retained.
# In particular FIRST boundary=3.7985 conflicts with its printed numerator;
# the separate accumulated boundary elsewhere in the book implies 3.7983.
# This variant is NOT silently substituted here.
BOOK_1599 = (
    BookIngress('星纪','丑','斗','3.7985','3.37954868','1.047082','39.9922','甲寅','冬正',42,8,'巳初二刻'),
    BookIngress('玄枵','子','女','2.0891','1.881101','1.032134','20.1523','壬午','冬正',42,36,'寅正三刻'),
    BookIngress('娵訾','亥','危','12.801','12.21788786','1.014501','57.4777','壬子','冬正',42,66,'未初三刻'),
    BookIngress('降娄','戌','奎','1.7731','1.62837758','0.993273','14.5702','乙酉','春正',10,11,'寅初二刻'),
    BookIngress('大梁','酉','胃','3.697','2.91010554','0.975681','80.6507','丁巳','春正',10,43,'戌初一刻'),
    BookIngress('实沈','申','毕','6.8047','6.46146372','0.960222','35.7455','戊子','春正',10,74,'辰正二刻'),
    BookIngress('鹑首','未','井','8.3575','7.53172934','0.95511','86.4581','丁巳','夏正',44,9,'戌正三刻'),
    BookIngress('鹑火','午','柳','3.9094','3.02395214','0.970017','91.2816','丁亥','夏正',44,39,'亥初三刻'),
    BookIngress('鹑尾','巳','张','15.4348','14.77253146','0.987038','67.0965','己未','夏正',44,71,'申正初刻'),
    BookIngress('寿星','辰','轸','10.0599','9.41244979','1.006979','64.2962','壬辰','秋正',18,10,'申初一刻'),
    BookIngress('大火','卯','氐','1.1314','1.08683731','1.026443','4.3414','甲子','秋正',18,42,'丑初初刻'),
    BookIngress('析木','寅','尾','2.9791','2.21447253','1.041911','73.3870','壬辰','秋正',18,70,'酉初二刻'),
)


def ganzhi(idx):
    return STEMS[idx % 10] + BRANCHES[idx % 12]


def ingress(book, frame=FRAME):
    """Ancient printed equation t_ke=100*(boundary-midnight)/daily_motion.

    There is NO automatic modern hour, UTC JDN, or 1594 position conversion.
    """
    if frame != FRAME:
        return {'status':'FRAME_EPOCH_MISMATCH', 'ke':None,
                'reason':'1599 source numerical data cannot be interpreted in another historical yellow-lodge frame'}
    if not isinstance(book, BookIngress):
        return {'status':'INVALID_RECORD', 'ke':None}
    bound, night, motion, stated = map(D, (book.boundary_old_du,
                         book.midnight_old_du,book.fixed_daily_speed_old_du,book.printed_ke))
    if not (motion > 0 and bound > night and D(0) <= stated < 100):
        return {'status':'INVALID_SOURCE_DOMAIN', 'ke':None}
    crossing = D(100)*(bound-night)/motion
    if not 0 <= crossing < 100:
        return {'status':'CROSSING_OUTSIDE_THIS_DAY', 'ke':str(crossing)}
    err = crossing - stated
    return {'status':'IN_BOOK_NUMERIC_PASS' if abs(err) < BOOK_ARITHMETIC_TOLERANCE_KE
            else 'IN_BOOK_NUMERIC_CONFLICT',
            'section':book.section, 'new_branch':book.new_branch,
            'lodge':book.lodge, 'calculated_ke':str(crossing),
            'printed_ke':str(stated), 'delta_ke':str(err),
            'day_ganzhi':book.source_ganzhi, 'source_time_label':book.printed_hour_label,
            'epistemic_level':'E1_IN_BOOK_NOT_INDEPENDENT_E3',
            'solar_frame':FRAME}


def first_entry_variant():
    """Explicit 斗3.7983 alternate implied by the book's own 宫界积度.

    Same printed book: 斗13.3683 minus 箕9.57 => 斗3.7983.
    It is an EXPLANATORY VARIANT, not proven correction to the witness.
    """
    b = BOOK_1599[0]
    implied = D('13.3683') - D('9.57')
    assert implied == D('3.7983')
    alternative_ke = D(100)*(implied-D(b.midnight_old_du))/D(b.fixed_daily_speed_old_du)
    return {'status':'ALTERNATIVE_INTERNAL_READING_NOT_EMENDED',
            'book_written_boundary':'3.7985', 'accumulation_implies':str(implied),
            'book_written_ke':b.printed_ke,'alternative_calculated_ke':str(alternative_ke),
            'alternative_error_ke':str(alternative_ke-D(b.printed_ke)),
            'reason':'book has non-identical boundary tokens; independent image/version collation needed'}


def palace_from_hour(solar_branch, hour_branch):
    """P93 textual rule, replicated here for in-book cross-volume regression.

    Not a real ascendant and not proof all traditions apply the same rule.
    """
    if solar_branch not in BRANCHES or hour_branch not in BRANCHES:
        return {'status':'MISSING_OR_INVALID_BRANCH', 'palace':None}
    m=(BRANCHES.index(solar_branch)+3-BRANCHES.index(hour_branch))%12
    return {'status':'CONDITIONAL_TEXTUAL_P93_RULE', 'palace':BRANCHES[m]}


def dated_natal_1599():
    """Vol.65 '壬辰午时' two SOLAR-PALACE paths compared by Xing Yunlu.

    Authors 1599 ingress at 壬辰日申初一刻; at 壬辰午时 still previous
    巳宫. Rival 大统 earlier on 辛卯日酉正三刻 -> already 辰 at 壬辰午时.
    This is a source-internal functional case, not an E3 independent test.
    """
    local_noon_in_ke = D('50')
    entering = D(BOOK_1599[9].printed_ke)
    assert local_noon_in_ke < entering
    new = palace_from_hour('巳','午')
    rival = palace_from_hour('辰','午')
    return {'source_year':'1599_己亥', 'date_label':'秋正后十日_壬辰',
            'test_time_label':'午时', 'author_entering_辰_at_ke':str(entering),
            'author_at_noon':{'solar_branch':'巳', 'natal_palace':new['palace'],
                              'book_planet_lord':'木'},
            'rival_Datong_at_noon':{'solar_branch':'辰','natal_palace':rival['palace'],
                                   'book_planet_lord':'土'},
            'date_shift':'大统书说辛卯日酉正三刻较早入辰',
            'epistemic_level':'E1_E2_CROSS_VOLUME_SAME_AUTHOR_NOT_E3'}


class TestBook1599(unittest.TestCase):
    def test_twelve_distinct_sections_and_branches(self):
        self.assertEqual(len(BOOK_1599),12)
        self.assertEqual(len({r.section for r in BOOK_1599}),12)
        self.assertEqual(len({r.new_branch for r in BOOK_1599}),12)

    def test_all_day_motion_and_crossing_in_domain(self):
        for b in BOOK_1599:
            t=D(ingress(b)['calculated_ke'])
            self.assertTrue(D(0)<=t<D(100),b.section)

    def test_eleven_pass_one_source_discrepancy_not_hidden(self):
        rs=[ingress(r) for r in BOOK_1599]
        self.assertEqual(sum(r['status']=='IN_BOOK_NUMERIC_PASS' for r in rs),11)
        self.assertEqual([r['section'] for r in rs if r['status']!='IN_BOOK_NUMERIC_PASS'],['星纪'])
        self.assertTrue(D(rs[0]['delta_ke'])>D('0.019') and D(rs[0]['delta_ke'])<D('0.02'))

    def test_alternative_first_boundary_is_separate_witness_hypothesis(self):
        v=first_entry_variant()
        self.assertEqual(v['accumulation_implies'],'3.7983')
        self.assertLess(abs(D(v['alternative_error_ke'])),BOOK_ARITHMETIC_TOLERANCE_KE)
        self.assertNotEqual(v['book_written_boundary'],v['accumulation_implies'])

    def test_original_printed_day_ganzhi_all_twelve(self):
        for b in BOOK_1599:
            self.assertEqual(ganzhi(b.anchor_day_index+b.days_after_anchor),b.source_ganzhi,
                             (b.section,b.anchor,b.anchor_day_index,b.days_after_anchor))

    def test_autumn_ten_plus_eighteen_is_twenty_eight(self):
        self.assertEqual(18+10,28)
        self.assertEqual(ganzhi(28),'壬辰')
        self.assertEqual(ganzhi(27),'辛卯')
        # A 27 vs 28 in some electronic reprints is an unresolved textual
        # difference, NOT evidence the actual old cyclical day was 辛卯.

    def test_autumn_ten_and_seventy_same_cycle_day(self):
        self.assertEqual(ganzhi(18+10),ganzhi(18+70))
        self.assertEqual(ganzhi(18+70),'壬辰')

    def test_historical_natal_branches_match_vol65(self):
        d=dated_natal_1599()
        self.assertEqual(d['author_at_noon']['natal_palace'],'寅')
        self.assertEqual(d['rival_Datong_at_noon']['natal_palace'],'丑')
        self.assertEqual(d['author_at_noon']['book_planet_lord'],'木')
        self.assertEqual(d['rival_Datong_at_noon']['book_planet_lord'],'土')

    def test_before_and_after_incident_not_midnight_switch(self):
        self.assertLess(D('50'),D(BOOK_1599[9].printed_ke))
        self.assertGreater(D('75'),D(BOOK_1599[9].printed_ke))
        self.assertEqual(palace_from_hour('巳','午')['palace'],'寅')
        self.assertEqual(palace_from_hour('辰','午')['palace'],'丑')

    def test_wrong_epoch_fails_closed(self):
        self.assertEqual(ingress(BOOK_1599[9],frame='1594')['status'],'FRAME_EPOCH_MISMATCH')
        self.assertIsNone(ingress(BOOK_1599[9],frame='1594')['ke'])

    def test_negative_no_absolute_JDN_or_modern_sun(self):
        d=dated_natal_1599()
        self.assertNotIn('JD_UT',d)
        self.assertNotIn('modern_tropical_solar_longitude',d)

    def test_precision_report_is_source_local(self):
        for b in BOOK_1599:
            r=ingress(b)
            self.assertIn('E1_IN_BOOK',r['epistemic_level'])
            self.assertNotEqual(r['epistemic_level'],'E3_INDEPENDENT_BLIND')


def main():
    if '--test' in sys.argv:
        unittest.main(argv=[sys.argv[0]],verbosity=2)
        return
    for b in BOOK_1599:
        result=ingress(b)
        print(json.dumps(result,ensure_ascii=False))
    print('FIRST_BOUNDARY_VARIANT:',json.dumps(first_entry_variant(),ensure_ascii=False))
    print('DATED_NATAL:',json.dumps(dated_natal_1599(),ensure_ascii=False))
    print('IMPORTANT: 12 source cases, 11 numeric PASS, one variant; NOT E3 holdout.')

if __name__=='__main__':
    main()
