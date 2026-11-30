# GZ288, Python / pyswisseph 2.10.03 / scipy
import swisseph as s, math, datetime as dt
from scipy.optimize import brentq
from collections import Counter
Y=365.2425
E=2188925.56 # local apparent solar date, not UT
def lon(j,p=s.SUN):return s.calc_ut(j,p,s.FLG_MOSEPH|s.FLG_SPEED)[0][0]
def root(est,target):return brentq(lambda j:(lon(j)-target+180)%360-180,est-4,est+4)
def day(j):return (int(j+.5)+49)%60
def jd(d):return s.julday(d.year,d.month,d.day,0)
def civil(j):return math.floor(j+.5)
def q(t,u):return (t//12,(B[t]-1+(-3 if t<12 else 3)*u)%9+1)
B=[1,2,3,8,9,1,3,4,5,4,5,6,9,8,7,2,1,9,7,6,5,6,5,4]
def month(t):return ((t-3)%24)//2
def term(l):return int(((l-270)%360)//15)
def sy(d,l):return d.year-int(d.month<=2 and 270<=l<315)
def key(d,j,l):return (sy(d,l)%60,int(((l-315)%360)//30),day(j))
def white(y):return (-(y-1864))%9+1
C=Counter()
for y in range(1904,2005,10):
 d=dt.date(y,1,1)
 while d.year==y:
  e=d+dt.timedelta(days=21900);j,k=jd(d),jd(e);a,b=lon(j),lon(k)
  if key(d,j,a)==key(e,k,b):
   t,v=term(a),term(b);u=day(j)%15//5
   C['pairs']+=1;C['same_term']+=t==v;C['same_q']+=q(t,u)==q(v,u);C['same_yearwhite']+=white(sy(d,a))==white(sy(e,b))
  d+=dt.timedelta(days=1)
print(s.version,C)
P=[s.SUN,s.MOON,s.MERCURY,s.VENUS,s.MARS,s.JUPITER,s.SATURN]
def dist(d,e):return [abs((lon(jd(d),p)-lon(jd(e),p)+180)%360-180) for p in P]
rows=[dist(dt.date(y,2+i%10,25),dt.date(y,2+i%10,25)+dt.timedelta(days=21900)) for i,y in enumerate(range(1904,2005,10))]
print([(round(min(c),3),round(max(c),3)) for c in zip(*rows)])
print([round(x,3) for x in dist(dt.date(1304,5,25),dt.date(2024,5,30))])
T0=root(s.julday(1588,12,21,0),270)
X=[root(T0+k*Y/24,(270+15*k)%360) for k in range(481)]
H=[E+(1588-1280)*Y+k*Y/24 for k in range(481)]
T=[civil(x+8/24) for x in X]
F=[civil(x) for x in H]
for k in (4,23,24):print(k,s.revjul(H[k]),day(H[k]),s.revjul(X[k]+8/24),day(X[k]+8/24))
print(Counter(b-a for a,b in zip(T,T[1:])),Counter(a-b for a,b in zip(T,F)))
def sim(A,anchor,h,rule):
 start=anchor;leaps=[];err=[];seq=[]
 for k in range(480):
  err.append(A[k]-start);seq.append(start)
  check=A[k]-start if rule=='current' else A[k+1]-(start+15)
  if k%12==11 and check>=h:leaps.append(k);start+=15
  start+=15
 return leaps,seq, A[-1]-start, min(err),max(err),sum(map(abs,err))/480
for rule in ('current','next'):
 for h in (9,10):
  for delta in (0,15):
   f=sim(F,F[0]-(F[0]+49)%15+delta,h,rule);t=sim(T,T[0]-(T[0]+49)%15+delta,h,rule)
   print(rule,h,delta,f[0],t[0],sum(a==b for a,b in zip(f[1],t[1])),len(set(f[0])&set(t[0])),f[2:],t[2:])
print(len({q(t,u)[1] for t in range(24) for u in range(3)}),len({q(t,u) for t in range(24) for u in range(3)}),len({(month(t),q(t,u)[1]) for t in range(24) for u in range(3)}),len({(month(t),*q(t,u)) for t in range(24) for u in range(3)}))
