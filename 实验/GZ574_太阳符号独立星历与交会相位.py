# GZ574: consolidated actual Python notebook computations. Standalone CLI/CI NOT_RUN.
import math, statistics as st
import swisseph as swe
from scipy.optimize import brentq
U=12030; A=5944808; Y=4393880/U; T=Y/2; L=88+10958/U; M=T-L; C=365.2564; S=355253/U; f=2320/U; flags=swe.FLG_MOSEPH
def lon(jd,body): return swe.calc(jd,body,flags)[0][0]
def wrap(x): return (x+180)%360-180
jd=swe.julday(1091,12,16,0,swe.JUL_CAL)
sol=brentq(lambda t:wrap(lon(t,swe.SUN)-270),jd-5,jd+5)
def E(t):
 u=t%Y; a,b=(L,M) if u<T else (M,L); x=u if u<T else u-T
 return (1 if u<T else -1)*(x*(2*a-x)/(3294 if u<T else 3659) if x<=a else (T-x)*(2*b-(T-x))/(3659 if u<T else 3294))
solarrows=[]
for i in range(24):
 t=i*Y/24; actual=((lon(sol+t,swe.SUN)-270)%360)*Y/360
 solarrows.append((i,actual-t,E(t),actual-t-E(t),actual-t+E(t)))
print("version",swe.version,"flags",swe.calc(sol,swe.SUN,flags)[1],"solsticeTT",sol,swe.revjul(sol,swe.JUL_CAL),"jd",jd,"solar MAE",*[st.mean(abs(r[k]) for r in solarrows) for k in (3,4)])
print("solar",solarrows)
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
GI=A*4393880; R=GI%355253; base=GI-R; t0=-R/U
rows=[]
for j in range(104,157):
 t=t0+j*S/4; x=((base*4+j*355253)*2500%3314820389)/10000/U
 qold=t+(F(t)+lunar(x))/U; qnew=t+(-F(t)+lunar(x))/U
 def fun(z):return wrap(lon(z,swe.MOON)-lon(z,swe.SUN)-(j%4)*90)
 root=brentq(fun,sol+t-3,sol+t+3)
 rows.append((j,t,x,qold,qnew,root-sol,root-(jd+f)))
for k in [5,6]:
 for q in [3,4]:
  err=[r[q]-r[k] for r in rows]; off=st.mean(err[:26])
  print("ref",k,"candidate",q,"mae",st.mean(map(abs,err)),"bias",st.mean(err),"hold no fit",st.mean(map(abs,err[26:])),"train offset",off,"hold offset MAE",st.mean(abs(x-off) for x in err[26:]),"max",max(map(abs,err)))
print("phases",rows)
targets=[765,795,824,854,883,913,942,972,1002,1031,1061,1091,1120]
for a,k in [(1,3),(-1,4)]:
 rr=[r for r in rows if r[0]%4==0][:13]; q=[r[k] for r in rr]; raw=[math.floor(f+x) for x in q]; adv=[n+int((f+x)%1>=.75) for n,x in zip(raw,q)]
 print(a,"raw",raw,"gate",adv,"hits",sum(x==y for x,y in zip(raw,targets)),sum(x==y for x,y in zip(adv,targets)))
def dawn(t):
 u=t%Y; x=(u+E(u))%Y; s=x%T; k=min(s,T-s); z=k*k*700/9703; zz=z+z*(601.5-z)/2670
 return 2100.25+zz if Y/4<=x<3*Y/4 else 3308.25-zz
allr=[]
for k in range(-1,41):
 t=(k*355253-R)/U; x=((base+k*355253)*10000%3314820389)/10000/U; q=t+(-F(t)+lunar(x))/U
 n=math.floor(f+q); frac=(f+q)%1; noon=n-f+.5
 th=.75-(2706.748365481073-dawn(noon))/(3*U) if Y/4<=noon%Y<3*Y/4 else .75
 allr.append(dict(k=k,q=q,n=n,frac=frac,th=th,gate=n+(frac>=th),fixed=n+(frac>=.75)))
ar={x['k']:x for x in allr}
print("94 seasonal",[(k,ar[k]['n'],ar[k]['frac'],ar[k]['th'],ar[k]['gate'],targets[k-26]) for k in range(26,39)])
anc=[max(x['k'] for x in allr if x['q']<=j*Y) for j in range(4)]
print("anchors",anc)
for j in range(3):
 for k in range(anc[j],anc[j+1]):
  a=ar[k]; b=ar[k+1]; c=sum(a['q']<=i*Y/12<b['q'] for i in range(49)); cg=sum(a['gate']<=math.floor(f+i*Y/12)<b['gate'] for i in range(49))
  if c!=1 or cg!=1: print("no or double middle",j,k,c,cg)
print("gate lengths 94",[ar[k+1]['gate']-ar[k]['gate'] for k in range(26,39)])
print("1092",[(k,ar[k]['n'],ar[k]['gate']) for k in range(2,14)])
Jterm=3273619944; Dnode=Jterm/10000/U
print("node constants",Dnode,S-Dnode,S/2,Dnode/2,327361.9944/900,(327361.9944/900)/4,183/2331)
rnode=[]
for j,t,x,qold,qnew,ref,ab in rows:
 if j%2:continue
 mean_n=((base*4+j*355253)*2500%Jterm)/10000/U
 for a,q in [(1,qold),(-1,qnew)]:
  d=(mean_n+(a*F(t)+lunar(x)*183/2331)/U)%Dnode; phi=d/Dnode*360
  b=swe.calc(sol+ref,swe.MOON,flags)[0][1]; ml=lon(sol+ref,swe.MOON); nod=lon(sol+ref,swe.MEAN_NODE); arcl=(ml-nod)%360
  rnode.append((j,a,d,phi,b,arcl,wrap(phi-arcl),5.145*math.sin(math.radians(phi))))
for a in [1,-1]:
 r=[r for r in rnode if r[1]==a]
 for offset in [0,180]:
  err=[wrap(x[3]+offset-x[5]) for x in r]
  print(a,offset,"phase MAE",st.mean(map(abs,err)),"bias",st.mean(err),"lat MAE",st.mean(abs(x[4]-5.145*math.sin(math.radians(x[3]+offset))) for x in r))
r=[r for r in rnode if r[1]==-1]
for off in [0,-90,90,180]:
 print("offset",off,"MAE",st.mean(abs(wrap(x[3]+off-x[5])) for x in r),"lat",st.mean(abs(x[4]-5.145*math.sin(math.radians(x[3]+off))) for x in r))
err=[wrap(x[3]-x[5]) for x in r]; off=st.mean(err[:13]); print("fit",off,"holdMAE",st.mean(abs(wrap(e-off)) for e in err[13:]))
print("node rows",rnode)
for d in [-10,-1,0,1,10]:
 den=Jterm+d; u=((base*4+112*355253)*2500%den)/den*360; print(d,den/10000,u)
