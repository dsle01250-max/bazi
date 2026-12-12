# IR094 supplementary independent modern ephemeris, not historical calendar.
import swisseph as s
j=s.julday(1128,7,26,0,s.JUL_CAL)
print(s.version)
for lon in [100,125]:
    for hour in [3,5]:
        jd=j+(hour-lon/15)/24
        print(lon,hour,jd,s.calc_ut(jd,s.SUN,s.FLG_MOSEPH)[0][0])
for jd in [j-125/360,s.julday(1128,7,27,0,s.JUL_CAL)-100/360,j+.5,s.julday(1128,7,26,12,s.GREG_CAL)]:
    print(jd,s.calc_ut(jd,s.SUN,s.FLG_MOSEPH)[0][0])
