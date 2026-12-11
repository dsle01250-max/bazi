import swisseph as s, numpy as np, json
from scipy.optimize import brentq
from datetime import datetime,timedelta
F=s.FLG_MOSEPH|s.FLG_SPEED
LON,LAT=116.4,39.9
s.set_topo(LON,LAT,0)
R=np.pi/180

def pos(t,p,top=False,eq=True):
    x,f=s.calc_ut(t,p,F|(s.FLG_TOPOCTR if top else 0)|(s.FLG_EQUATORIAL if eq else 0)); assert f&s.FLG_MOSEPH
    return x

def wrap(a):return (a+180)%360-180

def vec(a):
    l,b=np.array(a[:2])*R;return np.array([np.cos(b)*np.cos(l),np.cos(b)*np.sin(l),np.sin(b)])

def col(t,top):
    j,m,q=[vec(pos(t,p,top)) for p in [s.JUPITER,s.MARS,s.MOON]]
    n=np.cross(j,m);return float(np.arcsin(np.clip(q@ (n/np.linalg.norm(n)),-1,1))/R)

def gap(t,a,b,top=False,eq=True):return wrap(pos(t,a,top,eq)[0]-pos(t,b,top,eq)[0])
def iso(t,lon=LON):
    y,m,d,h=s.revjul(t+lon/360);return (datetime(y,m,d)+timedelta(hours=h)).isoformat(timespec='seconds')
# Month containing September equinox, modern calendar proxy not historical calendar proof.
new=brentq(lambda t:gap(t,s.MOON,s.SUN,False,False),s.julday(1635,9,10,0),s.julday(1635,9,12,0))
base=s.julday(1635,10,7,0)-LON/360
assert iso(new)[:10]=='1635-09-11'
assert (datetime(1635,10,7)-datetime(1635,9,11)).days==26
lo,hi=base,base+10/24
rows=[]
for top in [False,True]:
    for label,fn in [('collinearity',lambda t:col(t,top)),('Moon-Jupiter RA',lambda t:gap(t,s.MOON,s.JUPITER,top)),('Moon-Jupiter longitude',lambda t:gap(t,s.MOON,s.JUPITER,top,False))]:
        grid=np.linspace(lo,hi,101); roots=[]
        for a,b in zip(grid,grid[1:]):
            if fn(a)*fn(b)<0:
                t=brentq(fn,a,b,xtol=1e-9);assert abs(fn(t))<1e-5;roots.append(dict(local=iso(t),hour=(t-base)*24,ra_gap_arcmin=60*gap(t,s.MOON,s.JUPITER,top),col_arcmin=60*col(t,top)))
        rows.append(dict(topocentric=top,event=label,roots=roots))
snap=[]
for hour in [0,4.5,6,14]:
    t=base+hour/24
    snap.append(dict(hour=hour,geocentric_col_arcmin=60*col(t,False),topocentric_col_arcmin=60*col(t,True),geo_ra_arcmin=60*gap(t,s.MOON,s.JUPITER,False),topo_ra_arcmin=60*gap(t,s.MOON,s.JUPITER,True),geo_moon_dec=pos(t,s.MOON)[1],topo_moon_dec=pos(t,s.MOON,True)[1],planet_ra_gap_arcmin=60*gap(t,s.MARS,s.JUPITER,True)))
# Location intervention, identical UT at Beijing collinearity root.
t=base+rows[3]['roots'][0]['hour']/24
regions=[]
for name,lon,lat in [('Beijing',116.4,39.9),('Nanjing',118.8,32.1),('Rome',12.5,41.9)]:
    s.set_topo(lon,lat,0)
    regions.append(dict(place=name,lon=lon,lat=lat,local=iso(t,lon),col_arcmin=60*col(t,True),moon_alt_deg=s.azalt(t,s.EQU2HOR,(lon,lat,0),0,10,pos(t,s.MOON,True)[:3])[1],sun_alt_deg=s.azalt(t,s.EQU2HOR,(lon,lat,0),0,10,pos(t,s.SUN,True)[:3])[1]))
s.set_topo(LON,LAT,0)
assert all(len(x['roots'])==1 for x in rows)
advance=(rows[0]['roots'][0]['hour']-rows[3]['roots'][0]['hour'])*60
assert advance>60 and advance<100
assert abs(regions[0]['col_arcmin'])<1e-4 and abs(regions[1]['col_arcmin'])>1
assert abs(rows[3]['roots'][0]['ra_gap_arcmin'])>1
assert abs(snap[1]['topocentric_col_arcmin'])<abs(snap[1]['geocentric_col_arcmin'])
print(json.dumps(dict(engine=s.version,place=[LON,LAT],month_proxy_newmoon=iso(new),rows=rows,snap=snap,advance_minutes=advance,regions=regions),indent=2))
