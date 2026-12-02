# GZ527 equivalent of actually executed Python blocks, uses frozen GZ526.
import runpy
from pathlib import Path
import numpy as np
from itertools import product
from collections import Counter
g=runpy.run_path(str(Path(__file__).with_name("GZ526_水星外合全域相位及留窗反证_chatgpt.py")))
W,U,S,Y,C,c,p,r,P,roots,typ,solar,fc,E,targets=[g[k] for k in ("W","U","S","Y","C","c","p","r","P","roots","typ","solar","fc","E","targets")]
rows=[]
for y in range(700,1326):
    a=716497+y-1001;w=W(y)
    if w is None:continue
    d=float((-a*S%p)/U);z=float(a*r%C/U)
    for k in range(4):
        d2=d+k*P
        if d2>=Y:continue
        rr=roots(w+d2,-25,26)
        if not rr:continue
        t=min(rr,key=lambda t:abs(t-w-d2))
        rows.append((y,w,d2,z,t,typ(t),k))
print(len(rows),Counter(z[5] for z in rows),Counter(z[6] for z in rows),len(set(round(z[4],5) for z in rows)))
def cell(x,h=182.63):
    side=int(x>h);u=x-side*h;j=min(np.searchsorted(E,u,side='right'),11)
    return side,j
def err(row):
    y,w,d,z,t,ty,k=row;x=(d+z)%c;f=fc(x,182.63);f2=fc(x,183.62);f3=fc(x,182.63,'interp')
    return [w+d-t,w+d+f-t,w+d+solar(d)-t,w+d+f+solar(d+f)-t,w+d+f2+solar(d+f2)-t,w+d+f3+solar(d+f3)-t]
a=np.array([err(z) for z in rows]);cells=np.array([cell((z[2]+z[3])%c) for z in rows])
print('MAE',abs(a).mean(0),'bias',a.mean(0))
for side in range(2):
    for j in range(12):
        b=a[(cells[:,0]==side)&(cells[:,1]==j)]
        print(side,j+1,len(b),*np.round(np.r_[abs(b).mean(0)[[0,2,3,4,5]],b[:,3].mean()],6))
print('paired improve/worse',sum(abs(a[:,3])<abs(a[:,2])),sum(abs(a[:,3])>abs(a[:,2])))
for k in range(4):
    mask=np.array([z[6]==k for z in rows]);print(k,mask.sum(),abs(a[mask]).mean(0))
rs=sorted(rows,key=lambda z:z[4]);wrap=lambda v:(v+c/2)%c-c/2
delta=wrap(np.diff([(z[2]+z[3])%c for z in rs]));same=np.array([a[0]==b[0] for a,b in zip(rs,rs[1:])])
dx=[27.94,29,0,2,0,27.94,27.94];v=[x for x in dx if x]
print('seam',np.unique(np.round(delta[same],9),return_counts=True),np.unique(np.round(delta[~same],9),return_counts=True))
print('seam residual',np.mean(abs(wrap(sum(dx)-delta))),np.mean(abs(wrap(sum(dx)-delta[same]))),np.mean(abs(wrap(sum(dx)-delta[~same]))))
print('sign rank',sorted((np.mean(abs(wrap(sum(x*s for x,s in zip(v,sg))-delta))),sum(x*s for x,s in zip(v,sg)),sg) for sg in product([-1,1],repeat=len(v)))[:3])
first=[z for z in rows if z[6]==0];tt=np.array([targets(z[:6]) for z in first]);pred=np.array([z[4]+err(z)[3] for z in first]);truth=np.array([z[4] for z in first])
dd=np.array([17,27,3,12,3,27,16.8799])
def gaptest(k,anchor):
    D=np.r_[0,np.cumsum(dd)];starts=D[:-1]+10*(np.arange(7)>=k);ends=D[1:]+10*(np.arange(7)>=k);tar=tt-anchor[:,None]
    front=(tar[:,1]>=starts[2])&(tar[:,1]<=ends[2]);rear=(tar[:,2]>=starts[4])&(tar[:,2]<=ends[4]);inn=(tar[:,0]>=ends[2])&(tar[:,0]<=starts[4])
    return [int(inn.sum()),int(front.sum()),int(rear.sum()),int((front&rear).sum()),round(np.mean(abs(tar[:,1]-(starts[2]+ends[2])/2)),6),round(np.mean(abs(tar[:,2]-(starts[4]+ends[4])/2)),6)]
for k in range(8):print(k,gaptest(k,truth),gaptest(k,pred))
# Actual blocks used a 3-day bracketing mesh and Brent roots; frozen wrapper uses predecessor 1-day mesh.
# 1973 roots reproduced. Wrapper not separately executed after upload. No new dates.
