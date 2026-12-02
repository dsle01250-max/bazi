# Actual GZ504 Python calculations. Swiss Ephemeris 2.10.03 Moshier. Julian labels, Kaifeng proxy LMT.
import swisseph as s,numpy as np,math
from fractions import Fraction as F
from scipy.optimize import brentq,minimize_scalar
flag=s.FLG_MOSEPH;off=114.35/360
ps=[s.MERCURY,s.VENUS,s.MARS,s.JUPITER,s.SATURN]
def pos(t):return np.array([s.calc_ut(t,p,flag)[0][:2] for p in ps])
def sun(t):return s.calc_ut(t,s.SUN,flag)[0][:2]
def wrap(x):return (x+180)%360-180
def span(x):
 x=np.sort(x%360);return 360-max(np.diff(np.r_[x,x[0]+360]))
def arc(t):return span(pos(t)[:,0])
def tday(y,m,d,h=12):return s.julday(y,m,d,h,s.JUL_CAL)-off
def rev(t):return s.revjul(t+off,s.JUL_CAL)
def spica(t):return s.fixstar2_ut("Spica",t,flag)[0][0]
order=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
yu=[12.87,9.56,16.40,5.48,6.27,17.95,9.59,23.47,6.90,11.12,9.005,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.50,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75]
yi=[13,9.5,15.5,5,4.75,17,10,23.5,7.5,11.5,10.5,17.75,16.75,10,17.5,12.75,14.75,11,16.25,1,9.25,30,2.75,14.25,6.75,18.75,19.25,18.75]
# 10.5 inferred from group closure; other branches diagnostic only.
event=tday(1007,8,3)
for name,w in [('yuan',yu),('yi group',yi),('yi sensitivity1',yi[:10]+[10.06399]+yi[11:]),('yi sensitivity2',yi[:10]+[10.5+63.99/10100]+yi[11:])]:
 st=dict(zip(order,np.r_[0,np.cumsum(w)[:-1]]));k=360/sum(w)
 for a,b in [(('柳',0),('翼',0)),(('柳',3.868),('张',15.2606)),(('柳',3),('张',14))]:
  l=(spica(event)+(st[a[0]]+a[1])*k)%360;r=(spica(event)+(st[b[0]]+b[1])*k)%360
  print(name,sum(w),a,b,l,r,sum((pos(event)[:,0]-l)%360<(r-l)%360))
A=716497+6;U=10100;S=3688970
P={n:F(i*10000+j,10000) for n,i,j in [('木',4028587,7560),('火',7877191,1100),('土',3818608,3500),('金',5897489,5400),('水',1170387,2800)]}
for a,yr in [(A,1006),(A+1,1007)]:
 w=F(a*S,U)%60;ds=[d for d in range(1,32) if (int(s.julday(yr,12,d,12,s.JUL_CAL))+49)%60==math.floor(w)]
 assert len(ds)==1
 W0=tday(yr,12,ds[0],0)+float(w%1)
 sol=brentq(lambda t:wrap(sun(t)[0]-270),W0-5,W0+5)
 print('winter',a,float(w),rev(W0),rev(sol),24*(W0-sol))
 if a==A:W=W0
for n,pl in zip(['木','火','土','金','水'],[s.JUPITER,s.MARS,s.SATURN,s.VENUS,s.MERCURY]):
 p=P[n];per=float(p/U);dt=float((-A*S%p)/U)
 d=dt+round((event-W-dt)/per)*per;pred=W+d
 fn=lambda t:wrap(s.calc_ut(t,pl,flag)[0][0]-sun(t)[0])
 rt=[brentq(fn,j,j+1) for j in np.arange(event-120,event+120,1) if fn(j)*fn(j+1)<=0 and abs(fn(j+1)-fn(j))<180]
 print('mean',n,per,dt,d,rev(pred),[(rev(r),r-pred) for r in rt])
def elong3(t):
 a=pos(t);su=sun(t);l=np.radians(a[:,0]-su[0]);b=np.radians(a[:,1]);bs=math.radians(su[1])
 return np.degrees(np.arccos(np.clip(np.cos(b)*np.cos(bs)*np.cos(l)+np.sin(b)*np.sin(bs),-1,1)))
st=dict(zip(order,np.r_[0,np.cumsum(yi)[:-1]]));k=360/sum(yi)
for m,d in [(7,12),(7,29),(8,3),(8,10),(8,11),(8,14),(8,15),(8,20),(8,26)]:
 t=tday(1007,m,d);p=pos(t)[:,0]
 l,r=(spica(t)+st['柳']*k)%360,(spica(t)+st['翼']*k)%360
 j1,j2=(spica(t)+st['井']*k)%360,(spica(t)+st['鬼']*k)%360
 print('event',m,d,arc(t),elong3(t),span(np.r_[p,sun(t)[0]]),sum((p-l)%360<(r-l)%360),sum((p-j1)%360<(j2-j1)%360))
mi=minimize_scalar(arc,bounds=(tday(1007,8,8),tday(1007,8,25)),method='bounded',options={'xatol':1e-8})
print('local minimum',rev(mi.x),mi.fun)
for q in [30,33]:
 rr=[brentq(lambda tt:arc(tt)-q,t,t+1) for t in np.arange(tday(1007,7,1),tday(1007,9,1),1) if (arc(t)-q)*(arc(t+1)-q)<0]
 print('threshold',q,[rev(t) for t in rr])
site=(114.35,34.81,0)
def alt(t,p):
 a=s.calc_ut(t,p,flag|s.FLG_EQUATORIAL)[0]
 return s.azalt(t,s.EQU2HOR,site,0,15,a[:3])[1]
for m,d in [(7,29),(8,3),(8,10),(8,11)]:
 base=tday(1007,m,d,0);ts=base+np.arange(288)/288
 aa=np.array([[alt(t,p) for p in [s.SUN,*ps]] for t in ts])
 print('horizon counts',m,d,[(dep,int(np.max((aa[aa[:,0]<=-dep,1:]>0).sum(1)))) for dep in [0,6,12,18]],np.sum((aa[:,0]<0)&np.all(aa[:,1:]>0,axis=1)))
 for dep in [6,12,18]:
  for a,b in [(base,base+.5),(base+.5,base+1)]:
   r=brentq(lambda t:alt(t,s.SUN)+dep,a,b)
   print(dep,(r-base)*24,[alt(r,p) for p in ps])
# Actual: W1006-12-17 00:01:25, +11.55954382h; W1007-12-17 05:53:35, +11.65788126h, day index4 戊辰.
# 30 crossing 7/29 11:19:20, 8/23 18:57:35; 33 crossing 7/27 20:49:11, 8/26 21:03:32.
# Yi group broad Liu/Xing/Zhang 5/5 on 7/29 and 8/3, 4/5 on 8/10,8/11; Jing 0/5 on all listed.
# max geometric above horizon with sun<=0,-6,-12,-18: 7/29 [3,2,1,0], 8/3 [3,1,0,0], 8/10 and 8/11 [4,1,0,0].
# This is not a naked-eye visibility calculation or an original Song horoscope reconstruction.
