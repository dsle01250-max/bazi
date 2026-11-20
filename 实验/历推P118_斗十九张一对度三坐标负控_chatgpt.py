#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P118: independent book example 斗十九->張一 and the ambiguity of 對度.
No person-specific destiny reading. No mixing old (365.25) and western
(360/60) coordinates; later 1628 frames are NEGATIVE CONTROLS ONLY.
Sources: 《星學大成》四庫本卷01〈約二十八宿度數歌/過宮歌〉, 卷06〈太陽在斗十九〉
https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷01
https://zh.wikisource.org/wiki/星學大成_(四庫全書本)/卷06
Historical 1628 widths: 《明史》卷25, reused exact inputs from P104.
"""
from decimal import Decimal as D
import json
import unittest

BRANCHES = '子丑寅卯辰巳午未申酉戌亥'
LODGES = '角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 参 觜 井 鬼 柳 星 张 翼 轸'.split()
WIDTHS_1628_RED = '11:44 9:19 16:41 5:28 6:09 21:06 8:46 24:24 6:50 11:07 8:41 14:53 17:00 10:28 14:30 12:04 15:45 10:24 16:34 0:24 11:24 32:49 2:21 12:04 5:48 17:19 20:28 15:30'.split()
WIDTHS_1628_YELLOW = '10:35 10:40 17:54 4:46 7:33 15:36 9:20 23:51 7:41 11:39 9:59 20:07 15:41 13:16 11:29 13:00 13:01 8:29 13:58 1:21 11:33 30:25 5:30 16:06 8:23 18:04 17:00 13:03'.split()
# Only the arc from 張一 forward through 翼/軫/角/亢/氐/房/心/尾/箕 to 斗十九 is
# used. These are approximate widths from the *same* book 卷一 '約...歌':
# 張19, 翼19, 軫18.5, 角13, 亢9, 氐16, 房5, 心5, 尾17, 箕10.
# The total approximate verse is not a self-contained exact table and
# cannot be silently treated as one calendar epoch's 365.25 exact ephemeris.
OLD_APPROX_SHORT_ARC = [('张', D(19)-D(1)), ('翼', D(19)),
                      ('轸', D('18.5')), ('角', D(13)), ('亢', D(9)),
                      ('氐', D(16)), ('房', D(5)), ('心', D(5)),
                      ('尾', D(17)), ('箕', D(10)), ('斗', D(19))]
CASE = {'source_text':'《星學大成》卷六',
        'sun_star':'斗', 'sun_degree':19,
        'recorded_target_star':'张','recorded_target_degree':1,
        'operation_literal':'對度', 'recorded_birth_hour':None,
        'birth_year':None,'birth_month':None,'birth_day':None,
        'birth_place':None,'real_natal_chart_verified':False}
# Book 卷一 '約二十八宿過宮' says 斗三度兮丑中陳; 張十四巳.
# So 斗十九 is in 丑, 張一 before 巳 boundary is in 午, on that specific book verse.
SOURCE_HOUSE='丑'
TARGET_HOUSE='午'

def minutes(dm):
    a,b=dm.split(':')
    return int(a)*60 + int(b)

def lodge_pos(widths,star,degree_min):
    if len(widths)!=28 or len(LODGES)!=28: raise ValueError('incomplete 28 lodges')
    if star not in LODGES: raise ValueError('unknown lodge')
    k=LODGES.index(star)
    n=sum(map(minutes,widths[:k]))+degree_min
    if not (0<=degree_min<minutes(widths[k])):raise ValueError('degree outside lodge')
    if sum(map(minutes,widths))!=21600:raise ValueError('not 360 frame')
    return n

def arc_1628(frame):
    widths={'red':WIDTHS_1628_RED,'yellow':WIDTHS_1628_YELLOW}[frame]
    sun=lodge_pos(widths,'斗',19*60)
    target=lodge_pos(widths,'张',60)
    return {'forward_arcmin':(target-sun)%21600,
            'reverse_arcmin':(sun-target)%21600,
            'sun_pos_arcmin':sun,
            'target_pos_arcmin':target}

def unlocate(widths,pos):
    if not 0<=pos<21600:raise ValueError('longitude not in 360°')
    offset=pos
    for star,w in zip(LODGES,widths):
        n=minutes(w)
        if offset<n:return (star,offset//60,offset%60)
        offset-=n
    raise AssertionError('bad full table')

def if_opposition_180(frame):
    widths={'red':WIDTHS_1628_RED,'yellow':WIDTHS_1628_YELLOW}[frame]
    x=arc_1628(frame)['sun_pos_arcmin']
    return unlocate(widths,(x+180*60)%21600)

def old_approx_reverse_arc():
    return sum((x[1] for x in OLD_APPROX_SHORT_ARC),D(0))

def old_half_circumference():
    # Common classical quarter-day convention, not the disputed 卷一 20分50秒 reading.
    return D('365.25')/2

def textual_half_if_365_20_50_hundredths():
    # What the literal 卷一 passage would mean IF 1度=100分, 1分=100秒.
    # Textual numeral and original ink still need a separate palaeographic check.
    return (D(365)+D(20)/100+D(50)/10000)/2

def conditional_hour(solar_house,target_house):
    if solar_house not in BRANCHES or target_house not in BRANCHES:
        raise ValueError('invalid branch')
    s,t=BRANCHES.index(solar_house),BRANCHES.index(target_house)
    return BRANCHES[(s+3-t)%12]

def all_hour_targets(solar_house):
    return [BRANCHES[(BRANCHES.index(solar_house)+3-h)%12] for h in range(12)]

def eligibility():
    return {'solar_degree_given':True,'target_mingdu_given':True,
            'birth_hour_in_original':False,
            'same_textbook_mingdu_transfer_operator_as_P117':False,
            'same_epoch_complete_width_table':False,
            'can_test_P117_two_case_fitted_borders':False,
            'can_test_180_as_hypothesis_with_later_1628_frames':True,
            'not_a_full_E3_natal_chart':True,
            'genuine_P117_holdout':False}

def report():
    return {'case':CASE,
            'textual_houses_from_book_old_palace_verse':{'sun':SOURCE_HOUSE,'target':TARGET_HOUSE},
            'old_approx_reverse_arc_degrees':str(old_approx_reverse_arc()),
            'old_approx_half_circle_degrees':str(old_half_circumference()),
            'literal_365d20m50s_if_hundredths_half':str(textual_half_if_365_20_50_hundredths()),
            'old_approx_difference_from_half_degrees':str(old_half_circumference()-old_approx_reverse_arc()),
            'later_1628_red_short_arc_arcmin':arc_1628('red')['reverse_arcmin'],
            'later_1628_yellow_short_arc_arcmin':arc_1628('yellow')['reverse_arcmin'],
            'later_1628_red_if_true_180_target':if_opposition_180('red'),
            'later_1628_yellow_if_true_180_target':if_opposition_180('yellow'),
            'P112_birth_hour_required_conditionally':conditional_hour(SOURCE_HOUSE,TARGET_HOUSE),
            'P112_hour_actually_attested':False,
            'P117_free_parameters_changed':False,
            'holdout_eligibility':eligibility(),
            'original_folio_checked':False,
            'remote_CI':'NOT_RUN',
            'provenance_note':'Approx old lodge widths and later 1628 frames are incompatible; no old precise 180 test'}
class P118Tests(unittest.TestCase):
    def test_star_order_28(self):self.assertEqual(len(LODGES),28)
    def test_later_red_full_circle(self):self.assertEqual(sum(map(minutes,WIDTHS_1628_RED)),21600)
    def test_later_yellow_full_circle(self):self.assertEqual(sum(map(minutes,WIDTHS_1628_YELLOW)),21600)
    def test_text_book_sun_degree(self):self.assertEqual(CASE['sun_degree'],19)
    def test_text_target(self):self.assertEqual((CASE['recorded_target_star'],CASE['recorded_target_degree']),('张',1))
    def test_book_operation_is_duidu(self):self.assertEqual(CASE['operation_literal'],'對度')
    def test_no_birth_hour(self):self.assertIsNone(CASE['recorded_birth_hour'])
    def test_no_birth_year(self):self.assertIsNone(CASE['birth_year'])
    def test_no_birthplace(self):self.assertIsNone(CASE['birth_place'])
    def test_sun_house_old(self):self.assertEqual(SOURCE_HOUSE,'丑')
    def test_target_house_old(self):self.assertEqual(TARGET_HOUSE,'午')
    def test_conditional_hour_is_xu(self):self.assertEqual(conditional_hour('丑','午'),'戌')
    def test_different_hours_different_targets(self):self.assertEqual(len(set(all_hour_targets('丑'))),12)
    def test_approx_arc(self):self.assertEqual(old_approx_reverse_arc(),D('149.5'))
    def test_approx_half(self):self.assertEqual(old_half_circumference(),D('182.625'))
    def test_approx_180_not_match(self):self.assertEqual(old_half_circumference()-old_approx_reverse_arc(),D('33.125'))
    def test_literal_if_hundredths_half(self):self.assertEqual(textual_half_if_365_20_50_hundredths(),D('182.6025'))
    def test_both_half_conventions_far_from_short_arc(self):self.assertGreater(textual_half_if_365_20_50_hundredths()-old_approx_reverse_arc(),D(33))
    def test_1628_red_arc(self):self.assertEqual(arc_1628('red')['reverse_arcmin'],150*60+30)
    def test_1628_yellow_arc(self):self.assertEqual(arc_1628('yellow')['reverse_arcmin'],142*60+31)
    def test_later_red_true_opposite_not_zhang(self):self.assertEqual(if_opposition_180('red'),('井',24,32))
    def test_later_yellow_true_opposite_not_zhang(self):self.assertEqual(if_opposition_180('yellow'),('井',23,55))
    def test_later_red_forward_and_reverse_close(self):self.assertEqual(arc_1628('red')['reverse_arcmin']+arc_1628('red')['forward_arcmin'],21600)
    def test_later_yellow_forward_and_reverse_close(self):self.assertEqual(arc_1628('yellow')['reverse_arcmin']+arc_1628('yellow')['forward_arcmin'],21600)
    def test_not_P117_holdout(self):self.assertFalse(eligibility()['genuine_P117_holdout'])
    def test_no_same_version_full_widths(self):self.assertFalse(eligibility()['same_epoch_complete_width_table'])
    def test_no_fitted_palace_border_use(self):self.assertFalse(eligibility()['can_test_P117_two_case_fitted_borders'])
    def test_original_not_checked(self):self.assertFalse(report()['original_folio_checked'])
    def test_not_E3(self):self.assertTrue(eligibility()['not_a_full_E3_natal_chart'])
    def test_P117_not_changed(self):self.assertFalse(report()['P117_free_parameters_changed'])
    def test_no_CI(self):self.assertEqual(report()['remote_CI'],'NOT_RUN')
    def test_bad_star(self):
        with self.assertRaises(ValueError):lodge_pos(WIDTHS_1628_RED,'?',60)
    def test_bad_house(self):
        with self.assertRaises(ValueError):conditional_hour('辰','?')
    def test_json(self):self.assertIn('holdout_eligibility',json.loads(json.dumps(report(),ensure_ascii=False)))
if __name__=='__main__':
    import sys
    if '--test' in sys.argv: unittest.main(argv=[sys.argv[0]],verbosity=1)
    else:print(json.dumps(report(),ensure_ascii=False,indent=2))
