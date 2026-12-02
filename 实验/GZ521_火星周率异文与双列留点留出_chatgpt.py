# GZ521 equivalent of actual Python blocks; Swiss Ephemeris 2.10.03, Moshier.
import swisseph as s
import numpy as np, math
from fractions import Fraction as F
from scipy.optimize import brentq
U=10100; S=3688970; Y=S/U; C=F("3689088.99"); c=float(C/U); off=114.35/360
p=F("7877191.11"); palt=F("7876191.11"); r0=F("98.38")
dd=np.array([72,112,102,64.5,9,34.16,24.15,9,64.5,102,112,72.0096])
dl=np.array([55,76.21,60.5,23,0,-9.25,-9.5,0,23,64.5,76.21,55.0051])
D=np.r_[0,np.cumsum(dd)]
upper=np.array([55.06,67.5,48.5,33.5,0,2.12,3.59,0,26.92,51.76,72.01,53.0068])
lower=np.array([41,81.5,48.5,33.96,0,2.32,4.83,0,31.49,46,72,53.0068])
lim=(196.8,168.4563)
B=[[0,12.17,21.27,24.98,26.98,26.64,24.69,21.48,17.41,13.02,8.47,3.97],[0,3.93,8.39,12.98,17.42,21.45,24.71,26.75,27.02,24.97,20.24,12.13]]
def W(y):
    a=716497+y-1001;w=F(a*S,U)%60
    ds=[d for d in range(1,32) if (int(s.julday(y-1,12,d,12,s.JUL_CAL))+49)%60==math.floor(w)]
    return s.julday(y-1,12,ds[0],0,s.JUL_CAL)-off+float(w%1) if len(ds)==1 else None
def conj(t):return (s.calc_ut(t,s.MARS,s.FLG_MOSEPH)[0][0]-s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]+180)%360-180
def speed(t):return s.calc_ut(t,s.MARS,s.FLG_MOSEPH|s.FLG_SPEED)[0][3]
def root(t,f,lo,hi):
    for j in range(lo,hi):
        a,b=t+j,t+j+1;fa,fb=f(a),f(b)
        if fa*fb<=0 and abs(fa-fb)<180:return brentq(f,a,b)
    return None
def fc(x):
    side=int(x>=lim[0]);u=x-side*lim[0];w=lim[side]/12;j=min(int(u/w),11);v=u-j*w
    z=B[side][j]+v*((B[side][j+1] if j<11 else 0)-B[side][j])/w
    return (-1 if side else 1)*z
def solar(d,tail=946785.5):
    a=897699.5/U;b=tail/U;k=24543/U;x=d%(2*(a+b))
    if x<a:return k*(2*x/a-(x/a)**2)
    if x<a+b:return k*(1-((x-a)/b)**2)
    if x<a+2*b:
        u=(x-a-b)/b;return -k*(2*u-u*u)
    u=(x-a-2*b)/a;return -k*(1-u*u)
def events(years,pp):
    rows=[]
    for y in years:
        a=716497+y-1001;d=float((-a*S%pp)/U);x=(d-float(a*r0%C/U))%c;w=W(y)
        if d>=Y or w is None:continue
        t=root(w+d,conj,-45,45);f=fc(x)
        rows.append((y,w,d,x,t,w+d+f-solar(d+f)))
    return rows
def stations(rows):
    out=[]
    for y,w,d,x,t,pred in rows:
        if t is None:continue
        t1=root(t,speed,260,430);t2=root(t1,speed,1,150) if t1 is not None else None
        assert t1 is not None and t2 is not None and speed(t1-1)>0 and speed(t2-1)<0
        out.append((y,w,d,x,t,pred,t1,t2))
    return out
def phases(x,mode,retro):
    out=[x]
    for j in range(12):
        a=upper if mode=="upper" else lower if mode=="lower" else (upper if (x if mode=="initial" else out[-1])<lim[0] else lower)
        out.append((out[-1]+a[j]*(-1 if retro and j in [5,6] else 1))%c)
    return out
def report(rows,mode,ret=False):
    ar=[]
    for y,w,d,x,t,pred,t1,t2 in rows:
        if mode=="truth_anchor":pts=t+D
        elif mode=="pred_anchor":pts=pred+D
        elif mode=="mean_anchor":pts=w+d+D
        else:
            f=np.array([fc(q) for q in phases(x,mode,ret)]);f[1]*=.9
            pts=w+d+D+f
            for j in [0,1,11,12]:pts[j]-=solar(d+D[j]+f[j])
        ar.append((pts[4]<=t1<=pts[5],pts[7]<=t2<=pts[8],(pts[4]+pts[5])/2-t1,(pts[7]+pts[8])/2-t2,all(np.diff(pts)>0)))
    ar=np.array(ar)
    print(mode,ret,ar[:,0].sum(),ar[:,1].sum(),sum((ar[:,0]+ar[:,1])==2),np.mean(abs(ar[:,2:4]),0),sum(ar[:,4]==0))
if __name__=="__main__":
    print(s.version,Y,c,float(p/U),float(palt/U),sum(dd),sum(dl),sum(dd)-float(p/U),sum(dl)-(float(p/U)-Y))
    primary=events(range(900,1126),p)
    alt=events(range(900,1126),palt)
    for pp,rows in [(p,primary),(palt,alt)]:
        for lo,hi in [(900,984),(985,1040),(1041,1125)]:
            group=[z for z in rows if lo<=z[0]<=hi];ok=[z for z in group if z[4] is not None]
            print(pp,lo,hi,len(group),len(ok),np.mean([abs(z[1]+z[2]-z[4]) for z in ok]) if ok else None,np.mean([abs(z[5]-z[4]) for z in ok]) if ok else None)
    for rows in [stations(primary),stations(events(list(range(800,900))+list(range(1126,1226)),p))]:
        print("station sample",len(rows))
        for m in ["truth_anchor","pred_anchor","mean_anchor"]:report(rows,m)
        for m in ["upper","lower","initial","dynamic"]:
            for ret in [False,True]:report(rows,m,ret)
    H=F("182.62");T=F(72)
    for k in [F(2),F("2.3"),F("2.6"),4*T/(H-T)]:
        a=4*T/100;b=k*(H-T)/100
        print(k,float(a),float(b),float(b-a),float(3*(b-a)))
    print("half-cycle gap",float(2*H),c-float(2*H),Y-float(2*H))
    print("phase sums",sum(upper),sum(lower),sum(upper)-2*sum(upper[5:7]),sum(lower)-2*sum(lower[5:7]))
# No original source alteration. No leave/retro angular correction or full native daily rate implemented.
# Equal grid interpolation and phase sign/selection are conditional diagnostic models.
# This assembled file is equivalent to actually executed independent blocks; after upload not CLI rerun.
