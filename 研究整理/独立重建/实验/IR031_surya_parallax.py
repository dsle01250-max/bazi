import swisseph as s, math as m, json
from scipy.optimize import brentq
R=m.pi/180; F=s.FLG_MOSEPH|s.FLG_NONUT|s.FLG_SPEED
lon,lat=126.978,37.5665
s.set_topo(lon,lat,0)
def pos(t,p,top=False):
 x,f=s.calc_ut(t,p,F|(s.FLG_TOPOCTR if top else 0));assert f&s.FLG_MOSEPH;return x
def wrap(x):return (x+180)%360-180
def gap(t,top=False):return wrap(pos(t,s.MOON,top)[0]-pos(t,s.SUN,top)[0])
day=s.julday(1447,9,10,0,s.JUL_CAL); t0=brentq(gap,day,day+1,xtol=1e-9)
def geo(t):
 eps=s.calc_ut(t,s.ECL_NUT)[0][1]*R; th=s.sidtime0(t,eps/R,0)*15*R+lon*R; p=lat*R
 x=m.cos(p)*m.cos(th);y=m.cos(p)*m.sin(th)*m.cos(eps)+m.sin(p)*m.sin(eps);z=-m.cos(p)*m.sin(th)*m.sin(eps)+m.sin(p)*m.cos(eps)
 B=m.atan2(y,x)/R%360; L=m.atan2(m.sin(th)/m.cos(eps),m.cos(th))/R%360
 return B,L,m.hypot(x,y),z
# Native V.7-9 time equation with common modern geometrical inputs, not native ascendant or sine table.
def corr(t,mode):
 B,L,h,z=geo(t);return -96*h*m.sin(wrap(pos(t,s.SUN)[0]-(B if mode=='commentary' else L))*R)
def solve(mode):
 t=t0; steps=[]
 for i in range(30):
  c=corr(t,mode); new=t0+c/1440;steps.append(c)
  if abs(new-t)*1440<1e-5: t=new;break
  t=new
 assert abs((t-t0)*1440-corr(t,mode))<1e-4
 return {'mode':mode,'shift_min':(t-t0)*1440,'iterations':len(steps),'steps_min':steps,'modern_topo_gap_arcmin':gap(t,True)*60,'lat_corr_arcmin':-geo(t)[3]*48.7666666667}
true=brentq(lambda t:gap(t,True),t0-.15,t0+.15,xtol=1e-9)
flag,times=s.lun_eclipse_when(s.julday(1447,9,23,0,s.JUL_CAL),s.FLG_MOSEPH)
regions=[]
for x,y in [(lon,lat),(116.4,39.9),(12.5,41.9)]:
 f,a=s.lun_eclipse_how(times[0],(x,y,0),s.FLG_MOSEPH);regions.append({"place":[x,y],"umbra_mag":a[0],"moon_alt_deg":a[5],"local_visible_flag":f})
assert len(set(r["umbra_mag"] for r in regions))==1
s.set_topo(lon,lat,0)
assert abs(gap(true,True))<1e-6
print(json.dumps({"lunar":{"max_jd_ut":times[0],"regions":regions},'julian_date':'1447-09-10','gregorian_date':s.revjul(day,s.GREG_CAL)[:3],'place':[lon,lat],'engine':s.version,'t0_jd_ut':t0,'common_sun':pos(t0,s.SUN)[0],'geometry':geo(t0),'modern_shift_min':(true-t0)*1440,'modern_topo_lat_arcmin':pos(true,s.MOON,True)[1]*60,'rows':[solve('commentary'),solve('literal')]},indent=2))
