# GZ577: actual Python notebook blocks consolidated; standalone CLI/CI NOT_RUN.
import math, statistics as st
from fractions import Fraction as Fr
import swisseph as swe
from scipy.optimize import brentq
U=12030; A=5944808; Y=4393880/U; T=Y/2; L=88+10958/U; M=T-L; S=355253/U
GI=A*4393880; R=GI%355253; base=GI-R; t0=-R/U; J=3273619944
P=[0,1187,2276,3221,3986,4546,4869,4959,4805,4436,3842,3032,2053,954,-270,-1431,-2483,-3383,-4094,-4606,-4885,-4922,-4724,-4301,-3644,-2798,-1116,-674]
rate=[1187,1089,945,765,560,322,None,-154,-369,-594,-810,-979,-1099,None,-1161,-1052,-900,-711,-512,-279,None,198,423,657,846,1008,1116,None]
def lunar(x):
 i=int(x); r=x-i; B=P[i]
 if i==6:return B+(99*r/(10690/U) if r<=10690/U else 99-9*(r-10690/U)/(1340/U))
 if i==13:return 954-954*r/(9351/U) if r<=9351/U else -270*(r-9351/U)/(2679/U)
 if i==20:return B-(82*r/(8011/U) if r<=8011/U else 82-45*(r-8011/U)/(4019/U))
 if i==27:return B+674*r/(6672.0389/U)
 return B+rate[i]*r
def F(t):
 u=t%Y; a=L if u<T else M; x=u if u<T else u-T; l=a if x<=a else T-a; d=x if x<=a else T-x; n=int(d); r=d-n
 den=366 if (u<T)==(x<=a) else 407
 p=lambda x:100*x*(2*l-x)/den
 return (-1 if u<T else 1)*(p(n)+r*(p(n+1)-p(n)))
def wrap(x):return (x+180)%360-180
def lon(t,b):return swe.calc(t,b,swe.FLG_MOSEPH)[0][0]
sol=brentq(lambda t:wrap(lon(t,swe.SUN)-270),swe.julday(1091,12,16,0,swe.JUL_CAL)-5,swe.julday(1091,12,16,0,swe.JUL_CAL)+5)

f=2320/U; C=365.2564; jd=swe.julday(1091,12,16,0,swe.JUL_CAL)
def data(k):
 t=t0+k*S; x=((base+k*355253)*10000%3314820389)/10000/U
 q=t+(-F(t)+lunar(x))/U
 return t,x,q
def node(k,j):
 t,x,q=data(k); d=j/10000/U
 return (((base+k*355253)*10000%j)/10000/U+(-F(t)+lunar(x)*183/2331)/U)%d
def dist(k,j):
 d=j/10000/U; p=node(k,j)%(d/2); return min(p,d/2-p)
ks=[28,40,69,104,116]
for k in ks:
 t,x,q=data(k); n=math.floor(f+q)
 print(k,swe.revjul(jd+n,swe.JUL_CAL)[:3],(24+n)%60,[(j,node(k,j),dist(k,j),dist(k,j)<=(S-j/10000/U)/2) for j in (J,J+10,J+10000)])
def within(k):
 y=swe.revjul(jd+math.floor(f+data(k)[2]),swe.JUL_CAL)[0]
 return 1094<=y<=1102
allks=[k for k in range(20,150) if within(k)]
print("limits",[(j,(S-j/10000/U)/2) for j in (J,J+10,J+10000)])
print(len(allks),[(j,sum(dist(k,j)<=(S-j/10000/U)/2 for k in allks)) for j in (J,J+10,J+10000)])
for j in (J,J+10,J+10000):
 print(j,[k for k in allks if (dist(k,j)<=(S-j/10000/U)/2)!=(dist(k,j)<=(S-J/10000/U)/2)])
import bisect,itertools
hw=[13,9.5,15.5,5,4.75,17,10,23.5,7.5,11.5,10.2564,17.75,17.25,9.75,17.75,12.75,14.5,10.75,16,1,9.25,30,2.75,14.25,7,18.75,19.5,18.75]
H=[0]+list(itertools.accumulate(hw)); y0=H[7]+4.941550431
idx=[7,9,11,14,16,18,21,23,25,27,2,5]; bv=[9,6.25,15.25,3.5,5.5,10.5,12,7.5,17.25,12,3.25,8]
bounds=sorted([((H[i]+x-y0)%C,(1-j)%12) for j,(i,x) in enumerate(zip(idx,bv))])
def palace(x):return bounds[bisect.bisect_right([b[0] for b in bounds],x%C)-1][1]
start,end=883,913
print("boundaries",swe.revjul(jd+start,swe.JUL_CAL),swe.revjul(jd+end,swe.JUL_CAL),data(30),data(31))
def outputs(m,h):return ((4-m-h)%12,(m+1-h)%12,(m+1+h)%12)
def physical(t):
 s=lon(t,swe.SUN); q=lon(t,swe.MOON)
 j,p=palace((s-270)%360*C/360),palace((q-270)%360*C/360)
 return s,q,j,p
samples=[]
for n in range((end-start)*24):
 day=n//24+1; hr=n%24+.5; tt=jd+start+n/24+.5/24
 h=math.floor((hr+1)/2)%12
 s,q,j,p=physical(tt)
 star=((j+3-h)%12,(p+9-h)%12,(p+h-9)%12)
 labels=(4,5,4 if day<=15 else 5)
 outs=[outputs(m,h) for m in labels]
 samples.append((day,hr,h,s,q,j,p,star,outs,physical(tt)==physical(tt)))
print("counts",len(samples),[sum(r[8][0][i]!=r[8][1][i] for r in samples) for i in range(3)],[sum(r[8][0][i]!=r[8][2][i] for r in samples) for i in range(3)],sum(r[-1] for r in samples))
print("examples",samples[11],samples[15*24+11])
for d in [0,22.735,45.47]:
 print(d,3*d*(400-3*d)/20040,3*d*(400-3*d)/24000)
