import swisseph as s, numpy as np
from scipy.optimize import brentq
def circ(x):return (x+180)%360-180
R=[("軫",[10,9,7,5,4,2,1]),("翼",[18,16,15,13,12,10,8,7,5,3,2]),("張",[19,18,17,14,13,12,10,8,6,5,3,0]),("星",[7,5,4,0]),("柳",[13,11])]
K=[("牛",[5]),("女",[0,4,8,11]),("虛",[3,7,10]),("危",[4,7,10,14,17]),("室",[3,7,10,14,17]),("壁",[4,7,10]),("奎",[4,7,10,14,17]),("婁",[4,7,10]),("胃",[0,4,8,11,14]),("昴",[2,6])]
for name,groups in [('R',R),('K',K)]:
    d=np.concatenate([np.diff(a) for n,a in groups])
    print(name,len(d),d.mean(),np.unique(d,return_counts=True))
for name,v,n,k in [('R',19+1/3,18,1),('R',19+1/3,93,5),('K',40.7,9,1),('K',40.7,62,7)]:
    print(name,n,v*n-360*k,v*n-365.25*k)
for cal in [s.JUL_CAL,s.GREG_CAL]:
    t=s.julday(657,3,20,0,cal)
    print("657",cal,t,[(p,s.calc_ut(t,p,s.FLG_MOSEPH)[0][0]) for p in [s.SUN,s.MEAN_NODE,s.MEAN_APOG]])
t=s.julday(806,2,1,0,s.JUL_CAL)
t=brentq(lambda x:circ(s.calc_ut(x,s.SUN,s.FLG_MOSEPH)[0][0]-315),t-15,t+15)
print("806 LiChun",s.revjul(t,s.JUL_CAL),[(p,s.calc_ut(t,p,s.FLG_MOSEPH)[0][0]) for p in [s.MEAN_NODE,s.TRUE_NODE,s.MEAN_APOG]])
ts=np.array([s.julday(y,2,1,0,s.JUL_CAL) for y in range(806,900)])
for p in [s.MEAN_NODE,s.MEAN_APOG]:
    a=np.rad2deg(np.unwrap(np.deg2rad([s.calc_ut(t,p,s.FLG_MOSEPH)[0][0] for t in ts])))
    print(p,(a[-1]-a[0])/93,360/abs((a[-1]-a[0])/93),a[62]-a[0],a[93]-a[0])
epoch=s.julday(657,3,20,0,s.GREG_CAL)
ts=np.array([s.julday(y,3,20,0,s.GREG_CAL) for y in range(657,807)])
node=np.array([s.calc_ut(t,s.MEAN_NODE,s.FLG_MOSEPH)[0][0] for t in ts]);d=ts-epoch
for period in [6794,6994]:
    for mult in [30,13]:
        r=d%period;a=np.floor(r*12/period);b=(r*12)%period
        pred=(174+2/3-30*a-b*mult/period)%360
        e=abs(circ(pred-node))
        print(period,mult,e.mean(),e.max(),pred[-1],node[-1])
print("period",360/(19+1/3),365.25/(19+1/3),360/40.7,365.25/40.7,6794/365.2466871)
