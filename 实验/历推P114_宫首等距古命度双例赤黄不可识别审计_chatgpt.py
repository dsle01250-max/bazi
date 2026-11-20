#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P114: historical mingdu as continuous angular displacement, not a +1-cell fix.

Source A: 《古今圖書集成·藝術典》567《張果星宗》:
    子宮 begins 女2; 午宮 begins 柳3; 虛6→星5, 女3→柳4.
Source B: 邢雲路《古今律歷考》39: red 女11.35 柳13.30;
    yellow 女11.12 柳13.00 (old degrees, 100 parts/degree).
Negative controls: P104 Ming 1628 and P111 Qing 1684 widths (60'/degree).
The A+B combination is a research reconstruction, not an attested
historical instruction to use this exact red/yellow epoch. No genuine
natal case or complete 360-cell primary collation is claimed.
"""
from decimal import Decimal as D
import json
import unittest

WIDTHS = {
    'SHOUSHI_RED': {'unit':'OLD_100','女':D('11.35'),'柳':D('13.30'),'星':D('6.30')},
    'SHOUSHI_YELLOW': {'unit':'OLD_100','女':D('11.12'),'柳':D('13.00'),'星':D('6.31')},
    'MING_1628_WESTERN': {'unit':'WESTERN_60','女':D(11)+D(39)/60,'柳':D(16)+D(6)/60,'星':D(8)+D(23)/60},
    'QING_1684_WESTERN': {'unit':'WESTERN_60','女':D(11)+D(38)/60,'柳':D(17)+D(4)/60,'星':D(8)+D(27)/60},
}
EXAMPLES = [('虚', D(6), ('星',5)), ('女',D(3),('柳',4))]
PRIMARY_BOUNDARIES = {'子':('女',D(2)), '午':('柳',D(3))}
PROVENANCE = {'primary_page':'古今圖書集成468册DJVU/45 = 569卷22L',
              'table_120':'SECONDARY_NOT_GLYPH_COLLATED', 'table_360':'NOT_COLLATED',
              'full_birth_case_E3':'OPEN', 'remote_CI':'NOT_RUN'}

def continuous(sun_star, sun_degree, width_source, zi_degree=D(2), wu_degree=D(3)):
    if width_source not in WIDTHS: raise ValueError('unknown epoch/source')
    w=WIDTHS[width_source]
    if sun_star == '女':
        delta = sun_degree - zi_degree
        if not D(0)<=delta<w['女']-zi_degree:raise ValueError('outside 女 in 子')
    elif sun_star == '虚':
        if not D(0)<=sun_degree<D(7):raise ValueError('source Xu range not independently completed')
        delta = w['女']-zi_degree+sun_degree
    else:raise NotImplementedError('only historically sourced example sun mansions')
    dest=wu_degree+delta
    if dest<w['柳']:return ('柳',dest)
    dest-=w['柳']
    if dest>=w['星']:raise NotImplementedError('outside sourced 星 width')
    return ('星',dest)

def compare(source,zi=D(2),wu=D(3)):
    return [{'solar':f'{star}{value}','predicted':f'{continuous(star,value,source,zi,wu)[0]}{continuous(star,value,source,zi,wu)[1]}',
             'matches_integer':(continuous(star,value,source,zi,wu)[0],int(continuous(star,value,source,zi,wu)[1]))==expected}
            for star,value,expected in EXAMPLES]

def report():
    return {'classical_rule':'equal_continuous_offset_from_start',
            'tables':{key:compare(key) for key in WIDTHS},
            'other_boundary_negative_control':compare('SHOUSHI_RED',zi=D(1)),
            'red_and_yellow_indistinguishable_at_integer_degree':True,
            'source_readiness':PROVENANCE}

class Audit(unittest.TestCase):
    def test_primary_start(self):self.assertEqual(PRIMARY_BOUNDARIES['子'],('女',D(2)))
    def test_primary_dest(self):self.assertEqual(PRIMARY_BOUNDARIES['午'],('柳',D(3)))
    def test_old_red_params(self):self.assertEqual((WIDTHS['SHOUSHI_RED']['女'],WIDTHS['SHOUSHI_RED']['柳']),(D('11.35'),D('13.30')))
    def test_old_yellow_params(self):self.assertEqual((WIDTHS['SHOUSHI_YELLOW']['女'],WIDTHS['SHOUSHI_YELLOW']['柳']),(D('11.12'),D('13.00')))
    def test_red_offset(self):self.assertEqual(D('11.35')-2+6,D('15.35'))
    def test_red_xu(self):self.assertEqual(continuous('虚',D(6),'SHOUSHI_RED'),('星',D('5.05')))
    def test_yellow_xu(self):self.assertEqual(continuous('虚',D(6),'SHOUSHI_YELLOW'),('星',D('5.12')))
    def test_red_nu(self):self.assertEqual(continuous('女',D(3),'SHOUSHI_RED'),('柳',D(4)))
    def test_yellow_nu(self):self.assertEqual(continuous('女',D(3),'SHOUSHI_YELLOW'),('柳',D(4)))
    def test_two_red_matches(self):self.assertEqual([r['matches_integer'] for r in compare('SHOUSHI_RED')],[True,True])
    def test_two_yellow_matches(self):self.assertEqual([r['matches_integer'] for r in compare('SHOUSHI_YELLOW')],[True,True])
    def test_old_red_ecl_nonunique(self):self.assertTrue(report()['red_and_yellow_indistinguishable_at_integer_degree'])
    def test_ming_xu_reject(self):self.assertEqual(continuous('虚',D(6),'MING_1628_WESTERN')[0:1],('星',))
    def test_ming_xu_not_five(self):self.assertEqual(int(continuous('虚',D(6),'MING_1628_WESTERN')[1]),2)
    def test_qing_xu_not_five(self):self.assertEqual(int(continuous('虚',D(6),'QING_1684_WESTERN')[1]),1)
    def test_late_versions_fail(self):self.assertFalse(all(r['matches_integer'] for r in compare('MING_1628_WESTERN')))
    def test_wrong_nu1_boundary_first(self):self.assertEqual(continuous('虚',D(6),'SHOUSHI_RED',zi_degree=D(1)),('星',D('6.05')))
    def test_wrong_nu1_boundary_second(self):self.assertEqual(continuous('女',D(3),'SHOUSHI_RED',zi_degree=D(1)),('柳',D(5)))
    def test_wrong_nu1_both_fail(self):self.assertEqual([r['matches_integer'] for r in compare('SHOUSHI_RED',zi=D(1))],[False,False])
    def test_old_parts_not_sexagesimal(self):self.assertNotEqual(D('11.35'),D(11)+D(35)/60)
    def test_unverified_star_unsupported(self):
        with self.assertRaises(NotImplementedError):continuous('牛',D(2),'SHOUSHI_RED')
    def test_unknown_catalogue(self):
        with self.assertRaises(ValueError):continuous('女',D(3),'UNKNOWN')
    def test_invalid_nu_degree(self):
        with self.assertRaises(ValueError):continuous('女',D(1),'SHOUSHI_RED')
    def test_invalid_xu_degree(self):
        with self.assertRaises(ValueError):continuous('虚',D(9),'SHOUSHI_RED')
    def test_no_360_claim(self):self.assertEqual(PROVENANCE['table_360'],'NOT_COLLATED')
    def test_true_birth_E3_open(self):self.assertEqual(PROVENANCE['full_birth_case_E3'],'OPEN')
    def test_no_CI_claim(self):self.assertEqual(PROVENANCE['remote_CI'],'NOT_RUN')
    def test_json_serializable(self):self.assertIn('tables',json.loads(json.dumps(report(),ensure_ascii=False)))

if __name__=='__main__':
    import sys
    if '--test' in sys.argv:unittest.main(argv=[sys.argv[0]],verbosity=1)
    else:print(json.dumps(report(),ensure_ascii=False,indent=2))
