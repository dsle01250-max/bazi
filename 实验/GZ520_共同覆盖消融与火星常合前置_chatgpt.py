# GZ520: equivalent code for actually executed Python blocks; predecessor data immutable.
import runpy
from pathlib import Path
g=runpy.run_path(str(Path(__file__).with_name("GZ519_疑数分限留出及木土逐日宿度候选_chatgpt.py")))
import numpy as np, swisseph as s
from fractions import Fraction as F
from scipy.optimize import brentq
U,S,Y,C,c,off,W,solar,phase,pts,native_z,hs,star,nearroot=[g[k] for k in ("U","S","Y","C","c","off","W","solar","phase","pts","native_z","hs","star","nearroot")]
def wrap(x):return (x+180)%360-180
def sample(n,y,variant,kzero=False):
    pp=[(a,pts(n,a,variant,"raw",kzero)) for a in range(1005,1010) if phase(n,a)]
    start=s.julday(y,1,1,12,s.JUL_CAL)-off;end=s.julday(y+1,1,1,12,s.JUL_CAL)-off
    rr={}
    for t in np.arange(start,end):
        avail=[(a,p) for a,p in pp if p[0,0]<=t<=p[-1,0]]
        if not avail:continue
        a,p=avail[-1];pos=np.interp(t,p[:,0],p[:,1]);sp=s.fixstar2_ut("Spica",t,s.FLG_MOSEPH)[0][0];truth=s.calc_ut(t,star[n][2],s.FLG_MOSEPH)[0][0]
        base=wrap(sp+pos*360/365.25-truth)
        rr[t]=(base,wrap(sp+pos*360/c-truth),wrap(sp+(pos+native_z(y)-native_z(a))*360/365.25-truth),wrap(270+(pos-native_z(a))*360/365.25-truth),a)
    return rr
for n in ("木","土"):
    for y in (1007,1008):
        raw=sample(n,y,"raw");cl=sample(n,y,"closure");k0=sample(n,y,"closure",True);keys=sorted(raw.keys()&cl.keys()&k0.keys())
        a=np.array([raw[t][0] for t in keys]);b=np.array([cl[t][:4] for t in keys]);k=np.array([k0[t][0] for t in keys]);print(n,y,len(keys),len(cl)-len(raw),np.mean(abs(a)),np.mean(abs(b),0),np.mean(abs(k)),np.sum(abs(b[:,0])<abs(a)-1e-10),np.sum(abs(b[:,0])>abs(a)+1e-10),np.mean(b[:,0]),np.mean(b[:,3]-b[:,0]),sum(cl[t][4]!=y for t in keys))
lim=(196.8,168.4563)
b=[[0,12.17,21.27,24.98,26.98,26.64,24.69,21.48,17.41,13.02,8.47,3.97],[0,3.93,8.39,12.98,17.42,21.45,24.71,26.75,27.02,24.97,20.24,12.13]]
r=[[741,495,287,122,-21,-119,-196,-248,-268,-281,-271,-242],[283,315,327,316,287,232,145,19,-146,-337,-578,None]]
def fc(x,mode):
    side=int(x>=lim[0]);u=x-side*lim[0];w=lim[side]/12;j=min(int(u/w),11);v=u-j*w
    if mode=="interp":z=b[side][j]+v*((b[side][j+1] if j<11 else 0)-b[side][j])/w
    elif r[side][j] is not None:z=b[side][j]+v*r[side][j]/1000
    else:return None
    return (-1 if side else 1)*z
p,r0=F("7877191.11"),F("98.38")
rows=[]
for y in range(900,1126):
    a=716497+y-1001;d=float((-a*S%p)/U);x=(d-float(a*r0%C/U))%c
    if d>=Y or W(y) is None:continue
    root=nearroot(W(y)+d,s.MARS)
    if root is None:print("missing",y);continue
    truth=root-W(y)-d;f=fc(x,"raw");g0=fc(x,"interp")
    rows.append((y,x,-truth,None if f is None else f-solar(d+f,946785.5)-truth,g0-solar(d+g0,946785.5)-truth))
assert len(rows)==106
for lo,hi in [(900,984),(985,1040),(1041,1125)]:
    rr=[i for i in rows if lo<=i[0]<=hi];v=np.array([[i[2],i[4]] for i in rr]);pp=np.array([[i[2],i[3],i[4]] for i in rr if i[3] is not None]);print(lo,hi,len(rr),len(pp),np.mean(abs(v),0),np.mean(abs(pp),0))
for side in range(2):
    w=lim[side]/12;print(side,[b[side][i]+w*r[side][i]/1000-b[side][i+1] for i in range(11)])
dd=[72,112,102,64.5,9,34.16,24.15,9,64.5,102,112,72.0096]
dl=[55,76.21,60.5,23,0,-9.25,-9.5,0,23,64.5,76.21,55.0051]
print("cycle",float(p/U),sum(dd),sum(dd)-float(p/U),sum(dl),float(p/U)-Y,sum(dl)-(float(p/U)-Y))
# Note: actual independent blocks used identical arrays/formulas; this runpy wrapper has not been CLI-run.
# Interpolation on equal cells with zero endpoint is candidate, last lower rate intentionally missing.
# No fire station/retrograde correction assembled. No historical date acceptance.
