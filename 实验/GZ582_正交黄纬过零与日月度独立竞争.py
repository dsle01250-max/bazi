# GZ582 actual Python notebook blocks consolidated, standalone CLI/CI NOT_RUN.
import math, statistics as st
import swisseph as swe
from scipy.optimize import brentq
U=12030; A=5944808; Y=4393880/U; Q=Y/24; M=Y/12; S=355253/U; f=2320/U
R=A*4393880%355253; B=A*4393880-R; t0=-R/U; An=331482.0389/U; x0=(B*10000%3314820389)/10000/U
def wrap(x):return (x+180)%360-180
def lon(jd,p):return swe.calc(jd,p,swe.FLG_MOSEPH)[0][0]
sol=brentq(lambda t:wrap(lon(t,swe.SUN)-270),swe.julday(1091,12,16,0,swe.JUL_CAL)-5,swe.julday(1091,12,16,0,swe.JUL_CAL)+5)
P=[0,1187,2276,3221,3986,4546,4869,4959,4805,4436,3842,3032,2053,954,-270,-1431,-2483,-3383,-4094,-4606,-4885,-4922,-4724,-4301,-3644,-2798,-1116,-674]
rate=[1187,1089,945,765,560,322,None,-154,-369,-594,-810,-979,-1099,None,-1161,-1052,-900,-711,-512,-279,None,198,423,657,846,1008,1116,None]
def lunar(x):
 i=int(x); r=x-i; p=P[i]
 if i==6:return p+(99*r/(10690/U) if r<=10690/U else 99-9*(r-10690/U)/(1340/U))
 if i==13:return 954-954*r/(9351/U) if r<=9351/U else -270*(r-9351/U)/(2679/U)
 if i==20:return p-(82*r/(8011/U) if r<=8011/U else 82-45*(r-8011/U)/(4019/U))
 if i==27:return p+674*r/(6672.0389/U)
 return p+rate[i]*r
def beta(t):return swe.calc(t,swe.MOON,swe.FLG_MOSEPH)[0][1]
def node_roots(t):
 a=t-16; roots=[]
 for n in range(64):
  b=a+.5
  if beta(a)*beta(b)<0:
   r=brentq(beta,a,b); roots.append((r,beta(r+.001)>beta(r-.001)))
  a=b
 return roots
rs={}
for tag,J in [('raw',3273619944),('small',3273619954),('whole',3273629944)]:
 D=J/10000/U; rows=[]
 for i in range(37):
  c=i*M; z=R*36+i*4393880*3;k=z//(355253*36);r=(z%(355253*36))/36/U
  p=((B+k*355253)*10000%J)/10000/U
  t=c+(-(p+r))%D
  tc=t+lunar((x0+t-t0)%An)*183/2331/U
  rt=sol+tc
  roots=node_roots(rt); near,asc=min(roots,key=lambda x:abs(x[0]-rt))
  s,m=lon(rt,swe.SUN),lon(rt,swe.MOON)
  rows.append(dict(i=i,k=k,t=t,tc=tc,dt=(rt-near)*24,asc=asc,sep=abs(wrap(m-s)),beta=beta(rt),node_sun=abs(wrap(lon(near,swe.MOON)-lon(near,swe.SUN)))))
 rs[tag]=rows
print(swe.version,sol)
for tag,rows in rs.items():
 print(tag,'node time MAE hours',st.mean(abs(r['dt']) for r in rows),'beta MAE',st.mean(abs(r['beta']) for r in rows),'sun-moon sep',st.mean(r['sep'] for r in rows),'actual node sun-moon sep',st.mean(r['node_sun'] for r in rows),'asc',sum(r['asc'] for r in rows),'rows',rows)
V=13.36875; C=365.2564; L=88+10958/U; T=Y/2; Mlim=T-L
def E(t):
 u=t%Y;a,b=(L,Mlim) if u<T else (Mlim,L);x=u if u<T else u-T
 return (1 if u<T else -1)*(x*(2*a-x)/(3294 if u<T else 3659) if x<=a else (T-x)*(2*b-(T-x))/(3659 if u<T else 3294))
def F(t):
 u=t%Y;a=L if u<T else Mlim;x=u if u<T else u-T;l=a if x<=a else T-a;d=x if x<=a else T-x;n=int(d);r=d-n
 den=366 if (u<T)==(x<=a) else 407
 p=lambda x:100*x*(2*l-x)/den
 return (-1 if u<T else 1)*(p(n)+r*(p(n+1)-p(n)))
def corr(x):
 D=[0,-1.31,-2.53,-3.57,-4.43,-5.05,-5.41,-5.51,-5.34,-4.93,-4.27,-3.37,-2.28,-1.06,.30,1.59,2.76,3.76,4.55,5.12,5.43,5.47,5.25,4.78,4.05,3.11,1.99,.75]
 inc=[-1.31,-1.22,-1.04,-.86,-.62,-.36,None,.17,.41,.61,.90,1.09,1.22,None,1.29,1.17,1,.79,.57,.31,None,-.22,-.47,-.73,-.94,-1.12,-1.24,None]
 i=int(x);r=x-i;B=D[i]
 if i==6:return B-.10*min(r/(10690/U),1)
 if i==13:return B+1.06*r/(9351/U) if r<=9351/U else .30*(r-9351/U)/(2679/U)
 if i==20:return B+(.09*r/(8011/U) if r<=8011/U else .09-.05*(r-8011/U)/(4019/U))
 if i==27:return B-.75*r/(An-27)
 return B+inc[i]*r
def fast(t):return Y+t0+V*(t-t0)+corr((x0+t-t0)%An)
for k in [30,31,32]:
 t=t0+k*S;x=((B+k*355253)*10000%3314820389)/10000/U;q=t+(-F(t)+lunar(x))/U
 print("month",k,t,q,math.floor(q+f),"at qi30",q-30*M)
for tag,J in [('raw',3273619944),('small',3273619954),('whole',3273629944)]:
 D=J/10000/U; out=[]
 for r in rs[tag]:
  t=r['t'];tc=r['tc'];near=sol+tc-r['dt']/24;x=(x0+t-t0)%An
  scale=V/(C/D)
  candidates=[t,tc,t+lunar(x)/U,t+lunar(x)*scale/U]
  angles=[(t+E(t))*360/C+270,(tc+E(tc))*360/C+270,fast(tc)*360/C+270]
  mid=math.floor(f+tc)-f;h=tc-mid;day_rate=1+E(mid+1)-E(mid)
  angles.append((mid+E(mid)+h*day_rate)*360/C+270)
  actual=lon(near,swe.MOON)
  out.append(([abs(sol+q-near)*24 for q in candidates],[abs(wrap(x-actual)) for x in angles],abs(wrap(angles[1]-angles[3])),abs(wrap(angles[1]-lon(sol+tc,swe.SUN)))))
 print(tag,"time MAE",[st.mean(x[0][i] for x in out) for i in range(4)],"angle MAE",[st.mean(x[1][i] for x in out) for i in range(4)],"interp max",max(x[2] for x in out),"sun MAE",st.mean(x[3] for x in out))
