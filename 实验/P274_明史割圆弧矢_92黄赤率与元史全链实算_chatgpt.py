#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P274 E1 ancient sagitta solver -> 92 Huangchi rates -> 28 and 12 bounds.
Source arithmetic: 明史/卷32 弧矢割圆/黄赤道差 (E2 textual edition).
Source validation numbers: 元史/卷54 黄赤道率及28宿、12次 (E2).
No fitted obliquity or epoch; original print S1 & transmission E5 OPEN.
Long independently executed version is in the P274 local experiment package.
"""
import math,bisect
D=121.75; R=D/2; G=56.0268; C=365.2575; Q=C/4
REF=[0,1.0865,2.1728,3.2588,4.3445,5.4294,6.5137,7.597,8.6793,9.7605,
 10.8406,11.9192,12.9964,14.0719,15.1459,16.2179,17.2883,18.3567,19.423,
 20.4872,21.5494,22.6093,23.6668,24.7222,25.7752,26.8258,27.874,28.9196,
 29.9628,31.0036,32.0418,33.0773,34.1105,35.1411,36.1691,37.1945,38.2174,
 39.2377,40.2554,41.2706,42.2832,43.2934,44.3009,45.3058,46.3085,47.3085,
 48.3059,49.301,50.2935,51.2836,52.2712,53.2563,54.239,55.2193,56.1973,
 57.1728,58.1459,59.1167,60.0852,61.0513,62.0152,62.9768,63.9362,64.8934,
 65.8485,66.8014,67.7523,68.701,69.648,70.593,71.5357,72.4769,73.4161,
 74.3546,75.2899,76.2242,77.1571,78.0886,79.019,79.9476,80.8751,81.8016,
 82.7271,83.6515,84.5753,85.4981,86.4203,87.3418,88.263,89.184,90.1044,91.0248]
NAMES=list("角亢氐房心尾箕斗牛女虛危室壁奎婁胃昴畢觜參井鬼柳星張翼軫")
RED=[12.10,9.20,16.30,5.60,6.50,19.10,10.40,25.20,7.20,11.35,8.9575,15.40,
 17.10,8.60,16.60,11.80,15.60,11.30,17.40,.05,11.10,33.30,2.20,13.30,6.30,17.25,18.75,17.30]
YELLOW=[12.87,9.56,16.40,5.48,6.27,17.95,9.59,23.47,6.90,11.12,9.0075,15.95,
 18.32,9.34,17.87,12.36,15.81,11.08,16.50,.05,10.28,31.03,2.11,13.,6.31,17.79,20.09,18.75]
STARTS=[("娵訾","危",12.6491),("降婁","奎",1.7363),("大梁","胃",3.7456),
 ("實沈","畢",6.8805),("鶉首","井",8.3494),("鶉火","柳",3.868),
 ("鶉尾","張",15.2606),("壽星","軫",10.0797),("大火","氐",1.1452),
 ("析木","尾",3.0115),("星紀","斗",3.7685),("玄枵","女",2.0638)]
def sag(b):
 if b==0:return 0.
 def f(x):return D*D*b*b-(D**3-D*D*x+(2*b*D-x*x)*x)*x
 lo,hi=0.,R
 assert f(lo)>0>f(hi)
 for _ in range(80):
  m=(lo+hi)/2
  if f(m)>0:lo=m
  else:hi=m
 return (lo+hi)/2
def red(y):
 x=sag(y); small=(R-x)*G/R; half=y-x*x/D
 chord=math.hypot(half,small)
 halfR=half*R/chord; cross=small*R/chord
 return halfR+(R-cross)**2/D
def avgerr(err):return math.sqrt(sum(x*x for x in err)/len(err))
def interp(q,xx,yy):
 i=max(0,min(bisect.bisect_right(xx,q)-1,len(xx)-2))
 return yy[i]+(q-xx[i])*(yy[i+1]-yy[i])/(xx[i+1]-xx[i])
def yellow_of_red(v,nodes):
 v%=C;k=min(int(v/Q),3);x=v-k*Q;nn=nodes+[Q];jj=list(range(92))+[Q]
 return (k*Q+(interp(x,nn,jj) if k%2==0 else Q-interp(Q-x,nn,jj)))%C
def red_of_yellow(v,nodes):
 v%=C;k=min(int(v/Q),3);x=v-k*Q;nn=nodes+[Q];jj=list(range(92))+[Q]
 return (k*Q+(interp(x,jj,nn) if k%2==0 else Q-interp(Q-x,jj,nn)))%C
def circ(a,b):return (a-b+C/2)%C-C/2
def cum(vals):
 out=[0.]
 for v in vals[:-1]:out.append(out[-1]+v)
 return out
def cyc(vals):return [(vals[(i+1)%len(vals)]-vals[i])%C for i in range(len(vals))]
def test(nodes):
 r0=cum(RED);y0=cum(YELLOW)
 winter=r0[NAMES.index("虛")]+6+315.1075
 starts=[yellow_of_red(r-winter,nodes) for r in r0]
 e28=[v-w for v,w in zip(cyc(starts),YELLOW)]
 origin=yellow_of_red(-winter,nodes)
 obs=[(y0[NAMES.index(n)]+off+origin)%C for _,n,off in STARTS]
 a=red_of_yellow(obs[0],nodes)
 pred=[yellow_of_red(a+i*C/12,nodes) for i in range(12)]
 e12=[circ(p,o)*360/C for p,o in zip(pred,obs)][1:]
 return avgerr(e28),avgerr(e12),max(abs(x) for x in e12)
if __name__=="__main__":
 assert len(REF)==92 and abs(sum(RED)-C)<1e-8 and abs(sum(YELLOW)-C)<1e-8
 nodes=[red(i) for i in range(92)]
 e=[x-y for x,y in zip(nodes,REF)]
 assert abs(sag(24)-4.848261202163582)<1e-8
 assert .00010<avgerr(e)<.00013 and max(map(abs,e))<.0007
 r28,r12,max12=test(nodes)
 b28,b12,_=test([float(i) for i in range(92)])
 assert .003<r28<.005 and r12<.01 and b28>.8 and b12>2.
 print("P274 verified 92/92 ; 92 RMSE old",avgerr(e),"max",max(map(abs,e)),
       "outlier y",max(range(92),key=lambda i:abs(e[i])))
 print("P274 source-sagitta24",sag(24))
 print("P274 28-mansion end-to-end RMSE old",r28)
 print("P274 11-heldout 12-cis RMSE modern degree",r12,"max",max12)
 print("P274 identity negative control 28 old",b28,"12 modern",b12)
 print("E1 arithmetic PASS / E2 digital text / S1 original ink not yet double-read / E5 open")
