#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P140: historical chart witness provenance gates. Python3 standard library.
Run python this-file.py; tests require exact original-plate reading to claim
such a result. Already-known 1536 case can NEVER become a blind holdout.
"""
from dataclasses import dataclass
from typing import Optional
import unittest
import json

@dataclass(frozen=True)
class Witness:
    id: str
    edition: str
    witness_cluster: str
    representation: str
    title: str
    chart_fingerprint: Optional[str]
    photo_checked: bool
    plate_frame: Optional[int]
    birth_directly_read: bool
    output_directly_read: bool
    seen_target_before_prediction: bool

A=Witness("MING7-JINSHI-YANG3","Ming_7vol","MING7_edition",
          "electronic_transcription","進士之命","陽男木三局;二十九三十連登",
          False,None,False,False,True)
B=Witness("MING7-JINSHI-YIN4","Ming_7vol","MING7_edition",
          "electronic_transcription","進士之命","陰男金四局;五十四後方利達",
          False,None,False,False,True)
J=Witness("JIELAN-1581","Jielan_1581","JIELAN_1581",
          "bibliographic_report","unknown",None,False,None,False,False,False)
MOD=Witness("FENGYI-MODERN","Jielan_collation","JIELAN_mixed_3_books",
            "modern_computer_replot","進士之命",None,False,None,False,False,True)

def qualifies_direct_glyph(w):
    return (w.photo_checked and w.plate_frame is not None
            and w.representation=="original_print_photo"
            and w.birth_directly_read and w.output_directly_read)

def qualifies_blind_E3(w):
    return qualifies_direct_glyph(w) and not w.seen_target_before_prediction

def same_chart(a,b):
    if a.title!=b.title:
        return False
    return a.chart_fingerprint is not None and a.chart_fingerprint == b.chart_fingerprint

def report():
    return {"experiment":"P140","status":"PROVENANCE_GATE_E1",
            "image_index":"266 scans Ming seven volume, 129+137; NOT located candidate leaf",
            "known_candidate":"1536 leap December day10 Hai, output pre-exposed in 2012/2024 analysis",
            "variants":[{"id":w.id,"edition":w.edition,"cluster":w.witness_cluster,
                         "representation":w.representation,"title":w.title,
                         "fingerprint":w.chart_fingerprint,
                         "photo_checked":w.photo_checked,
                         "original_chart_eligible":qualifies_direct_glyph(w),
                         "blind_E3_eligible":qualifies_blind_E3(w)}
                        for w in (A,B,J,MOD)],
            "same_title_is_not_same_chart":not same_chart(A,B),
            "retroactive_E3_prohibited":"Known 1536 chart remains a post-exposure historical case even if its original page is later read.",
            "open":"Identify numbered original leaves for both Jinshi charts and 1581 printing; pre-register truly unseen new case."
            }

class TestP140(unittest.TestCase):
    def test_same_title_not_same_chart(self):self.assertFalse(same_chart(A,B))
    def test_exact_chart_identity(self):self.assertTrue(same_chart(A,A))
    def test_unseen_chart_not_auto_match(self):self.assertFalse(same_chart(A,J))
    def test_early_replot_not_original(self):self.assertFalse(qualifies_direct_glyph(MOD))
    def test_catalog_not_original(self):self.assertFalse(qualifies_direct_glyph(J))
    def test_ming_transcription_not_original(self):self.assertFalse(qualifies_direct_glyph(A))
    def test_ming_target_not_blind(self):self.assertFalse(qualifies_blind_E3(A))
    def test_photo_without_birth_not_complete(self):
        z=Witness("X","Ming_7vol","MING7","original_print_photo","進士之命","陽男木三局",
                  True,160,False,True,False)
        self.assertFalse(qualifies_direct_glyph(z))
    def test_seen_target_not_blind_even_original(self):
        z=Witness("A","Ming_7vol","MING7","original_print_photo","進士之命","陽男木三局",
                  True,160,True,True,True)
        self.assertTrue(qualifies_direct_glyph(z))
        self.assertFalse(qualifies_blind_E3(z))
    def test_new_holdout_witness_only(self):
        z=Witness("X","independent_old_ed","independent","original_print_photo","另一史例","閏五月生",
                  True,42,True,True,False)
        self.assertTrue(qualifies_blind_E3(z))

if __name__=="__main__":
    results=unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(TestP140))
    if not results.wasSuccessful():
        raise SystemExit(1)
    print(json.dumps(report(),ensure_ascii=False,indent=2))
