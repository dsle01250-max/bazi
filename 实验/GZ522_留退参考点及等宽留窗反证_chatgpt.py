# GZ522: equivalent of actually executed Python experiment; predecessor frozen.
import runpy
from pathlib import Path
import numpy as np
g=runpy.run_path(str(Path(__file__).with_name("GZ521_火星周率异文与双列留点留出_chatgpt.py")))
D,dd,dl,c,fc,solar,phases,events,stations,p=[g[k] for k in ("D","dd","dl","c","fc","solar","phases","events","stations","p")]
L=np.r_[0,np.cumsum(dl)];H=182.62
def baseline(row):
    y,w,d,x,t,pred,t1,t2=row
    f=np.array([fc(q) for q in phases(x,"lower",True)]);f[1]*=.9
    pts=w+d+D+f
    for j in [0,1,11,12]:pts[j]-=solar(d+D[j]+f[j])
    return pts,f
def gate(a,k=2.6,period=2*H):
    a=a%period;sign=1 if a<=H else -1;u=a if sign==1 else a-H
    return sign*(.04*u if u<=72 else k/100*(H-u))
def adjusted(row,k=2.6,coord="winter",retro=0,period=2*H,carry=False,stage="prior"):
    pts,f=baseline(row);y,w,d,x,t,pred,t1,t2=row
    a=L+f+(d if coord=="winter" else 0)
    ret=retro*gate(119-a[7],k,period)*2
    front=gate(124.5-a[4],k,period)
    back=3*gate(246.25+a[7]+ret,k,period)
    new=pts.copy()
    new[5]=w+d+D[5]+(f[4] if stage=="prior" else f[5])+front
    new[8]+=back
    if carry:new[6:8]+=front;new[9:]+=back
    return new,front,back,ret
def scores(pts,row):
    t1,t2=row[-2:]
    return [pts[4]<=t1<=pts[5],pts[7]<=t2<=pts[8],abs((pts[4]+pts[5])/2-t1),abs((pts[7]+pts[8])/2-t2),any(np.diff(pts)<=0)]
def summary(rows,fn):
    a=np.array([scores(fn(row),row) for row in rows])
    return tuple(map(int,a[:,:2].sum(0)))+(int((a[:,:2].sum(1)==2).sum()),)+tuple(a[:,2:4].mean(0).round(6))+(int(a[:,4].sum()),)
def fixed(row,coord):
    q,*_=adjusted(row,2.6,coord)
    for a,b in [(4,5),(7,8)]:
        mid=(q[a]+q[b])/2;q[a]=mid-4.5;q[b]=mid+4.5
    return q
samples=[stations(events(range(900,1126),p)),stations(events(list(range(800,900))+list(range(1126,1226)),p)),stations(events(list(range(700,800))+list(range(1226,1326)),p))]
for rows in samples:
    print(len(rows), "base",summary(rows,lambda r:baseline(r)[0]))
    for coord in ["winter","cycle"]:
        for k in [2,2.3,2.6]:print(coord,k,summary(rows,lambda r:adjusted(r,k,coord)[0]))
        print(coord,"fixed9",summary(rows,lambda r:fixed(r,coord)))
        a=np.array([[q[5]-q[4],q[8]-q[7],r[-2]-q[4],r[-1]-q[7],f,b] for r in rows for q,f,b,_ in [adjusted(r,2.6,coord)]])
        print("width mean/min/max",a[:,:2].mean(0),a[:,:2].min(0),a[:,:2].max(0),"before start",np.sum(a[:,2:4]<0,0),"after end",np.sum(a[:,2:4]>a[:,:2],0))
    for k in [1/3,1]:print("retro proxy",k,summary(rows,lambda r:adjusted(r,retro=k)[0]))
    print("carry",summary(rows,lambda r:adjusted(r,carry=True)[0]))
    print("C68",summary(rows,lambda r:adjusted(r,period=c)[0]))
# Full historical retro operator unknown. 2H, coordinate choices, gate, direct rear-time
# correction, and fixed width are explicitly conditional diagnostics, not original algorithm.
# New 94 held out after coordinate and fixed-width diagnostics frozen.
# Assembled wrapper not executed after upload.
