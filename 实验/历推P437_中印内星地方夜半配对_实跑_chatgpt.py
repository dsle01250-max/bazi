import numpy as np, math, swisseph as swe
from fractions import Fraction as F
from bisect import bisect_right

# Direct transcription P415/416/417/418/423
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
def sun(t):return (270+360*(phase(t)-sol(t))/float(Y))%360
def wrap(x):return (x+180)%360-180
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
def f(d,n=0):return F(d*760+n,760)
base=[(f(41,719),f(52,719)),(f(171),f(206)),(f(12),f(12)),(f(42),f(31)),(f(8),F(0)),(f(10),-f(5)),(f(6),-f(5))]
alt7=base.copy();alt7[-1]=(f(7),-f(5))
alt43=base.copy();alt43[3]=(f(43),f(31))
KV=[(797,209),(791,209),(515,156),(515,137),(515,92),(515,86),(515,84),(515,83),(515,84),(515,86),(515,92),(515,137),(515,156),(797,209),(797,209)]
KM=[(286,287),(286,287),(495,194),(496,195),(497,196),(498,197),(500,198),(498,198),(497,196),(496,195),(493,194),(286,287),(286,287)]
water=[(f(16,715),f(33,715)),(f(12),f(17)),(f(9),f(9)),(f(6),f(4)),(f(3),F(0)),(f(11),-f(6))]
def events(name):
 R,d,rs,m,k,p=PARS[name];R=F(R,100);d=F(d,100);prog=make_prog(rs,d);P=R/U
 out=[]
 for n in range(N0-3,N0+102):
  Dn=n*S//U;limit=(n+1)*S//U-Dn;O=(n*d%(C*U))/U
  first=((R-Dn*U%R)/U)%P
  x=first-P/2 if first>=P/2 else first;typ=1 if first>=P/2 else 0
  while x<limit:
   t=jd0+Dn-D0+float(x);c=prog(x-O)*F(m,760*k);fac=2 if name=="Venus" else 1
   tc=t+float(fac*c);q=tc+sol(tc);corr=fac*c+F(sol(tc))
   out.append((q,typ,x-O+corr));x+=P/2;typ=1-typ
 return out
def segments(name,half,typ,xx,kind):
 rows=half+half[::-1];h=len(half);i0=typ*h;i1=i0+h;rows=rows[i0:i1]
 D=[a for a,b in rows];V=[b for a,b in rows];ls=[F(0)]
 for a in D:ls.append(ls[-1]+a)
 if kind=="raw":return D,V
 R,d,rs,_,_,p=PARS[name];prog=make_prog(rs,F(d,100));K=KV if name=="Venus" else KM
 b=[prog(xx+l)*F(a,760*c) for l,(a,c) in zip(ls,K[i0:i1+1])]
 delta=[v-u for u,v in zip(b,b[1:])]
 D=[a+z for a,z in zip(D,delta)]
 V=[a+z if a else a for a,z in zip(V,delta)]
 stay=4 if typ==0 else (2 if name=="Venus" else 1)
 slow=stay-1 if typ==0 else stay+1
 V[slow]+=delta[stay]
 if name=="Mercury" and kind=="special":
  fast=1 if typ==0 else 4
  D[fast]=rows[fast][0];D[stay]+=delta[fast]
  if D[stay]<0:D[slow]+=D[stay];D[stay]=F(0)
 assert sum(V)==sum(b for a,b in rows)+sum(delta)
 assert sum(D)==sum(a for a,b in rows)+sum(delta)
 return D,V
dv=[F(16,3*760),-F(9,5*760),F(0),-F(10,760),F(0),-F(9,760),-F(15,760)]
dm=[F(22,760),-F(50,760),F(0),-F(76,760),F(0),-F(31,760)]
def cum(D,V,d):
 return np.r_[0,np.cumsum([float(a) for a in D])],np.r_[0,np.cumsum([float(a) for a in V])],np.array(D,dtype=float),np.array(V,dtype=float),np.array(d,dtype=float)
def calc_at(model,z):
 B,A,D,V,d=model;k=np.searchsorted(B,z,side="right")-1
 u=z-B[k];n=np.floor(u);h=n*(n-1)/2+(u-n)*n
 N=np.floor(D[k]);hd=N*(N-1)/2+(D[k]-N)*N
 return A[k]+V[k]*u/D[k]+d[k]*(h-u*hd/D[k])
ev={p:events(p) for p in PARS}
print(jd0,[(p,len(e),all(a[0]<b[0] for a,b in zip(e,e[1:]))) for p,e in ev.items()])

# Frozen P435, independent names
BI=1577917828; offsetI=714402296627; AI=1811945
RI={'Sun':4320000,'Mercury':17937060,'Venus':7022376}
apsI={'Sun':387,'Mercury':368,'Venus':535}
paramsI={'Mercury':((30,28),(133,132)),'Venus':((12,11),(262,260))}
TI=np.array([0,225,449,671,890,1105,1315,1520,1719,1910,2093,2267,2431,2585,2728,2859,2978,3084,3177,3256,3321,3372,3409,3431,3438]); XI=np.arange(25)*225; rad=3438
q=lambda x:np.floor(x+.5)
def sinT(x):
 x=np.mod(x,21600); sign=np.where(x<=10800,1,-1); x=x%10800; x=np.minimum(x,10800-x)
 return sign*np.interp(x,XI,TI)
def inv(x):return np.sign(x)*np.interp(np.abs(x),TI,XI)
def eq(x,u,p,kind):
 k=(u-x)%21600;b=q(sinT(k));c=q(sinT(k+5400));per=q(60*p[0]+60*(p[1]-p[0])*np.abs(b)/rad)/60
 bb=q(b*per/360);cc=q(c*per/360);H=q(np.hypot(rad+cc,bb))
 return q(inv(q(rad*bb/H) if kind=='s' else bb))
def four(m,u,v,mp,sp):
 x=m+eq(m,u,sp,'s')/2;y=x+eq(x,v,mp,'m')/2;z=m+eq(y,v,mp,'m');return z+eq(z,u,sp,'s')
jdK=swe.julday(1860,1,1,0,swe.GREG_CAL)-(5*3600+3*60+8)/86400-AI
def angleI(d,r,den=BI):return np.array([float((21600*x*r/den)%21600) for x in d])
def ayana(x):
 ph=(360*600*x/BI)%360;return -F(3,10)*(ph if ph<=90 else 180-ph if ph<=270 else ph-360)
wins=[(724,762),(763,779),(780,799),(800,819)]
TABLES=[("Venus",base,dv,"raw"),("Venus",alt7,dv,"7"),("Venus",alt43,dv,"43"),("Mercury",water,dm,"M")]
def get_china(lo,hi,name,half,ds,kind):
 start=swe.julday(lo,1,1,0,swe.JUL_CAL);end=swe.julday(hi+1,1,1,0,swe.JUL_CAL)
 expected=np.arange(math.ceil(start-jd0),math.ceil(end-jd0),dtype=np.int64)
 rows={}; n_ev=0;invalid=0; max_off=0;zero=0
 for (t,typ,xx),(nt,_,_) in zip(ev[name],ev[name][1:]):
  if nt<=start or t>=end:continue
  D,V=segments(name,half,typ,xx,kind);d=ds if typ==0 else [-a for a in ds[::-1]]
  n_ev+=1;zero+=sum(a==0 for a in D)
  if any(a<0 or (a==0 and v!=0) for a,v in zip(D,V)):
   invalid+=1;continue
  h=1-F(t-jd0)%1
  zs=np.arange(float(h),min(float(sum(D)),nt-t),1)
  zs=zs[(t+zs>=start)&(t+zs<end)]
  if not len(zs):continue
  ts=t+zs;idx=np.rint(ts-jd0).astype(np.int64)
  max_off=max(max_off,float(np.max(np.abs(ts-(jd0+idx)))))
  assert np.all(np.abs(ts-(jd0+idx))<1e-8)
  pred=(sun(t)+calc_at(cum(D,V,d),zs)*360/float(C))%360
  for i,j,predj in zip(idx,ts,pred):
   assert int(i) not in rows
   rows[int(i)]=(j,predj,typ)
 assert set(rows)<=set(expected)
 return rows,dict(grid=len(expected),n_ev=n_ev,invalid=invalid,zero=zero,offset=max_off)
china_res={}
for lo,hi in wins:
 for name,half,ds,tag in TABLES:
  kind="leave" if name=="Venus" else "special"
  rr,meta=get_china(lo,hi,name,half,ds,kind)
  china_res[lo,tag]=rr,meta
  print(lo,name,tag,len(rr),meta)

flags=swe.FLG_MOSEPH|swe.FLG_NONUT
def score(name,rr,ids):
 ids=sorted(ids);ts=np.array([rr[i][0] for i in ids]);cl=np.array([rr[i][1] for i in ids]);typ=np.array([rr[i][2] for i in ids])
 d=[F(j-jdK)+offsetI for j in ts];s=angleI(d,RI['Sun']);a=angleI(d,apsI['Sun'],1000*BI);ST=(s+eq(s,a,(14,13+2/3),'m'))/60
 ay=np.array([float(ayana(x-offsetI)) for x in d])
 body=angleI(d,RI[name]);ap=angleI(d,apsI[name],1000*BI);L=four(s,body,ap,*paramsI[name])/60
 pt=np.array([swe.calc_ut(j,PARS[name][-1],flags)[0][0] for j in ts]);st=np.array([swe.calc_ut(j,swe.SUN,flags)[0][0] for j in ts]);cs=np.array([sun(t) for t in ts])
 e=np.column_stack([wrap(cl-pt),wrap(L+ay-pt),wrap((cl-cs)-(pt-st)),wrap((L-ST)-(pt-st))])
 return e,typ
def stat(e):
 return [len(e),*np.mean(abs(e),axis=0),*np.sum(abs(e[:,[0,2]])<abs(e[:,[1,3]]),axis=0),*np.sum(abs(e[:,[0,2]])==abs(e[:,[1,3]]),axis=0)]
own={};common={};out=[]
for lo,hi in wins:
 vcommon=set.intersection(*(set(china_res[lo,k][0]) for k in ['raw','7','43']))
 print('common',lo,len(vcommon))
 for name,half,ds,tag in TABLES:
  rr,meta=china_res[lo,tag];e,typ=score(name,rr,rr);own[lo,tag]=e
  ec,tc=score(name,rr,vcommon if name=='Venus' else rr);common[lo,tag]=ec
  print(lo,tag,'own',stat(e),'common',stat(ec))
  out.append([lo,tag,meta['grid'],len(rr),*stat(ec)])
for tag in ['raw','7','43','M']:
 print('TOTAL',tag,'own',stat(np.concatenate([own[lo,tag] for lo,hi in wins])),'common',stat(np.concatenate([common[lo,tag] for lo,hi in wins])))

# Independent common Venus/Mercury dates; score same absolute JD.
for lo,hi in wins:
 vr=china_res[lo,'raw'][0];mr=china_res[lo,'M'][0];ids=set(vr)&set(mr)
 ve,vt=score('Venus',vr,ids);me,mt=score('Mercury',mr,ids)
 print(lo,len(ids),[float(x) for x in stat(ve)[1:5]],[float(x) for x in stat(me)[1:5]])
print('grid',sum(china_res[lo,'raw'][1]['grid'] for lo,hi in wins))
# Is original stage label raw actually raw rows with corrections? yes.
for name,tag in [('Venus','raw'),('Mercury','M')]:
 es=[];ty=[]
 for lo,hi in wins:
  rr=china_res[lo,tag][0];e,t=score(name,rr,rr);es.append(e);ty.append(t)
 e=np.concatenate(es);t=np.concatenate(ty)
 print(name,'phase0',stat(e[t==0]),'phase1',stat(e[t==1]))
