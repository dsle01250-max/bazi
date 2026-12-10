import swisseph as s, math, json
names=['日','月','木','火','土','金','水']
ids=[s.SUN,s.MOON,s.JUPITER,s.MARS,s.SATURN,s.VENUS,s.MERCURY]
wrap=lambda v:(v+180)%360-180
jd=s.julday(665,1,6,0,s.JUL_CAL)
rows=[]
for label,lon in [('UT0',0),('长安LMT0',108.94),('洛阳LMT0',112.45)]:
 ut=jd-lon/360
 dt=s.deltat_ex(ut,s.FLG_MOSEPH)
 raw=[(s.calc_ut(ut,p,s.FLG_MOSEPH|s.FLG_SPEED),s.calc_ut(ut,p,s.FLG_MOSEPH|s.FLG_SPEED|s.FLG_EQUATORIAL)) for p in ids]
 data=[]
 sun=raw[0][0][0];ra0=raw[0][1][0][0]
 for (e,flag),(eq,eflag) in raw:
  assert flag==260 and eflag==2308
  el=math.degrees(math.acos(max(-1,min(1,math.sin(math.radians(e[1]))*math.sin(math.radians(sun[1]))+math.cos(math.radians(e[1]))*math.cos(math.radians(sun[1]))*math.cos(math.radians(e[0]-sun[0]))))))
  data.append([e[0],e[1],eq[0],eq[1],wrap(e[0]-sun[0]),wrap(eq[0]-ra0),el,e[3]])
 rows.append(dict(label=label,longitude=lon,ut=ut,tt=ut+dt,deltaT_seconds=dt*86400,data=data))
print(json.dumps(dict(version=s.version,flag=260,eqflag=2308,fields=['lon','lat','ra','dec','relative_lon','relative_ra','elongation','lon_speed'],names=names,rows=rows),ensure_ascii=False,indent=2))
