# P335 four remainder phases: periods and relative-rate tests
import numpy as np, swisseph as swe
from fractions import Fraction as Q
C=Q("365.2564")
periods={"qi":Q("10227.1792"),"apo":Q("3231.9684"),"node":Q("6793.4432")}
rates={"qi":Q(28),"apo":Q("8.848492"),"node":Q("18.59910776")}
for k,p in periods.items():
    print(k,float(p/rates[k]),float(p-C*rates[k]),float(p/Q("365.2425")),float(360/p*Q("365.2425")))
assert Q("5077.5818")-Q("1680.8602")==periods["node"]/2
for D in [171300,22073,15873]:
    print(D,divmod(D-1288,10228),divmod(D+1235,3235),divmod(D+560,6794))
for name,t,a,b in [('qi',10228,Q(1,28),Q(0)),('apo_noq',3235,Q(7,62),Q(0)),('apo_q21',3235,Q(7,62),Q(21,62)),('node_noq',6794,Q(5,93),Q(0)),('node_q2',6794,Q(5,93),Q(2,93))]:
    print(name,float(Q("365.25")-t*a+b))
Y=Q("365.2425");M=Q("29.530593");r=Y-12*M
counts=[((i+28)*7)//19-(i*7)//19 for i in range(19)]
assert counts.count(10)==13 and counts.count(11)==6
print(counts,float(28*r/M),float(10*M/r),float(28*r-10*M))
for cal in [swe.JUL_CAL,swe.GREG_CAL]:
    t=swe.julday(930,10,3,9,cal)
    print(cal,t,[(p,swe.calc_ut(t,p,swe.FLG_MOSEPH)[0][0]) for p in [swe.SUN,swe.MEAN_NODE,swe.TRUE_NODE,swe.MEAN_APOG,swe.MOON]])
ts=np.array([swe.julday(y,10,3,9,swe.JUL_CAL) for y in range(930,1431)])
days=ts-ts[0]
swe.set_sid_mode(swe.SIDM_FAGAN_BRADLEY)
models={"node":{"fine":6793.4432,"integer":6794},"apo":{"fine":3231.9684,"integer":3235}}
for name,p,sgn in [("node",swe.MEAN_NODE,-1),("apo",swe.MEAN_APOG,1)]:
    for coord,flag in [("trop",0),("sid",swe.FLG_SIDEREAL)]:
        ar=np.array([swe.calc_ut(float(t),p,swe.FLG_MOSEPH|flag)[0][0] for t in ts])
        obs=np.rad2deg(np.unwrap(np.deg2rad(ar)))-ar[0]
        for label,T in models[name].items():
            e=sgn*360*days/T-obs
            print(name,coord,label,np.mean(abs(e)),np.max(abs(e)),e[-1])
