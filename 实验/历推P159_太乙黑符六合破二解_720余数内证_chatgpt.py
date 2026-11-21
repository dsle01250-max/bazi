#!/usr/bin/env python3
# coding: utf-8
"""P159: Taiyi full-operator disambiguation & internal 720-residue control.

The electronic Gujin Tushu Jicheng, Art 698, contains further time-based
operations beyond heaven+ming+shen. E1 finite math/E2 transcription only.
No original target glyphs or independent historical natal E3 are certified.
Run: python3 实验/历推P159_太乙黑符六合破二解_720余数内证_chatgpt.py
"""
from itertools import product
from collections import Counter
import unittest

ZHI="子丑寅卯辰巳午未申酉戌亥"
GAN="甲乙丙丁戊己庚辛壬癸"
# 黑符：甲寅 乙卯 丙子 丁亥 戊戌 己酉 庚申 辛未 壬午 癸巳
BLACK=(2,3,0,11,10,9,8,7,6,5)
# 六支六合：子丑、寅亥、卯戌、辰酉、巳申、午未
MATE=(1,0,11,10,9,8,7,6,5,4,3,2)
def mod(x,n=12):return x%n
def stem_hour(day_stem,h):
    """Five-rat conventional mapping, a named assumption pending source table ink."""
    if not (0<=day_stem<10 and 0<=h<12):raise ValueError("invalid day stem/hour branch")
    return (2*day_stem+h)%10
def black_palace(day_stem,h):return BLACK[stem_hour(day_stem,h)]
def first_limit(h):
    if not 0<=h<12:raise ValueError("hour branch")
    return MATE[h]
def G(y,d,m,h,s):
    if s not in (-1,1):raise ValueError("direction")
    return (mod(m+h),mod(m+s*(h-y)),mod(d-s*(h-m)))
def day_pillar(i):
    if not 0<=i<60:raise ValueError("day sexagenary index")
    return i%10,i%12
def record(y,day_index,m,h,s):
    ds,d=day_pillar(day_index)
    C,M,S=G(y,d,m,h,s)
    return dict(C=C,M=M,S=S,black=black_palace(ds,h),first_limit=first_limit(h))
def output_signature(v,extra=None):
    keys=("C","M","S") if extra is None else ("C","M","S",extra)
    return tuple(v[k] for k in keys)
def sums_720():
    source=(133235450,18262125,1522843,80000)
    total=sum(source)
    return (total,total%720,(total%720)%72,(total%720)%72%12)

class TaiyiP159(unittest.TestCase):
    def test_public_text_examples_black_and_limit(self):
        # 辛未日/庚寅时; G1 戊辰丁巳辛未庚寅, 阴男
        a=record(4,7+0,5,2,-1) # day-index is NOT 辛未, correct below
        # Explicit sexagenary 辛未: indexes i satisfying i%10=7,i%12=7.
        idx=[i for i in range(60) if i%10==7 and i%12==7]
        self.assertEqual(len(idx),1)
        p=record(4,idx[0],5,2,-1)
        q=record(4,idx[0],11,8,-1)
        self.assertEqual((p["C"],p["M"],p["S"]),(7,7,4))
        self.assertEqual((q["C"],q["M"],q["S"]),(7,7,4))
        self.assertEqual((GAN[stem_hour(7,2)],ZHI[black_palace(7,2)],ZHI[first_limit(2)]),
                         ("庚","申","亥"))
        self.assertEqual((GAN[stem_hour(7,8)],ZHI[black_palace(7,8)],ZHI[first_limit(8)]),
                         ("丙","子","巳"))
        self.assertNotEqual(p["black"],q["black"])
        self.assertNotEqual(p["first_limit"],q["first_limit"])
    def test_all_207360_symbolic_doubling_pairs_break(self):
        # 60 legal day pillars x 12 year branches x 12 months x 12 hours x 2 directions
        totals=Counter()
        for day_index,y,m,h,s in product(range(60),range(12),range(12),range(12),(-1,+1)):
            p=record(y,day_index,m,h,s)
            other=record(y,day_index,mod(m+6),mod(h+6),s)
            self.assertEqual(output_signature(p),output_signature(other))
            self.assertNotEqual(p["black"],other["black"])
            self.assertNotEqual(p["first_limit"],other["first_limit"])
            totals["n"]+=1
        self.assertEqual(totals["n"],207360)
    def test_full_signature_unique_per_fixed_day_year_direction(self):
        # A time-dependent auxiliary operator breaks the G twofold ambiguity.
        for s in (-1,+1):
            for day_index in (0,7,31,59):
                for y in (0,4,11):
                    base=set(); b=set(); lim=set()
                    for m,h in product(range(12),repeat=2):
                        p=record(y,day_index,m,h,s)
                        base.add(output_signature(p))
                        b.add(output_signature(p,"black"))
                        lim.add(output_signature(p,"first_limit"))
                    self.assertEqual((len(base),len(b),len(lim)),(72,144,144))
    def test_luhe_and_black_are_injective_in_their_direct_inputs(self):
        self.assertEqual(sorted(MATE),list(range(12)))
        self.assertEqual(len(set(BLACK)),10)
        self.assertEqual(first_limit(2),11)
        self.assertEqual(first_limit(8),5)
    def test_residue_mismatch_is_localized_to_720(self):
        # Text has fine-unit '分七十五杪'; integer-part-only audit cannot
        # decide whether historical unit conversion or OCR is the cause.
        total,t,d,r=sums_720()
        self.assertEqual(total,153100418)
        self.assertEqual((t,d,r),(338,50,2))
        self.assertEqual((188%72,44%12),(44,8))
        self.assertEqual((t-188)%720,150)
        self.assertNotEqual(t,188)
    def test_invalid_out_of_range_inputs(self):
        with self.assertRaises(ValueError):day_pillar(60)
        with self.assertRaises(ValueError):stem_hour(7,12)
        with self.assertRaises(ValueError):first_limit(-1)

if __name__=="__main__":
    unittest.main(verbosity=2)
