# P326 actual core reproduction; modern pressure test, not historical fit
import math
import numpy as np
import swisseph as swe
from scipy.optimize import minimize_scalar
def sex(g):
    return next(i for i in range(60) if "甲乙丙丁戊己庚辛壬癸"[i%10]+"子丑寅卯辰巳午未申酉戌亥"[i%12]==g)
def jd(J,g): return J+(sex(g)-(J+49)%60)%60
rows=[(961,11,2072408,"癸未","Jupiter"),(962,2,2072496,"乙巳","Jupiter"),(962,4,2072555,"壬辰","舆鬼"),(962,4,2072555,"庚子","氐"),(962,5,2072584,"甲子","eta Vir"),(962,6,2072614,"丙申","pi Sco"),(962,12,2072792,"庚戌","南斗魁")]
swe.set_topo(114.3,34.8,0)
flags=swe.FLG_MOSEPH|swe.FLG_J2000|swe.FLG_EQUATORIAL|swe.FLG_NONUT|swe.FLG_TRUEPOS
stars={"eta Vir":(15*(12+19/60+54.342398196/3600),-(40/60+0.466313196/3600)),"pi Sco":(15*(15+58/60+51.1132378/3600),-(26+6/60+50.788602/3600))}
def pos(t,body,topo=False):
    return swe.calc_ut(t,body,flags|(swe.FLG_TOPOCTR if topo else 0))[0][:2]
def sep(a,b):
    ra,dec=map(math.radians,a); rb,db=map(math.radians,b)
    return math.degrees(math.acos(max(-1,min(1,math.sin(dec)*math.sin(db)+math.cos(dec)*math.cos(db)*math.cos(ra-rb)))))
def dist(t,obj,topo=False):
    return sep(pos(t,swe.MOON,topo),pos(t,swe.JUPITER,topo) if obj=="Jupiter" else stars[obj])
def argmin_interval(start,end,obj,topo):
    grid=np.linspace(start,end,145); vals=[dist(t,obj,topo) for t in grid]; i=int(np.argmin(vals))
    a,b=grid[max(0,i-1)],grid[min(len(grid)-1,i+1)]
    z=minimize_scalar(lambda x:dist(start+x,obj,topo),bounds=(a-start,b-start),method="bounded",options={"xatol":1e-9})
    return min([(z.fun,start+z.x),(vals[0],start),(vals[-1],end)])
def alt(t,body):
    p=swe.calc_ut(t,body,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL|swe.FLG_TOPOCTR)[0][:3]
    return swe.azalt(t,swe.EQU2HOR,(114.3,34.8,0),0,10,p)[1]
assert [jd(J,g) for y,m,J,g,obj in rows]==[2072430,2072512,2072559,2072567,2072591,2072623,2072817]
for y,m,J,g,obj in rows:
    j=jd(J,g); start=j-.5-114.3/360
    print(y,m,g,obj,j,j-J+1,swe.revjul(j,swe.JUL_CAL))
    if obj!="Jupiter" and obj not in stars: continue
    for topo in [False,True]:
        for offset in [-1,0,1]:
            v,t=argmin_interval(start+offset,start+offset+1,obj,topo)
            print(topo,offset,round(v,4),round((t-start)*24,4),round(alt(t,swe.MOON),2),round(alt(t,swe.SUN),2))
