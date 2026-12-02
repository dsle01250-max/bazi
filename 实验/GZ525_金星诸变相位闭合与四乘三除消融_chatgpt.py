# GZ525: equivalent of actual Python blocks; predecessor inputs immutable.
# Consolidated wrapper not separately run after upload.
import runpy
from pathlib import Path
from itertools import product
from fractions import Fraction as F
import numpy as np
g=runpy.run_path(str(Path(__file__).with_name("GZ524_金星常合相位及内合留点外验_chatgpt.py")))
U,C,c,p,dd,dl,dx,D,fc,solar,sample,root,typ,speedroot=[g[k] for k in ("U","C","c","p","dd","dl","dx","D","fc","solar","sample","root","typ","speedroot")]
def samples(ys):
    out=[]
    for y,w,d,z,t,ty in sample(ys):
        assert ty=="superior"
        ti=root(t+float(p/U)/2);f=speedroot(t,220,290);b=speedroot(t,300,365)
        assert typ(ti)=="inferior" and f is not None and b is not None
        out.append((y,w,d,z,t,ti,f,b))
    return out
def base(row):
    y,w,d,z,t,ti,f,b=row;f0=fc(z)
    return w+d+f0+solar(d+f0)+D
def nodes(row,sg="plus",phase="plus",scale=1,sol="marked"):
    y,w,d,z,t,ti,f,b=row
    x=np.array(dx,dtype=float)
    if phase=="retro":x[5:8]*=-1
    xx=np.r_[z,z+np.cumsum(x)]%c
    f=np.array([fc(q) for q in xx])
    if sg=="literal":f[[0,1,2,3,11,13]]*=-1
    elif sg=="relative":f[[4,5,6,7,8,9,10,12]]*=-1
    f[[1,12,13]]*=scale
    v=np.array([solar(d+D[j]+f[j]) for j in range(14)])
    if sol=="marked":
        v[[2,3,4,5,8,9,10,11]]=0;v[[6,7]]*=-1
    elif sol=="none":v*=0
    return w+d+D+f+v
def metrics(group,fn):
    a=[]
    for row in group:
        y,w,d,z,t,ti,f,b=row;q=fn(row)
        a.append([abs(q[0]-t),q[6]<=ti<=q[7],q[4]<=f<=q[5],q[8]<=b<=q[9],abs((q[4]+q[5])/2-f),abs((q[8]+q[9])/2-b),any(np.diff(q)<=0)])
    a=np.array(a)
    return [len(a),a[:,0].mean(),*map(int,a[:,1:4].sum(0)),int(sum(a[:,2]+a[:,3]==2)),*a[:,4:6].mean(0),int(a[:,6].sum())]
def wrapc(x):return (x+c/2)%c-c/2
if __name__=="__main__":
    groups=[range(900,985),range(985,1041),range(1041,1126),list(range(800,900))+list(range(1126,1226)),list(range(700,800))+list(range(1226,1326))]
    rows=[samples(ys) for ys in groups]
    print("base",[metrics(g,base) for g in rows])
    for sg in ["plus","literal","relative"]:
        for ph in ["plus","retro"]:
            for m in [1,4/3]:
                print(sg,ph,m,[metrics(g,lambda r:nodes(r,sg,ph,m)) for g in [sum(rows[:4],[]),rows[4]]])
    allrows=sorted(sum(rows,[]));delta=np.diff([a[3] for a in allrows])
    print("phase delta",np.unique(np.round(delta,10),return_counts=True))
    print("outer spacing",min(np.diff([a[4] for a in allrows])),max(np.diff([a[4] for a in allrows])))
    dq=[F(str(v)) for v in dx];nz=[i for i,v in enumerate(dq) if v];vals=[]
    for sg in product([1,-1],repeat=len(nz)):
        val=sum(dq[i]*q for i,q in zip(nz,sg))
        vals.append((float(np.mean(abs(wrapc(float(val)-delta)))),val))
    print("all sign combos",len(vals),"best",min(vals))
    for name,ds in [("positive",sum(dx)),("retro",sum(dx)-2*sum(dx[5:8])),("best+",.93),("best-",-.93)]:
        e=wrapc(ds-delta);print(name,ds,np.mean(abs(e)),min(abs(e)),max(abs(e)))
    for name,fn in [("base",base),("plus1",lambda r:nodes(r)),("plus4/3",lambda r:nodes(r,scale=4/3)),("retro1",lambda r:nodes(r,phase="retro")),("retro4/3",lambda r:nodes(r,phase="retro",scale=4/3))]:
        e=np.array([fn(a)[-1]-b[4] for a,b in zip(allrows,allrows[1:])])
        seam=np.array([fn(a)[-1]-fn(b)[0] for a,b in zip(allrows,allrows[1:])])
        print(name,np.mean(abs(e)),np.mean(abs(seam)),min(seam),max(seam))
    dif=np.array([nodes(r,scale=4/3)-nodes(r) for r in allrows])
    print("scale effect mean/max",np.mean(abs(dif),0)[[1,12,13]],np.max(abs(dif),0)[[1,12,13]])
# Same 392 events as GZ524, NOT new blind dates.
# Node signs and solar gate assignment are explicitly conditional; literal 夕顺疾/夕次疾/晨次疾
# interpreted at j=2/3/11 for this experiment, ambiguous source not overwritten.
# Phase seam assumes direct z model at next common conjunction; phase sign exhaustion conditional.
# No native daily positions, no angle-solar multiplier assembly, no heliacal observation.
