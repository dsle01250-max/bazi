# GZ526 consolidated reproduction of actually executed Python blocks.
# Swiss Ephemeris 2.10.03, Moshier; consolidated file not separately run after upload.
import swisseph as s
import numpy as np, math
from fractions import Fraction as F
from scipy.optimize import brentq
from itertools import product
from collections import Counter
U=10100;S=3688970;Y=S/U;C=F("3689088.99");c=float(C/U);p=F("1170387.28");r=F("98.003");P=float(p/U);off=114.35/360
def W(y):
    a=716497+y-1001;w=F(a*S,U)%60
    ds=[d for d in range(1,32) if (int(s.julday(y-1,12,d,12,s.JUL_CAL))+49)%60==math.floor(w)]
    return s.julday(y-1,12,ds[0],0,s.JUL_CAL)-off+float(w%1) if len(ds)==1 else None
def conj(t):
    return (s.calc_ut(t,s.MERCURY,s.FLG_MOSEPH)[0][0]-s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]+180)%360-180
def typ(t):
    return 'inner' if s.calc_ut(t,s.MERCURY,s.FLG_MOSEPH)[0][2]<s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][2] else 'outer'
def roots(t,lo,hi,fn=conj):
    out=[]
    for j in range(lo,hi):
        a,b=t+j,t+j+1;fa,fb=fn(a),fn(b)
        if fa*fb<0 and abs(fa-fb)<180:out.append(brentq(fn,a,b))
    return out
def solar(d):
    a=897699.5/U;b=946785.5/U;k=24543/U;x=d%(2*(a+b))
    if x<a:return k*(2*x/a-(x/a)**2)
    if x<a+b:return k*(1-((x-a)/b)**2)
    if x<a+2*b:
        u=(x-a-b)/b;return -k*(2*u-u*u)
    u=(x-a-2*b)/a;return -k*(1-u*u)
def speed(t):return s.calc_ut(t,s.MERCURY,s.FLG_MOSEPH|s.FLG_SPEED)[0][3]
def sample(ys):
    out=[]
    for y in ys:
        a=716497+y-1001;w=W(y)
        if w is None:continue
        d=float((-a*S%p)/U);z=float(a*r%C/U)
        rr=roots(w+d,-25,26)
        if not rr:out.append((y,w,d,z,None,None));continue
        t=min(rr,key=lambda t:abs(t-w-d));out.append((y,w,d,z,t,typ(t)))
    return out
E=np.array([15.21,30.44,45.66,60.88,76.11,91.31,106.54,121.76,136.98,152.20,167.42,182.63])
B=np.array([0,.91,1.67,2.25,2.66,2.90,2.99,2.90,2.66,2.25,1.67,.91])
R=np.array([60,50,38,27,16,6,-6,-16,-27,-38,-50,-60])/1000
def fc(x,h=183.62,method='raw'):
    side=x>h;u=x-h if side else x
    j=min(np.searchsorted(E,u,side='right'),11);st=0 if j==0 else E[j-1]
    v=B[j]+(u-st)*R[j] if method=='raw' else np.interp(u,np.r_[0,E],np.r_[B,0])
    return (-1 if side else 1)*v
def predict(z,ph,sg,so,h=183.62,m='raw'):
    y,w,d,a,t,ty=z
    x={'z':a,'d-z':d-a,'z-d':a-d,'d+z':d+a}[ph]%c
    f=sg*fc(x,h,m)
    return w+d+f+so*solar(d+f)
def mae(rows,m):return np.mean([abs(predict(z,*m)-z[4]) for z in rows])
def rawmae(rows):return np.mean([abs(z[1]+z[2]-z[4]) for z in rows])
# 10-day slot INFERRED from residual, not read as a separate Yi-tian 再合 node.
D=np.r_[0,np.cumsum([17,27,3,10,12,3,27,16.8799])]
def targets(row):
    t=row[4]
    ti=[x for x in roots(t,35,81) if typ(x)=='inner']
    f=[x for x in roots(t,25,65,speed) if speed(x-.1)>0]
    b=[x for x in roots(t,50,96,speed) if speed(x-.1)<0]
    assert len(ti)==len(f)==len(b)==1
    return ti[0],f[0],b[0]
def stat(rows,tt,model):
    pred=np.array([z[4] if model=='truth' else z[1]+z[2] if model is None else predict(z,*model) for z in rows])
    tar=np.array(tt)-pred[:,None]
    i=(tar[:,0]>=D[3])&(tar[:,0]<=D[5])
    f=(tar[:,1]>=D[2])&(tar[:,1]<=D[3])
    b=(tar[:,2]>=D[5])&(tar[:,2]<=D[6])
    return [len(rows),*map(int,[i.sum(),f.sum(),b.sum(),(f&b).sum()]),*np.mean(abs(tar-np.array([P/2,45.5,70.5])),axis=0).round(6)]
def cells(rows,h):
    out=Counter()
    for y,w,d,z,t,ty in rows:
        x=(d+z)%c;side=int(x>h);u=x-side*h;j=min(np.searchsorted(E,u,side='right'),11)
        out[(side,int(j))]+=1
    return out
if __name__=='__main__':
    print(s.version,P,115*U+8887.28,c,183.62+182.6263,c-182.6263)
    groups=[range(900,985),range(985,1041),range(1041,1126),list(range(800,900))+list(range(1126,1226)),list(range(700,800))+list(range(1226,1326))]
    rs=[sample(g) for g in groups]
    mods=list(product(['z','d-z','z-d','d+z'],[-1,1],[-1,0,1],[183.62,182.63],['raw','interp']))
    train=sum(rs[:4],[])
    rank=sorted((mae(train,m),m) for m in mods)
    print('rank',rank[:10])
    m=rank[0][1];lit=('z',-1,1,183.62,'raw')
    for a in rs:
        print(len(a),Counter(x[-1] for x in a),min(x[3] for x in a),max(x[3] for x in a),rawmae(a),mae(a,m),mae(a,lit))
        t=[targets(z) for z in a]
        print('windows',stat(a,t,None),stat(a,t,m),stat(a,t,lit),stat(a,t,'truth'))
        ar=np.array(t)-np.array([z[4] for z in a])[:,None]
        print('true relative range',ar.min(0),ar.max(0))
    later=[[],[],[]]
    for y,w,d,z,t,ty in sum(rs,[]):
        for k in range(1,4):
            d2=d+k*P
            if d2>=Y:continue
            rr=roots(w+d2,-25,26)
            if not rr:continue
            t2=min(rr,key=lambda t:abs(t-w-d2))
            later[k-1].append((y,w,d2,z,t2,typ(t2)))
    for k,a in enumerate(later,1):
        print('later',k,len(a),Counter(z[-1] for z in a),rawmae(a),mae(a,m),mae(a,lit))
    allx=sum(rs,[])+sum(later,[])
    print('unique',len(set(round(z[4],5) for z in allx)),len(allx))
    for h in (182.63,183.62):
        print('all cells',h,len(cells(allx,h)),sorted(cells(allx,h).items()),mae(allx,('d+z',1,1,h,'raw')))
    print('first pooled',mae(sum(rs,[]),m),rawmae(sum(rs,[])))
    print('conditional stages',D,D[-1]-P,(D[-1]-P)*86400,'known arc sum',sum([34,32,0,-12,0,30,30.8799]))
# Subsequent annual events retain annual z, advance d by P: experimental, not historical interface.
# True conjunctions are used only for validation/search targets except explicitly labeled truth-anchor diagnostic.
# Original stage day slot and arc/phase missing; no native daily longitude or visibility claimed.
