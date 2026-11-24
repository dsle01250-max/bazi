"""P415: inner planet mean conjunction enumeration and conditional correction controls.
Modern Moshier only scores predictions. No-double is a negative control, not an emendation."""
from fractions import Fraction as F
import numpy as np
import swisseph as swe
U,S,N0=3040,1110343,96961740
Y=F(S,U);C=F(4441519,12160);D0=N0*S//U
jd0=swe.julday(723,12,18,0,swe.JUL_CAL)-108.95/360
A=np.array([0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0])
kn=np.arange(25)*float(Y)/24+A/U
PARS={"Venus":(177503012,3053,[255,231,198,156,105,45],797,209,swe.VENUS),"Mercury":(35227972,13678,[643,585,501,391,255,93],286,287,swe.MERCURY)}
def phase(t):
 n=N0+int((t-jd0)/float(Y))
 while t<jd0+float(F(n*S,U)-D0):n-=1
 while t>=jd0+float(F((n+1)*S,U)-D0):n+=1
 return t-(jd0+float(F(n*S,U)-D0))
def sol(t):return float(np.interp(phase(t),kn,A/U))
def wrap(x):return (x+180)%360-180
def calc(t,p):return swe.calc_ut(t,p,swe.FLG_MOSEPH)[0][0]
def elong(t,p):return wrap(calc(t,p)-calc(t,swe.SUN))
def roots(p,lo,hi):
 a=swe.julday(lo,1,1,0,swe.JUL_CAL);end=swe.julday(hi+1,1,1,0,swe.JUL_CAL);ga=elong(a,p);out=[]
 while a<end:
  b=min(a+2,end);gb=elong(b,p)
  if ga*gb<0 and abs(ga-gb)<180:
   l,h=a,b
   for _ in range(30):
    m=(l+h)/2
    if elong(m,p)*ga>0:l=m
    else:h=m
   out.append(((l+h)/2,0 if ga<0 else 1))
  a,ga=b,gb
 return out
def make_prog(rs,d):
 T=(S+d)/U;Q=T/4;L=T/24
 c=2*rs[1]-rs[0]-rs[2]
 B=[None]+[F(rs[i]+rs[i+1],2)+F(c,4) for i in range(4)]
 B[0]=2*rs[0]-B[1];B.append(2*rs[4]-B[4]);B.append(2*rs[5]-B[5])
 def prog(x):
  x=x%T;i=int(x//Q);z=x-i*Q
  if i%2:z=Q-z
  j=min(5,int(z//L));u=(z-j*L)/L
  return (sum(rs[:j])+B[j]*u+(B[j+1]-B[j])*u*u/2)*(1 if i<2 else -1)
 return prog
def gen(name):
 R,d,rs,m,k,p=PARS[name];R=F(R,100);d=F(d,100);prog=make_prog(rs,d);events=[]
 for n in range(N0-3,N0+80):
  Dn=n*S//U;limit=(n+1)*S//U-Dn;P=R/U;O=(n*d%(C*U))/U
  first=((R-Dn*U%R)/U)%P
  x=first-P/2 if first>=P/2 else first;typ=1 if first>=P/2 else 0
  while x<limit:
   t=jd0+Dn-D0+float(x)
   events.append((t,typ,float(prog(x-O)*F(m,760*k)),float(prog(x-O)*(F(515,760*83) if name=="Venus" else F(500,760*198)))))
   x+=P/2;typ=1-typ
 return events,float(R/U)
def predict(name,mode,mult=1):
 ev,P=gen(name);factor=2 if name=="Venus" else 1;out=[];up=None
 for t,k,c,c2 in ev:
  f=factor*mult
  if mode=="mean":q=t
  elif mode=="upper_propagate":
   if k==0:up=t+f*c;up+=sol(up);q=up
   else:
    if up is None:continue
    q=up+P/2
  else:
   corr=c if k==0 or mode!="ind_stage" else c2
   q=t+f*corr
   if mode=="ind_reverse" and k==1:q=t-f*corr
   q+=(-1 if mode in ["ind_reverse","ind_solar_reverse"] and k==1 else 1)*sol(q)
  out.append((q,k))
 return out
def stats(pred,rr,lo,hi):
 start=swe.julday(lo,1,1,0,swe.JUL_CAL);end=swe.julday(hi+1,1,1,0,swe.JUL_CAL);result=[]
 for k in (0,1):
  pts=[t for t,j in pred if j==k];true=[t for t,j in rr if j==k]
  inds=[min(range(len(pts)),key=lambda i:abs(pts[i]-t)) for t in true]
  errs=np.array([pts[i]-t for i,t in zip(inds,true)])
  result.append((sum(start<=t<end for t in pts),len(true),len(set(inds)),float(np.mean(abs(errs))),float(np.mean(errs)),float(max(abs(errs)))))
 return result
def water_conservation():
 def f(d,n=0):return F(d*760+n,760)
 half=[(f(16,715),f(33,715)),(f(12),f(17)),(f(9),f(9)),(f(6),f(4)),(f(3),F(0)),(f(11),-f(6))]
 rows=half+half[::-1]
 K=[(286,287),(286,287),(495,194),(496,195),(497,196),(498,197),(500,198),(498,198),(497,196),(496,195),(493,194),(286,287),(286,287)]
 R=F(35227972,100);d=F(13678,100);prog=make_prog([643,585,501,391,255,93],d);ls=[F(0)]
 for t,v in rows:ls.append(ls[-1]+t)
 n_cycles=0;minD=999;minL=999;maxdelta=0;spill=0;pre_max=0;minslow=999;fast_abs=[]
 for n in range(N0,N0+40):
  Dn=n*S//U;limit=(n+1)*S//U-Dn;P=R/U;O=(n*d%(C*U))/U
  x=((R-Dn*U%R)/U)%P
  while x<limit:
   t=jd0+Dn-D0+float(x)
   if swe.julday(724,1,1,0,swe.JUL_CAL)<=t<swe.julday(763,1,1,0,swe.JUL_CAL):
    tc=t+float(prog(x-O)*F(286,760*287));cor=F(sol(tc));xx=x-O+prog(x-O)*F(286,760*287)+cor
    bb=[prog(xx+l)*F(m,760*k) for l,(m,k) in zip(ls,K)];ds=[v-u for u,v in zip(bb,bb[1:])]
    days=[row[0]+z for row,z in zip(rows,ds)];arcs=[row[1]+(z if row[1] else 0) for row,z in zip(rows,ds)]
    arcs[3]+=ds[4];arcs[8]+=ds[7]
    for j,stay,slow in [(1,4,3),(10,7,8)]:
     days[j]=rows[j][0];pre_max=max(pre_max,abs(float(ds[1]+ds[10])));q=days[stay]+ds[j]
     if q<0:spill+=1;days[stay]=F(0);days[slow]+=q
     else:days[stay]=q
     fast_abs.append(float(ds[j]))
    assert sum(days)==sum(t for t,v in rows)+bb[-1]-bb[0]
    assert sum(arcs)==sum(v for t,v in rows)+bb[-1]-bb[0]
    assert sum(days)==sum(arcs)
    n_cycles+=1;minD=min(minD,float(min(days)));minL=min(minL,float(days[4]),float(days[7]));minslow=min(minslow,float(days[3]),float(days[8]))
   x+=P
 print("water",n_cycles,minD,minL,minslow,spill,pre_max,min(fast_abs),max(fast_abs))
if __name__=="__main__":
 for name in PARS:
  ev,P=gen(name)
  print(name,"max gap deviation",max(abs(b[0]-a[0]-P/2) for a,b in zip(ev,ev[1:])),"alternates",all(a[1]!=b[1] for a,b in zip(ev,ev[1:])))
  for lo,hi in [(724,762),(763,779)]:
   rr=roots(PARS[name][-1],lo,hi)
   for mode in ["mean","upper_propagate","ind_same","ind_solar_reverse","ind_reverse","ind_stage"]:print(name,lo,mode,stats(predict(name,mode),rr,lo,hi))
   if name=="Venus":print("no_double",stats(predict(name,"ind_same",.5),rr,lo,hi))
   if lo==724:print("swapped",stats([(t,1-k) for t,k in predict(name,"mean")],rr,lo,hi))
 water_conservation()
