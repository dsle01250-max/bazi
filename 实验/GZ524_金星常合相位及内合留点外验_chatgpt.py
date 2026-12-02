# GZ524 actual independent Python blocks consolidated for reproducibility.
# Swiss Ephemeris 2.10.03 Moshier; historical constants are candidates; no modern positions in predictions.
# Uploaded consolidated script not separately CLI-run.
import swisseph as s, numpy as np, math
from fractions import Fraction as F
from scipy.optimize import brentq
from collections import Counter
U=10100; S=3688970; Y=S/U; C=F("3689088.99"); c=float(C/U); p=F("5897489.54"); r=F("120.8309"); off=114.35/360
def W(y):
    a=716497+y-1001;w=F(a*S,U)%60
    ds=[d for d in range(1,32) if (int(s.julday(y-1,12,d,12,s.JUL_CAL))+49)%60==math.floor(w)]
    return s.julday(y-1,12,ds[0],0,s.JUL_CAL)-off+float(w%1) if len(ds)==1 else None
def conj(t):return (s.calc_ut(t,s.VENUS,s.FLG_MOSEPH)[0][0]-s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]+180)%360-180
def typ(t):return "inferior" if s.calc_ut(t,s.VENUS,s.FLG_MOSEPH)[0][2]<s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][2] else "superior"
def root(t,span=45):
    for j in range(-span,span):
        a,b=t+j,t+j+1;fa,fb=conj(a),conj(b)
        if fa*fb<=0 and abs(fa-fb)<180:return brentq(conj,a,b)
    return None
def solar(d,tail=946785.5):
    a=897699.5/U;b=tail/U;k=24543/U;x=d%(2*(a+b))
    if x<a:return k*(2*x/a-(x/a)**2)
    if x<a+b:return k*(1-((x-a)/b)**2)
    if x<a+2*b:
        u=(x-a-b)/b;return -k*(2*u-u*u)
    u=(x-a-2*b)/a;return -k*(1-u*u)
B=[[0,2.48,4.65,5.47,5.78,5.93,6.01,5.93,5.98,5.47,4.65,2.48],[0,2.38,4.20,5.31,5.74,5.94,6.01,5.94,5.74,5.32,4.20,2.38]]
R=[[151,132,50,19,9,5,-5,-9,-19,-50,-132,-151],[140,130,80,30,16,5,-5,-16,-30,-80,-130,-170]]
E=[[16.43,32.86,49.29,65.72,82.15,98.58,115.01,131.44,147.87,164.30,180.73,197.1075],[14.01,28.01,42.02,56.03,70.04,84.05,98.05,112.06,126.07,140.08,154.09,168.0963]]
def fc(x,mode='eqraw'):
    side=int(x>=197.16);u=x-side*197.16
    e=np.linspace((197.16,168.0963)[side]/12,(197.16,168.0963)[side],12) if mode.startswith('eq') else np.array(E[side])
    j=min(np.searchsorted(e,u,side='right'),11);st=0 if j==0 else e[j-1]
    if mode.endswith('interp'):z=np.interp(u,np.r_[0,e],np.r_[B[side],0])
    else:z=B[side][j]+(u-st)*R[side][j]/1000
    return (-1 if side else 1)*z
def sample(years):
    out=[]
    for y in years:
        a=716497+y-1001;w=W(y);d=float((-a*S%p)/U)
        if w is None or d>=Y:continue
        t=root(w+d)
        out.append((y,w,d,float(a*r%C/U),t,typ(t) if t else None))
    return out
def predict(row,phase,sgn,sol,mode):
    y,w,d,z,t,ty=row
    x={'z':z,'d-z':d-z,'z-d':z-d,'d+z':d+z}[phase]%c
    f=fc(x,mode)*sgn
    return w+d+f+sol*solar(d+f)
def speed(t):return s.calc_ut(t,s.VENUS,s.FLG_MOSEPH|s.FLG_SPEED)[0][3]
def speedroot(t,lo,hi):
    for j in range(lo,hi):
        a,b=t+j,t+j+1
        if speed(a)*speed(b)<=0:return brentq(speed,a,b)
    return None
# 10 day missing evening-retro value is inferred from adjacent Ying-tian cumulative column, not source reading.
# Morning retro arc sign conditional; source lacks explicit minus at this row.
dd=[42,103,74,49,7,10,13.91,10,7,49,74,103,42]
dl=[53.02,127.48,84.5,37,0,-6,-8.10,-6.5,0,37,84.5,127.48,53.03]
dx=[46,113,78,46.96,0,4,60,4,0,47.98,78,113,45.95]
D=np.r_[0,np.cumsum(dd)]
M=('z',1,1,'eqraw')
def report(rs,rank=False):
    print('N',len(rs),Counter(z[-1] for z in rs),'phase',min(z[3] for z in rs),max(z[3] for z in rs))
    assert all(z[-1]=='superior' for z in rs)
    print('mean',np.mean([abs(z[1]+z[2]-z[4]) for z in rs]))
    if rank:
        models=[(ph,sg,so,m) for ph in ['z','d-z','z-d','d+z'] for sg in [-1,1] for so in [-1,0,1] for m in ['eqraw','eqinterp']]
        print('rank',sorted((np.mean([abs(predict(z,*m)-z[4]) for z in rs]),m) for m in models)[:6])
    for m in [M,('z',1,1,'litraw'),('z',1,1,'eqinterp'),('z',-1,1,'eqraw'),('d-z',-1,1,'eqraw')]:
        e=np.array([predict(z,*m)-z[4] for z in rs]);print(m,np.mean(abs(e)),np.mean(e))
    result=[]
    for z in rs:
        t=z[4];pred=predict(z,*M);ti=root(t+float(p/U)/2);f=speedroot(t,220,290);b=speedroot(t,300,365)
        assert typ(ti)=='inferior' and speed(f-1)>0 and speed(b-1)<0
        result.append([ti-t,abs(t+float(p/U)/2-ti),abs(z[1]+z[2]+float(p/U)/2-ti),abs(pred+float(p/U)/2-ti),pred+D[6]<=ti<=pred+D[7],pred+D[4]<=f<=pred+D[5],pred+D[8]<=b<=pred+D[9],abs(pred+(D[4]+D[5])/2-f),abs(pred+(D[8]+D[9])/2-b)])
    a=np.array(result)
    print('inner span',a[:,0].min(),a[:,0].max(),a[:,0].mean(),'midpoint MAE',a[:,1:4].mean(0),'inner/front/rear',a[:,4:7].sum(0),'dual',sum(a[:,5]+a[:,6]==2),'station MAE',a[:,7:].mean(0))
if __name__=='__main__':
    print(s.version,float(p/U),583*U+9189.54,c,197.16+168.0063,197.16+168.0963)
    print('cycles',sum(dd),sum(dl),sum(dx),'D',D)
    groups=[range(900,985),range(985,1041),range(1041,1126),list(range(800,900))+list(range(1126,1226))]
    for ys in groups:report(sample(ys),True)
    # Additional 126 events evaluated after M and windows fixed.
    report(sample(list(range(700,800))+list(range(1226,1326))),False)
# Search windows use modern outer root only for finding independent inner/station targets, not candidate predictions.
# No genuine heliacal visibility computation, native daily positions, or historic original plate acceptance.
