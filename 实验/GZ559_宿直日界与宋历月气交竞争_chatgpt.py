# GZ559: consolidation of actually executed Python blocks; not independently CLI-run.
import swisseph as s, numpy as np
from collections import Counter
from scipy.optimize import brentq
print(s.version)
flags=s.FLG_MOSEPH|s.FLG_NONUT
H=list("娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗女虚危室壁奎")
lon=114.35;lat=34.8
def jd(y,m,d,h=0):return s.julday(y,m,d,h,s.JUL_CAL)
def sl(t):return s.calc_ut(t,s.SUN,flags)[0][0]
def wrap(x):return (x+180)%360-180
def moon(t):return (s.calc_ut(t,s.MOON,flags)[0][0]-s.fixstar2_ut("Spica",t,flags)[0][0]+180)%360
def sunrise(t):
 r,a=s.rise_trans(t,s.SUN,s.CALC_RISE,(lon,lat,0),0,15,flags)
 assert r==0
 return a[0]
def k(x):return int(x//(360/27))
for y in [759,930]:
 days=np.arange(jd(y,1,1)-lon/360,jd(y+1,1,1)-lon/360+0.1)
 T=np.array([[t,sunrise(t),t+.5] for t in days])
 a=np.array([[k(moon(t)) for t in row] for row in T])
 print(y,len(days)-1,"time disagreements",[int(sum(a[:-1,i]!=a[:-1,j])) for i,j in [(0,1),(1,2),(0,2)]])
 print("steps",[Counter((np.diff(a[:,i]))%27) for i in range(3)],"sunrise hours",(T[:,1]-T[:,0]).min()*24,(T[:,1]-T[:,0]).max()*24)
 print("first repeat/skip sunrise",[(s.revjul(days[i]+lon/360,s.JUL_CAL)[:3],H[a[i,1]],H[a[i+1,1]],int((a[i+1,1]-a[i,1])%27)) for i in range(len(days)-1) if (a[i+1,1]-a[i,1])%27!=1][:6])
def roots(t,angle):
 d=(angle-sl(t))%360;est=t+d/.9856
 return brentq(lambda x:wrap(sl(x)-angle),est-4,est+4)
def jmonth(t):return int(((sl(t)-315)%360)//30)+1
def zmonth(t):return int(((sl(t)-330)%360)//30)+1
rows=[(1094,m,*s.revjul(jd(1094,1,19)+d,s.JUL_CAL)[:3]) for m,d in zip(range(1,5),[0,30,59,89])]
rows += [(1171,m,*s.revjul(jd(1171,10,31)+d,s.JUL_CAL)[:3]) for m,d in zip(range(6,13),[-118,-88,-59,-30,0,29,59])]
for y,m,yy,mm,dd in rows:
 t=jd(yy,mm,dd,12)-lon/360
 print(y,m,mm,dd,round(sl(t),5),jmonth(t),zmonth(t),round(roots(t,(315+(m-1)*30)%360)-t,5) if jmonth(t)!=m else None)
print("matches",sum(jmonth(jd(yy,mm,dd,12)-lon/360)==m for y,m,yy,mm,dd in rows),sum(zmonth(jd(yy,mm,dd,12)-lon/360)==m for y,m,yy,mm,dd in rows))
for y,base,offsets,ms in [(1094,jd(1094,1,19),[0,30,59,89],range(1,4)),(1171,jd(1171,10,31),[-118,-88,-59,-30,0,29,59],range(6,12))]:
 c=Counter();rows2=[]
 for m,a,b in zip(ms,offsets,offsets[1:]):
  ct=Counter()
  for i in range(a,b):
   t=base+i+.5-lon/360
   v=(int(jmonth(t)==m),int(zmonth(t)==m),int(jmonth(t)==zmonth(t)))
   ct[v]+=1;c[v]+=1
  rows2.append((m,b-a,sum(n*v[0] for v,n in ct.items()),sum(n*v[1] for v,n in ct.items()),sum(n*v[2] for v,n in ct.items())))
 print(y,rows2,dict(c),sum(c.values()),[sum(n*v[i] for v,n in c.items()) for i in range(3)])
n=eqY=eqM=0
for a in range(10):
 for d in range(10):
  for m in range(12):
   for h in range(12):
    M=(2*a+2+m)%10;T=(2*d+h)%10
    eqY+=T==(2*a+h)%10;eqM+=T==(2*M+h)%10;n+=1
print("dependency",n,eqY,eqM)
print("month stem candidates",[(k,k%10,k%12) for k in range(1,13) if k%10==0])
# Real modern moon & sun; historical dates inherited, no historical ephemeris fitting.
# Day boundary used for sunrise test is Kaifeng LMT midnight; altitude/refraction follows Swiss default.
# Zhongqi month is a modern proxy, not actual historical solar ingress or native yuejiang.
