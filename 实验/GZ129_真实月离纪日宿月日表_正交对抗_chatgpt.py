# GZ129: actual Python core, consolidated for replay. Use same directory JSON.
import json
from itertools import groupby
from pathlib import Path
import numpy as np
import swisseph as swe
p=Path(__file__).with_name("GZ129_1256宋历28与420日_不等宿对抗证据_chatgpt.json")
raw=json.loads(p.read_text(encoding="utf8"))
W=np.array(raw["W"]);C=W.sum();assert abs(C-365.2575)<1e-9
Wdeg=W*360/C;bounds=np.r_[0,np.cumsum(Wdeg)]
origin=(270-(W[:6].sum()+raw["winterJi"])*360/C)%360
S="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸";Z=S.replace("牛","");F="翼角氐心箕女室娄昴觜鬼星"
A=[11,14,16,18,24,23,25,26,0,3,6,8];B=A.copy();B[4]=21
r=raw["records"];starts=[x[0] for x in r]
for j,y,m,l,g in r:
    i=(j+49)%60
    assert "甲乙丙丁戊己庚辛壬癸"[i%10]+"子丑寅卯辰巳午未申酉戌亥"[i%12]==g
assert set(np.diff(starts))=={29,30}
js=np.arange(starts[0],starts[-1]);n=starts[12]-starts[0]
moon=np.array([swe.calc_ut(float(j)-8/24,swe.MOON,swe.FLG_MOSEPH)[0][0] for j in js])
ix=np.searchsorted(starts,js,side="right")-1
labels=[(r[i][2],int(j-r[i][0]+1),r[i][3]) for j,i in zip(js,ix)]
def h3(x,p):
    m,d,leap=x
    if leap and (p==1 or p==2 and d>=16):m=m%12+1
    return [S[(10+2*(m-1)+d-1)%28],Z[(Z.index(F[m-1])+d-15)%27],S[(A[m-1]+d-1)%28],S[(B[m-1]+d-1)%28]]
def host(l,shift=0):
    return np.searchsorted(bounds[1:],(l-origin-shift)%360,side="right")
def wrap(x):return (x+180)%360-180
def sweep(x,delta):
    # positive angular separation <180; intervals (l,r] in phase space
    ev=[];base=0
    for a,d in zip(x,delta):
        for i,w in enumerate(Wdeg):
            if w<=d:continue
            l=(a-origin-bounds[i+1]+d)%360;r=(a-origin-bounds[i])%360
            if l<r:ev.extend([(l,1),(r,-1)])
            else:base+=1;ev.extend([(l,1),(r,-1)])
    v=base;lo=hi=v
    for a,group in groupby(sorted(ev),lambda e:round(e[0],10)):
        v+=sum(inc for _,inc in group);lo=min(lo,v);hi=max(hi,v)
    assert v==base
    return lo,hi,len(ev),len({round(a,10) for a,_ in ev})
for k in [28,420]:
    a=np.arange(n);b=a+k
    delta=wrap(moon[b]-moon[a]);absd=np.abs(delta)
    changed=host(moon[a])!=host(moon[b])
    allrot=[int(np.sum(host(moon[a],o)==host(moon[b],o))) for o in range(360)]
    print(k,n,"delta",min(delta),np.median(delta),max(delta),"MAE",absd.mean(),"same H1",sum(~changed),"equal28",sum(np.floor(moon[a]/(360/28))==np.floor(moon[b]/(360/28))),"robust diff",sum(absd>=Wdeg.max()),"rotation grid",min(allrot),max(allrot),"expected",np.maximum(Wdeg[None,:]-absd[:,None],0).sum()/360)
    for p in [0,1,2]:
        aa=np.array([h3(labels[i],p) for i in a]);bb=np.array([h3(labels[i],p) for i in b]);d3=aa!=bb
        print("policy",p,"H3 same",np.sum(~d3,axis=0),"H1 same H3 diff",np.sum((~changed)[:,None]&d3,axis=0),"H1 diff H3 same",np.sum(changed[:,None]&~d3,axis=0))
    if k==28:print("full phase sweep",sweep(moon[a],delta))

print('historical mean motion', [wrap(13.36875*k*360/C) for k in [28,420]])
