#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P152: audit PDF-generated text; NEVER treat OCR as printed source.
Run: python3 实验/历推P152_中气命宫检查表144格与心算交叉审计_chatgpt.py
"""
import json
import unittest
from pathlib import Path

J=json.loads(Path(__file__).with_name("历推P152_新命理探原_检查表144格OCR差异与心算公式_chatgpt.json").read_text(encoding="utf-8"))
Z="子丑寅卯辰巳午未申酉戌亥"
CYCLE="寅卯辰巳午未申酉戌亥子丑"

def bazi(month,hour):
    if month not in range(1,13) or hour not in Z: raise ValueError("bad inputs")
    return Z[(4-month-Z.index(hour))%12]

def inv_hour(month,palace):
    if month not in range(1,13) or palace not in Z: raise ValueError("bad inputs")
    return Z[(4-month-Z.index(palace))%12]

def mental(month,hour):
    if month not in range(1,13) or hour not in Z: raise ValueError("bad inputs")
    count=month+CYCLE.index(hour)+1
    ordinal=(14-count-1)%12
    return CYCLE[ordinal]

class P152Audit(unittest.TestCase):
    def test_full_144_mnemonic(self):
        for m in range(1,13):
            for h in Z:
                self.assertEqual(mental(m,h),bazi(m,h))
    def test_pdf_grid_anomalies_only_first_row_columns6to12(self):
        anomalies=[]
        for i,raw in enumerate(J["ocr_rows"],1):
            self.assertEqual(len(raw),12)
            for col,p in enumerate(J["header_palaces"],1):
                expected=inv_hour(i,p)
                if raw[col-1]!=expected:
                    anomalies.append((i,col,p,raw[col-1],expected))
        self.assertEqual(len(anomalies),7)
        self.assertEqual([(i,c) for i,c,_,_,_ in anomalies],[(1,j) for j in range(6,13)])
        self.assertEqual(J["matched"],137)
    def test_rows2to12_aligned(self):
        for m in range(2,13):
            self.assertEqual(J["ocr_rows"][m-1],
                             "".join(inv_hour(m,p) for p in J["header_palaces"]))
    def test_proposed_first_row_emendation_not_transcription(self):
        expected="".join(inv_hour(1,p) for p in J["header_palaces"])
        self.assertEqual(expected,"亥戌酉申未午巳辰卯寅丑子")
        self.assertEqual(J["expected_first_row"],expected)
        self.assertNotEqual(J["ocr_rows"][0],expected)
    def test_prose_anomalies_not_source_typos(self):
        self.assertEqual(len(J["prose"]),7)
        self.assertEqual(sum(x["OCR"]==x["predicted"] for x in J["prose"]),4)
        wrong=[(x["month"],x["hour"]) for x in J["prose"] if x["OCR"]!=x["predicted"]]
        self.assertEqual(wrong,[(1,"寅"),(1,"卯"),(2,"子")])
    def test_no_original_scan_early_editions(self):
        self.assertEqual(J["source_status"],"AUTO_PDF_TEXT_NOT_EYE_VERIFIED_PRINT")
        self.assertTrue(all(not v for k,v in J["history"].items() if k.startswith("edition_")))
        self.assertEqual(J["history"]["E3_hidden_real_person_cases"],0)
        self.assertEqual(J["history"]["A04"],"PARTIAL_IMAGE_CONFIRMED")
    def test_original_day_example(self):
        self.assertEqual(bazi(3,"酉"),"辰")
        self.assertEqual(bazi(4,"戌"),"寅")
        self.assertEqual(bazi(3,"戌"),"卯")
if __name__=="__main__":
    unittest.main(verbosity=2)
    print("P152 PDF-OCR table 137/144; seven row1 anomalies; mnemonic 144/144.")
