# GZ537 equivalent of actually executed Fraction/NumPy/Swiss Ephemeris blocks.
# Consolidated script not independently rerun after upload.
from fractions import Fraction as F
import numpy as np, swisseph as s
U=10100;Y=F(3688970,U);C=F("3689088.99")/U;r=C-Y;Q=Y/4;I=F(24543,U)
def w(y):return (123+F((716497+y-1001)*3688970,U))%C-75
def k(x):return F(107-10*min(8,int(x//5)),1010)
def h0(x):return x*(1-F(107,1000))
def h1(x):return x*(1-F(107,1010))
def h2(x):return x*(1-k(x))
def h3(x):
    n=min(8,int(x//5))
    return x-(sum((F(5*(107-10*j),1010) for j in range(n)),F(0))+(x-5*n)*F(107-10*n,1010))
models=[h0,h1,h2,h3];years=range(700,1326)
def annual(H,y):return C+H(w(y+1))-H(w(y))-Y
for H,K in zip(models,[lambda _:F(107,1000),lambda _:F(107,1010),k,k]):
    for div in [1,2,4]:
        er=[4*r*K(w(y))/div-annual(H,y) for y in years]
        print(H.__name__,div,sum(v==0 for v in er),np.mean([abs(float(v)) for v in er]),max(abs(float(v)) for v in er))
    for y in years:
        if k(w(y))!=k(w(y+1)):
            print("cross",y,H.__name__,float(w(y)),float(w(y+1)),float(annual(H,y)),float(r*K(w(y))-annual(H,y)))
off=114.35/360;flags=s.FLG_MOSEPH|s.FLG_NONUT
def W(y):
    A=716497+y-1001;v=F(A*3688970,U)%60
    ds=[d for d in range(1,32) if (int(s.julday(y-1,12,d,12,s.JUL_CAL))+49)%60==int(v)]
    return s.julday(y-1,12,ds[0],0,s.JUL_CAL)-off+float(v%1) if len(ds)==1 else None
a=float(Q-I);b=float(Q+I);i=float(I);Yf=float(Y);Cf=float(C)
def sol(t):
    t=t%Yf
    if t<a:return i*(2*t/a-(t/a)**2)
    if t<a+b:return i*(1-((t-a)/b)**2)
    if t<a+2*b:
        v=(t-a-b)/b;return -i*(2*v-v*v)
    return -i*(1-((t-a-2*b)/a)**2)
def wrap(x):return (x+180)%360-180
def calc(y,grid):
    T=np.array(grid);jd=W(y)+T
    sp=np.array([s.fixstar2_ut("Spica",j,flags)[0][0] for j in jd])
    tru=np.array([s.calc_ut(j,s.SUN,flags)[0][0] for j in jd])
    season=T+np.array([sol(t) for t in T]);es=[]
    for H in models:
        ang=sp+(74.75+float(H(w(y)))+season+T/Yf*float(annual(H,y)))*360/Cf
        es.append(wrap(ang-tru))
    return np.array(es)
for y in [900,1001,1007,1023,1125,806,807,1231,1232]:
    v=calc(y,np.arange(366));print(y,np.mean(abs(v),axis=1),np.mean(v,axis=1))
ev=np.concatenate([calc(y,[0,a,a+b,a+2*b]) for y in range(900,1126)],axis=1)
print("cardinal",ev.shape,np.mean(abs(ev),axis=1),np.mean(ev,axis=1))
# 74.75 is inherited candidate angle-to-Dou offset; exact C scaling differs from GZ519 365.25.
# Annual interpolation closes by construction. Spica is one external anchor, not independent multi-star calibration.
# No civil-midnight recursion, native integer rounding, planetary daily longitude, or historical chart validation.
