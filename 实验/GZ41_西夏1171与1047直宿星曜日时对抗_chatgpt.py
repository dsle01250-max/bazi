import swisseph as s
from math import sqrt
names="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"
g="甲乙丙丁戊己庚辛壬癸"; b="子丑寅卯辰巳午未申酉戌亥"
dates={1047:[(6,26),(7,26),(8,24),(9,22),(10,22),(11,20),(12,20)],1171:[(7,5),(8,4),(9,2),(10,1),(10,31),(11,29),(12,29)]}
refs=list("毕参井鬼星张轸")
sunrows=[(18,12),(16,10),(20,8),(23,6),(22,4),(25,2),(17,0)]
for y,dd in dates.items():
    matches=[]; z=[]
    for (m,d),r,(day,h) in zip(dd,refs,sunrows):
        j=int(s.julday(y,m,d,12,s.JUL_CAL)); k=(j+49)%60
        H=names[(j+11)%28]; matches.append(H==r)
        t=s.julday(y,m,d,0,s.JUL_CAL)+day-1+(h-8)/24
        x=s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]
        z.append((x+15)%30-15)
        print(y,m,d,j,g[k%10]+b[k%12],H,j%7,r,x,z[-1])
    print("match including reconstructed first",sum(matches),"direct",sum(matches[1:]),"RMS",sqrt(sum(x*x for x in z)/7),"mean",sum(z)/7,"centered RMS",sqrt(sum((x-sum(z)/7)**2 for x in z)/7))
    assert sum(matches)==(7 if y==1171 else 0)
d=int(s.julday(1171,7,5,12,s.JUL_CAL)-s.julday(1047,6,26,12,s.JUL_CAL))
assert d==45300
print("delta",d,d%60,d%28,d%7,d%420)
for p,day,h in [(s.SUN,18,12),(s.JUPITER,20,16),(s.MARS,7,10),(s.SATURN,27,14)]:
    t=s.julday(1171,7,5,0,s.JUL_CAL)+day-1+(h-8)/24
    x=s.calc_ut(t,p,s.FLG_MOSEPH)[0][0]
    print("June row",p,day,h,x,(x+15)%30-15)
j=2148701
print("5722 candidate",j,names[(j+11)%28],j%7)
