# P396 ChatGPT-Web; Python 3, numpy, scipy, pyswisseph 2.10.03
# Reparse P393 unchanged. Checksums were verified in V8 and Python independently.
import json,re
from pathlib import Path
import numpy as np
import swisseph as s
from scipy.optimize import brentq
src=Path(__file__).with_name("历推P393_罗计全表逐月差分_chatgpt.js").read_text(encoding="utf-8")
names="奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女虚危室壁"
def parse(raw):
    label=None; out=[]
    for line in raw.split("\n"):
        cells=line.split(" "); bad=len(cells)!=12
        if bad: out.extend([0]*12)
        for token in cells:
            m=re.fullmatch(r"([^\d初]*)(初\d*|\d+)?",token)
            h,d=m.groups() if m else (None,None)
            if h: label={"风":"箕","昂":"昴"}.get(h,h)
            v=1 if d in ("初","初1") else int(d) if d and d.isdigit() else None
            n=names.find(label) if label else -1
            if not bad: out.append(n*32+v+1 if n>=0 and v is not None else 0)
    return np.array(out,dtype=np.int64)
def load(k,n,v,h):
    a=parse(json.loads(re.search(r"const "+k+r"=(.*);",src).group(1)))
    assert len(a)==n and sum(a>0)==v and sum(a*np.arange(1,n+1))%1000000007==h
    return a
R=load("R",1116,1097,278470097)
K=load("K",744,730,119549625)
Y=365.2422; W=489428/1340
def wrap(x):return (x+180)%360-180
def lon(t):return s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]
def root(y,a):
    guess=s.julday(y,2,8 if a==315 else 23,0,s.JUL_CAL)
    return brentq(lambda t:wrap(lon(t)-a),guess-12,guess+12)
roots={}
for a0 in (315,330):
    t0=root(806,a0)
    roots[a0]=np.array([brentq(lambda t:wrap(lon(t)-(a0+30*i)%360),t0+i*Y/12-5,t0+i*Y/12+5) for i in range(1117)])
    t=roots[a0]; off=t-t[0]-np.arange(len(t))*Y/12
    print("roots",a0,t[0],s.revjul(t[0],s.JUL_CAL),np.diff(t).min(),np.diff(t).max(),off.min(),off.max(),off[-1],off[743])
ch=np.array([17,13,14,11,16,1,10,30,3,14,7,19,19,19,13,9,16,5,5,17,10,23,8,11,10,18,17,10])
g=np.array([17,13,14,11,16,1,10,29,2,14,7,19,18,19,13,9,16,5,4,17,10,23,8,11,10,17,17,10])
def stat(a,t,w,sign,cycle,turns):
    C=sum(w); edges=np.r_[0,np.cumsum(w)]
    n=(a-1)//32; d=(a-1)%32; valid=a>0
    p0=edges[n[0]]+d[0]
    p=p0+sign*(C*turns/cycle)/(Y/12)*t
    u=(np.ceil(p-1e-9).astype(int)-1)%C
    pn=np.searchsorted(edges[1:],u,side="right"); pd=u-edges[pn]+1
    m=valid&(pn==n)&(pd==d)
    e=np.abs((u-(edges[n]+d-1)+C/2)%C-C/2)
    return [int(m.sum()),int((valid&(pn==n)).sum()),round(float(e[valid].mean()),6),int(m[:len(a)//2].sum()),int(m[len(a)//2:].sum())]
for label,a,sign,cycle,turns in [("R",R,-1,1116,5),("K",K,1,743,7)]:
    i=np.arange(len(a)); m0=i*Y/12
    times={"30d":i*30,"equal":m0,"Wuji":i*W/12,"Wuji_floor":np.floor(i*W/12),"Wuji_round":np.floor(i*W/12+.5)}
    for ang,ts in roots.items():
        t=ts[:len(a)]; times[f"solar{ang}"]=t-t[0]
        for z in (0,8,9):
            days=np.floor(t+.5+z/24)
            times[f"solar{ang}_civil{z}"]=days-days[0]
    for nm,tt in times.items():
        print(label,nm,stat(a,tt,ch,sign,cycle,turns),stat(a,tt,g,sign,cycle,turns))
    assert stat(a,times["equal"],ch,sign,cycle,turns)[0]==(662 if label=="R" else 453)
