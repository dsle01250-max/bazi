import math as m, json, swisseph as s
from scipy.optimize import brentq
from datetime import datetime,timedelta
r=m.pi/180
# Mean equator/equinox of date: IAU 1976 precession, fixed center, no proper motion.
ra0=130.1; dec0=19+40/60+12/3600
F=s.FLG_MOSEPH|s.FLG_NONUT|s.FLG_SPEED|s.FLG_TRUEPOS

def center(t,offset=0):
 T=(t-2451545)/36525
 zeta=(2306.2181*T+.30188*T*T+.017998*T**3)/3600*r
 z=(2306.2181*T+1.09468*T*T+.018203*T**3)/3600*r
 th=(2004.3109*T-.42665*T*T-.041833*T**3)/3600*r
 a=(ra0+offset)*r; d=dec0*r
 A=m.cos(d)*m.sin(a+zeta); B=m.cos(th)*m.cos(d)*m.cos(a+zeta)-m.sin(th)*m.sin(d); C=m.sin(th)*m.cos(d)*m.cos(a+zeta)+m.cos(th)*m.sin(d)
 ra=(m.atan2(A,B)+z)/r%360; dec=m.asin(C)/r
 eps=s.calc_ut(t,s.ECL_NUT)[0][1]
 lam,beta,_=s.cotrans((ra,dec,1),eps)
 return ((lam,beta),(ra,dec))
def planet(t):
 x,f=s.calc_ut(t,s.JUPITER,F); assert f&s.FLG_MOSEPH
 y,g=s.calc_ut(t,s.JUPITER,F|s.FLG_EQUATORIAL); assert g&s.FLG_MOSEPH
 return (x,y)
def delta(t,i,offset=0):return (planet(t)[i][0]-center(t,offset)[i][0]+180)%360-180
def date(t):
 y,mo,d,h=s.revjul(t,s.GREG_CAL);return (datetime(y,mo,d)+timedelta(hours=h+116.4/15)).isoformat(timespec='minutes')
def roots(i,offset=0):
 start=s.julday(1634,7,1,0); end=s.julday(1635,7,1,0); out=[]
 for j in range(int(end-start)):
  a=start+j;b=a+1
  if delta(a,i,offset)*delta(b,i,offset)<0:
   t=brentq(lambda t:delta(t,i,offset),a,b,xtol=1e-9)
   if abs(delta(t,i,offset))<1e-6:out.append(t)
 return out
E,A=roots(0),roots(1);assert len(E)==len(A)==3
rows=[]
for e,a in zip(E,A):
 p=planet(e)[0];c=center(e)[0];rows.append(dict(ecl=date(e),eq=date(a),eq_minus_ecl_days=a-e,velocity=p[3],beta_diff=p[1]-c[1],jupiter_ecl=list(p[:2]),center_ecl=list(c),ganzhi=(int(e+116.4/360+.5)+49)%60))
assert [x['velocity']>0 for x in rows]==[True,False,True]
assert [x['eq_minus_ecl_days']>0 for x in rows]==[True,False,True]
# Historical local interpolation, not historical position production.
local=[]
for label,gap,speed,ref,center_gap in [('first',180,282,0,56),('second',110,270,-24,42),('third',540,660,0,35)]:
 hours=24*gap/speed;local.append(dict(case=label,hours=hours,relative_to_cited_day=ref+(-hours if label=='second' else hours),center_gap_arcmin=center_gap,edge_gap_arcmin=center_gap-12))
assert [x['edge_gap_arcmin'] for x in local]==[44,30,23]
# Candidate 42 arcminute gate: applies to edge or center?
assert sum(x['edge_gap_arcmin']<=42 for x in local)==2
out=dict(engine=s.version,coordinates='mean of date; geocentric true position, Moshier; fixed J2000 center; local mean time 116.4E',center_j2000=[ra0,dec0],rows=rows,local=local,vol44_reported_eq_minus_ecl_calendar_days=[-2,-1],vol43_third_ecl_day=23,vol44_third_ecl_day=24)
print(json.dumps(out,ensure_ascii=False,indent=2))
