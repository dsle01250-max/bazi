# GZ117: modern ephemeris controlled anchor experiment
import swisseph as swe, numpy as np, math
from scipy.optimize import brentq
from datetime import date
def lon(j,body): return swe.calc_ut(j,body,swe.FLG_MOSEPH)[0][0]
def wrap(x): return (x+180)%360-180
def jd(d): return swe.julday(d.year,d.month,d.day,-8)
def root(d): return brentq(lambda j:wrap(lon(j,swe.MOON)-lon(j,swe.SUN)),jd(d)-.2,jd(d)+1.2)
bounds=[(date(2025,6,25),date(2025,7,25),"2025六月"),(date(2025,7,25),date(2025,8,23),"2025闰六月"),(date(2025,8,23),date(2025,9,22),"2025七月"),(date(2026,2,17),date(2026,3,19),"2026正月")]
rates={"28等宿":360/28,"13现代度":13,"13古度":13*360/365.25,"五日两宫":12,"一时一古度":12*360/365.25,"平均恒星":360/27.321661}
def last_cross(t):
    v=lon(t,swe.MOON)
    edge=math.floor(v/30)*30
    r=brentq(lambda j:wrap(lon(j,swe.MOON)-edge),t-3,t,xtol=1e-9)
    return r,edge
rows=[]
for start,end,label in bounds:
    r=root(start); l0=lon(r,swe.MOON)
    for i in range((end-start).days):
        for h in range(12):
            t=jd(start)+i+h/12
            actual=lon(t,swe.MOON)
            cross,edge=last_cross(t)
            rows.append((label,i,h,t,r,l0,actual,cross,edge))
def stats(rate,mode,subset=rows):
    es=[]; hits=[]
    for label,i,h,t,r,l0,a,cross,edge in subset:
        if mode=="civil": pred=l0+rate*(i+h/12)
        elif mode=="date": pred=l0+rate*i
        elif mode=="exact": pred=l0+rate*(t-r)
        else: pred=edge+rate*(t-cross)
        es.append(wrap(pred-a)); hits.append(int((pred%360)//30)==int(a//30))
    return [round(float(np.sqrt(np.mean(np.square(es)))),4),round(float(np.max(np.abs(es))),4),sum(hits)]
print(swe.version,len(rows),[(label,root(start),lon(root(start),swe.MOON),(root(start)-jd(start))*24) for start,end,label in bounds])
for n,v in rates.items():
    print(n,v,{mode:stats(v,mode) for mode in ["date","civil","exact","cross"]})
for n in ["13古度","一时一古度","平均恒星"]:
    print(n,[(label,stats(rates[n],"exact",[r for r in rows if r[0]==label]),stats(rates[n],"cross",[r for r in rows if r[0]==label])) for _,_,label in bounds])
print("durations", min((t-c)*24 for _,_,_,t,_,_,_,c,_ in rows), max((t-c)*24 for _,_,_,t,_,_,_,c,_ in rows))
for days in [27,28,29]: print(days,[(n,wrap(days*v)) for n,v in rates.items()])
assert len(rows)==1428
