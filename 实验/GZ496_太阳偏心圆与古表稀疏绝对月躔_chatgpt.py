# ChatGPT-Web GZ496. Actually executed Python; sparse historic-table hybrid, not exact Yuan calendar.
import swisseph as s, numpy as np, math
U=72576000; S=73632888; B=897639909; L=970215909; T=962011956; Y=365.2425
base=52950849; off=116.4/360; flags=s.FLG_MOSEPH
wrap=lambda x:(x+180)%360-180
def phase(A,n): return 360*(A*n%U)/U
def W(label):
    A=base+label-1573
    w=phase(A,S)%60
    days=[s.julday(label-1,12,d,0,s.JUL_CAL) for d in range(1,32)]
    ds=[j for j in days if (math.floor(j+.5)+49)%60==math.floor(w)]
    assert len(ds)==1
    return ds[0]-off+w%1,A
xs=np.arange(0,181,15)
solar_f=np.array([0,1815,3515,4999,6165,7061,7243,7061,6385,5253,4336,1941,0])
solar_r=solar_f.copy();solar_r[5]=6934;solar_r[10]=3736
e=math.tan(math.radians(solar_f[6]/3600))
q=np.degrees(np.arctan2(e*np.sin(np.radians(xs)),1+e*np.cos(np.radians(xs))))*3600
mask=(xs!=90)&(xs!=0)&(xs!=180)
print('e',e,'residuals',solar_f-q,solar_r-q,'MAE',np.mean(abs(solar_f[mask]-q[mask])),np.mean(abs(solar_r[mask]-q[mask])),np.mean(abs(solar_r[mask]-solar_f[6]*np.sin(np.radians(xs[mask])))))
mean=177+21/60+40/3600; ap=92+25/60+50/3600+45/216000
a=mean-ap; cor=(119*60+37+17*(a-84))/3600
print('local',a,cor,mean-cor,(mean-cor-(175+21/60+47/3600))*3600)
F=np.array([0,128,255,379,498,604,690,742,745,676,524,288,0])/60
G=np.array([0,70,135,193,241,273,289,284,260,217,155,81,0])/60
R=np.array([0,0,63,91,116,135,147,150,142,121,90,47,0])/60
ww=np.array([0,1,3,8,13,20,27,35,43,49,55,59,60])
def f(v,arr,signed=True):
    v=v%360
    return np.interp(min(v,360-v),xs,arr)*(-1 if signed and v>180 else 1)
def sol(a,tab): return f(a,tab)/3600
def evaluate(labels):
    rec=[]; old=[]
    for label in labels:
        w,A=W(label)
        for d in range(365):
            t=w+d; D=(phase(A,B)+360*B/U/Y*d)%360; M=(phase(A,T)+360*T/U/Y*d)%360
            lm=(270+phase(A,L)+360*L/U/Y*d)%360; ls=(270+360/Y*d)%360
            tru=s.calc_ut(t,s.MOON,flags)[0][0];ts=s.calc_ut(t,s.SUN,flags)[0][0]
            # Approximate decimal year for published 1447 apogee + 58 arcsec/year; not Yuan's actual solar apogee.
            apx=ap+58/3600*((label-1)+.95+d/Y-(1447+252/365.25))
            v=ls-apx
            sol_geo=math.degrees(math.atan2(e*math.sin(math.radians(v)),1+e*math.cos(math.radians(v))))
            X=2*D; wgt=f(X,ww,False)/60; results=[]
            for m in [M+180,M]:
                for sign in [1,-1]:
                    a=m+sign*f(X,F)
                    results.append(lm-f(a,G)-wgt*f(a,R))
            pred=[ls,ls-sol(v,solar_f),ls-sol(v,solar_r),ls-sol_geo,ls+sol(v,solar_r)]
            rec.append([*[wrap(p-ts) for p in pred],*[wrap(p-tru) for p in [lm,*results]],*[int((p%360)//30==tru//30) for p in [lm,*results]]])
            gg=6.289*math.sin(math.radians(M)); ee=1.274*math.sin(math.radians(2*D-M)); vv=.658*math.sin(math.radians(2*D))
            old.append([wrap(p-tru) for p in [lm,lm+gg,lm-gg,lm+gg+ee+vv,lm-gg-ee-vv]])
    z=np.array(rec); print('labels',list(labels),'N',len(z),'MAE',np.mean(np.abs(z[:,:10]),axis=0),'bins',z[:,10:].sum(axis=0),'GZ495 replication',np.mean(np.abs(old),axis=0))
evaluate(range(1564,1574))
evaluate([1450,1500,1600,1650])
# actual GZ495 replication 4.07741383,.89367921,8.05467702,.31595250,8.13893876
# GZ496 solar MAE 1.23447651,.10353133,.09226137,.09293096,2.50867046; lunar 4.07741383,.54715438,1.15166868,7.85883258,7.77065051; bins 3153,3592,3524,2708,2697.
# 4 extra years solar 1.23525743,.10139819,.08984612,.09137097,2.50949163; lunar 4.02549403,.53887083,1.14095584,7.76494971,7.73447337; bins1258,1427,1408,1077,1083.
# old replication executed separately; here combined for reproducibility. No original 1-degree interpolation or nearest integer w yet.
