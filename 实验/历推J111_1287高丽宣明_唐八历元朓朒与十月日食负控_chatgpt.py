#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J111 E1: 1287 Goryeo Xuānming 唐八 epoch-vs-plain and table approximation.
J112 correction: original k12 NOV06/DingSi assertion was wrong; recomputed formula
has k12 NOV07/WuWu. Keep source limitations and J112 dedicated regression.
Primary E2 inputs: Goryeosa 50, Xin Tang Shu 30a, Goryeosa 30 and 47.
This is NOT complete historical Xuānming rounding/advance-new-moon
or a reproduction of the eclipse circumstances at Kaesong.
Standard library only; no late-fitted date offset or hand-shift.
"""
from fractions import Fraction as Q
import json

YUAN_TANG_822=7070138
YUAN_GORYEO_LITERAL_822=7070130
Y=1287
NPLUS=Y-822
TONG=8400
SUI=3068055
TONGYU=44055
CHAPMOON=248057
CHAPRUN=91371
SIXTY=60
XIUNZHOU=SIXTY*TONG
LUNAR_ORBIT=(Q(231458)+Q(19,300))/TONG
LUNAR_HALF=LUNAR_ORBIT/2
SYNODIC=Q(CHAPMOON,TONG)
SUN_YEAR=Q(SUI,TONG)
SUN_QI=SUN_YEAR/24
# solar apsidal accumulations from Goryeosa 50, 日躔, 24 solar qi
SUN_ACC=(0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,
         -449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0)
# '朒積' first 14 anomalistic days; absolute magnitude in 8400 parts
MOON_ACC=(0,830,1556,2162,2633,2970,3172,3218,3136,2912,
          2546,2037,1394,646,0)
STEMS="甲乙丙丁戊己庚辛壬癸"
BRANCHES="子丑寅卯辰巳午未申酉戌亥"
GZ=[STEMS[i%10]+BRANCHES[i%12] for i in range(60)]

def julian_jdn(y,m,d):
    a=(14-m)//12
    yy=y+4800-a
    mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

def from_jdn(j):
    c=j+32082
    d=(4*c+3)//1461
    e=c-(1461*d)//4
    m=(5*e+2)//153
    return (d-4800+m//10,m+3-12*(m//10),e-(153*m+2)//5+1)

BASE=julian_jdn(1287,1,15)
def gz(j): return GZ[(58+j-BASE)%60]

def interp(array,x):
    i=x.numerator//x.denominator
    f=x-i
    assert 0<=i<len(array)-1
    return Q(array[i])+(array[i+1]-array[i])*f

def lunar_correction(phase):
    fast=phase<=LUNAR_HALF
    p=phase if fast else phase-LUNAR_HALF
    magnitude=interp(MOON_ACC,p)/TONG
    return magnitude if fast else -magnitude

def solar_correction(t,winter_instant):
    elapsed=(t-winter_instant)%SUN_YEAR
    qi=elapsed/SUN_QI
    return interp(SUN_ACC,qi)/TONG

def source_epoch(basis,win_date):
    N=basis+NPLUS
    winter59=Q((N*TONGYU)%XIUNZHOU,TONG)
    runraw=((N%CHAPMOON)*CHAPRUN)%CHAPMOON
    run=Q(runraw,TONG)
    winJDN=julian_jdn(*win_date)
    assert gz(winJDN)==GZ[int(winter59)]
    # winter Julian absolute local day/time; not a modern physical winter.
    winter=winJDN+(winter59%1)
    mean0=winter-run
    phase0=(Q(N*SUI-runraw)%(LUNAR_ORBIT*TONG))/TONG
    return dict(N=N,winter= winter, mean0=mean0, phase0=phase0,
                winter_register=winter59,run=run)
def predict(context,k):
    mean=context["mean0"]+k*SYNODIC
    ph=(context["phase0"]+k*(SYNODIC-LUNAR_ORBIT))%LUNAR_ORBIT
    lunar=lunar_correction(ph)
    solar=solar_correction(mean,context["winter"])
    approx=mean+lunar+solar
    mj=mean//1; aj=approx//1
    return {
        "k":k,"mean_julian":from_jdn(mj),
        "approx_julian":from_jdn(aj),"ganzhi":gz(aj),
        "mean_fraction":float(mean%1),"phase_days":float(ph),
        "lunar_days":float(lunar),"solar_days":float(solar),
        "approx_fraction":float(approx%1),
        "note":"no autumn/spring progression threshold, eclipse-veto or exact ancient rounding"
    }
def main():
    literal=source_epoch(YUAN_GORYEO_LITERAL_822,(1287,1,2))
    tang=source_epoch(YUAN_TANG_822,(1286,12,15))
    assert literal["winter_register"] == Q(455625,10000)
    assert tang["winter_register"] == Q(231165,8400)  # 27.519642857; dated 1286-12-15
    rows=[predict(tang,k) for k in (3,4,5,6,7,12)]
    for k,day,g in ((5,(1287,4,15),"壬辰"),
                    (7,(1287,6,13),"辛卯"),
                    (12,(1287,11,7),"戊午")):
        got=next(r for r in rows if r["k"]==k)
        assert got["approx_julian"]==day and got["ganzhi"]==g
    assert gz(julian_jdn(1287,11,7))=="戊午"
    assert from_jdn(literal["winter"]//1)==(1287,1,2)
    assert from_jdn(tang["winter"]//1)==(1286,12,15)
    assert tang["N"]-literal["N"]==8
    print(json.dumps({
       "test":"J111_E1_XUANMING_PIECEWISE_THREE_PASS_RECALCULATED",
       "tang_epoch":tang["N"],"goryeo_literal_epoch":literal["N"],
       "tang_winter":from_jdn(tang["winter"]//1),
       "goryeo_literal_winter":from_jdn(literal["winter"]//1),
       "tang_solar_year":float(SUN_YEAR),
       "tang_mean_synodic":float(SYNODIC),
       "rows":rows,
       "historical":["1287 March first 壬辰 Apr15","May first 辛卯 Jun13","Oct first 戊午 Nov07 + announced eclipse"],
       "nasa":"1287 Julian Nov07 global partial solar eclipse, not evidence of local Goryeo visibility",
       "result_grade":"E1 provisional only; historical advance-new-moon and manuscript rounding not completed",
       "remote_CI":"NOT_RUN"},ensure_ascii=False,indent=2))
if __name__=="__main__": main()
