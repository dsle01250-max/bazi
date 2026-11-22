#!/usr/bin/env python3
# coding: utf-8
"""P223 independent integer-arcminute audit of Yano 1997 Table6/7.
Inputs are explicitly transcribed from the published scholarly tables, NOT raw manuscript pixels.
No network/dependencies; Python standard library. More accurate historical stellar observations NOT claimed.
"""
from fractions import Fraction
from collections import Counter
import json
# each table row: (Arabic Madkhal longitude, Almagest longitude) in 30deg sign, degree, minute
T6=[
((0,20,50),(0,7,50)),((1,25,40),(1,12,40)),((1,12,40),(0,29,40)),
((1,17,50),(1,4,50)),((2,10,0),(1,27,0)),((2,15,0),(2,2,0)),
((2,7,0),(1,24,0)),((2,10,20),(1,27,20)),((2,2,50),(1,19,50)),
((2,8,0),(1,25,0)),((2,15,50),(2,2,50)),((3,0,40),(2,17,40)),
((3,12,10),(2,29,10)),((3,6,20),(2,23,20)),((3,9,40),(2,26,40)),
((3,23,20),(2,10,20)),((4,15,10),(4,2,10)),((4,16,10),(4,2,30)),
((5,7,30),(4,24,30)),((6,10,0),(5,27,0)),((6,27,40),(5,26,40)),
((6,9,40),(6,14,40)),((7,25,40),(7,12,40)),((8,14,10),(8,1,10)),
((8,28,10),(8,15,10)),((9,0,20),(8,17,20)),((9,16,50),(9,3,30)),
((10,20,0),(10,7,0)),((10,22,10),(10,9,10)),((11,15,10),(11,2,10))
]
# Chinese translation Table7, in its own order: Spica and Corona swapped in lines21,22.
T7=[
(0,20,7),(1,20,40),(1,12,40),(1,17,50),(2,10,0),(2,15,0),
(2,7,5),(2,10,20),(2,2,3),(2,8,0),(2,15,50),(3,0,40),
(3,12,10),(3,6,20),(3,9,40),(3,23,20),(4,15,10),(4,16,10),
(5,7,30),(6,10,0),(6,9,40),(6,27,40),(7,25,40),(8,14,10),
(8,28,10),(9,0,20),(9,16,50),(10,20,0),(10,22,10),(11,15,10)
]
def am(x):return 1800*x[0]+60*x[1]+x[2]
def match(i):return 22 if i==21 else 21 if i==22 else i
raw={i:am(v[0])-am(v[1]) for i,v in enumerate(T6,1)}
reordered={i:am(v[0])-am(T6[match(i)-1][1]) for i,v in enumerate(T6,1)}
chinese={i:am(ch)-am(T6[match(i)-1][0]) for i,ch in enumerate(T7,1)}
anomalies={i:d for i,d in reordered.items() if d!=13*60}
ch_anomalies={i:d for i,d in chinese.items() if d!=0}
assert len(T6)==len(T7)==30
assert sum(d==780 for d in raw.values())==25
assert sum(d==780 for d in reordered.values())==27
assert anomalies=={16:2580,18:820,27:800}
assert sum(d==0 for d in chinese.values())==26
assert ch_anomalies=={1:-43,2:-300,7:5,9:-47}
# Chronometry
rate=54
p137_to_992=Fraction((992-137)*rate,3600)
ar13_epoch=Fraction(137)+Fraction(13*3600,rate)
revised_year=Fraction(992)+Fraction((5*60+10)*60,rate)
math392=392*rate
assert p137_to_992==Fraction(513,40)
assert ar13_epoch==Fraction(3011,3)
assert revised_year==Fraction(12028,9) # 1336+4/9
assert math392==21168
assert (6*3600+9*60+18-math392)==990
print(json.dumps({"status":"PASS_E1_PUBLISHED_TABLE_ARITHMETIC",
"yano_T6_raw_plus13_count":25,"T6_matched_by_star_identity_plus13_count":27,
"T6_after_correspondence_exceptions_arcminutes":anomalies,
"yano_T7_vs_T6_matched_unchanged_count":26,
"T7_vs_T6_remaining_arcminutes":ch_anomalies,
"54arcsec_per_year_Ptolemy137_to_992_deg":float(p137_to_992),
"p13_extrapolated_CE_year":float(ar13_epoch),
"Korean_plus5d10_at54arcsec_added_years":float(revised_year-992),
"Korean_plus5d10_extrapolated_CE_year":float(revised_year),
"54arcsec_times392_arcsec":math392,
"Yano_extracted_6d9m18_minus_exact_arcsec":990,
"status_original_ming_manuscript_pixels":"NOT_VERIFIED",
"remote_CI":"NOT_RUN"},ensure_ascii=False,indent=2))
