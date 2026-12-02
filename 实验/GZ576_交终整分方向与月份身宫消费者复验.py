# GZ576: actual Python blocks consolidated using GZ575 definitions; standalone CLI/CI NOT_RUN.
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
rows=[]
for j in range(96,548,2):
 t=t0+j*S/4; x=((base*4+j*355253)*2500%3314820389)/10000/U
 corr=(-F(t)+lunar(x)*183/2331)/U
 rt=brentq(lambda z:wrap(lon(z,swe.MOON)-lon(z,swe.SUN)-(j%4)*90),sol+t-3,sol+t+3)
 beta=swe.calc(rt,swe.MOON,swe.FLG_MOSEPH)[0][1]
 true=(lon(rt,swe.MOON)-lon(rt,swe.MEAN_NODE))%360
 yr,mo,da,h=swe.revjul(rt,swe.JUL_CAL)
 def phi(J):return ((((base*4+j*355253)*2500)%J)/10000/U+corr)%(J/10000/U)/(J/10000/U)*360
 rows.append(dict(j=j,year=yr,date=f"{yr}-{mo:02}-{da:02}",beta=beta,true=true,p=phi(J),p10=phi(J+10),p10000=phi(J+10000),jd=rt))
def metrics(rr,key,off=0):
 e=[wrap(r[key]+off-r['true']) for r in rr]
 return len(e),st.mean(map(abs,e)),st.mean(e),max(map(abs,e)),st.mean(abs(r['beta']-5.145*math.sin(math.radians(r[key]+off))) for r in rr)
train=[r for r in rows if r['year']==1094]; test=[r for r in rows if 1095<=r['year']<=1102]

for key in ['p','p10','p10000']:
 for off in [0,180]:
  print(key,off,metrics(train,key,off),metrics(test,key,off))
raw=Fr(J,10000); alt=raw+1; small=raw+Fr(1,1000)
for k in [raw,small,alt]:
 print(float(k),float((355253-k)/355253),float((355253-k)/355253-Fr(183,2331)),float(k/900),float(k/U))
print("implied",float(355253*(1-Fr(183,2331))))
for k in ['p','p10','p10000']:
 for orient in ([0,180] if k=='p10000' else [0]):
  offset=-st.mean(wrap(r[k]+orient-r['true']) for r in train)
  print(k,orient,offset,metrics(test,k,orient+offset))
f=2320/U; C=365.2564
def E(t):
 u=t%Y; a,b=(L,M) if u<T else (M,L); x=u if u<T else u-T
 return (1 if u<T else -1)*(x*(2*a-x)/(3294 if u<T else 3659) if x<=a else (T-x)*(2*b-(T-x))/(3659 if u<T else 3294))
actual=[3.855259249000482,30.932678941705674,60.910121767048466,93.6819301442508,126.56672264799565,157.72668770835543,186.82388237678776,216.26420905298943,248.01709139385292,281.2137378594799,313.29044633966566,342.36694359608805]
def dawn(t):
 u=t%Y; x=(u+E(u))%Y; s=x%T; k=min(s,T-s); z=k*k*700/9703; zz=z+z*(601.5-z)/2670
 return 2100.25+zz if Y/4<=x<3*Y/4 else 3308.25-zz
lrows=[]
for k in range(-1,16):
 t=(k*355253-R)/U; x=((base+k*355253)*10000%3314820389)/10000/U
 qold=t+(F(t)+lunar(x))/U; q=t+(-F(t)+lunar(x))/U
 n=math.floor(f+q); frac=(f+q)%1; noon=n-f+.5
 th=.75-(2706.748365481073-dawn(noon))/(3*U) if Y/4<=noon%Y<3*Y/4 else .75
 lrows.append(dict(k=k,t=t,qold=qold,q=q,n=n,gate=n+int(frac>=th),oldn=math.floor(f+qold)))
q0=Y/12
lists=dict(mean=[r['t'] for r in lrows],meanCivil=[math.floor(f+r['t'])-f for r in lrows],oldtrue=[r['qold'] for r in lrows],oldCivil=[r['oldn']-f for r in lrows],true=[r['q'] for r in lrows],trueCivil=[r['n']-f for r in lrows],gate=[r['gate']-f for r in lrows])
def lunarM(a,t):return (10+max(i for i,x in enumerate(a) if x<=t))%12
def build(t):return (11+math.floor(t/q0+.5))%12
def getJ(t):return (1-max([-1]+[i for i,x in enumerate(actual) if x<=t]))%12
labs={k:(lambda t,v=v:lunarM(v,t)) for k,v in lists.items()}
labs.update(build=build,R4=lambda t:-getJ(t)%12,R5=lambda t:(1-getJ(t))%12)
edges=sorted(set([0,Y]+[x for v in lists.values() for x in v if 0<x<Y]+actual+[(i+.5)*q0 for i in range(12)]))
def mismatch(a,b):
 return sum(y-x for x,y in zip(edges,edges[1:]) if labs[a]((x+y)/2)!=labs[b]((x+y)/2))
pairs=[('mean','true'),('meanCivil','trueCivil'),('true','trueCivil'),('trueCivil','build'),('trueCivil','R4'),('trueCivil','R5'),('oldtrue','true'),('oldCivil','trueCivil'),('gate','build'),('gate','R4'),('gate','R5'),('gate','trueCivil')]
print({a+'-'+b:mismatch(a,b) for a,b in pairs},lrows)
import bisect,itertools
hw=[13,9.5,15.5,5,4.75,17,10,23.5,7.5,11.5,10.2564,17.75,17.25,9.75,17.75,12.75,14.5,10.75,16,1,9.25,30,2.75,14.25,7,18.75,19.5,18.75]
H=[0]+list(itertools.accumulate(hw)); y0=H[7]+4.941550431
idx=[7,9,11,14,16,18,21,23,25,27,2,5]; bv=[9,6.25,15.25,3.5,5.5,10.5,12,7.5,17.25,12,3.25,8]
bounds=sorted([((H[i]+x-y0)%C,(1-j)%12) for j,(i,x) in enumerate(zip(idx,bv))])
def palace(x):
 x=x%C
 i=bisect.bisect_right([b[0] for b in bounds],x)-1
 return bounds[i][1]
D=[0,-1.31,-2.53,-3.57,-4.43,-5.05,-5.41,-5.51,-5.34,-4.93,-4.27,-3.37,-2.28,-1.06,.30,1.59,2.76,3.76,4.55,5.12,5.43,5.47,5.25,4.78,4.05,3.11,1.99,.75]
inc=[-1.31,-1.22,-1.04,-.86,-.62,-.36,None,.17,.41,.61,.90,1.09,1.22,None,1.29,1.17,1,.79,.57,.31,None,-.22,-.47,-.73,-.94,-1.12,-1.24,None]
An=331482.0389/U; x0=(base*10000%3314820389)/10000/U; v=13.36875
def corr(x):
 i=int(x); r=x-i; B=D[i]
 if i==6:return B-.10*min(r/(10690/U),1)
 if i==13:return B+1.06*r/(9351/U) if r<=9351/U else .30*(r-9351/U)/(2679/U)
 if i==20:return B+(.09*r/(8011/U) if r<=8011/U else .09-.05*(r-8011/U)/(4019/U))
 if i==27:return B-.75*r/(An-27)
 return B+inc[i]*r
def fast(t):return Y+t0+v*(t-t0)+corr((x0+t-t0)%An)
N=0; counts={k:0 for k in ['palace','body_minus','body_plus','directions','zi_month_gate','true_vs_gate']}; errors=[]; seen={}; counter=None
for n in range(math.ceil(24*Y)):
 t=(n+.5)/24
 if t>=Y: break
 N+=1; h=int(((t+f+1/24)%1)*12); m=labs['gate'](t); p=palace(fast(t)); modern=((lon(sol+t,swe.MOON)-270)%360)*C/360
 q=palace(modern); z=(m+1+h)%12; b1=(p+9-h)%12; b2=(p+h-9)%12
 errors.append(abs((fast(t)-modern+C/2)%C-C/2))
 counts['palace']+=p==q; counts['body_minus']+=b1==z; counts['body_plus']+=b2==z; counts['directions']+=b1==b2
 counts['zi_month_gate']+=m==build(t); counts['true_vs_gate']+=m==labs['true'](t)
 key=(m,h)
 if key in seen and seen[key][1]!=p and counter is None:counter=(key,seen[key],(t,p,b1,b2,z,fast(t)%C))
 seen.setdefault(key,(t,p,b1,b2,z,fast(t)%C))
print(N,counts,st.mean(errors),max(errors),counter,bounds)
V=[1206,1215,1232,1251,1275,1301,1327,1354,1378,1403,1427,1446,1457,1473,1466,1454,1437,1416,1394,1368,1341,1315,1290,1265,1243,1235,1213,1206]
def integ(a,b,kind):
 edges=[a,b]; n=math.floor(f+a)+1
 while n-f<b:edges.append(n-f);n+=1
 edges.sort()
 return sum((y-x)*(v if kind=='mean' else V[int((x0+math.floor(f+(x+y)/2)-f+.5-t0)%An)]/100) for x,y in zip(edges,edges[1:]))
for sign in [1,-1]:
 phases=[]
 for j in range(104,157):
  t=t0+j*S/4;x=((base*4+j*355253)*2500%3314820389)/10000/U
  q=t+(sign*F(t)+lunar(x))/U; phases.append((q,q+E(q)+j*C/4))
 errs={kind:[(b[1]-a[1])-integ(a[0],b[0],kind) for a,b in zip(phases,phases[1:])] for kind in ['mean','table']}
 print(sign,{k:st.mean(map(abs,e)) for k,e in errs.items()},max(map(abs,errs['table'])))
