#!/usr/bin/env python3
# coding: utf-8
"""P157: reconstruct Taiyi heaven/earth plate and reject fictive calendar pairing.
This is FORMAL E1 + public electronic teaching text, never hidden E3.
Run: python3 实验/历推P157_太乙天盘映射_六支对称性_历日负控制_chatgpt.py
"""
from itertools import product
import unittest

ZHI = "子丑寅卯辰巳午未申酉戌亥"
GAN = "甲乙丙丁戊己庚辛壬癸"
def mod(x,n=12): return x % n
def branch(x):
    if x not in ZHI: raise ValueError("expected an earthly branch")
    return ZHI.index(x)

def heaven(month, hour, ground):
    """G source: place month above hour, reverse heaven labels along earth."""
    return mod(month + hour - ground)

def G(year,month,day,hour,sign):
    if sign not in (+1,-1): raise ValueError("sign")
    return (mod(month+sign*(hour-year)),
            mod(day-sign*(hour-month)))

def T(year,month,day,hour,sign):
    if sign not in (+1,-1): raise ValueError("sign")
    return (mod(year+sign*(hour-month)),
            mod(year+sign*(day-month)))

def sexagenary_index(stem,branch_name):
    if stem not in GAN or branch_name not in ZHI:
        raise ValueError("bad stem or branch")
    matches=[i for i in range(60)
             if GAN[i%10]==stem and ZHI[i%12]==branch_name]
    if len(matches)!=1: raise ValueError("nonexistent pillar")
    return matches[0]

class P157Tests(unittest.TestCase):
    def test_raw_tianpan_example_five_points(self):
        # 巳月寅时: 地寅巳、丑午、子未、亥申、卯辰
        pairs={"寅":"巳","丑":"午","子":"未","亥":"申","卯":"辰"}
        self.assertEqual(len(pairs),5)
        for lower,upper in pairs.items():
            self.assertEqual(ZHI[heaven(5,2,branch(lower))],upper)
    def test_144_month_hour_pairs_only_12_unique_permutations(self):
        sky={tuple(heaven(m,h,x) for x in range(12))
             for m,h in product(range(12),repeat=2)}
        self.assertEqual(len(sky),12)
        self.assertTrue(all(sorted(v)==list(range(12)) for v in sky))
        self.assertEqual(len([1 for m,h in product(range(12),repeat=2)
                              if heaven(m,h,0)==7]),12)
    def test_invariance_exhaustive_41472_formal_tuples(self):
        count=0
        for s in (-1,+1):
          for y,m,d,h in product(range(12),repeat=4):
            count+=1
            mm,hh=mod(m+6),mod(h+6)
            self.assertEqual(G(y,m,d,h,s),G(y,mm,d,hh,s))
            self.assertEqual(T(y,m,d,h,s)[0],T(y,mm,d,hh,s)[0])
            self.assertEqual(mod(T(y,mm,d,hh,s)[1]-T(y,m,d,h,s)[1]),6)
            self.assertEqual([heaven(m,h,x) for x in range(12)],
                             [heaven(mm,hh,x) for x in range(12)])
            gm,gs=G(y,m,d,h,s)
            self.assertEqual(mod(gm+gs),mod(m+d+s*(m-y)))
        self.assertEqual(count,41472)
    def test_public_g_example_and_synthetic_six_shift(self):
        self.assertEqual(tuple(ZHI[x] for x in G(4,5,7,2,-1)),("未","辰"))
        self.assertEqual(tuple(ZHI[x] for x in G(4,11,7,8,-1)),("未","辰"))
        self.assertEqual(tuple(ZHI[x] for x in T(4,5,7,2,-1)),("未","寅"))
        self.assertEqual(tuple(ZHI[x] for x in T(4,11,7,8,-1)),("未","申"))
    def test_month_invalid_stem_glyph(self):
        self.assertNotIn("己",ZHI)
        with self.assertRaises(ValueError):branch("己")
    def test_two_public_hypotheticals_are_not_consecutive_births(self):
        first=sexagenary_index("戊","辰")
        NGJ=sexagenary_index("丙","子")
        PDF_OCR=sexagenary_index("丙","午")
        self.assertEqual((first,NGJ,PDF_OCR),(4,12,42))
        residues=set(range(12*29,12*30+1)) | set(range(13*29,13*30+1))
        residues={d%60 for d in residues}
        self.assertNotIn((NGJ-first)%60,residues)
        self.assertNotIn((PDF_OCR-first)%60,residues)
        # Conditional only: same 60-year cycle, successive Jiazi/Yichou
        # years with each 1st lunar month's 15th day.
if __name__=="__main__":
    unittest.main(verbosity=2)
