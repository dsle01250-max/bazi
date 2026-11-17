#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P10 field-qualified nine-palace inference; standard Python only.

A historical document's nine-COLOUR directional diagram is NOT a natal
male/female palace claim. Source stratification and pre-registered tests are
mandatory. The late Xuanze Yaolue 180-year sequence is mathematically
identical (under the given 1444 lower-yuan anchor) to the P8 continuous
nine-year function, NOT a third independent model. A 60-year *reset* is
an alternative that fits the 924 contemporary text but violates the S612
978 retrospective age55 text for the same 924 birth cohort.

No 959, 933, or 877 historical male/female glyph was read in P10. The
older (posthoc) four annual records do not become blind E3 observations.
"""
from dataclasses import dataclass, asdict
import argparse
import json
import unittest

YUAN_STARTS=((7,5),(1,2),(4,8)) # 上、中、下 from 《选择要略》 later received text
WITNESSES=(
    (924,'S.2404 contemporaneous 924 birth',5,7,'edited transcription directly read'),
    (978,'S.612 contemporaneous 978 birth',2,1,'edited transcription directly read'),
    (982,'S.1473+S.11427B contemporaneous',7,5,'Wang 2016 secondary quotation'),
    (986,'P.3403 contemporaneous',3,9,'Wang 2016 secondary quotation'),
)


def palace(x:int)->int: return (x-1)%9+1

def jiazi_index(year:int)->int: return (year-1984)%60

def continuous(year:int)->tuple[int,int]:
    """Already frozen in P8/P9, 978 newborn male2/female1."""
    shift=year-978
    return palace(2-shift),palace(1+shift)

def jiazi_restart(year:int)->tuple[int,int]:
    """P9 posthoc 60-cycle reset, k0 male7 female5."""
    k=jiazi_index(year)
    return palace(7-k),palace(5+k)

def xuanze_180(year:int)->tuple[int,int]:
    """Late text 1444 甲子 下元, three successive 60-year starts.

    ANACHRONISM CONTROL: not proof that 924/978 compilers used this phase.
    """
    k=jiazi_index(year)
    start=year-k
    assert (1444-start)%60==0
    back=(1444-start)//60
    yuan_index=(2-back)%3
    male,female=YUAN_STARTS[yuan_index]
    return palace(male-k),palace(female+k)

def source_phase_inversion(year:int,male:int,female:int)->tuple[int,int]:
    """Inverts to implied natal start at age1 of SAME sexagenary block."""
    k=jiazi_index(year)
    return palace(male+k),palace(female-k)

@dataclass(frozen=True)
class Audit:
    year:int
    manuscript:str
    document_type:str
    natal_gender_field:str
    extraction_status:str
    predicted_continuous:tuple[int,int]
    predicted_restart:tuple[int,int]
    observed:tuple[int,int]|None
    verdict:str
    source:str

PROSPECTIVE=(
  (959,'P.2623','33-line 959 fragment, Jan monthly nine-colour drawing',
   'NOT LOCATED IN EXTANT EXCERPT',
   'remaining short fragment not proven to preserve year-of-birth male/female field',
   'Ma Gan nine-colour diagram catalog; P9 pre-registration'),
  (933,'S.276','933 almanac Apr-Aug monthly nine-colour diagrams',
   'NOT LOCATED IN EDITED TRANSCRIPTION',
   'surviving months and day-body palace notices are not natal gender starts',
   'Shidianguji S00276 edited text; Ma Gan catalog'),
  (877,'S.P.6','877 printed almanac: 94-year 六十甲子宫宿法',
   'YEAR-877 SEX-PALACE NUMERALS NOT TRANSCRIBED',
   'having a long 60-Jiazi register does not prove an inspected male/female start for 877',
   'Wang Xiaohu 2016 pp151-152 and almanac catalog'),
)

def report()->dict:
    contemporary=[]
    for y,title,m,f,provenance in WITNESSES:
        contemporary.append({'year':y,'source':title,'read_level':provenance,
            'observed':[m,f], 'jiazi_index':jiazi_index(y),
            'implied_k0_male_female':list(source_phase_inversion(y,m,f)),
            'P8_continuous':list(continuous(y)),
            'P9_jiazi_restart':list(jiazi_restart(y)),
            'late_180_sanyuan':list(xuanze_180(y)),
            'matches_P8':continuous(y)==(m,f),
            'matches_P9_reset':jiazi_restart(y)==(m,f)})
    prospective=[asdict(Audit(y,title,typ,target,status,continuous(y),
                         jiazi_restart(y),None,'NOT SCORABLE: target field unverified',src))
                 for y,title,typ,target,status,src in PROSPECTIVE]
    return {'round':'P10','prior_locked_head':'3e58f7d136d5e59aa40ae71ce6086e247d7b5ec6',
       'independent_model_count':2,
       'late_three_yuan_1444_anchor_equals_P8_continuous':True,
       'source_scope':'S.2404 and S.612 editable transcription, 982/986 Niu/Wang secondary; Xuanze Yaolue later text',
       'inferred_k0':{'male':7,'female':5,
          'historical_later_upper_yuan':True,'not_ancient_924_proof':True},
       'four_contemporary_witnesses':contemporary,
       'same_924_birth_cohort_contradiction':{
          'S2404_924_newborn':[5,7],'S612_978_age55_backdated':[2,1],
          'P9_restart_model':[5,7], 'P8_continuous_model':[2,1],
          'status':'DIFFERENT SOURCE/ALGORITHM REGISTERS; not resolved historical attribution'},
       'pre_registered_P9_candidates':prospective,
       'late_small_luck_source':{'text':'选择要略 中 行年小运起例',
          'male_age1':'丙寅','female_age1':'壬申',
          'source_level':'late received text confirming algorithm, NOT original 978 S612 glyph'},
       'screening_rule':'Only independently transcribed ANNUAL BIRTH MALE+FEMALE PALACE LABELS are scorable; month colour graphs, year palettes, day deity palaces, 60-Jiazi headings are ineligible',
       'E3':'P10 new scorable historical holdouts = 0; 924 already used to choose reset model',
       'E5':'No transmission assignment; late upper-yuan 7/5 is a matching algorithmic convention only.'}

class P10Regression(unittest.TestCase):
    def test_all_ancient_year_labels(self):
        self.assertEqual([jiazi_index(y) for y in (924,978,982,986)],[20,14,18,22])
    def test_four_k0(self):
        self.assertEqual([source_phase_inversion(y,m,f) for y,_,m,f,_ in WITNESSES],[(7,5)]*4)
    def test_early_counterexample(self):
        self.assertEqual(continuous(924),(2,1))
        self.assertEqual(jiazi_restart(924),(5,7))
    def test_near_year_controls(self):
        self.assertEqual([continuous(y) for y in (978,982,986)],[(2,1),(7,5),(3,9)])
        self.assertEqual([jiazi_restart(y) for y in (978,982,986)],[(2,1),(7,5),(3,9)])
    def test_late_three_yuan_literally_180_years(self):
        for year in range(600,1801):
            self.assertEqual(xuanze_180(year),continuous(year),year)
            self.assertEqual(xuanze_180(year),xuanze_180(year+180))
    def test_actual_late_yuan_boundaries(self):
        self.assertEqual(xuanze_180(1444),(4,8))
        self.assertEqual(xuanze_180(1384),(1,2))
        self.assertEqual(xuanze_180(1324),(7,5))
        self.assertEqual(xuanze_180(904),(4,8))
        self.assertEqual(xuanze_180(964),(7,5))
    def test_identifiability(self):
        self.assertEqual(report()['independent_model_count'],2)
    def test_924_two_documents_not_one(self):
        d=report()['same_924_birth_cohort_contradiction']
        self.assertNotEqual(d['S2404_924_newborn'],d['S612_978_age55_backdated'])
    def test_prospective_values_frozen_P9(self):
        self.assertEqual([(p['year'],p['predicted_continuous'],p['predicted_restart']) for p in report()['pre_registered_P9_candidates']],
           [(959,(3,9),(6,6)),(933,(2,1),(5,7)),(877,(4,8),(1,2))])
    def test_no_false_witness_wins(self):
        self.assertTrue(all(p['observed'] is None for p in report()['pre_registered_P9_candidates']))
    def test_three_field_types(self):
        self.assertIn('monthly',report()['pre_registered_P9_candidates'][1]['document_type'])
        self.assertIn('94-year',report()['pre_registered_P9_candidates'][2]['document_type'])
        self.assertIn('33-line',report()['pre_registered_P9_candidates'][0]['document_type'])
    def test_e3_not_upgraded(self):
        self.assertIn('= 0',report()['E3'])
    def test_later_minor_source_not_original(self):
        self.assertIn('NOT original',report()['late_small_luck_source']['source_level'])
    def test_only_two_different_predictions(self):
        for y in (959,933,877):
            self.assertEqual(continuous(y),xuanze_180(y))
            self.assertNotEqual(continuous(y),jiazi_restart(y))

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--test',action='store_true')
    args=ap.parse_args()
    if args.test: unittest.main(argv=['p10'],verbosity=2)
    else: print(json.dumps(report(),ensure_ascii=False,indent=2))
