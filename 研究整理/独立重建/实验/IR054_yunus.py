import math,json,swisseph as s
R=math.pi/180
base=s.julday(979,11,6,0,s.JUL_CAL)
lat,lon=30.05,31.25
flags=s.FLG_MOSEPH
ret,t=s.lun_eclipse_when(base-1,flags)
assert ret&s.ECL_PARTIAL
# Freeze physical contact TT; built-in delta T only converts API's UT back to TT.
contacts=[('U1',t[2],64.5,'E'),('U4',t[3],65.,'W')]
def wrap(x):return (x+180)%360-180
def altitude(tt,ut,topo):
    (ra,dec,dist,*_),_=s.calc(tt,s.MOON,flags|s.FLG_EQUATORIAL)
    H=wrap(s.sidtime(ut)*15+lon-ra)
    a=math.asin(math.sin(lat*R)*math.sin(dec*R)+math.cos(lat*R)*math.cos(dec*R)*math.cos(H*R))
    if topo:a=math.atan2(math.sin(a)-6378.137/(dist*149597870.7),math.cos(a))
    return a/R, H

def roots(tt,target,topo):
    lo=tt-0.25; out={}
    for i in range(240):
        a=lo+i/480;b=a+1/480
        f=lambda u:altitude(tt,u,topo)[0]-target
        if f(a)*f(b)<0:
            for _ in range(35):
                m=(a+b)/2
                if f(a)*f(m)<=0:b=m
                else:a=m
            u=(a+b)/2; h=altitude(tt,u,topo)[1]
            out['E' if h<0 else 'W']={'ut_hours':(u-base)*24,'delta_t_seconds':(tt-u)*86400,'hour_angle_deg':h}
    assert set(out)=={'E','W'}
    return out
rows=[]
for name,ut,h,side in contacts:
    tt=ut+s.deltat(ut)
    rows.append(dict(contact=name,reported_altitude=h,reported_side=side,tt_hours=(tt-base)*24,api_ut_hours=(ut-base)*24,api_delta_t_seconds=s.deltat(ut)*86400,topocentric=roots(tt,h,True),geocentric=roots(tt,h,False)))
pairs=[]
for e in ['E','W']:
    for w in ['E','W']:
        a,b=rows[0]['topocentric'][e],rows[1]['topocentric'][w]
        pairs.append(dict(sides=e+w,chronological=b['ut_hours']>a['ut_hours'],delta_t_difference_seconds=b['delta_t_seconds']-a['delta_t_seconds'],duration_hours=b['ut_hours']-a['ut_hours']))
held=[]
for model in ['topocentric','geocentric']:
    first=rows[0][model]['E']['delta_t_seconds']; last=rows[1][model]['W']['delta_t_seconds']
    tt=base+rows[1]['tt_hours']/24; alt,H=altitude(tt,tt-first/86400,model=='topocentric')
    held.append(dict(model=model,from_first_delta_t=first,from_last_delta_t=last,difference=last-first,predicted_last_altitude=alt,last_altitude_residual=alt-65,side='E' if H<0 else 'W'))
# fixed contacts plus independent altitude roots; never tune delta T to the second datum.
print(json.dumps(dict(scope='modern Moshier eclipse and fixed TT inversion; spherical lunar parallax approximation; no native Zij producer',version=s.version,site=[lon,lat],rows=rows,pairs=pairs,held_out=held),indent=2))
