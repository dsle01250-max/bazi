import math,json
import numpy as np
import swisseph as swe
from scipy.optimize import brentq
U=8400; S=40000; Y=3068055*S; P=248057*S; A=23145819*400; N=7070138; DAY=U*S
off=2021279-N*Y//DAY
Q=365+(2153+299/300)/8400
K=[0]
for r in [60,50,40,30,18,6,-6,-18,-30,-40,-50,-60,-60,-50,-40,-30,-18,-6,6,18,30,40,50,60]: K.append(K[-1]+Y//24-r*100*S)
C=[0,449,823,1122,1346,1481,1526,1481,1346,1122,823,449,0,-449,-823,-1122,-1346,-1481,-1526,-1481,-1346,-1122,-823,-449,0]
a1=[0,830,1556,2162,2633,2970,3172,3218,3136,2912,2546,2037,1394,646];a2=[0,830,1556,2154,2618,2947,3142,3188,3106,2881,2515,2014,1386,646]
def trunc(a,b):return (abs(a)//abs(b))*(1 if a*b>=0 else -1)
def lerp(tab,x):
 i=0
 while i<len(tab)-2 and x>=tab[i+1][0]:i+=1
 l,a=tab[i];h,b=tab[i+1];return a+trunc((b-a)*(x-l),h-l)
mt=[]
for side,ar in enumerate([a1,a2]):
 h=side*A//2
 for i,v in enumerate(ar):mt.append((h+i*DAY,v*S*(-1 if side else 1)))
 mt.append((h+A//4,(ar[6]+53)*S*(-1 if side else 1)))
mt=sorted(mt+[(A,0)]);solar=list(zip(K,[v*S for v in C]))
R=[1012,1026,1042,1060,1078,1096,1115,1134,1153,1172,1191,1209,1223,1234,1234,1220,1203,1185,1167,1149,1131,1112,1093,1074,1056,1039,1024,1012]
def rate(t):
 p=t%A;h=int(p>=A//2);return R[14*h+min(13,(p-h*(A//2))//DAY)]/84
def sr(t):
 p=t%Y;i=min(np.searchsorted(K,p,side='right')-1,23);return Q/24/((K[i+1]-K[i])/DAY)
lon=113+8/60+44/3600
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
def wrap(x):return (x+180)%360-180
def phase_error(t,q):return wrap(swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0][0]-swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0]-90*q)
def metric(x):return dict(n=len(x),mae=float(np.mean(abs(x))),bias=float(np.mean(x)),max=float(np.max(abs(x))))
vmean=360/(P/DAY);e=10+19/60;r=5+15/60;Rdef=60-e
# Only the syzygy/quadrature slices; no prosneusis away from those elongations.
def ptolemy(a):
 return np.degrees(np.arctan2(r*np.sin(a),Rdef-e+r*np.cos(a))-np.arctan2(r*np.sin(a),60+r*np.cos(a)))
def audit(i,j):
 rows=[]
 for k in range((N+i)*Y//P,(N+j)*Y//P):
  for q in range(4):
   t=k*P+q*P//4;dt=t+lerp(solar,t%Y)+lerp(mt,t%A);day,f=divmod(dt,DAY);ut=day+off-.5-lon/360+f/DAY
   root=brentq(lambda x:phase_error(x,q),ut-1,ut+1,xtol=1e-9)
   a=2*np.pi*(t%A/A);v=(rate(dt)-sr(dt))*360/Q;err=(ut-root)*1440
   shift=2.548*np.sin(a)/vmean*1440 if q%2 else 0
   local=2.548*np.sin(a)/v*1440 if q%2 else 0
   indian=(2+29/60)*np.sin(a)/vmean*1440 if q%2 else 0
   pt=ptolemy(a)/vmean*1440 if q%2 else 0
   rows.append([k,q,day+off,err,err+shift,err+local,err-shift,err+indian,err+pt,err+2.548*np.sin(a)/vmean*1440,shift])
 data=np.array(rows);names=['base','modern_mean','modern_local','reverse','indian_slice','ptolemy_slice','all_phases'];stats={name:[metric(data[data[:,1]==q,c]) for q in range(4)] for c,name in enumerate(names,3)}
 return dict(window=[i,j],firstJDN=int(data[0,2]),lastJDN=int(data[-1,2]),n=len(rows),stats=stats,quarterImproved={name:int(np.sum(abs(data[data[:,1]%2==1,c])<abs(data[data[:,1]%2==1,3]))) for c,name in enumerate(names,3) if c>3},quarterN=int(np.sum(data[:,1]%2==1)))
if __name__=='__main__':
 out=dict(swe=swe.version,windows=[audit(-71,0),audit(0,71),audit(71,142)],ptolemyParameters=[e,Rdef,r],ptolemyMaxCorrection=float(max(abs(ptolemy(np.linspace(0,2*np.pi,36001))))),method='Frozen half-open month ranges, no duplicate boundary phase; no parameter fitting. Indian and Ptolemy quarter slices on shared ancient phase, not full historical ephemerides.')
 print(json.dumps(out,ensure_ascii=False,indent=2))
