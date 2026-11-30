# GZ298 reproducible experiment, Swiss Moshier 2.10.03. Not historical calendars.
import swisseph as s
import numpy as np
import collections as C
from scipy.optimize import brentq
from functools import lru_cache
from fractions import Fraction as F
import math,json
def lon(j,p):return s.calc_ut(j,p,s.FLG_MOSEPH)[0][0]
def ph(j):return (lon(j,s.MOON)-lon(j,s.SUN))%360
def civil(t):return math.floor(t+.5+8/24)
rows=[]
for y in [1000,1250,1590,2020]:
    start=s.julday(y,1,1,0,s.GREG_CAL);end=s.julday(y+10,1,1,0,s.GREG_CAL)
    js=np.arange(start-35,end+2);pp=[ph(j) for j in js]
    roots=[brentq(lambda t:(ph(t)+180)%360-180,js[i],js[i+1],xtol=1e-8) for i in range(len(js)-1) if pp[i]>300 and pp[i+1]<60]
    for j in np.arange(start,end):
        sun=lon(j,s.SUN);moon=lon(j,s.MOON);p=(moon-sun)%360
        root=roots[np.searchsorted(roots,j,side='right')-1]
        cr=roots[np.searchsorted([civil(x) for x in roots],civil(j),side='right')-1]
        A=int(j+.5)
        rows.append(dict(block=y,day=(A+49)%60,mg=int(((sun-330)%360)//30),cycle27=A%27,cycle28=A%28,age=int(j-root),civil=civil(j)-civil(cr)+1,tithi=int(p//12)+1,phase360=int(p),sun1=int(sun),moon27=int(moon*27/360),moon28=int(moon*28/360),sun=sun,moon=moon,phase=p,age_cont=j-root,root=root,cr=cr,j=j))
def evaluate(keys,target):
    groups=C.defaultdict(C.Counter);train=C.defaultdict(C.Counter);test=[]
    for r in rows:
        k=tuple(r[x] for x in keys);v=r[target];groups[k][v]+=1
        if r['block']==1000:train[k][v]+=1
        else:test.append((k,v))
    seen=[(k,v) for k,v in test if k in train]
    match=sum(train[k].most_common(1)[0][0]==v for k,v in seen)
    return [len(groups),sum(len(x)>1 for x in groups.values()),max(map(len,groups.values())),len(seen),match,len(test)]
models=[['day','mg'],['day','mg','cycle27'],['day','mg','cycle28'],['mg','civil'],['day','mg','civil'],['day','mg','age'],['day','mg','tithi'],['mg','tithi'],['sun1','civil'],['sun1','tithi'],['sun1','phase360']]
def err(a,b):return abs((a-b+180)%360-180)
physical=[]
for label,pred in [('mg+civil',lambda r:(330+(r['mg']+.5)*30+(r['civil']-1)*360/29.53059)%360),('sun+civil',lambda r:(r['sun']+(r['civil']-1)*360/29.53059)%360),('sun+age',lambda r:(r['sun']+r['age_cont']*360/29.53059)%360),('sun+tithi',lambda r:(r['sun']+(r['tithi']-.5)*12)%360),('sun1+phase1',lambda r:(r['sun1']+r['phase360']+1)%360)]:
    e=[err(pred(r),r['moon']) for r in rows]
    physical.append([label,float(np.mean(e)),max(e),sum(int(pred(r)*27/360)==r['moon27'] for r in rows),sum(int(pred(r)*28/360)==r['moon28'] for r in rows)])
@lru_cache(None)
def full(root):return brentq(lambda t:ph(t)-180,root+10,root+20,xtol=1e-8)
@lru_cache(None)
def nextnew(root):return brentq(lambda t:(ph(t)+180)%360-180,root+25,root+34,xtol=1e-8)
cnt=[0,0,0];errs=[[],[],[]]
for R in rows:
    j=R['root']+R['age_cont']
    cr=nextnew(R['root']) if R['civil']==1 and R['age_cont']>25 else R['root']
    f=full(cr);W=int(lon(f,s.MOON)*27/360)
    preds=[(W+R['civil']-15)%27,(W+civil(j)-civil(f))%27,(W+math.floor(j-f+.5))%27]
    for i,v in enumerate(preds):
        cnt[i]+=v==R['moon27'];errs[i].append(min((v-R['moon27'])%27,(R['moon27']-v)%27))
r=list(map(F,['12.1','9.2','16.3','5.6','6.5','19.1','10.4','25.2','7.2','11.35','8.9575','15.4','17.1','8.6','16.6','11.8','15.6','11.3','17.4','.05','11.1','33.3','2.2','13.3','6.3','17.25','18.75','17.3']))
w=list(map(F,['12.87','9.56','16.4','5.48','6.27','17.95','9.59','23.47','6.9','11.12','9.0075','15.95','18.32','9.34','17.87','12.36','15.81','11.08','16.5','.05','10.28','31.03','2.11','13','6.31','17.79','20.09','18.75']))
a=(sum(r[:10])+6+F('315.1075'))%sum(r)
qi=float(w[6]-(sum(r[:7])-a)/F('1.0865'))
b=[(14,1.7363),(16,3.7456),(18,6.8805),(21,8.3494),(23,3.868),(25,15.2606),(27,10.0797),(2,1.1452),(5,3.0115),(7,3.7685),(9,2.0638),(11,12.6491)]
z=[(270+(float(sum(w[:i]))+x-float(sum(w[:6]))-qi)*360/float(sum(w)))%360 for i,x in b]
rel=[(x-z[0])%360 for x in z]
print(json.dumps(dict(version=s.version,days=len(rows),preimages=[[k,evaluate(k,'moon27'),evaluate(k,'moon28')] for k in models],physical=physical,before_conjunction=sum(R['civil']==1 and R['age_cont']>25 for R in rows),full_oracle=cnt,full_errors=[float(np.mean(e)) for e in errs],full_max=[max(e) for e in errs],ra_total=float(sum(r)),ecl_total=float(sum(w)),ra_qi=float(a-sum(r[:6])),ecl_qi=qi,boundaries=z,widths=np.diff(np.r_[rel,360]).tolist(),max_offset=max(abs(x-i*30) for i,x in enumerate(rel))),ensure_ascii=False,indent=2))
