# GZ182: imports GZ181 archived kernel and repeats the local tests.
# Equivalent cells actually executed; this archive wrapper not independently run.
from pathlib import Path
import runpy
g=runpy.run_path(str(Path(__file__).with_name('GZ181_四应平移及大统条件相位_chatgpt.py')))
F,math,swe,pred,solar,Y,L,T,old,D,S=[g[k] for k in ('F','math','swe','pred','solar','Y','L','T','old','D','S')]
mid=250*Y;r=(mid+old[1])%L;a=(mid+old[2])%T
rel=-r+F(9,4)*L
qday=float((a+rel)%T)-float(T)/2
rel=float(rel);m=pred(1)[0]
so=1.75594496+(rel-44)*.02759629
assert abs(so-solar(rel,1))<1e-12
for k,d,mag,loss,slow in [(128,10.4970,3.7864,.07368775,1.1700),(129,10.5790,3.71271225,.07501025,1.1713)]:
    f=(qday-d)/.082 if k==128 else qday*12.2-k
    lunar=-(mag-loss*f)
    t=m+.082*(so-lunar)/(slow-.082)
    print(k,f,lunar,(t-pred(1)[1])*1440,g['label'](t,1))
def label2(t,i,lat,geometric=False,apparent=False):
    j=math.floor(t+116.5/360+.5);md=j-.5-116.5/360
    flags=swe.CALC_RISE|(swe.BIT_DISC_CENTER|swe.BIT_NO_REFRACTION if geometric else 0)
    rise=swe.rise_trans(md,swe.SUN,flags,(116.5,lat,0),0,15,swe.FLG_MOSEPH)[1][0]
    if apparent:rise+=swe.time_equ(rise)
    return j-S[i]+1-int(i%4!=0 and t<=rise),(t-rise)*1440
for lat in (39.9,34.8,32.1):
    for geom in (False,True):
        for app in (False,True):
            labs=[label2(pred(i)[1],i,lat,geom,app) for i in range(11)]
            print(lat,geom,app,sum(l[0]==d for l,d in zip(labs,D)),labs[1],[i for i,l in enumerate(labs) if l[0]!=D[i]])
