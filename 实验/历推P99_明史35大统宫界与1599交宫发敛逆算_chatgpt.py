#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P99: Cross-book Ming 《明史》 vol.35 zodiac boundary + 邢云路1599 quoted 《大统历》 daily solar data.

《明史》卷35：日躔十二次 '轸十度○七九七 入寿星辰在辰'; 发敛加时
日小余×12、万分换时、五千换初、千二百换刻.
https://zh.wikisource.org/wiki/明史/卷35
邢云路《古今律历考》卷43：'以大统推...秋正后九日辛卯酉正三刻入辰'
nightly 轸9.289665; fixed solar speed 1.00634.
https://zh.wikisource.org/wiki/古今律厯考_(四庫全書本)/卷43

The historical source for the boundary is a later Qing compilation (not a
contemporaneous, separately verified 1599 ephemeris). The daily inputs are
STILL quoted by the same Xing source. E3 astronomical independence fails.
"""
from decimal import Decimal, getcontext
from dataclasses import dataclass
import json
import unittest

getcontext().prec = 34
D = Decimal
BRANCHES='子丑寅卯辰巳午未申酉戌亥'
MINGSHI_DATONG_BOUNDARY = D('10.0797')
XING_QUOTED_DATONG_NIGHT = D('9.289665')
XING_QUOTED_DATONG_SPEED = D('1.00634')
XING_SELF_BOUNDARY = D('10.0599')
XING_SELF_NIGHT = D('9.41244979')
XING_SELF_SPEED = D('1.006979')

@dataclass(frozen=True)
class InputFrame:
    name: str
    boundary: Decimal
    night: Decimal
    speed: Decimal
    day_offset: int
    source_boundary: str
    source_daily: str

DATONG_CROSS_BOOK = InputFrame(
    'MINGSHI_BOUNDARY_PLUS_XING_QUOTES_DATONG_1599',
    MINGSHI_DATONG_BOUNDARY,XING_QUOTED_DATONG_NIGHT,
    XING_QUOTED_DATONG_SPEED,27,'MINGSHI_QING_COMPILATION',
    'XING_VOL43_QUOTATION')
XING_1599_SELF = InputFrame(
    'XING_1599_AUTHOR_COMPUTATION',
    XING_SELF_BOUNDARY,XING_SELF_NIGHT,XING_SELF_SPEED,
    28,'XING_VOL43','XING_VOL43')

def ingress_ke(frame):
    if not isinstance(frame,InputFrame):
        raise ValueError('source frame required')
    if frame.speed<=0 or frame.boundary<=frame.night:
        raise ValueError('invalid solar interval')
    k=D(100)*(frame.boundary-frame.night)/frame.speed
    if not D(0)<=k<D(100):
        raise ValueError('ingress not on this day')
    return k

def fa_lian_label(ke):
    """《明史》卷35发敛加时: 10000小余 *12 /10000 hour.
    For remainder>=5000, interpret following branch 初; else current 正.
    Ancient time annotation conditional on hundred-ke day; NOT UTC.
    """
    k=D(ke)
    if not 0<=k<100:
        raise ValueError('time out of day')
    q,r=divmod(k*D(1200),D(10000))
    i=int(q)
    if r>=D(5000):
        branch=BRANCHES[(i+1)%12]
        part='初'
        rem=r-D(5000)
    else:
        branch=BRANCHES[i]
        part='正'
        rem=r
    count=int(rem//D(1200))
    return {'text': f'{branch}{part}{"初一二三四"[count]}刻',
            'branch':branch,'part':part,'ke_index':count,
            'remainder':str(r),'condition':'HISTORICAL_FALIAN_100KE_NO_UTC'}

def inverse_boundary_for_you_zheng_san(night=XING_QUOTED_DATONG_NIGHT,speed=XING_QUOTED_DATONG_SPEED):
    """酉正三刻 is [78,79) ke in this specific 100-ke converter.
    Invert to permitted own-frame lodge boundary interval.
    """
    return {'lower_inclusive':night+speed*D('0.78'),
            'upper_exclusive':night+speed*D('0.79'),
            'time_ke_interval':'[78,79)'}

def mixed_epoch_negative():
    """Deliberately wrong frame for testing only, never recommended."""
    wrong=InputFrame('DO_NOT_USE_MIXED_XING_BOUNDARY_DATONG_DAILY',
                     XING_SELF_BOUNDARY,XING_QUOTED_DATONG_NIGHT,
                     XING_QUOTED_DATONG_SPEED,27,'XING_SELF_1599',
                     'XING_QUOTES_DATONG_1599')
    return {'status':'MIXED_FRAME_NEGATIVE_CONTROL_ONLY',
            'ke':str(ingress_ke(wrong)),
            'clock':fa_lian_label(ingress_ke(wrong))['text']}

def event_separation():
    """Autumn-zheng-based day counts: self 28 + fraction; rival 27 + fraction."""
    x= D(XING_1599_SELF.day_offset)+ingress_ke(XING_1599_SELF)/100
    d= D(DATONG_CROSS_BOOK.day_offset)+ingress_ke(DATONG_CROSS_BOOK)/100
    return {'delta_days':str(x-d),
            'delta_ke':str((x-d)*100),
            'delta_conditional_hours':str((x-d)*24),
            'x_date':'壬辰','d_date':'辛卯',
            'context':'BOTH_FALL_WITHIN_21H_NOT_AN_EXACT_24H_DIFFERENCE'}

def conditional_natal_at_renchen_noon():
    """Check at day 28 noon 50 ke; completely independent of predictor validity."""
    at=D(28)+D('0.5')
    author=D(XING_1599_SELF.day_offset)+ingress_ke(XING_1599_SELF)/100
    datong=D(DATONG_CROSS_BOOK.day_offset)+ingress_ke(DATONG_CROSS_BOOK)/100
    if not (datong<at<author):
        return {'status':'DATE_OR_CLOCK_INVALID'}
    h=BRANCHES.index('午')
    author_branch='巳'
    datong_branch='辰'
    return {
        'status':'SOURCE_CONDITIONAL_NATAL_SPLIT',
        'author':BRANCHES[(BRANCHES.index(author_branch)+3-h)%12],
        'datong':BRANCHES[(BRANCHES.index(datong_branch)+3-h)%12],
        'source_dependent':True
    }

def report():
    x=ingress_ke(XING_1599_SELF)
    d=ingress_ke(DATONG_CROSS_BOOK)
    inv=inverse_boundary_for_you_zheng_san()
    return {
      'datong_cross_book':{'ke':str(d),'fa_lian':fa_lian_label(d),
                           'source_boundary':'MINGSHI_NOT_OFFICIAL_1599_RAW_EPHEMERIS',
                           'source_daily':'XING_VOL43_RIVAL_QUOTATION'},
      'xing_self':{'ke':str(x),'fa_lian':fa_lian_label(x)},
      'inverse_boundary':{k:str(v) for k,v in inv.items()},
      'mixed_negative':mixed_epoch_negative(),
      'separation':event_separation(),
      'natal_condition':conditional_natal_at_renchen_noon(),
      'evidence_level':'E1_ARITHMETIC_E2_CROSS_TEXT_SOURCE_NOT_E3_INDEPENDENT_SKY'
    }

class P99Tests(unittest.TestCase):
    def test_datong_ke(self):
        self.assertLess(abs(ingress_ke(DATONG_CROSS_BOOK)-D('78.50577339666514')),D('0.00000001'))
    def test_datong_label(self):
        self.assertEqual(fa_lian_label(ingress_ke(DATONG_CROSS_BOOK))['text'],'酉正三刻')
    def test_xing_label(self):
        self.assertEqual(fa_lian_label(ingress_ke(XING_1599_SELF))['text'],'申初一刻')
    def test_xing_printed_ke(self):
        self.assertLess(abs(ingress_ke(XING_1599_SELF)-D('64.2962')),D('0.0001'))
    def test_inverse_boundary_contains_mingshi(self):
        inv=inverse_boundary_for_you_zheng_san()
        self.assertTrue(inv['lower_inclusive']<=MINGSHI_DATONG_BOUNDARY<inv['upper_exclusive'])
    def test_mixed_frame_fails_printed_clock(self):
        self.assertEqual(mixed_epoch_negative()['clock'],'酉正一刻')
        self.assertNotEqual(mixed_epoch_negative()['clock'],'酉正三刻')
    def test_exact_inverse_78_79(self):
        self.assertEqual(fa_lian_label(D('78'))['text'],'酉正三刻')
        self.assertNotEqual(fa_lian_label(D('79'))['text'],'酉正三刻')
    def test_separation_not_full_day(self):
        sep=D(event_separation()['delta_conditional_hours'])
        self.assertTrue(D('20')<sep<D('21'))
    def test_natal_two_legs(self):
        x=conditional_natal_at_renchen_noon()
        self.assertEqual(x['author'],'寅')
        self.assertEqual(x['datong'],'丑')
    def test_source_independence_still_blocked(self):
        self.assertIn('NOT_E3',report()['evidence_level'])
        self.assertEqual(DATONG_CROSS_BOOK.source_daily,'XING_VOL43_QUOTATION')
    def test_day_domain(self):
        with self.assertRaises(ValueError):
            fa_lian_label(D('100'))
        with self.assertRaises(ValueError):
            fa_lian_label(D('-0.01'))
    def test_missing_or_bad_frame_fails_closed(self):
        with self.assertRaises(ValueError):
            ingress_ke(None)
        with self.assertRaises(ValueError):
            ingress_ke(InputFrame('BAD',D('8'),D('9'),D('1'),27,'?','?'))

if __name__=='__main__':
    import sys
    if '--test' in sys.argv:
        unittest.main(argv=[sys.argv[0]],verbosity=2)
    else:
        print(json.dumps(report(),ensure_ascii=False,indent=2))
