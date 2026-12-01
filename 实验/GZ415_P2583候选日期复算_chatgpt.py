import swisseph as s
S="甲乙丙丁戊己庚辛壬癸"; B="子丑寅卯辰巳午未申酉戌亥"
print(s.version)
for d in range(1,31):
    j=int(s.julday(821,4,d,12,s.JUL_CAL))
    gz=S[(j+49)%10]+B[(j+49)%12]
    if gz in ("丁酉","甲辰","己酉"):
        print(d,j,gz,s.calc_ut(j-.25,s.SUN,s.FLG_MOSEPH)[0][0])
