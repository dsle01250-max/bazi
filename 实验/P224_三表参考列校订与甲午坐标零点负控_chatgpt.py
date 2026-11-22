#!/usr/bin/env python3
# coding:utf-8
"""P224: compare 1997 Yano Table6 anomalies with 1917 Peters-Knobel edited Ptolemy
and test whether a literal single +5deg10 shift fits an OCR'd separate 甲午 table.
Independent numeric model; never claims manuscript original glyphs or date anchors.
"""
from statistics import median
from math import sqrt
import json
T6A=[(0,20,50),(1,25,40),(1,12,40),(1,17,50),(2,10,0),(2,15,0),
 (2,7,0),(2,10,20),(2,2,50),(2,8,0),(2,15,50),(3,0,40),(3,12,10),
 (3,6,20),(3,9,40),(3,23,20),(4,15,10),(4,16,10),(5,7,30),(6,10,0),
 (6,27,40),(6,9,40),(7,25,40),(8,14,10),(8,28,10),(9,0,20),
 (9,16,50),(10,20,0),(10,22,10),(11,15,10)]
T6P=[(0,7,50),(1,12,40),(0,29,40),(1,4,50),(1,27,0),(2,2,0),
 (1,24,0),(1,27,20),(1,19,50),(1,25,0),(2,2,50),(2,17,40),
 (2,29,10),(2,23,20),(2,26,40),(2,10,20),(4,2,10),(4,2,30),
 (4,24,30),(5,27,0),(5,26,40),(6,14,40),(7,12,40),(8,1,10),
 (8,15,10),(8,17,20),(9,3,30),(10,7,0),(10,9,10),(11,2,10)]
am=lambda x:(x[0]*30+x[1])*60+x[2]
# Table6 Ptolemy references no21/no22 mismatched by star NAME, not an epoch change.
idmap=lambda i:22 if i==21 else 21 if i==22 else i
as_printed={i:am(T6A[i-1])-am(T6P[idmap(i)-1]) for i in range(1,31)}
assert sum(v==780 for v in as_printed.values())==27
assert {i:v for i,v in as_printed.items() if v!=780}=={16:2580,18:820,27:800}
# Independently edited printed Ptolemy catalogue of Peters/Knobel 1917:
pt1917={16:(3,10,20),18:(4,2,30),27:(9,3,50)}
corrected=as_printed.copy()
for i,p in pt1917.items():corrected[i]=am(T6A[i-1])-am(p)
assert sum(v==780 for v in corrected.values())==29
assert {i:v for i,v in corrected.items() if v!=780}=={18:820}
# OCR of scanned Huihuilifa 回回三十星甲午經度 printed pp44-49,
# selected star numbers: align star identity; #22 "Crown" = T6 Arabic #21.
Q={1:(1,3,54),2:(2,7,31),5:(2,21,5),6:(2,26,30),7:(2,20,9),
 8:(2,22,25),12:(3,11,54),13:(3,23,37),14:(3,17,50),
 16:(4,5,5),17:(4,27,17),18:(4,27,35),19:(5,19,21),
 20:(6,21,58),22:(7,9,57),23:(8,7,31),24:(8,25,20),
 25:(9,9,20),26:(9,12,30),27:(9,24,9),28:(11,1,30),
 29:(11,3,12),30:(11,27,58)}
# A one-based palace number is an unproven comparison convention, not original rule.
def qmin(x):return ((x[0]-1)*30+x[1])*60+x[2]
shift={i:(qmin(v)-am(T6A[(21 if i==22 else i)-1]))/60 for i,v in Q.items()}
inliers=[v for i,v in shift.items() if i!=27]
m=median(inliers);mad=median(abs(v-m) for v in inliers)
rms=lambda a,c:sqrt(sum((v-c)**2 for v in a)/len(a))
assert len(Q)==23 and len(inliers)==22
assert abs(m-(-18.2))<1e-9 and abs(mad-0.3583333333)<1e-6
assert abs(rms(inliers,m)-0.594578)<0.00001
assert abs(rms(inliers,5+10/60)-23.356805)<0.00001
print(json.dumps({"status":"PASS_CONDITIONAL_E1_ON_EDITED_TABLES_AND_OCR",
 "T6_plus13_before_1917_references":27,"T6_plus13_after_1917_references":29,
 "T6_remaining_exceptions_arcmin":{i:v for i,v in corrected.items() if v!=780},
 "T6_1917_reference_corrections_arcmin":{16:1800,27:20},
 "Qing_OCR_rows":len(Q),"Qing_model_inlier_count":len(inliers),
 "Qing_offset_median_deg":m,"Qing_MAD_deg":mad,
 "Qing_RMS_vs_median_deg":rms(inliers,m),
 "Qing_RMS_vs_direct_plus5deg10_deg":rms(inliers,5+10/60),
 "Qing_no27_offset_deg":shift[27],
 "assumptions":["Chinese palace count 1 based","Arabic sign count 0 based",
 "identities matched including Crown at Q row22","OCR minute values unverified in raw page"],
 "S1_ancient_target_glyph_read":False,"remote_CI":"NOT_RUN"},
 ensure_ascii=False,indent=2))
