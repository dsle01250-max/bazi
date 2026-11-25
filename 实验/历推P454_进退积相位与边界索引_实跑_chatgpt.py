"""P454 reconstruction of executed Python core, using P454 44-row boundary CSV.
Run with python script.py path/to/P454_boundary.csv. Packaging not independently executed."""
import sys,numpy as np,swisseph as swe
from scipy.optimize import brentq
U,S,N0=3040,1110343,96961740
Y=S/U;C=4441519/12160;fac=360/C;D0=N0*S//U
jd0=swe.julday(723,12,18,0,swe.JUL_CAL)-108.95/360
an=np.array([0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0]);kn=np.arange(25)*Y/24+an/U
flags=swe.FLG_MOSEPH|swe.FLG_NONUT|swe.FLG_SPEED
def pos(t):return swe.calc_ut(float(t),swe.MARS,flags)[0]
def sun(t):return swe.calc_ut(float(t),swe.SUN,flags)[0][0]
def w(x):return (x+180)%360-180
def roots(f,a,b,angular=False):
    z=np.r_[np.arange(a,b,1),b];v=[f(x) for x in z]
    return [brentq(f,l,h,xtol=1e-8) for l,h,x,y in zip(z[:-1],z[1:],v[:-1],v[1:]) if x*y<0 and (not angular or abs(x-y)<180)]
def phase(t):
    n=N0+int((t-jd0)/Y)
    def winter(n):return jd0+(n*S//U-D0)+(n*S%U)/U
    while t<winter(n):n-=1
    while t>=winter(n+1):n+=1
    return t-winter(n)
def sol(t):return np.interp(phase(t),kn,an/U)
def csun(t):return (270+360*(phase(t)-sol(t))/Y)%360
rs=np.array([1237,1143,991,781,513,187]);T=(S+32.02)/U;Q=T/4;L=T/24
c=2*rs[1]-rs[0]-rs[2];B=np.r_[0,(rs[:4]+rs[1:5])/2+c/4,0,0];B[0]=2*rs[0]-B[1];B[5]=2*rs[4]-B[4];B[6]=2*rs[5]-B[5]
def prog(x):
    x=np.asarray(x)%T;i=np.floor(x/Q).astype(int);zz=x-i*Q;zz=np.where(i%2,Q-zz,zz);j=np.minimum(5,np.floor(zz/L).astype(int));u=(zz-j*L)/L
    return (np.r_[0,np.cumsum(rs)][j]+B[j]*u+(B[j+1]-B[j])*u*u/2)*np.where(i<2,1,-1)
def g(a,b=0):return a+b/760
D=np.array([g(71,735),214,60,13,31,31,13,60,214,g(71,736)])
A=np.array([g(54,735),136,25,0,-g(8,473),-g(8,473),0,25,136,g(54,736)])
Ls=np.array([g(38,201),g(113,596),g(31,685),g(6,693),g(16,367),g(16,367),g(6,693),g(31,685),g(113,596),g(38,201)])
K=np.array([127/30,127/30,203/54,203/54,203/48,203/48,203/48,203/54,203/54,127/30,127/30])/760
cum=lambda a:np.r_[0,np.cumsum(a)]
raw=np.loadtxt(sys.argv[1],delimiter=',',skiprows=1)
ev=[((r[1],r[3],r[4],r[5],r[6]),r[2]) for r in raw]
assert len(ev)==44
m=[]
for a,b in ev:
    l,r=roots(lambda t:pos(t)[3],a[0],b);o,=roots(lambda t:w(pos(t)[0]-sun(t)-180),a[0],b,True)
    assert l<o<r
    m.append([l,r,o,-w(pos(r)[0]-pos(l)[0])])
m=np.array(m)
configs=[
('base',0,'L','native','none','same'),('mean_phase',0,'L','native','none','mean'),('constant_phase',0,'L','native','none','constant'),
('minus_half_claw',-.5*L,'L','native','none','same'),('plus_half_claw',.5*L,'L','native','none','same'),
('minus_one_claw',-L,'L','native','none','same'),('plus_one_claw',L,'L','native','none','same'),
('half_quadrant',Q/2,'L','native','none','same'),('quarter_turn',Q,'L','native','none','same'),('half_turn',2*Q,'L','native','none','same'),
('shift_K_left',0,'L','left','none','same'),('shift_K_right',0,'L','right','none','same'),
('nominal_days_phase',0,'D','native','none','same'),('signed_arc_phase',0,'A','native','none','same'),
('solar_old',0,'L','native','old','same'),('solar_new',0,'L','native','new','same'),
('solar_new_double',0,'L','native','newdouble','same'),('double_only',0,'L','native','double','same')]
def make(a,conf):
    name,shift,axis,kidx,solar,anchor=conf;t,x,xm,cc,s=a
    x={'same':x,'mean':xm,'constant':xm+cc}[anchor]+shift
    kk=K if kidx=='native' else np.r_[K[1:],K[-1]] if kidx=='right' else np.r_[K[0],K[:-1]]
    nodes=prog(x+cum({'L':Ls,'D':D,'A':A}[axis]))*kk
    delta=np.diff(nodes);dd=D+delta;aa=A+np.where(A!=0,delta,0);aa[2]+=delta[3];aa[7]+=delta[6]
    if solar in ('old','new','newdouble'):
        zz=cum(dd);f=sol(t)-sol(t+zz[1]);g1=sol(t+zz[8])-sol(t+zz[9])
        aa[0]+=f;dd[9]+=f
        if solar!='old':dd[1]+=f;dd[8]-=g1;aa[9]-=g1;aa[1]-=g1
    if solar in ('newdouble','double'):
        aa[1]+=2*(abs(aa[4])-abs(A[4]));aa[8]+=2*(abs(aa[5])-abs(A[5]))
    return dd,aa,nodes
allmod=[[make(a,cfg) for a,b in ev] for cfg in configs]
valid=np.array([[np.all(d>0) and np.all(aa*A>=0) for d,aa,_ in mm] for mm in allmod])
def common(ids,inds):
    result=[]
    for i,(a,b) in enumerate(ev):
        if i not in inds:continue
        t=a[0];limit=min(b-t,*[sum(allmod[k][i][0]) for k in ids]);grid=np.arange(0,limit,5.)
        result.append((i,grid,np.array([pos(t+x)[0] for x in grid])))
    return result
def stats(mm,gridrows):
    d=np.array([v[0][4]+v[0][5] for v in mm]);ar=np.array([-sum(v[1][4:6])*fac for v in mm]);half=d+np.array([(v[0][3]+v[0][6])/2 for v in mm])
    tm=np.array([sum(v[0])-(b-a[0]) for v,(a,b) in zip(mm,ev)])
    cl=np.array([w(csun(a[0])+sum(v[1])*fac-csun(b)) for v,(a,b) in zip(mm,ev)])
    errors=[]
    for i,grid,actual in gridrows:
        dd,aa,_=mm[i];Bx=cum(dd);Ax=cum(aa);j=np.searchsorted(Bx,grid,side='right')-1
        est=csun(ev[i][0][0])+fac*(Ax[j]+aa[j]*(grid-Bx[j])/dd[j]);errors.extend(w(est-actual))
    md=m[:,1]-m[:,0];corr=lambda a,b:np.corrcoef(a,b)[0,1] if np.std(a)>1e-10 and np.std(b)>1e-10 else None
    return [d.mean(),ar.mean(),corr(d,ar),corr(d,md),corr(ar,m[:,3]),np.mean(abs(d-md)),np.mean(abs(half-md)),np.mean(abs(ar-m[:,3])),np.mean(abs(tm)),np.mean(abs(cl)),np.mean(abs(np.array(errors)))]
ix=[i for i in range(len(configs)) if valid[i].all()]
grid44=common(ix,range(44));grid13=common(range(len(configs)),np.where(valid.all(0))[0])
print('modern',swe.version,np.mean(m[:,1]-m[:,0]),np.mean(m[:,3]),np.corrcoef(m[:,1]-m[:,0],m[:,3])[0,1])
print('common',sum(len(x[1]) for x in grid44),sum(len(x[1]) for x in grid13))
for k in range(len(configs)):print(configs[k][0],valid[k].sum(),stats(allmod[k],grid44) if k in ix else None,stats(allmod[k],grid13)[-1])
print('mean+solar closure',np.mean(abs(raw[:,-1])),np.max(abs(raw[:,-1])))
