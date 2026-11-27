# GZ119: independently transcribed mansion widths, historical mean-qi versus true-qi controls
import numpy as np, swisseph as swe
from scipy.optimize import brentq
names=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
ming=np.array([12.74,9.45,16.21,5.42,6.20,17.81,9.58,23.63,6.98,11.25,9.10,16.13,18.44,9.33,17.74,12.23,15.63,10.95,16.35,.05,10.24,31.23,2.13,13.15,6.38,18,20.22,18.68])
yuan=np.array([12.87,9.56,16.40,5.48,6.27,17.95,9.59,23.47,6.90,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.50,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75])
Y=[("奎",1.7363),("胃",3.7456),("毕",6.8805),("井",8.3494),("柳",3.868),("张",15.2606),("轸",10.0797),("氐",1.1452),("尾",3.0115),("斗",3.7685),("女",2.0638),("危",12.6491)]
A=[("奎",2),None,("毕",7),("井",9),("柳",4),("张",15),("轸",9),("氐",2),None,None,("女",2),("危",13)]
D=np.array([7,9,10,9,9,10,12,13,12,8,5,5],float)
def wrap(x):return (x+180)%360-180
def sun(j):return swe.calc_ut(j,swe.SUN,swe.FLG_MOSEPH)[0][0]
def coord(w,a):return np.array([sum(w[:names.index(z[0])])+z[1] if z else np.nan for z in a])
def off(w,a):
    c=coord(w,a)*360/365.25
    return wrap(c-c[0]-np.arange(12)*30)
def evalyear(y):
    t0=swe.julday(y,3,20,0)
    t=np.array([brentq(lambda t:wrap(sun(t)-30*i),t0+i*365.2422/12-6,t0+i*365.2422/12+6) for i in range(12)])
    winter=brentq(lambda t:wrap(sun(t)-270),swe.julday(y-1,12,15),swe.julday(y-1,12,27))
    p=winter+np.arange(3,15)*365.2425/12
    o=np.array([wrap(sun(j+d)-30*i) for i,(j,d) in enumerate(zip(t,D))])
    v=np.array([wrap(sun(j+d)-30*i) for i,(j,d) in enumerate(zip(p,D))])
    return t,p,o,v
for y in [1300,1600,2026]:
    t,p,o,v=evalyear(y)
    print(y,"equal",np.std(o),np.std(v),"yuan",np.std(off(yuan,Y)-o),np.std(off(yuan,Y)-v),"spring_holdout",np.sqrt(np.mean((off(yuan,Y)[1:]-(v-v[0])[1:])**2)))
    if y==1600:
        print("mean_offset",v,"relative",off(yuan,Y))
        for n,w,a in [("元表",yuan,Y),("明宿宽元界",ming,Y),("明宿宽明界",ming,A)]:
            z=off(w,a);ok=np.isfinite(z);k=ok & (np.arange(12)>0)
            print(n,"mean errors",(z+v[0]-v)[ok],"holdout",np.sqrt(np.mean((z[k]+v[0]-v[k])**2)),"constant",np.std(v[ok]),"centered",np.std((z-v)[ok]))
            for base in [t,p]:
                lo=np.array([wrap(sun(j+d-1)-30*i) for i,(j,d) in enumerate(zip(base,D))])
                hi=np.array([wrap(sun(j+d+1)-30*i) for i,(j,d) in enumerate(zip(base,D))])
                print("interval_gap",max((lo-z)[ok])-min((hi-z)[ok]))
        z=off(yuan,Y)
        pred=np.array([brentq(lambda j:wrap(sun(j)-(30*i+z[i]+v[0])),p[i]-5,p[i]+20)-p[i] for i in range(12)])
        print("pred_days",pred,"errors",pred-D,"heldout_1day",sum(abs(pred[1:]-D[1:])<=1),"heldout_day_rmse",np.sqrt(np.mean((pred[1:]-D[1:])**2)))
        print("opposition",z[6:]-z[:6],o[6:]-o[:6],v[6:]-v[:6])
        print("widths",30+np.roll(z,-1)-z)
print("width sums",sum(yuan),sum(ming))
print("boundary errors",[a[1]-b[1] for a,b in zip(A,Y) if a is not None])
