# Python 3, pyswisseph 2.10.03, scipy. GZ288 fixed model.
import swisseph as s, math, bisect, collections as c, itertools
from scipy.optimize import brentq
Y=365.2425; E=2188925.56
B=[1,2,3,8,9,1,3,4,5,4,5,6,9,8,7,2,1,9,7,6,5,6,5,4]
def q(t,u):
 t%=24
 return (t//12,(B[t]-1+(-3 if t<12 else 3)*u)%9+1)
def month(t):return ((t-3)%24)//2
def civil(j):return math.floor(j+.5)
def lon(j):return s.calc_ut(j,s.SUN,s.FLG_MOSEPH)[0][0]
def root(est,target):return brentq(lambda j:(lon(j)-target+180)%360-180,est-5,est+5)
T0=root(s.julday(1588,12,21,0),270)
X=[root(T0+k*Y/24,(270+15*k)%360) for k in range(481)]
T=[civil(x+8/24) for x in X]; F=[civil(E+(1588-1280)*Y+k*Y/24) for k in range(481)]
def sim(A,h=9,rule='next'):
 start=A[0]-(A[0]+49)%15; rows=[]; leaps=[]
 for k in range(480):
  check=A[k]-start if rule=='current' else A[k+1]-(start+15)
  n=30 if k%12==11 and check>=h else 15
  if n==30:leaps.append(k)
  for d in range(start,start+n):rows.append((d,k,(d-start)%15//5,(d-start)//15))
  start+=n
 return rows,leaps
r,l=sim(F)
print(s.version,len(r),l)
def stats(A,rows):
 data=[]
 for d,k,u,leap in rows:
  if A[0]<=d<A[-1]:
   e=bisect.bisect_right(A,d)-1
   data.append((d,k,u,leap,e,e-k))
 def counts(fn):
  g=c.defaultdict(set)
  for d,k,u,leap,e,delta in data:g[fn(d,k,u,leap,e,delta)].add((k%24,u))
  return (len(g),c.Counter(map(len,g.values())),sum(len(g[fn(*row)])>1 for row in data))
 print('N',len(data),'delta',c.Counter(x[-1] for x in data),'month match',sum(month(x[1])==month(x[4]) for x in data))
 funcs=[lambda d,k,u,l,e,delta:(month(e),*q(k,u)),
 lambda d,k,u,l,e,delta:(month(e),*q(k,u),u),
 lambda d,k,u,l,e,delta:(month(e),*q(k,u),l),
 lambda d,k,u,l,e,delta:(month(e),*q(k,u),delta),
 lambda d,k,u,l,e,delta:(month(e),*q(k,u),int(month(e)!=month(k))),
 lambda d,k,u,l,e,delta:(month(k),*q(k,u)),
 lambda d,k,u,l,e,delta:(e%24,*q(k,u)),
 lambda d,k,u,l,e,delta:(e%24,*q(k,u),delta)]
 print([counts(f) for f in funcs])
 return data
data=stats(F,r);stats(T,r)
def formal(ds):
 g=c.defaultdict(set)
 for t,u,delta in itertools.product(range(24),range(3),ds):
  e=(t+delta)%24
  g[(month(e),*q(t,u),int(month(e)!=month(t)))].add((t,u))
 return len(g),c.Counter(map(len,g.values()))
print(formal([-1,0,1]),formal([-2,-1,0,1,2]))
g=c.defaultdict(dict)
for d,k,u,l,e,delta in data:
 g[(month(e),*q(k,u))].setdefault((k%24,u),(s.revjul(d-.5)[:3],e%24,delta,l))
print([(key,val) for key,val in g.items() if len(val)>1][:6])
ring=[1,8,3,4,9,2,7,6];a=tuple((i+1)%9 for i in range(9));b=list(range(9))
for x,y in zip(ring,ring[1:]+ring[:1]):b[x-1]=y-1
b=tuple(b)
def comp(a,b):return tuple(a[i] for i in b)
I=tuple(range(9));group={I};frontier=[I]
while frontier:
 p=frontier.pop()
 for v in [a,b]:
  n=comp(v,p)
  if n not in group:group.add(n);frontier.append(n)
print(a,b,len(group),sum(x==y for x,y in zip(comp(a,b),comp(b,a))))
