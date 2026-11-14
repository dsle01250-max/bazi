#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J114: historically supported denominators 100 and 300 in Xuānming.
E1 Fraction. E2 Goryeosa 50, NAOJ, Gujin Tushu Jicheng vol15.
Not the original complete clerkly progression or E3 facsimile.
"""
from fractions import Fraction as F
import json
T=8400
Y=F(3068055,T); M=F(248057,T); ORIGIN_822=7070138
SUN=(0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,
     -449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0)
ADV=(0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646)
RET=(0,820,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646)
STEMS="甲乙丙丁戊己庚辛壬癸";BRANCHES="子丑寅卯辰巳午未申酉戌亥"
GZ=[STEMS[i%10]+BRANCHES[i%12] for i in range(60)]
def jdn(y,m,d):
 a=(14-m)//12;yy=y+4800-a;mm=m+12*a-3
 return d+(153*mm+2)//5+365*yy+yy//4-32083
def date(j):
 c=j+32082;d=(4*c+3)//1461;e=c-(1461*d)//4;m=(5*e+2)//153
 return d-4800+m//10,m+3-12*(m//10),e-(153*m+2)//5+1
def gz(j):return GZ[(58+j-jdn(1287,1,15))%60]
def intr(arr,x):
 n=x//1;f=x-n
 assert 0<=n<len(arr)-1, (n,len(arr))  # J123: SUN=24 segments; ADV/RET=13
 return F(arr[n])+(arr[n+1]-arr[n])*f
N0=ORIGIN_822+1287-822
W0=F(jdn(1286,12,15))+(F((N0*44055)%(60*T),T)%1)
def model(year,k,den):
 n=ORIGIN_822+year-822
 w=W0+(year-1287)*Y
 run=((n%248057)*91371)%248057
 mean=w-F(run,T)+k*M
 p=F(27)+(F(4658)+F(19,den))/T
 ph=((F(n*3068055-run)%(p*T))/T+k*(M-p))%p
 front=ph<=p/2
 x=ph if front else ph-p/2
 moon=intr(ADV if front else RET,x)/T*(1 if front else -1)
 sun=intr(SUN,((mean-w)%Y)/(Y/24))/T
 true=mean+moon+sun
 return {"date":date(true//1),"ganzhi":gz(true//1),"fraction":float(true%1),
  "frac_exact":str(true%1),"mean_day":date(mean//1),"phase":float(ph),
  "lunar_days":float(moon),"solar_days":float(sun)}
def run():
 p100=F(27)+(F(4658)+F(19,100))/T
 p300=F(27)+(F(4658)+F(19,300))/T
 stated=F(1)+(F(8198)+F(81,100))/T
 assert M-p100==stated and M-p300!=stated
 cases=[
 (1282,8,(1282,8,5),"戊午"),
 (1286,6,(1286,5,25),"丁卯"),
 (1287,5,(1287,4,15),"壬辰"),
 (1287,7,(1287,6,13),"辛卯"),
 (1287,12,(1287,11,7),"戊午"),
 (1289,4,(1289,3,23),"庚辰"),
 (1290,9,(1290,9,5),"辛未")]
 rows=[]
 for y,k,h,g in cases:
  old=model(y,k,300);new=model(y,k,100)
  assert gz(jdn(*h))==g
  rows.append({"historical_date":h,"historical_gz":g,
               "P300":old,"P100":new,
               "P300_raw_match":old["date"]==h,"P100_raw_match":new["date"]==h})
 assert [r["P300_raw_match"] for r in rows]==[True,True,True,True,True,True,False]
 assert [r["P100_raw_match"] for r in rows]==[True,True,False,False,True,True,True]
 march=F(rows[2]["P100"]["frac_exact"])
 may=F(rows[3]["P100"]["frac_exact"])
 assert may>F(998,1000)
 low=3*(F(3,4)-march);high=5*(F(3,4)-march)
 assert F(58,1000)<low<F(59,1000)
 assert F(97,1000)<high<F(98,1000)
 # Gujin Tushu Jicheng vol15 Chunqing Xuānming leak qi-first table.
 apr=F(jdn(1287,4,14))+march
 q7=W0+Y*7/24;q8=W0+Y*8/24
 u=(apr-q7)/(q8-q7)
 assert 0<u<1
 leak=F(2210,100)+(F(1975,100)-F(2210,100))*u
 D=(F(2242,100)-leak)/100
 gth=F(3,4)-D/3; tth=F(3,4)-D/5
 assert F(24,1000)<D<F(25,1000)
 assert march<gth and march<tth
 assert F(3859,10)<F(rows[-1]["P300"]["frac_exact"])*1440<F(3861,10)
 return {"test":"J114_SOURCE_CLOSURE_AND_SEVEN_HISTORIC_CASES_PASS",
  "P100":float(p100),"P300":float(p300),"period_difference_seconds":float((p100-p300)*86400),
  "zouchā_exact":str(stated),
  "march_advance_exclusive_D_interval":[float(low),float(high)],
  "interpolated_leak_Qingming_to_Guyu":{"spring":22.42,"qingming":22.10,"guyu":19.75,
   "Apr14_leak_ke":float(leak),"D":float(D),"Goryeo_threshold":float(gth),
   "Tang_threshold":float(tth),"neither_advance":True},
  "historical_advance_fully_implemented":False,
  "source_facsimile_E3":False,"remote_CI":"NOT_RUN","rows":rows}
if __name__=="__main__":
 print(json.dumps(run(),ensure_ascii=False,indent=2))
