#!/usr/bin/env python3
# coding: utf-8
"""P156 textual variants and parity-anchor selection, standard library only.
All examples are PUBLIC TRAINING texts, NOT blinded E3 historical charts.
Run: python3 实验/历推P156_太乙双版本日支勘误_年日干定顺逆判别_chatgpt.py
"""
from itertools import product
import unittest
ZHI="子丑寅卯辰巳午未申酉戌亥"
GAN="甲乙丙丁戊己庚辛壬癸"
def z(x): return ZHI.index(x)
def q(x): return x%12
def pol(stem):
    if stem not in GAN: raise ValueError("invalid stem")
    return 1 if GAN.index(stem)%2==0 else -1
def T(y,m,d,h,s):
    if s not in (1,-1):raise ValueError("direction")
    return q(y+s*(h-m)),q(y+s*(d-m))
def G(y,m,d,h,s):
    if s not in (1,-1):raise ValueError("direction")
    return q(m+s*(h-y)),q(d-s*(h-m))
def palace(pair):return tuple(ZHI[k] for k in pair)
def sx_index(stem,branch):
    hits=[i for i in range(60) if GAN[i%10]==stem and ZHI[i%12]==branch]
    if len(hits)!=1: raise ValueError("sexagenary pair invalid")
    return hits[0]
# Raw T2 OCR in the second PDF is corrupt even within T1; do not treat
# its "戌寅" monthly marker as an independently resolved "戊寅".
TRAIN=[
 {"id":"T1_NGJ","year":"甲子","month":"丙寅","day":"戊辰","hour":"庚申","source":"T","direction":"YEAR","reported":("午","寅"),"ink_confirmed":False},
 {"id":"T2_NGJ","year":"乙丑","month":"戊寅","day":"丙子","hour":"丙申","source":"T","direction":"YEAR","reported":("未","卯"),"ink_confirmed":False},
 {"id":"G1_J698","year":"戊辰","month":"丁巳","day":"辛未","hour":"庚寅","source":"G","direction":"DAY","reported":("未","辰"),"ink_confirmed":False},
]
def args(case):
    return (z(case["year"][1]),z(case["month"][1]),
            z(case["day"][1]),z(case["hour"][1]))
def direction(case,policy):
    return pol(case["year"][0] if policy=="YEAR" else case["day"][0])
def forecast(case,model,policy):
    fn={"T":T,"G":G}[model]
    return palace(fn(*args(case),direction(case,policy)))
class Tests(unittest.TestCase):
 def test_three_transcripts_conditional(self):
    for r in TRAIN:
        self.assertFalse(r["ink_confirmed"])
        self.assertEqual(forecast(r,r["source"],r["direction"]),r["reported"])
 def test_T2_NGJ_conflict_and_policy(self):
    v=TRAIN[1]
    self.assertEqual(forecast(v,"T","YEAR"),("未","卯"))
    self.assertEqual(forecast(v,"T","DAY"),("未","亥"))
    self.assertEqual(forecast(v,"G","YEAR"),("未","午"))
 def test_T2_PDF_OCR_conditional_rather_than_verified(self):
    v=dict(TRAIN[1],day="丙午",reported=("未","酉"))
    # conditional on reading month branch as 寅 -- NOT independent
    # confirmation of OCR's raw "戌寅" or original printed characters.
    self.assertEqual(forecast(v,"T","YEAR"),v["reported"])
    self.assertEqual(forecast(v,"T","DAY"),("未","巳"))
    self.assertEqual(forecast(v,"G","YEAR"),("未","子"))
    self.assertEqual((sx_index("丙","午")-sx_index("丙","子"))%60,30)
    self.assertEqual((z("酉")-z("卯"))%12,6)
 def test_G1_year_versus_day_anchor(self):
    v=TRAIN[2]
    self.assertEqual(direction(v,"YEAR"),1)
    self.assertEqual(direction(v,"DAY"),-1)
    self.assertEqual(forecast(v,"G","DAY"),("未","辰"))
    self.assertEqual(forecast(v,"G","YEAR"),("卯","戌"))
 def test_parity_mismatch_formal_sensitivity(self):
    eqM=eqS=eqBoth=0
    for m,d,h in product(range(12),repeat=3):
        a=T(1,m,d,h,-1);b=T(1,m,d,h,1)
        eqM+=a[0]==b[0]; eqS+=a[1]==b[1];eqBoth+=a==b
    self.assertEqual((eqM,eqS,eqBoth),(288,288,48))
 def test_P155_formal_matrix_unchanged(self):
    for sign,want in [(1,(3456,1728,288)),(-1,(20736,1728,1728))]:
        cm=cs=cb=0
        for y,m,d,h in product(range(12),repeat=4):
            a=T(y,m,d,h,sign);b=G(y,m,d,h,sign)
            cm+=a[0]==b[0];cs+=a[1]==b[1];cb+=a==b
        self.assertEqual((cm,cs,cb),want)
if __name__=="__main__":
 unittest.main(verbosity=2)
