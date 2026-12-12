import swisseph as s
for cal in (s.JUL_CAL,s.GREG_CAL):
 jd=s.julday(930,10,3,9,cal)
 print(s.version,cal,jd,[s.calc_ut(jd,p,s.FLG_MOSEPH)[0][0] for p in [s.SUN,s.MOON,s.MERCURY,s.VENUS,s.MARS,s.JUPITER,s.SATURN]])
