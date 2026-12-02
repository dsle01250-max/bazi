# GZ575: consolidated actual Python notebook blocks; standalone CLI/CI NOT_RUN.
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
 rows.append(dict(j=j,year=yr,date=f"{yr}-{mo:02}-{da:02}",beta=beta,true=true,p=phi(J),p10=phi(J+10),jd=rt))
def metrics(rr,key,off=0):
 e=[wrap(r[key]+off-r['true']) for r in rr]
 return len(e),st.mean(map(abs,e)),st.mean(e),max(map(abs,e)),st.mean(abs(r['beta']-5.145*math.sin(math.radians(r[key]+off))) for r in rr)
train=[r for r in rows if r['year']==1094]; test=[r for r in rows if 1095<=r['year']<=1102]
offset=-st.mean(wrap(r['p']-r['true']) for r in train)
models=[('p',0),('p',-90),('p10',0),('p',offset)]
print('train/test',len(train),len(test),test[0]['date'],test[-1]['date'])
for key,off in models:print(key,off,metrics(train,key,off),metrics(test,key,off))
solar_dates=['1101-04-30','1101-10-24','1102-04-19','1102-10-13']
lunar_umb=['1102-04-05','1102-09-28']
lunar_pen=['1101-04-15','1101-05-14','1101-10-09','1101-11-07']
rr=[r for r in test if r['year']>=1101]
def nearest(date,kind):
 y,m,d=map(int,date.split('-')); jd=swe.julday(y,m,d,12,swe.JUL_CAL)
 return min((r for r in rr if r['j']%4==kind),key=lambda r:abs(r['jd']-jd))
sets={k:{nearest(d,kind)['j'] for d in dates} for k,dates,kind in [('solar',solar_dates,0),('umb',lunar_umb,2),('pen',lunar_pen,2)]}
def nodist(p):return abs((p+90)%180-90)
for key,off in models:
 print(key,off)
 for kind,ids,threshold in [(0,sets['solar'],18),(2,sets['umb'],11700/U*360/(J/10000/U))]:
  cand={r['j'] for r in rr if r['j']%4==kind and nodist(r[key]+off)<=threshold}
  print('gate',kind,len(cand&ids),len(cand-ids),len(ids-cand),'FP',[(r['date'],round(nodist(r[key]+off),3)) for r in rr if r['j'] in cand-ids])
 print('eclipse samples',[(r['date'],round(nodist(r[key]+off),4)) for r in rr if r['j'] in sets['solar']|sets['umb']])
def lat(p,den):
 h=181.88; x=(p%180)/180*h; d=min(x,h-x); q=d*(h-d)/(den*10)
 q+=(-.002*d if d<=45.47 else .002*(d-45.47))
 return q*(1 if p%360<180 else -1)*360/365.2564
for den in [128,138]:
 for key,off in models:print('latitude',den,key,off,st.mean(abs(lat(r[key]+off,den)-r['beta']) for r in test))
print('threshold',11700/U*360/(J/10000/U),'N',len(rr),'sets',sets)
j=Fr(3273619944,10000); jj=j+Fr(1,1000)
for k in [j,jj]:print(str(k),[float(x) for x in [k-27*U,k/2-13*U,355253-k,30*U-k,29*U-k]])
slope=360*(1/float(jj/U)-1/float(j/U))
print('slope per year',slope*Y,'eight yrs',slope*8*Y,'one deg yrs',1/abs(slope*Y))
for a in [-3,-2,-1,0,1,2,3]:print(a,wrap(a*Y/(float(j)/U)*360),a*Y%60)
dif=[wrap(r['p10']-r['p']) for r in train+test]
print('difference',min(dif),max(dif),max(dif)-min(dif))
print('all rows',rows)
