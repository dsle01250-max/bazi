# P351 Python numerical core executed; saved consolidated script not separately run.
import swisseph as s
import numpy as np
from scipy.optimize import brentq
from collections import Counter
s.set_sid_mode(s.SIDM_LAHIRI)
F=s.FLG_MOSEPH|s.FLG_SIDEREAL
def lon(j,p,flags=F):return s.calc_ut(j,p,flags)[0][0]
def elong(j):return (lon(j,s.MOON)-lon(j,s.SUN))%360
def signed(j):return (elong(j)+180)%360-180
start=s.julday(1800,1,1,0); end=s.julday(2100,1,1,0)
roots=[]
a=start-35; va=signed(a)
while a<end+35:
    b=a+3; vb=signed(b)
    if va<0<=vb and vb-va<100: roots.append(brentq(signed,a,b,xtol=1e-8))
    a,va=b,vb
rows=[]
for a,b in zip(roots,roots[1:]):
    if start<=a<end:
        la,lb=lon(a,s.SUN),lon(b,s.SUN)
        k=(int(lb//30)-int(la//30))%12
        rows.append((a,b,la,lb,k))
print(len(rows),Counter(r[4] for r in rows))
print('double',[(s.revjul(a),s.revjul(b),la,lb) for a,b,la,lb,k in rows if k==2])
print('minmax month',min(b-a for a,b,*_ in rows),max(b-a for a,b,*_ in rows))
print('balance',sum(r[-1] for r in rows),sum(r[-1]-1 for r in rows))
basek=np.array([r[4] for r in rows])
for mode in [s.SIDM_RAMAN,s.SIDM_FAGAN_BRADLEY,None]:
    if mode is not None:s.set_sid_mode(mode)
    flags=F if mode is not None else s.FLG_MOSEPH
    ks=np.array([(int(lon(b,s.SUN,flags)//30)-int(lon(a,s.SUN,flags)//30))%12 for a,b,*_ in rows])
    print(mode,np.sum(ks!=basek),Counter(zip(basek,ks)),[(s.revjul(r[0])[:3],int(k)) for r,k in zip(rows,ks) if k==2])
s.set_sid_mode(s.SIDM_LAHIRI)
d0=s.julday(1980,1,1,0); d1=s.julday(2000,1,1,0)
days=np.arange(d0,d1)
locs={'Ujjain':(75.78,23.18,0),'Ujjain+30E':(105.78,23.18,0),'Beijing':(116.4,39.9,0),'Greenwich':(0,51.48,0)}
def sunrise_labels(loc,bit):
    ts=[]
    for d in days:
        code,t=s.rise_trans(float(d-loc[0]/360),s.SUN,s.CALC_RISE|bit,loc,flags=s.FLG_MOSEPH)
        if code!=0:raise ValueError(code)
        ts.append(t[0])
    return np.array(ts),np.array([int(elong(t)//12) for t in ts])
labels={}
for name,loc in locs.items():
    ts,lab=sunrise_labels(loc,s.BIT_HINDU_RISING)
    labels[name]=(ts,lab)
    print(name,len(lab),Counter(np.diff(lab)%30))
t,l=labels['Ujjain']
tstd,lstd=sunrise_labels(locs['Ujjain'],0)
mid=np.array([int(elong(d-locs['Ujjain'][0]/360)//12) for d in days])
meanlab=np.floor((elong(t[0])+(t-t[0])*360*53433336/1577917828)%360/12).astype(int)
print('std',Counter(np.diff(lstd)%30),'changed',sum(lstd!=l),'time mins range',np.min((t-tstd)*1440),np.max((t-tstd)*1440))
print('mid',Counter(np.diff(mid)%30),'changed',sum(mid!=l))
print('mean',Counter(np.diff(meanlab)%30),'changed',sum(meanlab!=l))
for name,(ts,lab) in labels.items():print('diff',name,sum(lab!=l))
for a,b,la,lb,k in rows:
    if s.revjul(a)[0]==1987:
        ta,tb=lon(a,s.SUN,s.FLG_MOSEPH),lon(b,s.SUN,s.FLG_MOSEPH)
        kt=(int(tb//30)-int(ta//30))%12
        print(s.revjul(a),s.revjul(b),s.revjul(a+8/24),s.revjul(b+8/24),la,lb,k,ta,tb,kt)
for target in [120,150,180]:
    a=s.julday(1987,7 if target==120 else 8 if target==150 else 9,15,0)
    t=brentq(lambda j:(lon(j,s.SUN,s.FLG_MOSEPH)-target+180)%360-180,a,a+20)
    print(target,s.revjul(t),s.revjul(t+8/24))
