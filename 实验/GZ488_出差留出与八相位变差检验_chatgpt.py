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

# GZ488: frozen GZ487 model and new held-out windows.
def experiment(n,div=4,months=28):
 A=n*Y; age=(A+20.205)%B
 rows=[]
 for k in range(months*div):
  t=A-age+k*B/div; a=(t+13.0205)%T
  so=solar(t); lu=lunar(a); v=vel(a); d=h*(so+lu)/v
  D=2*math.pi*(k%div)/div; M=2*math.pi*a/T
  unit=365.2575/360
  E=1.274*(math.sin(2*D-M)+math.sin(M))
  Ei=(2+29/60)*math.sin(D)*math.cos(D-M)
  V=.658*math.sin(2*D)
  mean=anchor+t
  root=brentq(lambda j:wrap(lon(j,s.MOON)-lon(j,s.SUN)-360*(k%div)/div),mean-2,mean+2,xtol=1e-9)
  corrections=[0,E,-E,1.274*math.sin(2*D-M),E+V,Ei,Ei+V]
  preds=[mean+d-h*unit*z/(v-h) for z in corrections]
  rows.append([k%div,*[(p-root)*1440 for p in preds],*[int(civil(p)==civil(root)) for p in preds]])
 return np.array(rows)
def summary(a):
 return dict(n=len(a),bias=np.mean(a[:,1:8],axis=0).round(4).tolist(),mae=np.mean(abs(a[:,1:8]),axis=0).round(4).tolist(),max=np.max(abs(a[:,1:8]),axis=0).round(4).tolist(),same=a[:,8:15].sum(axis=0).astype(int).tolist())
for n in [70,120,270]:
 a=experiment(n,8)
 print(1280+n, 'cardinal',summary(a[a[:,0]%2==0]),'octant',summary(a[a[:,0]%2==1]),'all',summary(a))
 print('phase', {i:summary(a[a[:,0]==i]) for i in range(8)})
 A=n*Y; A2=n*(Y-(n//100)*.0001)
 print('secular winter offset, mean lunation anchor offset minutes',(A2-A)*1440,(A2-(A2+20.205)%B-(A-(A+20.205)%B))*1440)
print('identity max',max(abs(1.274*(math.sin(2*d-m)+math.sin(m))-2.548*math.sin(d)*math.cos(d-m)) for d in np.linspace(0,2*math.pi,73) for m in np.linspace(0,2*math.pi,73)))
