#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P106: 1628 western ecliptic mansion-width table vs 1684 Qing star-table OCR.

1628 historical table: 《明史》卷25 https://zh.wikisource.org/wiki/明史/卷25
1684 original scanned charts (machine-assisted, NOT human page-collated):
 https://upload.wikimedia.org/wikipedia/commons/c/c4/Harvard_drs_428542013_御製律曆淵源_v.37.pdf
 https://upload.wikimedia.org/wikipedia/commons/7/7f/NLC892-412000013180-137736_曆志_第13冊.pdf
 https://zh.wikisource.org/wiki/御製厯象考成_(四庫全書本)/表卷14

The two PDF witnesses are reproductions of the SAME historical table lineage.
The 1684 candidate entries below come from automated visual summaries of the
PDFs and are NOT verified against high-resolution printed glyphs. Some PDFs
have contradictory OCR values; preserve these as error controls, not emendations.
All 1628 widths have integer arcminutes. Adding 56*51" = 47'36" thus forces
EVERY 1628-derived 1684 prediction to end in 36 seconds: a repeated -36"
residual against minute-truncated 1684 values is a quantization fingerprint,
not independently observed astrometric accuracy.
"""
import json
import unittest

STARS='角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 参 觜 井 鬼 柳 星 张 翼 轸'.split()
WIDTHS='10:35 10:40 17:54 4:46 7:33 15:36 9:20 23:51 7:41 11:39 9:59 20:07 15:41 13:16 11:29 13:00 13:01 8:29 13:58 1:21 11:33 30:25 5:30 16:06 8:23 18:04 17:00 13:03'.split()
CIRCLE=360*3600
DRIFT=(1684-1628)*51
# Catalogue candidate: lunar-sign-0 based 30deg houses; values only from parsed
# SOURCE PDF summaries. Not a claim that these are independently checked prints.
OCR_CANDIDATES={
 '斗':(0,'5:50'),'牛':(0,'29:37'),'女':(1,'7:23'),'虚':(1,'19:01'),
 '危':(1,'29:00'),'室':(2,'19:07'),'壁':(3,'4:48'),'奎':(3,'17:54'),
 '娄':(3,'29:33'),'胃':(4,'12:33'),'昴':(4,'24:48'),'毕':(5,'4:03'),
 '参':(5,'18:01'),'觜':(5,'19:22'),'井':(6,'0:55'),'鬼':(7,'1:20'),
 '柳':(7,'5:56'),'星':(7,'22:56'),'张':(8,'1:19'),'翼':(8,'19:23'),
 '轸':(9,'6:23'),'角':(9,'19:26'),'亢':(10,'0:03')}
# Known conflict between machine readings from the two image-backed scans.
MACHINE_TEXT_CONFLICTS={
 '奎':('3:17:54','3:27:54'),'胃':('4:12:33','4:11:32'),
 '张':('8:01:19','8:01:29'),'翼':('8:19:23','8:29:23')}
UNCERTAIN_OCR={'危','奎','胃','昴','柳','张','翼','亢'}

def dms_to_min(v):
    d,m=map(int,v.split(':'))
    if d<0 or m<0 or m>=60:raise ValueError('bad old-page degree minute')
    return 60*d+m

WIDTHS_MIN={x:dms_to_min(y) for x,y in zip(STARS,WIDTHS)}

def absolute_star(star,zero_斗_arcseconds):
    """Reproduce 28 candidate starts using the same frozen 1628 width ring."""
    if star not in STARS:raise ValueError('unknown star')
    k=STARS.index('斗'); target=STARS.index(star)
    current=zero_斗_arcseconds
    for i in range((target-k)%28):
        current+=WIDTHS_MIN[STARS[(k+i)%28]]*60
    return current%CIRCLE

def dms(n):
    n%=CIRCLE
    house,offset=divmod(n,30*3600)
    degrees,rem=divmod(offset,3600)
    minutes,seconds=divmod(rem,60)
    return f'{house}:{degrees:02d}:{minutes:02d}:{seconds:02d}'

def parse_candidate(house,degree_min):
    deg=dms_to_min(degree_min)
    if not 0<=house<12 or deg>=1800:raise ValueError('invalid 30-degree house')
    return house*30*3600+deg*60

def candidates():
    predicted_1628=absolute_star('斗',(dms_to_min('9:20')-dms_to_min('4:17'))*60)
    predicted_shifted=predicted_1628+DRIFT
    observed_dou=parse_candidate(*OCR_CANDIDATES['斗'])
    result={}
    for star,(house,symbol) in OCR_CANDIDATES.items():
        observed=parse_candidate(house,symbol)
        annual=absolute_star(star,predicted_shifted)
        anchored=absolute_star(star,observed_dou)
        result[star]={'ocr':dms(observed),'annual':dms(annual),'anchored':dms(anchored),
                      'annual_minus_ocr_arcsec':annual-observed,
                      'ocr_minus_anchored_arcsec':observed-anchored,
                      'status':'MACHINE_READING_CONFLICT' if star in MACHINE_TEXT_CONFLICTS else
                               'MACHINE_READING_UNVERIFIED'}
    return result

def score():
    vals=list(candidates().values())
    return {'provisional_source_entries':len(vals),
            'missing_star_entries':len(STARS)-len(vals),
            'exact_same_width_reproduction':sum(x['ocr_minus_anchored_arcsec']==0 for x in vals),
            'within_one_arcminute_from_annual':sum(abs(x['annual_minus_ocr_arcsec'])<=60 for x in vals),
            'annual_exact_plus36_arcsec':sum(x['annual_minus_ocr_arcsec']==36 for x in vals),
            'machine_conflicts':sorted(MACHINE_TEXT_CONFLICTS),
            'independent_1684_star_observations':0,
            'source_quality':'UNVERIFIED_PDF_MACHINE_VISUAL_TEXT_NOT_FINAL_HISTORICAL_TRANSCRIPTION'}

def evidence_gate():
    return {'P105_36_arcsec':'REINTERPRET_AS_MINUTE_QUANTIZATION_SHARED_TABLE_POSSIBILITY',
      '1628_to_1684_prediction':'HISTORICAL_CATALOGUE_TRANSMISSION_NOT_E3_ASTROMETRY',
      'two_PDFs':'OVERLAPPING_TABLE_TRADITION_NOT_TWO_INDEPENDENT_SKY_MEASUREMENTS',
      'all_28_source_entries':'NOT_COMPLETE_5_MISSING_IN_MACHINE_EXTRACTION',
      'person_natal_degree':'NOT_VERIFIED',
      'star_identity':'NOT_VERIFIED_WESTERN_CATALOGUE_IDS',
      'remote_CI':'NOT_RUN'}

class P106Tests(unittest.TestCase):
    def test_all28_names(self):self.assertEqual(len(STARS),28)
    def test_widths_full_circle(self):self.assertEqual(sum(WIDTHS_MIN.values()),360*60)
    def test_anchor_precession(self):self.assertEqual(DRIFT,2856)
    def test_1628_dou(self):self.assertEqual(dms_to_min('9:20')-dms_to_min('4:17'),303)
    def test_1684_dou_with_seconds(self):self.assertEqual(dms(absolute_star('斗',303*60+DRIFT)),'0:05:50:36')
    def test_anchor_dou_exact(self):self.assertEqual(candidates()['斗']['ocr_minus_anchored_arcsec'],0)
    def test_virtual_mansion_28(self):self.assertEqual(len([absolute_star(n,0) for n in STARS]),28)
    def test_virgin_angular_interval(self):self.assertEqual(sum(WIDTHS_MIN[n] for n in ('斗','牛','女')),43*60+11)
    def test_xu_anchor(self):self.assertEqual(candidates()['虚']['anchored'],'1:19:01:00')
    def test_shi_anchor(self):self.assertEqual(candidates()['室']['anchored'],'2:19:07:00')
    def test_bi_anchor(self):self.assertEqual(candidates()['壁']['anchored'],'3:04:48:00')
    def test_jing_anchor(self):self.assertEqual(candidates()['井']['anchored'],'6:00:55:00')
    def test_lou_anchor(self):self.assertEqual(candidates()['娄']['anchored'],'3:29:33:00')
    def test_annual_seconds_same_for_all(self):
        self.assertEqual({absolute_star(n,303*60+DRIFT)%60 for n in STARS},{36})
    def test_provisional_23_of28(self):self.assertEqual(score()['provisional_source_entries'],23)
    def test_missing5(self):self.assertEqual(score()['missing_star_entries'],5)
    def test_17_exact_anchor(self):self.assertEqual(score()['exact_same_width_reproduction'],17)
    def test_18_within_min(self):self.assertEqual(score()['within_one_arcminute_from_annual'],18)
    def test_17_36second(self):self.assertEqual(score()['annual_exact_plus36_arcsec'],17)
    def test_five_anomalies(self):self.assertEqual(23-score()['within_one_arcminute_from_annual'],5)
    def test_conflict_preserved(self):self.assertNotEqual(*MACHINE_TEXT_CONFLICTS['胃'])
    def test_machine_fail_closed(self):self.assertEqual(score()['independent_1684_star_observations'],0)
    def test_unknown_star(self):
        with self.assertRaises(ValueError):absolute_star('不存在',0)
    def test_30degree_house_not_above(self):
        with self.assertRaises(ValueError):parse_candidate(11,'30:01')
    def test_not_E3(self):self.assertIn('NOT_E3',evidence_gate()['1628_to_1684_prediction'])

if __name__=='__main__':
    import sys
    if '--test' in sys.argv:unittest.main(argv=[sys.argv[0]],verbosity=2)
    else:print(json.dumps({'score':score(),'cases':candidates(),'gate':evidence_gate()},ensure_ascii=False,indent=2))
