import swisseph as s, math, numpy as np
from scipy.optimize import brentq
Y=365.2425; B=29.530593; T=27.5546; J=27.212224; h=.082
anchor=s.julday(1280,12,14,0,s.JUL_CAL)+.06-116.5/360
def solar(t):
 t=t%Y
 M=lambda c:(5133200-(31*c+24600)*c)*c/1e8
 N=lambda c:(4870600-(27*c+22100)*c)*c/1e8
 if t<=88.909225:return M(t)
 if t<=Y/2:return N(Y/2-t)
 if t<=Y/2+93.712025:return -N(t-Y/2)
 return -M(Y-t)
def P(x):return .1111*x-.000281*x*x-.00000325*x*x*x
def lunar(a):
 a=a%T
 if a<=6.888:return -P(a/h)
 if a<=T/2:return -P((T/2-a)/h)
 if a<=20.6653:return P((a-T/2)/h)
 return P((T-a)/h)
def Q(g):return .11081575-.0005815*g-.00000975*g*(g-1)
def vel(a):
 a%=T
 if a<=6.642:return 1.0962+Q(a/h)
 if a<=7.052:return 1.0962
 if a<=20.4193:return 1.0962-Q(abs(T/2-a)/h)
 if a<=20.8293:return 1.0962
 return 1.0962+Q((T-a)/h)
def lon(t,p):return s.calc_ut(t,p,s.FLG_MOSEPH)[0][0]
def wrap(a):return (a+180)%360-180
def civil(t,lon=116.5):return math.floor(t+.5+lon/360)
def fmt(t):
 y,m,d,hour=s.revjul(t+116.5/360,s.JUL_CAL)
 return [y,m,d,round(hour,6)]
def ancient(n,k,re,tr,ce):
 A=n*Y; age=(A+re)%B
 t=A-age+k*B/4
 a=(t+tr)%T
 so=solar(t); lu=lunar(a); v=vel(a)
 d=h*(so+lu)/v
 return dict(t=t,a=a,c=(t+ce)%J,so=so,lu=lu,v=v,d=d,jd=anchor+t+d,mean=anchor+t)
sets={"old":(20.185,13.1904,26.018786),"re_only":(20.205,13.1904,26.018786),"tr_only":(20.185,13.0205,26.018786),"new":(20.205,13.0205,26.0388)}
allrows=[]
for n in [0,19]:
 for k in range(112):
  a=ancient(n,k,*sets["old"])
  root=brentq(lambda j:wrap(lon(j,s.MOON)-lon(j,s.SUN)-90*(k%4)),a["mean"]-2,a["mean"]+2,xtol=1e-9)
  models={key:ancient(n,k,*v) for key,v in sets.items()}
  allrows.append(dict(n=n,k=k,root=root,models=models,err={key:(v['jd']-root)*1440 for key,v in models.items()},match={key:civil(v['jd'])==civil(root) for key,v in models.items()}))
def stat(rs,key):
 e=np.array([x["err"][key] for x in rs])
 return [round(float(np.mean(e)),4),round(float(np.mean(abs(e))),4),round(float(max(abs(e))),4),sum(x['match'][key] for x in rs),len(rs)]
for x in allrows:
 a=x['models']['new']; D=(x['k']%4)*math.pi/2; M=2*math.pi*a['a']/T
 extra=1.274*(math.sin(2*D-M)+math.sin(M))*365.2575/360
 delta=-h*extra/(a['v']-h)
 x['extra']=extra;x['evectionDelta']=delta
 x['err']['evection']=x['err']['new']+delta*1440
 x['match']['evection']=civil(a['jd']+delta)==civil(x['root'])
for n in [0,19]:
 rr=[x for x in allrows if x['n']==n]
 print(n, 'all', {key:stat(rr,key) for key in list(sets)+["evection"]})
 print('phase',{p:{key:stat([x for x in rr if x['k']%4==p],key) for key in list(sets)+["evection"]} for p in range(4)})
 print('changed',[(x['k'],fmt(x['models']['old']['jd']),fmt(x['models']['new']['jd']),fmt(x['root'])) for x in rr if civil(x['models']['old']['jd'])!=civil(x['models']['new']['jd'])])
 print('shift',min((x['models']['new']['jd']-x['models']['old']['jd'])*1440 for x in rr),max((x['models']['new']['jd']-x['models']['old']['jd'])*1440 for x in rr))
 print('quarters corr',np.corrcoef([math.sin(2*math.pi*x['models']['new']['a']/T) for x in rr if x['k']%2],[x['err']['new'] for x in rr if x['k']%2])[0,1])
print("anchor",anchor,fmt(anchor),"deltaT seconds",s.deltat(anchor)*86400)
for n in [0,19]:
 w=anchor+n*Y
 rt=brentq(lambda j:wrap(lon(j,s.SUN)-270),w-2,w+2)
 print("winter",n,fmt(w),fmt(rt),(w-rt)*1440)
