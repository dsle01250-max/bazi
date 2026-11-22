#!/usr/bin/env python3
# coding: utf-8
"""P225: fix Huihui palace origin 0, test Jiawu 1834 epoch and diagnostic holdout.
Input rows are OCR transcriptions P224 and Arabic Yano Table6 transcriptions,
NOT verified ancient folios. Historical 51'' rate is from a DIFFERENT Qing system;
48'' is from 277-star Huihui table, not automatically the 30-star table.
"""
from statistics import median
from math import sqrt
import json
# the published Madkhal 30-star table in zero-origin 30-degree signs
A=[(0,20,50),(1,25,40),(1,12,40),(1,17,50),(2,10,0),(2,15,0),
(2,7,0),(2,10,20),(2,2,50),(2,8,0),(2,15,50),(3,0,40),
(3,12,10),(3,6,20),(3,9,40),(3,23,20),(4,15,10),(4,16,10),
(5,7,30),(6,10,0),(6,27,40),(6,9,40),(7,25,40),(8,14,10),
(8,28,10),(9,0,20),(9,16,50),(10,20,0),(10,22,10),(11,15,10)]
# Qing "回回三十星甲午經度" OCR values; palace labels already zero-based
Q={1:(1,3,54),2:(2,7,31),5:(2,21,5),6:(2,26,30),7:(2,20,9),
8:(2,22,25),12:(3,11,54),13:(3,23,37),14:(3,17,50),
16:(4,5,5),17:(4,27,17),18:(4,27,35),19:(5,19,21),
20:(6,21,58),22:(7,9,57),23:(8,7,31),24:(8,25,20),
25:(9,9,20),26:(9,12,30),27:(9,24,9),28:(11,1,30),
29:(11,3,12),30:(11,27,58)}
def longitude(t): return t[0]*30+t[1]+t[2]/60
def match(i): return 21 if i==22 else i
def rms(xs,v): return sqrt(sum((z-v)**2 for z in xs)/len(xs))
offset={i:longitude(row)-longitude(A[match(i)-1]) for i,row in Q.items()}
valid={i:v for i,v in offset.items() if i!=27}
old_mid=median(v-30 for v in valid.values())
new_mid=median(valid.values())
assert len(Q)==23 and len(valid)==22
assert abs(old_mid+18.2)<1e-9 and abs(new_mid-11.8)<1e-9
assert abs(offset[27]-(7+19/60))<1e-9
assert abs(rms(list(valid.values()),new_mid)-0.5945777722659416)<1e-8
# No real blind claim: 5 diagnostic rows chosen after all data were already read in P224.
held=(2,8,14,20,29)
training=[v for i,v in valid.items() if i not in held]
test=[valid[i] for i in held]
estimate=median(training)
assert len(training)==17 and len(test)==5 and abs(estimate-11.75)<1e-9
assert abs(rms(training,estimate)-0.6474686759021703)<1e-8
assert abs(rms(test,estimate)-0.38578923434090734)<1e-8
rates={f"{r}_arcsec_year":{"pred_deg":(1834-992)*r/3600,"rmse22":rms(list(valid.values()),(1834-992)*r/3600)} for r in (48,51,54)}
assert abs(rates["51_arcsec_year"]["rmse22"]-0.6045824588052093)<1e-8
print(json.dumps({"status":"PASS_CONDITIONAL_E1","jiawu_epoch_source":"Li Liang 2021 (1834 CE Daoguang 14)",
 "palace_mapping":"Chu=Aries [0,30), Yi=Taurus [30,60), per Kobayashi article",
 "old_one_based_error_deg":-30,"corrected_median_deg":new_mid,
 "corrected_mad_deg":median(abs(v-new_mid) for v in valid.values()),
 "corrected_rmse22":rms(list(valid.values()),new_mid),"outlier27_deg":offset[27],
 "diagnostic_heldout_ids":held,"diagnostic_holdout_not_blind":True,
 "training_count":17,"training_median":estimate,"training_rmse":rms(training,estimate),
 "diagnostic_five_rmse":rms(test,estimate),
 "rate_sensitivity_same_epoch_not_same_historic_model":rates,
 "S1_target_original_image":"NOT_READ","E3_real_birth":0,"E4_real_historical_chart":0,
 "E5_Xing_1599_specific_formula":"OPEN","CI":"NOT_RUN"},ensure_ascii=False,indent=2))
