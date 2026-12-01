# GZ420, frozen source inputs; no phase optimization except explicitly labeled control.
import math,json,bisect,collections
import numpy as np
import swisseph as swe
N=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
w=[12.87,9.56,16.4,5.48,6.27,17.95,9.59,23.47,6.90,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.50,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75]
Z=365.2575
assert abs(sum(w)-Z)<1e-9
edges=[("子","女",2.0638),("亥","危",12.6491),("戌","奎",1.7363),("酉","胃",3.7456),("申","毕",6.8805),("未","井",8.3494),("午","柳",3.8680),("巳","张",15.2606),("辰","轸",10.0797),("卯","氐",1.1452),("寅","尾",3.0115),("丑","斗",2.7685)]
cum=dict(zip(N,np.r_[0,np.cumsum(w)[:-1]]))
def wrap(x):return (x+180)%360-180
def proj(a,e):
    return math.degrees(math.atan2(math.sin(math.radians(a))/math.cos(math.radians(e)),math.cos(math.radians(a))))%360
# Huang Zongxi's worked calculation: winter->子 at 34.9309375 equatorial / 32.7960 ecliptic ancient degrees.
a0=(270+34.9309375*360/Z)%360
obs0=(270+32.7960*360/Z)%360
obs=[(obs0+((cum[n]+d)-(cum["女"]+2.0638))*360/Z)%360 for b,n,d in edges]
eps=swe.calc_ut(swe.julday(1280,12,1,12,swe.JUL_CAL),swe.ECL_NUT)[0][1]
pred=[proj(a0+i*30,eps) for i in range(12)]
base=[(obs0+i*30)%360 for i in range(12)]
tropical=[(300+i*30)%360 for i in range(12)]
def stats(p,o):
    d=np.array([wrap(x-y) for x,y in zip(p,o)])
    return dict(rmse=float(np.sqrt(np.mean(d*d))),max=float(max(abs(d))),d=d.tolist())
def check_variant(d):
    obsv=obs.copy();obsv[-1]=(obsv[-1]+(d-2.7685)*360/Z)%360
    return dict(variant=d,rmse=[stats(p,obsv)["rmse"] for p in [pred,base,tropical]],max=[stats(p,obsv)["max"] for p in [pred,base,tropical]],last=obsv[-1],last_offset=wrap(obsv[-1]-270),widths=[(obsv[(i+1)%12]-obsv[i])%360 for i in range(12)])
obsm=obs.copy();obsm[-1]=(obsm[-1]+360/Z)%360
def fit_equal(o):
    xs=[wrap(x-300-30*i) for i,x in enumerate(o)]
    a=math.degrees(math.atan2(sum(math.sin(math.radians(x)) for x in xs),sum(math.cos(math.radians(x)) for x in xs)))
    return dict(shift=a,rmse=stats([(300+30*i+a)%360 for i in range(12)],o)["rmse"])
six=[2,13,2,4,7,9,4,15,10,2,3,4]
br=list("子丑寅卯辰巳午未申酉戌亥")
def general(lon,ed):
    pairs=sorted(zip(ed,[b for b,n,d in edges]))
    return br.index(pairs[bisect.bisect_right([x[0] for x in pairs],lon)-1][1])
def build(lon):return (2+int((lon-315)%360//30))%12
def overlap(year):
    shift=(year-1280)*51/3600
    ed=[(x+shift)%360 for x in obsm]
    points=sorted(set([0.,360.,*tropical,*ed,*[(315+30*i)%360 for i in range(12)]]))
    counts=collections.Counter();modern=collections.Counter();diff=collections.Counter()
    for a,b in zip(points,points[1:]):
        l=(a+b)/2;j=general(l,ed);j0=general(l,tropical);B=build(l)
        counts[(B+j)%12]+=b-a;modern[(B+j0)%12]+=b-a
        diff[(j-j0)%12]+=b-a
    return dict(year=year,shift=shift,delta=dict(sorted(diff.items())),BplusJ=dict(sorted(counts.items())),modern=dict(modern))
def crossing(yr,target):
    a=swe.julday(yr,1,1,0,swe.JUL_CAL)
    f=lambda t:swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0]
    t=a
    for _ in range(380):
        lon=f(t);nxt=f(t+1)
        if (target-lon)%360 < (nxt-lon)%360:
            lo,hi=t,t+1
            for k in range(32):
                mid=(lo+hi)/2
                if (f(mid)-lon)%360 < (target-lon)%360:lo=mid
                else:hi=mid
            return (lo+hi)/2
        t+=1
    raise Exception(target)
def dates(y):
    shift=(y-1280)*51/3600
    offsets=[]
    for i,(b,n,d) in enumerate(edges):
        x=crossing(y,tropical[i]); z=crossing(y,(obsm[i]+shift)%360)
        if abs(z-x)>180:
            z=min([crossing(y-1,(obsm[i]+shift)%360),z,crossing(y+1,(obsm[i]+shift)%360)],key=lambda t:abs(t-x))
        offsets.append(z-x)
    return dict(year=y,offsetDays=offsets,min=min(offsets),max=max(offsets),mean=sum(offsets)/12)
if __name__=="__main__":
    print(json.dumps(dict(version=swe.version,Z=Z,eps=eps,a0=a0,obs0=obs0,edges=edges,obs=obs,pred=pred,base=base,tropical=tropical,variants=[check_variant(d) for d in [2.7685,3.7685,3.9685]],freeEqual=[fit_equal(obs),fit_equal(obsm)],rounded=[sum(round(d)==s for (b,n,d),s in zip(edges,six)),sum(round(3.7685 if b=="丑" else d)==s for (b,n,d),s in zip(edges,six))],overlaps=[overlap(y) for y in [600,1000,1280,1495,1724,2026]],times=[dates(y) for y in [1280,1495,1724,2026]]),ensure_ascii=False,indent=2))
