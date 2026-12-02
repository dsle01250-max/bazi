# Actual Python calculations GZ503, Moshier 2.10.03; no tuning Spica zero.
import swisseph as s,numpy as np,math,itertools
from scipy.optimize import brentq
from functools import lru_cache
wr=lambda a:(a+180)%360-180
off=116.4/360;offK=114.35/360
ps=[s.SUN,s.MOON,s.MERCURY,s.VENUS,s.MARS,s.JUPITER,s.SATURN]
def pos(t):return np.array([s.calc_ut(t,p,s.FLG_MOSEPH)[0][0] for p in ps])
def span(x):
 x=np.sort(x%360);return 360-max(np.diff(np.r_[x,x[0]+360]))
@lru_cache(None)
def sun(t):return s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]
@lru_cache(None)
def moon(t):return s.calc_ut(t,s.MOON,s.FLG_MOSEPH)[0][0]
def day(t):return math.floor(t+off+.5)
def roots(a,b,fn):
 return [brentq(fn,j,j+1,xtol=1e-8) for j in range(math.floor(a),math.ceil(b)) if fn(j)<0<=fn(j+1)]
def records(y0,y1):
 a=s.julday(y0-2,10,1,0,s.JUL_CAL);b=s.julday(y1+2,2,1,0,s.JUL_CAL)
 ns=roots(a,b,lambda t:wr(moon(t)-sun(t)))
 terms=sorted((t,k) for k in range(0,360,30) for t in roots(a,b,lambda t:wr(sun(t)-k)))
 starts=np.array([day(t) for t in ns]);ws=[np.searchsorted(starts,day(t),side='right')-1 for t,k in terms if k==270 and starts[0]<=day(t)<starts[-1]]
 result=[]
 for i,j in zip(ws,ws[1:]):
  assert j-i in [12,13]
  counts=[sum(starts[k]<=day(t)<starts[k+1] for t,_ in terms) for k in range(i,j)]
  leap=next((k for k in range(i+1,j) if counts[k-i]==0),None) if j-i==13 else None
  assert j-i==12 or leap is not None
  n=11
  for k in range(i,j):
   if k!=i and k!=leap:n=n%12+1
   result.append(dict(n=n,leap=k==leap,st=starts[k],end=starts[k+1],t=ns[k],nx=ns[k+1]))
 a=s.julday(y0,1,1,0,s.JUL_CAL);b=s.julday(y1+1,1,1,0,s.JUL_CAL)
 return [r for r in result if a<=r['st']-.5<b]
train=records(1564,1573);extra=sum([records(y,y) for y in [1450,1500,1600,1650]],[])
order=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
widths=[12.87,9.56,16.40,5.48,6.27,17.95,9.59,23.47,6.90,11.12,9.005,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.50,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75]
start=dict(zip(order,np.r_[0,np.cumsum(widths)[:-1]]));scale=360/sum(widths)
tabs=np.array([[start[x]*scale for x in a] for a in ["室奎胃觜鬼星翼亢房尾斗虚","危壁娄毕井柳张角亢心斗女","虚危奎胃参鬼星翼轸房箕斗"]])
def spica(t):return s.fixstar2_ut("Spica",t,s.FLG_MOSEPH)[0][0]
def calc(rs):
 v=[]
 for r in rs:
  t=r["st"]-off;lon=sun(t)
  v.append([*wr(spica(t)+tabs[:,r["n"]-1]-lon),(15-lon)%30,(-lon)%30,r["leap"],r["n"],spica(t)])
 return np.array(v)
a,b=calc(train),calc(extra)
print(s.version,len(a),len(b),"fixed",np.mean(abs(a[:,:3]),0),np.mean(abs(b[:,:3]),0))
for col in [3,4]:
 g=[]
 for p in itertools.permutations(range(3)):
  u=np.array(p)[(a[:,col]//10).astype(int)];v=np.array(p)[(b[:,col]//10).astype(int)]
  g.append((p,np.mean(abs(a[np.arange(len(a)),u])),np.mean(abs(b[np.arange(len(b)),v]))))
 print("col",col,"counts",np.bincount((a[:,col]//10).astype(int)),np.bincount((b[:,col]//10).astype(int)),sorted(g,key=lambda x:x[1]))
yu=[("危",12.6491,"亥"),("奎",1.7363,"戌"),("胃",3.7456,"酉"),("毕",6.8805,"申"),("井",8.3494,"未"),("柳",3.868,"午"),("张",15.2606,"巳"),("轸",10.0797,"辰"),("氐",1.1452,"卯"),("尾",3.0115,"寅"),("斗",2.7685,"丑"),("女",2.0638,"子")]
xue=[("危",12,"亥"),("奎",1,"戌"),("胃",3,"酉"),("毕",6,"申"),("井",8,"未"),("柳",3,"午"),("张",14,"巳"),("轸",9,"辰"),("氐",1,"卯"),("尾",3,"寅"),("斗",3,"丑"),("女",1,"子")]
def palace(lon,t,bs):
 z=(lon-spica(t))%360
 bd=sorted(((start[n]+d)*scale,p) for n,d,p in bs)
 return next((p for x,p in reversed(bd) if x<=z),bd[-1][1])
for y,m,d in [(1007,8,3),(1037,1,25),(1007,1,28),(1007,7,29),(1007,8,10)]:
 t=s.julday(y,m,d,12,s.JUL_CAL)-offK;p=pos(t)
 z=[(t-.5+h/24,pos(t-.5+h/24)) for h in np.arange(0,24,.25)]
 print(y,m,d,p,"Spica",spica(t),"span4/5",span(p[[3,4,5,6]]),span(p[2:]),"solar dist",wr(p[2:]-p[0]))
 print("ranges",min(span(q[[3,4,5,6]]) for _,q in z),max(span(q[[3,4,5,6]]) for _,q in z),min(abs(wr(q[1]-q[4])) for _,q in z),max(abs(wr(q[1]-q[4])) for _,q in z))
 for bs in [yu,xue]:
  print("palace",''.join(palace(l,t,bs) for l in p),"leo boundary",[(n,d,(spica(t)+(start[n]+d)*scale)%360) for n,d,p in bs if p in ("午","巳")],"daycounts",sum(palace(q[1],u,bs)==palace(q[4],u,bs) for u,q in z),sum(len(set(palace(q[i],u,bs) for i in [3,4,5,6]))==1 for u,q in z))
# actual: fixed A/B/C train [28.32333139,14.79172945,11.54168238], extra [30.39621491,16.79663683,11.51193674].
# best jie C/A/B 14.95040741/16.38313312, zhongqi B/C/A 15.90426572/17.81983494.
# 1007-08-03 four span26.27772257, same day range26.02526366..26.53567193, Yuan Leo bounds118.98699188..149.24786716, Xue118.13147998..148.00540367, all four same palace0/96.
# 1037-01-25 moon/Mars noon gap30.25939762 range24.59909071..35.85061676; 1007-01-28 gap39.24992484 range32.61453045..45.67289118; both no same palace in frozen historical proxies at96 samples.
