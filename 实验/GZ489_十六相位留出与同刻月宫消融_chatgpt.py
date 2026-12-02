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

# GZ489: 16 equally spaced target events, three new historical windows.
def extra(D,M):return 1.274*(math.sin(2*D-M)+math.sin(M)),.658*math.sin(2*D)
def exp(n,div=16,months=28):
 A=n*Y; age=(A+20.205)%B
 rows=[]
 for k in range(months*div):
  t=A-age+k*B/div; a=(t+13.0205)%T
  so=solar(t); lu=lunar(a); v=vel(a); d=h*(so+lu)/v
  D=2*math.pi*(k%div)/div; M=2*math.pi*a/T
  E,V=extra(D,M); unit=365.2575/360
  mean=anchor+t
  root=brentq(lambda j:wrap(lon(j,s.MOON)-lon(j,s.SUN)-360*(k%div)/div),mean-2,mean+2,xtol=1e-9)
  preds=[mean+d-h*unit*z/(v-h) for z in [0,E,E+V,E-V]]
  # Hybrid: actual solar longitude fixed across all candidates. At common instant.
  x=root-anchor; aa=(x+13.0205)%T; Dm=2*math.pi*((x+20.205)%B)/B; Mm=2*math.pi*aa/T
  ee,vv=extra(Dm,Mm)
  dp=(math.degrees(Dm)-(solar(x)+lunar(aa))/unit)%360
  su=lon(root,s.SUN); moon=lon(root,s.MOON)
  moons=[(su+dp+z)%360 for z in [0,ee,ee+vv,ee-vv]]
  rows.append([k%div,*[(p-root)*1440 for p in preds],*[int(civil(p)==civil(root)) for p in preds],*[wrap(z-moon) for z in moons],*[int(z//30==moon//30) for z in moons]])
 return np.array(rows)
def summary(a):
 return dict(n=len(a),time_mae=np.mean(abs(a[:,1:5]),axis=0).round(4).tolist(),time_bias=np.mean(a[:,1:5],axis=0).round(4).tolist(),time_max=np.max(abs(a[:,1:5]),axis=0).round(4).tolist(),civil=a[:,5:9].sum(axis=0).astype(int).tolist(),angle_mae=np.mean(abs(a[:,9:13]),axis=0).round(4).tolist(),angle_max=np.max(abs(a[:,9:13]),axis=0).round(4).tolist(),sign=a[:,13:17].sum(axis=0).astype(int).tolist())
out={}
for n in [40,170,320]:
 a=exp(n)
 out[1280+n]={x:summary(y) for x,y in [('all',a),('cardinal',a[a[:,0]%4==0]),('octant',a[a[:,0]%4==2]),('newphase',a[a[:,0]%2==1])]}
print(out)
