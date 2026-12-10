# GZ1173 independent four-snapshot calculation. Swiss Ephemeris 2.10.03; no formal engine publication.
import math,json,swisseph as s
from math import sin,cos,acos,asin,radians,degrees
def pos(j,p,eq=False): return s.calc_ut(j,p,s.FLG_MOSEPH|s.FLG_SPEED|(s.FLG_EQUATORIAL if eq else 0))[0]
def hr(ra,dec,lat,h=0): return degrees(acos((sin(radians(h))-sin(radians(lat))*sin(radians(dec)))/(cos(radians(lat))*cos(radians(dec)))))
def wrap(a): return (a+180)%360-180
def snapshot(date,p,lon,lat,side):
    midnight=s.julday(*date,0,s.JUL_CAL)-lon/360
    sign=1 if side=='eve' else -1
    j=midnight+(.75 if sign==1 else .25)
    for _ in range(7):
        sun=pos(j,s.SUN,True)
        j+=wrap(sun[0]+sign*hr(*sun[:2],lat)-((s.sidtime(j)*15+lon)%360))/360.985647
    sun=pos(j,s.SUN,True); pl=pos(j,p,True)
    es=pos(j,s.SUN); ep=pos(j,p)
    h0s=hr(*sun[:2],lat); h0p=hr(*pl[:2],lat)
    T=sign*wrap(pl[0]+sign*h0p-sun[0]-sign*h0s)
    hp=degrees(asin(sin(radians(lat))*sin(radians(pl[1]))+cos(radians(lat))*cos(radians(pl[1]))*cos(radians(wrap(sun[0]+sign*h0s-pl[0])))))
    return dict(jd=j,localHour=(j-midnight)*24,sunLon=es[0],planetLon=ep[0],beta=ep[1],speed=ep[3],relSpeed=ep[3]-es[3],deltaLon=wrap(ep[0]-es[0]),sep=degrees(acos(sin(radians(ep[1]))*sin(radians(es[1]))+cos(radians(ep[1]))*cos(radians(es[1]))*cos(radians(ep[0]-es[0])))),sunRA=sun[0],sunDec=sun[1],planetRA=pl[0],planetDec=pl[1],T=T,minutes=T*4,alt=hp,mag=s.pheno_ut(j,p,s.FLG_MOSEPH)[4])
dates=[((902,11,4),s.VENUS),((902,11,30),s.MERCURY)]
rows=[dict(date=date,p=p,side=k,**snapshot(date,p,108.95,34.26,k)) for date,p in dates for k in ['morn','eve']]
latRows=[]
for row in [rows[1],rows[2]]:
    sign=1 if row['side']=='eve' else -1
    vals=[]
    for lat in [0,23.15,34.26,36,45]:
        raS,decS,raP,decP=[row[k] for k in ['sunRA','sunDec','planetRA','planetDec']]
        T=sign*wrap(raP+sign*hr(raP,decP,lat)-raS-sign*hr(raS,decS,lat))
        vals.append([lat,T,T*4])
    latRows.append(vals)
def equ(l,b=0,e=23.6):
    L,B,E=map(radians,[l,b,e])
    return (degrees(math.atan2(sin(L)*cos(E)-math.tan(B)*sin(E),cos(L)))%360,degrees(asin(sin(B)*cos(E)+cos(B)*sin(E)*sin(L))))
seasons=[]
for l in [0,90,180,270]:
    ss=equ(l); pp=equ(l+12)
    seasons.append([l,wrap(pp[0]+hr(*pp,34.26)-ss[0]-hr(*ss,34.26))])
print(json.dumps(dict(version=s.version,rows=rows,latRows=latRows,seasons=seasons),indent=2))
