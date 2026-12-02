# GZ558 consolidated actually executed Python blocks. No independent CLI rerun after upload.
from fractions import Fraction as F
from itertools import accumulate
from collections import Counter
import swisseph as s
import numpy as np
H=list("娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗女虚危室壁奎")
L=[48,40,56,54,52,20,72,70,44,48,36,44,78,66,62,72,52,8,6,4,4,19,18,40,42,12,74]
b=[8,18,10,14,12,8,22,13,9,14,13,13,19,12,12,15,10,6,13,13,12,18,11,12,21,17,15]
assert len(H)==27 and sum(b)==360
# Lalla and Bhaskara I historical transcription; polar longitude, not true ecliptic longitude.
bh=[F(x)+(F(1,2) if h in "箕女尾星虚胃斗" else 0) for h,x in zip(H,accumulate(b))]
la=[F(i*800+10*v,60) for i,v in enumerate(L)]
labels=[1 if h in "奎娄胃昴毕觜" else -1 if h in "心尾箕斗女虚危室壁" else 0 for h in H]
mid=[F(40,3)*i+F(20,3) for i in range(27)]
def sign(x,t):return 1 if x>t else -1 if x< -t else 0
def classify(v,a,b,sgn):return -sgn if v<a else sgn if v>b else 0
for n,arr in [('Lalla',la),('Bhaskara',bh)]:
 d=[m-a for m,a in zip(mid,arr)]
 print(n,[(h,float(x),y) for h,x,y in zip(H,d,labels)])
 for t in [0,1,2,3,4,5,6,F(20,3)]:
  p=[sign(x,t) for x in d]
  print(t,sum(x==y for x,y in zip(p,labels)),sum(-x==y for x,y in zip(p,labels)),Counter(p))
 print('range',{g:(float(min(x for x,y in zip(d,labels) if y==g)),float(max(x for x,y in zip(d,labels) if y==g))) for g in [-1,0,1]})
 u=sorted(set(d));cuts=[u[0]-1]+[(a+b)/2 for a,b in zip(u,u[1:])]+[u[-1]+1]
 for sg in [1,-1]:
  res=[(sum(classify(x,a,b,sg)==y for x,y in zip(d,labels)),a,b) for a in cuts for b in cuts if a<=b]
  best=max(x[0] for x in res)
  print('best',n,sg,best,[(str(a),str(b)) for score,a,b in res if score==best][:8])
flags=s.FLG_MOSEPH|s.FLG_NONUT
t=s.julday(759,7,1,12,s.JUL_CAL)
stars=["beAri","41Ari","etaTau","Aldebaran","lamOri","Betelgeuse","Pollux","deCnc","epHya","Regulus","deLeo","Denebola","deCrv","Spica","Arcturus","alLib","deSco","Antares","lamSco","deSgr","sigSgr","Altair","beDel","lamAqr","alPeg","gaPeg","zePsc"]
for h,st in zip(H,stars):
 try: print('catalog',h,st,s.fixstar2_ut(st,t,flags)[0][:2])
 except Exception as e:print('catalog missing',h,str(e))
# Polar longitude is the ecliptic intersection of the equatorial hour circle.
def polar(lon,lat,eps):
 l,b,e=np.deg2rad([lon,lat,eps])
 a=np.arctan2(np.sin(l)*np.cos(e)-np.tan(b)*np.sin(e),np.cos(l))
 return np.rad2deg(np.arctan2(np.sin(a)/np.cos(e),np.cos(a)))%360
def wrap(x):return (x+180)%360-180
for yr in [759,930]:
 ts=np.arange(s.julday(yr,1,1,0,s.JUL_CAL),s.julday(yr+1,1,1,0,s.JUL_CAL),.25)
 ec=[];po=[]
 for t in ts:
  eps=s.calc_ut(t,s.ECL_NUT,flags)[0][1]
  m=s.calc_ut(t,s.MOON,flags)[0];st=s.fixstar2_ut("Spica",t,flags)[0]
  ec.append((m[0]-st[0]+180)%360)
  po.append((polar(m[0],m[1],eps)-polar(st[0],st[1],eps)+180)%360)
 ec=np.array(ec);po=np.array(po)
 k=np.floor(po/(360/27)).astype(int);lab=np.array(labels)[k]
 print('YEAR',yr,len(ts),'coord',np.max(abs(wrap(ec-po))),sum((ec//(360/27)).astype(int)!=k))
 for name,arr in [('Lalla',la),('Bhaskara',bh)]:
  d=wrap(po-np.array(arr,float)[k])
  for tol in [0,1,3]:
   p=np.where(d>tol,1,np.where(d< -tol,-1,0))
   print(name,tol,sum(p==lab),sum(-p==lab),Counter(p))
  print('both sign',sum(np.any(d[k==i]>0) and np.any(d[k==i]<0) for i in range(27)))
# RET-007 conditional reflection, not historical new sample.
for dn,dz in [(0,0),(1,0),(0,1),(1,1),(-1,-1)]:
 matches=sum((4-(n+dn)-h)%12==(5-(1+n+dz+h))%12 for n in range(1,13) for h in range(12))
 print('label',dn,dz,matches)
# No actual full modern star catalog in current environment; only Spica resolved.
# Separate Spica anchor for each coordinate is a diagnostic convention, not ancient zero point.
# No historical observation or calendar date label recovered by the moon comparison.
