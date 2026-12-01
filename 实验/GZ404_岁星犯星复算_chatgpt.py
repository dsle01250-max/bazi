# GZ404: actual Python Swiss Ephemeris 2.10.03 Moshier; fixed ICRS coordinates are a proxy, not ancient topocentric observation.
import swisseph as s, math, json
def name(i): return "甲乙丙丁戊己庚辛壬癸"[i%10]+"子丑寅卯辰巳午未申酉戌亥"[i%12]
stars={"beta Sco":(15*(16+5/60+26.23198/3600),-(19+48/60+19.6300/3600)), "Regulus":(15*(10+8/60+22.31099/3600),11+58/60+1.9516/3600)}
def angle(ra,dec,ra2,dec2):
 r,d,r2,d2=map(math.radians,(ra,dec,ra2,dec2))
 return math.degrees(math.acos(max(-1,min(1,math.sin(d)*math.sin(d2)+math.cos(d)*math.cos(d2)*math.cos(r-r2)))))
out={}
for y,m,d,st in [(73,2,12,"beta Sco"),(93,8,31,"Regulus")]:
 jd=s.julday(y,m,d,12,s.JUL_CAL)
 rows=[]
 for dt in [-60,-4,-1,0,1,4,60]:
  t=jd+dt
  p=s.calc_ut(t,s.JUPITER,s.FLG_MOSEPH|s.FLG_EQUATORIAL|s.FLG_J2000|s.FLG_NONUT)[0]
  e=s.calc_ut(t,s.JUPITER,s.FLG_MOSEPH|s.FLG_SPEED)[0]
  solar=s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]
  a,b,c=s.revjul(t,s.JUL_CAL)[:3]
  rows.append([f"{a}-{b:02}-{c:02}",name(int(t)+49),angle(*p[:2],*stars[st]),e[0],e[3],abs((e[0]-solar+180)%360-180)])
 out[str(y)]=rows
 if st=="Regulus":
  p=s.calc_ut(jd,s.JUPITER,s.FLG_MOSEPH|s.FLG_EQUATORIAL|s.FLG_J2000|s.FLG_NONUT)[0]
  ra,dec=stars[st]; yr=y-2000
  out["regulus_PM"]=angle(*p[:2],ra+yr*(-248.73)/3600000/math.cos(math.radians(dec)),dec+yr*5.59/3600000)
print(json.dumps(out,ensure_ascii=False,indent=2))
