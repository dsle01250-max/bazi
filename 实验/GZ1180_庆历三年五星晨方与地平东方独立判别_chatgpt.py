# GZ1180 reproduction; Python + pyswisseph 2.10.03
import swisseph as s
import json
loc=(114.35,34.8,75)
s.set_topo(*loc)
j=s.julday(1043,12,5,0,s.JUL_CAL)
d=j+27
assert [(int(x+.5)+49)%60 for x in (j,d,j+29)] == [1,28,30]
assert s.revjul(d,s.JUL_CAL)[:3] == (1044,1,1)
assert s.revjul(d,s.GREG_CAL)[:3] == (1044,1,7)
flags=s.FLG_MOSEPH|s.FLG_EQUATORIAL|s.FLG_TOPOCTR
def alt(t,p):
    c,f=s.calc_ut(t,p,flags)
    az,h,app=s.azalt(t,s.EQU2HOR,loc,0,10,c[:3])
    return c,f,(az+180)%360,h,app
def root(fun,lo,hi):
    a=fun(lo)
    assert a*fun(hi)<0
    for _ in range(50):
        mid=(lo+hi)/2
        if a*fun(mid)>0:lo=mid
        else:hi=mid
    return (lo+hi)/2
ps=[s.SUN,s.MERCURY,s.VENUS,s.MARS,s.JUPITER,s.SATURN]
rows=[]
for h in [-18,-12,-6,0]:
    t=root(lambda x:alt(x,s.SUN)[3]-h,d-.3,d+.05)
    vals=[alt(t,p) for p in ps]
    assert all(v[3]>0 for v in vals[1:])
    assert vals[4][2]>180
    rows.append(dict(sunAlt=h,jdUT=t,localHour=(t-d)*24+loc[0]/15,rows=[dict(ra=v[0][0],dec=v[0][1],flag=v[1],az=v[2],alt=v[3]) for v in vals]))
t=rows[1]['jdUT']
sun=s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]
relative=[(s.calc_ut(t,p,s.FLG_MOSEPH)[0][0]-sun+180)%360-180 for p in ps[1:]]
assert all(v<0 for v in relative)
r=root(lambda t:alt(t,s.MERCURY)[3],d-.2,d-.05)
m=root(lambda t:alt(t,s.JUPITER)[2]-180,d-.2,d-.05)
assert r>m
print(json.dumps(dict(version=s.version,JD=d,samples=rows,relative=relative,jupiterTransit=m,mercuryRise=r,gapMinutes=(r-m)*1440,mercuryAltAtTransit=alt(m,s.MERCURY)[3],jupiterAzAtRise=alt(r,s.JUPITER)[2]),ensure_ascii=False,indent=2))
