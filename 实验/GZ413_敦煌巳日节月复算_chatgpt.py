import swisseph as s,json
S="甲乙丙丁戊己庚辛壬癸"; B="子丑寅卯辰巳午未申酉戌亥"
ring="子 癸 丑 戊 寅 甲 卯 乙 辰 巽 巳 丙 午 丁 未 己 申 庚 酉 辛 戌 乾 亥 壬".split()
def bu(m):
    q=2*((-m-1)%12)
    a=[ring[(q-i)%24] for i in range(1,12) if ring[(q-i)%24] in S]
    b=[ring[(q+i)%24] for i in range(1,12) if ring[(q+i)%24] in B]
    return [x+y for x in a for y in b if S.index(x)%2==B.index(y)%2]
def gz(j): return S[(j+49)%10]+B[(j+49)%12]
rows=[(888,11,23,"丁巳",12,7),(893,8,8,"乙巳",9,14),(893,9,15,"辛巳",10,14),(893,10,21,"丁巳",11,12),(893,11,4,"己巳",12,12),(895,10,8,"癸巳",10,22),(923,11,16,"丁巳",12,11),(926,8,10,"癸巳",9,10),(926,11,17,"己巳",12,8),(956,9,4,"癸巳",10,7),(986,7,27,"癸巳",8,9),(986,9,16,"辛巳",10,6),(986,11,5,"己巳",12,4),(986,11,17,"辛巳",12,4),(989,11,3,"辛巳",12,1)]
out=[]
for y,m,d,g,sm,sd in rows:
    j=int(s.julday(y,sm,sd,12,s.JUL_CAL))+d-1
    shift=[k for k in range(-2,3) if gz(j+k)==g]
    rec=dict(y=y,m=m,d=d,g=g,nominal_jdn=j,nominal_gz=gz(j),delta=shift)
    if shift:
        t=j+shift[0]
        lon=s.calc_ut(t-.25,s.SUN,s.FLG_MOSEPH)[0][0]
        month=int((lon-315)%360//30)+1
        rec.update(jdn=t,julian=s.revjul(t,s.JUL_CAL)[:3],sun=lon,solar_month=month,hit=g in bu(month))
    out.append(rec)
print(json.dumps(dict(version=s.version,rows=out),ensure_ascii=False,indent=2))
