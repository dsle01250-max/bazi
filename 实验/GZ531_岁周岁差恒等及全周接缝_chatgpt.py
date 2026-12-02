# GZ531 consolidated reproduction of actual Python/NumPy blocks.
# No ephemeris needed: these are exact arithmetic and conditional coordinate tests.
from fractions import Fraction as F
import numpy as np
Y=F(2662626,7290); C=F(213018017,583200); r=F(7937,583200); Q=F("91.3109")
assert C-Y==r
print("exact",Y,C,r,C-Y-r)
def W(y):
    a=28613460+y-1100
    return (F(101,2)+F((-a*7937)%213018017,583200))%C
def D(x):return x*(101-x)/1000
def seam(a,b):return a-D(a)+Y+D(a)-D(b)-(C+b-D(b))
years=range(700,1326); prev=F(21,2)
ok=[y for y in years if 0<=W(y+1)<W(y)<25]
ji=[y for y in years if W(y)>=C-prev and W(y+1)>=C-prev and W(y+1)<W(y)]
assert all(seam(W(y),W(y+1))==0 for y in ok)
assert all(seam(W(y)-(C-prev),W(y+1)-(C-prev))==0 for y in ji)
print("same-host",len(ok),len(ji),"no annual correction in Dou",np.mean([abs(float(D(W(y))-D(W(y+1)))) for y in ok]),max(abs(float(D(W(y))-D(W(y+1)))) for y in ok))
for y in years:
    if W(y+1)>W(y):
        a=W(y); b=W(y+1)-(C-prev);u=a+prev
        print("cross",y,float(a),float(b),float(u),float(D(a)-D(b)),float(D(u)-D(b)),float(D(u)-D(a)))
        print("common origin seam",seam(u,b),"mixed origin seam",u-D(a)+Y+D(u)-D(b)-(C+b-D(b)))
CF=float(C);YF=float(Y);q0=float(Q)
def fwd(x,q):
    x=np.asarray(x);j=np.minimum(np.floor(x/q).astype(int),3)
    u=x-j*q;m=np.minimum(u,q-u)
    return x+np.where(j%2==0,-1,1)*m*(101-m)/1000
def inv(y,q):
    y=np.asarray(y);j=np.minimum(np.floor(y/q).astype(int),3);v=y-j*q;h=q/2
    cut=h+np.where(j%2==0,-1,1)*h*(101-h)/1000
    first=v<=cut;z=np.where(first,v,q-v);minus=(j%2==0)==first
    m=np.where(minus,np.sqrt(202050.25+1000*z)-449.5,550.5-np.sqrt(303050.25-1000*z))
    return j*q+np.where(first,m,q-m)
def mapx(x,mode):
    x=np.asarray(x)
    if mode=="C4":return fwd(x,CF/4)
    if mode=="scale":return fwd(x*YF/CF,YF/4)*CF/YF
    if mode=="tail":return np.where(x<=4*q0,fwd(np.minimum(x,4*q0),q0),x)
def imap(y,mode):
    y=np.asarray(y)
    if mode=="C4":return inv(y,CF/4)
    if mode=="scale":return inv(y*YF/CF,YF/4)*CF/YF
    if mode=="tail":return np.where(y<=4*q0,inv(np.minimum(y,4*q0),q0),y)
x=np.linspace(0,CF,365258)
for mode in ["C4","scale","tail"]:
    f=mapx(x,mode)
    print(mode,np.max(np.abs(imap(f,mode)-x)),np.diff(f).min(),f[0],f[-1],np.max(abs(f-mapx(x,"C4"))))
R=np.array([25,7.25,11.25,9.2572,15.5,17,8.75,16.5,12,15,11.25,17.25,.5,10.5,33.25,2.5,13.75,6.75,17.25,18.75,17,12,9.25,16,5.75,6.25,19.25,10.5])
E=np.array([23,7,11,9.2572,16,18,9.5,18,12.75,15.5,11,16.5,.5,9.75,30.5,2.5,13.25,6.75,17.75,20,18.5,12.75,9.75,16.25,5.75,6,18.25,9.5])
# Conditional precise-ring closure: place 0.0000307956 remainder in final host solely for experiment.
# Raw R/E are untouched; not a proposed historical correction.
Rtest=R.copy();Rtest[-1]+=CF-R.sum();edges=np.r_[0,np.cumsum(Rtest)]
def lift(x,mode):return np.floor(x/CF)*CF+mapx(x%CF,mode)
for y in [1100,1106,1199,1207,1271,1304,1305]:
    for mode in ["C4","scale","tail"]:
        a=np.diff(lift(edges-float(W(y)),mode))
        print(y,mode,np.mean(abs(a-E)),np.max(abs(a-E)))
print("Q round gap",4*q0-YF,CF-4*q0,"r modern arcsec",float(r)*360/CF*3600)
# The exact seam tests use the original integer denominator; global models use computed branch cuts,
# not the rounded cut values in the source. None is accepted as the unique historical full-circle method.
# No native midnight algorithm or historical observation tested. Consolidated wrapper not independently rerun.
