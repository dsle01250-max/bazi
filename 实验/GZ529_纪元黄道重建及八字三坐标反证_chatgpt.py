# GZ529: consolidated equivalent of actually executed Python blocks.
# Python Swiss Ephemeris 2.10.03 Moshier. This assembled wrapper not separately rerun.
import numpy as np, swisseph as s
from scipy.optimize import brentq
from fractions import Fraction
R=np.array([25,7.25,11.25,9.2572,15.5,17,8.75,16.5,12,15,11.25,17.25,.5,10.5,33.25,2.5,13.75,6.75,17.25,18.75,17,12,9.25,16,5.75,6.25,19.25,10.5])
E=np.array([23,7,11,9.2572,16,18,9.5,18,12.75,15.5,11,16.5,.5,9.75,30.5,2.5,13.25,6.75,17.75,20,18.5,12.75,9.75,16.25,5.75,6,18.25,9.5])
names="斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕".split()
ix=np.array([names.index(n) for n in "斗 女 危 奎 胃 毕 井 柳 张 轸 氐 尾".split()])
rr=np.array([4.8436,3.0318,12.9616,2.1498,4.088,8.2762,10.4644,5.1526,np.nan,9.529,1.7172,4.1554])
ee=np.array([4.3592,2.9507,13.4717,1.3725,4.1915,7.8204,9.4289,5.0027,15.6244,9.65,1.7451,3.8664])
C=R.sum(); Q=C/4; cum=np.r_[0,np.cumsum(R)]
def winter(y):
    a=28613460+y-1100
    return (50.5+((-a*7937)%213018017)/583200)%C
def project(t,zero,k=.001):
    u=(t-zero)%C; quad=np.floor(u/Q).astype(int); q=u%Q; m=np.minimum(q,Q-q)
    return t+np.where(quad%2==0,-1,1)*k*m*(101-m)
def widths(y,k=.001):
    return np.diff(project(cum,winter(y),k))
def lon(t):return s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]
def wrap(x):return (x+180)%360-180
def winterjd(y):
    t=s.julday(y-1,12,21,12,s.GREG_CAL)
    return brentq(lambda t:wrap(lon(t)-270),t-10,t+10)
def rootafter(t0,lam):
    guess=t0+((lam-270)%360)/360*365.2422
    return brentq(lambda t:wrap(lon(t)-lam),guess-8,guess+8)
def hist_winter(y):
    a=28613460+y-1100
    w=Fraction(a*2662626,7290)%60
    day=(int(w)+15)%60
    days=[j for j in range(1,32) if (int(s.julday(y-1,12,j,12,s.JUL_CAL))+49)%60==day]
    return days,w, s.julday(y-1,12,days[0],0,s.JUL_CAL)+float(w%1)-114.35/360 if len(days)==1 else None
def palace(y):
    w=widths(y);w0=winter(y)
    z=project(np.array([w0]),w0)[0]-project(np.array([0.]),w0)[0]
    b=np.r_[0,np.cumsum(w)][ix]+ee
    return (b-z)%C
if __name__=="__main__":
    print(s.version,C,Q)
    for y in [1100,1106,1194,1199,1207,1271]:
        w=widths(y);p=rr*w[ix]/R[ix]
        print(y,winter(y),w.sum(),np.mean(abs(w-E)),np.nanmean(abs(p-ee)),p-ee)
    w=widths(1199);error=rr*w[ix]/R[ix]-ee;mask=np.isfinite(error);mask[[3,9]]=False
    print("1199 9 nonoutlier",np.mean(abs(error[mask])),"implied host widths",ee*R[ix]/rr)
    print("1100 round quarters",np.round(widths(1100)*4)/4,"match tolerance .008",sum(np.isclose(np.round(widths(1100)*4)/4,E,atol=.008)))
    for y in [1106,1199,2026]:
        t0=winterjd(y);tnext=winterjd(y+1);eps=s.calc_ut(t0,s.ECL_NUT)[0][0]
        lams=(285+30*np.arange(12))%360;a=np.radians(lams)
        ra_lam=np.degrees(np.arctan2(np.sin(a)/np.cos(np.radians(eps)),np.cos(a)))%360
        td=np.array([rootafter(t0,x) for x in lams]);tr=np.array([rootafter(t0,x) for x in ra_lam]);tp=t0+(np.arange(12)+.5)*(tnext-t0)/12
        print(y,eps,"ra delta",tr-td,"MAE",np.mean(abs(tr-td)),"max",max(abs(tr-td)),"mean qi",tp-td,"MAE",np.mean(abs(tp-td)))
        if y==2026:
            for i in [0,1,2,4,7]:print(i,s.revjul(td[i]+8/24,s.GREG_CAL),s.revjul(tr[i]+8/24,s.GREG_CAL))
        else:
            lm=(270+palace(y)*360/C)%360
            offs=np.array([rootafter(t0,x)-rootafter(t0,(270+30*i)%360) for i,x in enumerate(lm)])
            print("mixed palace",lm,"vs modern principal term",offs)
            if y==1199:
                ref=np.array([4,6,2,2,5,6,5,4,5,8,9,7]);print("Ming diagnostic MAE",np.mean(abs(offs-ref)))
    Y=2662626/7290
    corr=np.array([0,7060,12980,17697,21148,23270,24000,23270,21148,17697,12980,7060,0,-7060,-12980,-17697,-21148,-23270,-24000,-23270,-21148,-17697,-12980,-7060,0])/10000
    for y in [1100,1106,1199]:
        ds,w,hw=hist_winter(y);m=winterjd(y);w0=winter(y);wn=winter(y+1);D=lambda v:v*(101-v)/1000
        tt=np.arange(25)*Y/24;vals=tt+corr+np.arange(25)/24*(D(w0)-D(wn))
        lm=(270+vals[:-1]*360/C)%360;tru=np.array([rootafter(m,l) for l in lm])
        target=palace(y);pred=np.interp(target,vals,tt);mroots=np.array([rootafter(m,l) for l in (270+target*360/C)%360])
        print("historic",y,ds,w,hw-m,"node time MAE",np.mean(abs(hw+tt[:-1]-tru)),"crossing relative mean qi",pred-tt[::2][:-1],"crossing MAE",np.mean(abs(hw+pred-mroots)),"max",max(abs(hw+pred-mroots)))
# All years labeled by following civil year; winter solstice is in prior Dec.
# Historical sky model uses local midnight at Kaifeng proxy; no actual calendar-day records validated.
# Exact solar equation uses frozen obliquity at winter, neglects solar ecliptic latitude.
# Mixed GZ528 palace boundaries with Jiyuan annual widths not independent same-year historical table.
