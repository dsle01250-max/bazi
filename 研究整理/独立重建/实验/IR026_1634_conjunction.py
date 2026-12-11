import swisseph as s, json, math
from scipy.optimize import brentq
from datetime import datetime,timedelta
F=s.FLG_MOSEPH|s.FLG_SPEED
lon=116.4; lat=39.9
pairs=[('Mars-Saturn',s.MARS,s.SATURN,(10,25),(10,28),'dusk',(1,54)),('Venus-Saturn',s.VENUS,s.SATURN,(10,28),(10,27),'morning',(3,30)),('Venus-Mars',s.VENUS,s.MARS,(11,1),(10,24),'dusk',(1,30))]
def jd(md):return s.julday(1634,*md,0,s.GREG_CAL)
def iso(t):
 y,m,d,h=s.revjul(t,s.GREG_CAL);return (datetime(y,m,d)+timedelta(hours=h)).isoformat(timespec='seconds')+'Z'
def pos(t,p,eq=False):
 x,flag=s.calc_ut(t,p,F|(s.FLG_EQUATORIAL if eq else 0));assert flag&s.FLG_MOSEPH;return x
def diff(t,a,b,eq=False):
 x,y=pos(t,a,eq),pos(t,b,eq);return (x[0]-y[0]+180)%360-180,x[1]-y[1]
def at(md,kind):
 base=jd(md)
 if kind=='morning':return base+(6.5-lon/15)/24
 def altitude(t):
  p=pos(t,s.SUN,True);return s.azalt(t,s.EQU2HOR,(lon,lat,0),0,10,p[:3])[1]+6
 return brentq(altitude,base+7/24,base+13/24,xtol=1e-9)
def snapshot(t,a,b):
 return dict(utc=iso(t),ecl_delta=diff(t,a,b),eq_delta=diff(t,a,b,True))
rows=[]
for name,a,b,new,old,kind,reported in pairs:
 t=at(new,kind);o=at(old,kind); roots={}
 for eq in [False,True]:
  r=brentq(lambda q:diff(q,a,b,eq)[0],jd(new)-10,jd(new)+10,xtol=1e-9)
  roots['eq' if eq else 'ecl']=dict(**snapshot(r,a,b),days_from_new=r-t,days_from_old=r-o)
 # new time proxy; latitude magnitude unit candidates vs ecl root and time
 unit60=reported[0]+reported[1]/60;unit100=reported[0]+reported[1]/100
 root=roots['ecl'];beta=abs(root['ecl_delta'][1]);rows.append(dict(pair=name,new_date=list(new),old_date=list(old),new=snapshot(t,a,b),old=snapshot(o,a,b),roots=roots,reported=list(reported),lat_error_arcmin={'sexagesimal':(unit60-beta)*60,'centesimal':(unit100-beta)*60}))
# common signed date offset: new dates vs old dates (same historical date convention), no exact old times
shifts=[jd(p[4])-jd(p[3]) for p in pairs]
result={'engine':s.version,'ephemeris':'Moshier analytic, apparent geocentric of-date; UT Gregorian','place_proxy':[lon,lat],'dusk_sun_true_alt_deg':-6,'morning_local_mean_hour':6.5,'rows':rows,'historical_old_minus_new_days':shifts,'common_shift_minimax_days':(max(shifts)-min(shifts))/2}
assert shifts==[3,-1,-8];assert result['common_shift_minimax_days']==5.5
assert all(abs(r['roots']['ecl']['ecl_delta'][0])<1e-6 and abs(r['roots']['eq']['eq_delta'][0])<1e-6 for r in rows)
assert all(abs(r['roots']['ecl']['days_from_new'])<abs(r['roots']['ecl']['days_from_old']) for r in rows)
assert [(int(jd(p[3])+.5)+49)%60 for p in pairs]==[53,56,0]
print(json.dumps(result,indent=2))
