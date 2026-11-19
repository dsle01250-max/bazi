#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P104: 1628 recorded 28-lodge widths, twelve 30-degree sign boundaries.

Historical sources (not independently checked 1628 original observatory paper):
- 《明史》卷25《天文志》 黄赤宫界/28宿宽：
  https://zh.wikisource.org/wiki/明史/卷25
- 《明史》卷37《回回历法》: 春分白羊戌, 96刻, 午正起命时
  https://zh.wikisource.org/wiki/明史/卷37
- 《五礼通考》观象授时 quotes these same tables; NOT a second observation:
  https://www.shidianguji.com/zh/book/SK0367/chapter/1lcuu0e5560b7

One full source family; fractions in these tables are 60 min/degree and
360°/circle. This must not replace older 365.25 old-degree Ming Datong.
The natal degree preservation step below is an explicitly UNATTESTED model.
"""
from dataclasses import dataclass
import json
import unittest

LODGES='角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 参 觜 井 鬼 柳 星 张 翼 轸'.split()
SIGNS='星纪 玄枵 娵訾 降娄 大梁 实沈 鹑首 鹑火 鹑尾 寿星 大火 析木'.split()
SIGN_BRANCHES='丑 子 亥 戌 酉 申 未 午 巳 辰 卯 寅'.split()
BRANCHES='子丑寅卯辰巳午未申酉戌亥'
# Source order is exactly the printed table: 参 before 觜. Do not silently
# substitute another star-catalogue order.
RED_WIDTHS='11:44 9:19 16:41 5:28 6:09 21:06 8:46 24:24 6:50 11:07 8:41 14:53 17:00 10:28 14:30 12:04 15:45 10:24 16:34 0:24 11:24 32:49 2:21 12:04 5:48 17:19 20:28 15:30'.split()
YELLOW_WIDTHS='10:35 10:40 17:54 4:46 7:33 15:36 9:20 23:51 7:41 11:39 9:59 20:07 15:41 13:16 11:29 13:00 13:01 8:29 13:58 1:21 11:33 30:25 5:30 16:06 8:23 18:04 17:00 13:03'.split()
RED_BOUNDARIES=list(zip('箕 斗 危 壁 娄 昴 觜 井 张 翼 亢 心'.split(),
                        '3:07 24:21 3:19 1:26 6:28 8:39 11:17 29:53 6:51 19:32 1:50 0:22'.split()))
YELLOW_BOUNDARIES=list(zip('箕 牛 危 室 娄 昴 觜 井 星 翼 亢 房'.split(),
                           '4:17 1:06 1:47 11:40 1:14 5:13 11:25 29:52 7:51 11:24 0:46 2:12'.split()))
CIRCLE=360*60
SIGN_WIDTH=30*60

def arcmin(v):
    a,b=map(int,v.split(':'))
    if a<0 or not 0<=b<60: raise ValueError('D:M expected, seconds or 100-part old degrees are not allowed')
    return a*60+b

def degree_label(n):
    return f'{n//60}:{n%60:02d}'

@dataclass(frozen=True)
class Frame:
    epoch: int
    axis: str
    widths: tuple
    boundaries: tuple
    unit: str='360_DEGREE_60_MINUTE'

RED=Frame(1628,'equatorial',tuple(RED_WIDTHS),tuple(RED_BOUNDARIES))
YELLOW=Frame(1628,'ecliptic',tuple(YELLOW_WIDTHS),tuple(YELLOW_BOUNDARIES))


def lodge_prefix(frame):
    if len(frame.widths)!=28 or len(LODGES)!=28: raise ValueError('incomplete lodges')
    out={}
    running=0
    for lod,width in zip(LODGES,frame.widths):
        out[lod]=running
        running+=arcmin(width)
    if running!=CIRCLE:raise ValueError(f'not a 360 degree table: {running}')
    return out


def locate(frame,star,degree):
    pos=lodge_prefix(frame)
    if star not in pos:raise ValueError('unknown lodge')
    n=arcmin(degree)
    i=LODGES.index(star)
    if n>=arcmin(frame.widths[i]):raise ValueError('lodge degree outside corresponding same-frame width')
    return pos[star]+n


def unlocate(frame,angle):
    if not 0<=angle<CIRCLE:raise ValueError('angle out of circle')
    running=0
    for star,width in zip(LODGES,frame.widths):
        end=running+arcmin(width)
        if running<=angle<end:return star,degree_label(angle-running)
        running=end
    raise AssertionError('360 degree closure failed')


def boundary_positions(frame,boundaries=None):
    bs=frame.boundaries if boundaries is None else boundaries
    if len(bs)!=12:raise ValueError('12 boundaries required')
    return [locate(frame,star,degree) for star,degree in bs]


def gap_report(frame,boundaries=None):
    p=boundary_positions(frame,boundaries)
    gaps=[(p[(i+1)%12]-p[i])%CIRCLE for i in range(12)]
    return {'axis':frame.axis,'epoch':frame.epoch,'total_arcmin':sum(map(arcmin,frame.widths)),
            'gaps_arcmin':gaps,'exact_30_degree_gaps':sum(x==SIGN_WIDTH for x in gaps),
            'all_exact':all(x==SIGN_WIDTH for x in gaps)}


def reconstruct_from_winter_anchor(frame,star,degree):
    """Generate all 12 textual boundaries from one seasonal origin and same-frame
    28-lodge widths. Does NOT infer the winter anchor from sky observations.
    """
    origin=locate(frame,star,degree)
    return [unlocate(frame,(origin+SIGN_WIDTH*i)%CIRCLE) for i in range(12)]


def forced_mixed_frame_diagnostic(frame,foreign_boundaries):
    """Counterfactual-only negative. Never create usable historical positions.
    Some foreign lodge positions exceed the receiving frame's lodge widths;
    they are invalid before even checking 30-degree arithmetic.
    """
    pref=lodge_prefix(frame)
    invalid=[f'{star}{degree}' for star,degree in foreign_boundaries
             if arcmin(degree)>=arcmin(frame.widths[LODGES.index(star)])]
    forced=[pref[star]+arcmin(degree) for star,degree in foreign_boundaries]
    gaps=[(forced[(i+1)%12]-forced[i])%CIRCLE for i in range(12)]
    return {'status':'INVALID_CROSS_AXIS_AND_EPOCH_FORCED_ARITHMETIC_ONLY',
        'invalid_lodge_cells':invalid, 'forced_exact_30_degree_gaps':sum(x==SIGN_WIDTH for x in gaps),
        'forced_gaps_arcmin':gaps}


def classify(frame,star,degree):
    pos=locate(frame,star,degree)
    origin=boundary_positions(frame)[0]
    delta=(pos-origin)%CIRCLE
    idx,offset=divmod(delta,SIGN_WIDTH)
    return {'status':'COMPLETE_SOURCE_TABLE_1628_CONDITIONAL_COORDINATE',
      'sign':SIGNS[idx],'traditional_branch':SIGN_BRANCHES[idx],
      'sign_index_from_winter':idx,'offset_arcmin':offset,
      'offset_degree_minute':degree_label(offset),'axis':frame.axis}


def shift_same_sign_offset(frame,star,degree,hour_branch):
    """Explicit UNATTESTED candidate, NOT a recovered historical natal degree.
    Only the palace formula M=(A+3-h)%12 is source attested in earlier P90.
    The continuous within-palace offset is here transferred by ASSUMPTION.
    """
    info=classify(frame,star,degree)
    if hour_branch not in BRANCHES:raise ValueError('birth-hour branch required')
    natal_idx=(BRANCHES.index(info['traditional_branch'])+3-BRANCHES.index(hour_branch))%12
    natal_branch=BRANCHES[natal_idx]
    target_idx=SIGN_BRANCHES.index(natal_branch)
    target=(boundary_positions(frame)[0]+target_idx*SIGN_WIDTH+info['offset_arcmin'])%CIRCLE
    lodge,degree_label_value=unlocate(frame,target)
    return {'status':'UNATTESTED_WITHIN_SIGN_OFFSET_TRANSFER_EXPERIMENT',
      'birth_hour':hour_branch,'solar':info,'natal_palace':natal_branch,
      'mapped_sign':SIGNS[target_idx], 'conditional_natal_lodge':lodge,
      'conditional_natal_degree':degree_label_value,'historical_degree_E3':'BLOCKED'}


def guard_same_epoch_and_axis(frame,day_source):
    if frame.epoch!=day_source.epoch or frame.axis!=day_source.axis or frame.unit!=day_source.unit:
        return 'SOURCE_FRAME_MISMATCH_BLOCKED'
    return 'SOURCE_FIELDS_MATCHED_NOT_INDEPENDENTLY_VERIFIED'


def report():
    return {'self':{'red':gap_report(RED),'yellow':gap_report(YELLOW)},
        'reconstruct_from_winter':{'yellow_matches_12':reconstruct_from_winter_anchor(YELLOW,*YELLOW.boundaries[0])==list(YELLOW.boundaries),
                                   'red_matches_12':reconstruct_from_winter_anchor(RED,*RED.boundaries[0])==list(RED.boundaries)},
        'mixed_negative':{'red_boundaries_in_yellow':forced_mixed_frame_diagnostic(YELLOW,RED.boundaries),
            'yellow_boundaries_in_red':forced_mixed_frame_diagnostic(RED,YELLOW.boundaries)},
        '12_solar_ingresses':[
          {'sign':name,'branch':branch, 'ecliptic_lodge':star,'ecliptic_degree':degree}
          for name,branch,(star,degree) in zip(SIGNS,SIGN_BRANCHES,YELLOW.boundaries)],
        'synthetic_degree_demo':shift_same_sign_offset(YELLOW,'箕','5:17','午'),
        'same_epoch_1628':guard_same_epoch_and_axis(YELLOW,YELLOW),
        'ming1599_block':guard_same_epoch_and_axis(YELLOW,Frame(1599,'ecliptic',tuple(YELLOW_WIDTHS),tuple(YELLOW_BOUNDARIES))),
        'evidence':'E1_24_OF_24_30DEG_SOURCE_INTERNAL_E2_RETROSPECTIVE_TEXT_E3_EXTERNAL_ASTRO_NOT_RUN'}

class P104Tests(unittest.TestCase):
    def test_length_28(self):self.assertEqual(len(LODGES),28)
    def test_source_order_unusual_not_corrected(self):self.assertEqual(LODGES[19:21],['参','觜'])
    def test_12_signs(self):self.assertEqual(len(SIGNS),12)
    def test_12_branches(self):self.assertEqual(len(set(SIGN_BRANCHES)),12)
    def test_total_yellow_360(self):self.assertEqual(sum(map(arcmin,YELLOW.widths)),CIRCLE)
    def test_total_red_360(self):self.assertEqual(sum(map(arcmin,RED.widths)),CIRCLE)
    def test_yellow_gaps(self):self.assertEqual(gap_report(YELLOW)['exact_30_degree_gaps'],12)
    def test_red_gaps(self):self.assertEqual(gap_report(RED)['exact_30_degree_gaps'],12)
    def test_generate_yellow_12_from_one_winter(self):
        self.assertEqual(reconstruct_from_winter_anchor(YELLOW,*YELLOW.boundaries[0]),list(YELLOW.boundaries))
    def test_generate_red_12_from_one_winter(self):
        self.assertEqual(reconstruct_from_winter_anchor(RED,*RED.boundaries[0]),list(RED.boundaries))
    def test_winter_anchor_one_minute_changes_every_boundary(self):
        generated=reconstruct_from_winter_anchor(YELLOW,'箕','4:18')
        self.assertTrue(all(a!=b for a,b in zip(generated,YELLOW.boundaries)))
        self.assertEqual(generated[0],('箕','4:18'))
    def test_cross_yellow_red_negative(self):self.assertEqual(forced_mixed_frame_diagnostic(YELLOW,RED.boundaries)['forced_exact_30_degree_gaps'],0)
    def test_cross_red_yellow_negative(self):self.assertEqual(forced_mixed_frame_diagnostic(RED,YELLOW.boundaries)['forced_exact_30_degree_gaps'],0)
    def test_first_yellow_step(self):
        self.assertEqual((arcmin('9:20')-arcmin('4:17'))+arcmin('23:51')+arcmin('1:06'),1800)
    def test_first_red_step(self):
        self.assertEqual((arcmin('8:46')-arcmin('3:07'))+arcmin('24:21'),1800)
    def test_boundary_roundtrip(self):
        for f in (RED,YELLOW):
            self.assertEqual([unlocate(f,p) for p in boundary_positions(f)],list(f.boundaries))
    def test_winter_chou(self):self.assertEqual(classify(YELLOW,'箕','4:17')['traditional_branch'],'丑')
    def test_spring_xu(self):self.assertEqual(classify(YELLOW,'室','11:40')['traditional_branch'],'戌')
    def test_summer_wei(self):self.assertEqual(classify(YELLOW,'觜','11:25')['traditional_branch'],'未')
    def test_autumn_chen(self):self.assertEqual(classify(YELLOW,'翼','11:24')['traditional_branch'],'辰')
    def test_finite_domain_first_minute(self):
        self.assertEqual(classify(YELLOW,'箕','4:18')['offset_arcmin'],1)
    def test_synthetic_1deg_solar(self):
        self.assertEqual(classify(YELLOW,'箕','5:17')['offset_arcmin'],60)
    def test_synthetic_natal_model_explicitly_blocked(self):
        x=shift_same_sign_offset(YELLOW,'箕','5:17','午')
        self.assertEqual((x['natal_palace'],x['mapped_sign'],x['conditional_natal_lodge'],x['conditional_natal_degree']),('戌','降娄','室','12:40'))
        self.assertEqual(x['historical_degree_E3'],'BLOCKED')
    def test_1628_epoch_block_1599(self):
        bad=Frame(1599,'ecliptic',tuple(YELLOW_WIDTHS),tuple(YELLOW_BOUNDARIES))
        self.assertEqual(guard_same_epoch_and_axis(YELLOW,bad),'SOURCE_FRAME_MISMATCH_BLOCKED')
    def test_axis_block(self):self.assertEqual(guard_same_epoch_and_axis(RED,YELLOW),'SOURCE_FRAME_MISMATCH_BLOCKED')
    def test_bad_degree(self):
        with self.assertRaises(ValueError):locate(YELLOW,'箕','9:20')
    def test_bad_rounding(self):
        with self.assertRaises(ValueError):arcmin('2:70')
    def test_mixed_entries_invalid_before_arithmetic(self):
        self.assertGreater(len(forced_mixed_frame_diagnostic(YELLOW,RED.boundaries)['invalid_lodge_cells']),0)
        self.assertGreater(len(forced_mixed_frame_diagnostic(RED,YELLOW.boundaries)['invalid_lodge_cells']),0)
    def test_e3_not_run(self):self.assertIn('E3_EXTERNAL_ASTRO_NOT_RUN',report()['evidence'])

if __name__=='__main__':
    import sys
    if '--test' in sys.argv: unittest.main(argv=[sys.argv[0]],verbosity=2)
    else:print(json.dumps(report(),ensure_ascii=False,indent=2))
