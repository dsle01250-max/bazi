#!/usr/bin/env python3
# coding: utf-8
"""P226: Mei Wending 43m20s/51/50-year ambiguity and prospective 7-row forecasts.
Inputs: Yano1997 Table6 Arabic 30-star longitudes; OCR-compiled 23 rows of Qing
Jiawu table from P225. NOT 7-row source text read yet. Not an independent
historical birth chart or physical manuscript-glyph verification.
"""
from statistics import median
from math import sqrt
import json
A=[(0,20,50),(1,25,40),(1,12,40),(1,17,50),(2,10,0),(2,15,0),
 (2,7,0),(2,10,20),(2,2,50),(2,8,0),(2,15,50),(3,0,40),
 (3,12,10),(3,6,20),(3,9,40),(3,23,20),(4,15,10),(4,16,10),
 (5,7,30),(6,10,0),(6,27,40),(6,9,40),(7,25,40),(8,14,10),
 (8,28,10),(9,0,20),(9,16,50),(10,20,0),(10,22,10),(11,15,10)]
Q={1:(1,3,54),2:(2,7,31),5:(2,21,5),6:(2,26,30),7:(2,20,9),
 8:(2,22,25),12:(3,11,54),13:(3,23,37),14:(3,17,50),
 16:(4,5,5),17:(4,27,17),18:(4,27,35),19:(5,19,21),
 20:(6,21,58),22:(7,9,57),23:(8,7,31),24:(8,25,20),
 25:(9,9,20),26:(9,12,30),27:(9,24,9),28:(11,1,30),
 29:(11,3,12),30:(11,27,58)}
def lng(t):return t[0]*30+t[1]+t[2]/60
def arabic_index(i):return 21 if i==22 else 22 if i==21 else i
def rms(xs,c):return sqrt(sum((x-c)**2 for x in xs)/len(xs))
diff={i:lng(q)-lng(A[arabic_index(i)-1]) for i,q in Q.items()}
train={i:v for i,v in diff.items() if i!=27}
c=median(train.values())
assert len(Q)==23 and len(train)==22 and abs(c-11.8)<1e-10
assert abs(diff[27]-(7+19/60))<1e-10
assert abs(rms(list(train.values()),c)-0.5945777722659416)<1e-8
# #27 24->28 is a FALSIFIABLE single-number glyph/OCR alternative, NOT a correction.
full_rmse=rms(list(diff.values()),c)
new27=diff.copy();new27[27]+=4
alt_rmse=rms(list(new27.values()),c)
assert abs(full_rmse-1.1009438199499524)<1e-8
assert abs(alt_rmse-0.5901772434989032)<1e-8
# Unknown Qing rows - LOCK FORECAST BEFORE ANY FUTURE READING:
unseen=(3,4,9,10,11,15,21)
pred={}
for i in unseen:
    j=arabic_index(i)
    # Median 11deg48min = 708 arcmin. Preserve exact integer minutes.
    s,d,m=A[j-1]
    total=(s*30+d)*60+m+708
    pred[str(i)]={"matching_arabic_id":j,"palace":(total//1800)%12,
         "degrees_in_palace":(total%1800)//60,"minutes":total%60,
         "absolute_arcminutes":total}
expected={3:(1,24,28),4:(1,29,38),9:(2,14,38),10:(2,19,48),
         11:(2,27,38),15:(3,21,28),21:(6,21,28)}
for k,(pal,deg,minute) in expected.items():
    r=pred[str(k)]
    assert (r["palace"],r["degrees_in_palace"],r["minutes"])==(pal,deg,minute)
assert 43*60+20==2600 and 51*51==2601 and 50*52==2600
rates={str(x):{"pred_offset_degrees":842*x/3600,
      "rmse_train22":rms(list(train.values()),842*x/3600)} for x in
      (48,49.47,2600/51,51,52,54)}
print(json.dumps({"status":"PASS_CONDITIONAL_E1_AND_PROSPECTIVE_PRE_REGISTRATION",
"Mei_record_43m20s_arcsec":2600,"Mei_counted_51_year_rate_arcsec":2600/51,
"Mei_elapsed_50_year_rate_arcsec":2600/50,
"Mei_51_times_51_arcsec":2601,
"Qing_training_n":22,"Qing_training_median_deg":c,
"Qing_training_rmse":rms(list(train.values()),c),
"Qing_all23_rmse":full_rmse,
"Qing_no27_24_to28_candidate_rmse":alt_rmse,
"rate_sensitivity":rates,
"FROZEN_UNSEEN_QING_IDS":unseen,"predicted_palace_degree_minute":pred,
"decision_rule":"7 verified: >=5 hits within +/-1deg PASS conditional; <=3 FAIL; 4 INCONCLUSIVE. Fewer than 7 verified INCONCLUSIVE.",
"status_7_source_values":"UNREAD_BEFORE_COMMIT","S1_original_ink":0,
"E3_independent_birth":0,"E4_historical_real_chart":0,
"E5_1383_to_1599_specific_algorithm":"OPEN","remote_CI":"NOT_RUN"},
ensure_ascii=False,indent=2))
