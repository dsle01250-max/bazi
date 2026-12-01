from korean_lunar_calendar import KoreanLunarCalendar
import swisseph as swe, math, json, importlib.metadata as md
S="甲乙丙丁戊己庚辛壬癸"; B="子丑寅卯辰巳午未申酉戌亥"
N="金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水"
def gz(j):return S[j%10]+B[j%12]
def idx(s):return next(i for i in range(60) if gz(i)==s)
def ny(j):return N[(j%60)//2]
def pillar(y,b):return next(j for j in range(60) if j%12==b and j%10==(2*(y%5)+2+(b-2)%12)%10)
rows=[]
for y,m,d,day,month in [(1830,8,4,"己丑","乙酉"),(1835,4,19,"戊申","辛巳"),(1849,10,28,"壬辰","丙子"),(1856,10,11,"乙未","己亥")]:
 c=KoreanLunarCalendar(); assert c.setLunarDate(y,m,d,False)
 jd=swe.julday(c.solarYear,c.solarMonth,c.solarDay,0)
 lons=[swe.calc_ut(jd+h/24,swe.SUN,swe.FLG_MOSEPH)[0][0] for h in [-126.98/15,12-126.98/15,24-126.98/15]]
 branches=[(int((l-315)%360//30)+2)%12 for l in lons]
 j=(math.floor(jd+0.5)+49)%60
 a=(y-1984)%60
 rows.append(dict(year=y,lunar=[m,d],solar=c.SolarIsoFormat(),day=gz(j),dayMatch=gz(j)==day,longitude=[round(l,6) for l in lons],solarMonths=[gz(pillar(a,b)) for b in branches],lunarMonth=gz(pillar(a,(m+1)%12)),archiveMonth=month))
M="子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬"
normal={m:e for e,ms in [('水','亥壬子癸'),('木','寅甲卯乙巽'),('火','巳丙午丁'),('金','申庚酉辛乾'),('土','辰未戌丑坤艮')] for m in ms}
hong={m:e for e,ms in [('水','甲寅辰巽戌子辛申'),('火','午壬丙乙'),('木','卯艮巳'),('金','乾亥酉丁'),('土','丑癸坤庚未')] for m in ms}
double={m:"水金火木"[((i+1)//2)%4] for i,m in enumerate(M)}
grave={'水':4,'土':4,'木':7,'火':10,'金':1}
def move(y,m,after=False):return (12*((y+(after and hong[m]=='金'))%5)+grave[hong[m]])%60
expected=[["木","火","土","金"],["金","土","木","水"],["水","木","金","火"],["火","金","水","土"],["土","水","火","木"]]
calc=[[ny(move(y,m)) for m in "子午卯酉"] for y in range(5)]
pal=[[M[(3*i+j-1)%24] for j in range(3)] for i in range(8)]
out=dict(versions=[md.version("korean_lunar_calendar"),swe.version],dates=rows,spatial=dict(normalHong=sum(normal[m]==hong[m] for m in M),normalDouble=sum(normal[m]==double[m] for m in M),hongDouble=sum(hong[m]==double[m] for m in M),samePalaceHong=[len(set(hong[m] for m in ms)) for ms in pal],rows=[[m,normal[m],double[m],hong[m],B[grave[hong[m]]]] for m in M],distinctHongGraves=len(set(grave.values()))),move=dict(table=calc,expected=expected,match=sum(a==b for x,y in zip(calc,expected) for a,b in zip(x,y)),winterChanges=sum(move(y,m)!=move(y,m,True) for y in range(60) for m in M),domain=60*24,example=[gz(move(0,'乾')),gz(move(0,'乾',True))],renling=[{'mountain':m,'normal':normal[m],'hong':hong[m],'grave':B[grave[hong[m]]],'pillar':gz(move(idx('乙未'),m)),'nayin':ny(move(idx('乙未'),m))} for m in '甲乙']))
archive=[(1830,'酉','丁丑','丁丑'),(1835,'甲','庚辰','癸未'),(1835,'乙','丙戌','癸未'),(1849,'酉','乙丑','乙丑'),(1856,'子','壬辰','壬辰'),(1864,'子','戊辰','戊辰')]
def luck(y,m,mp):
 return gz(12*((y-1984)%5)+grave[mp[m]])
aout=[dict(year=y,mountain=m,hong=luck(y,m,hong),normal=luck(y,m,normal),archiveHong=h,archiveNormal=p) for y,m,h,p in archive]
out["archive"]=aout
assert all(x["dayMatch"] and all(t==x["archiveMonth"] for t in x["solarMonths"]) for x in rows)
assert sum(x["archiveMonth"]==x["lunarMonth"] for x in rows)==3
assert out["move"]["match"]==20 and all(x["hong"]==x["archiveHong"] and x["normal"]==x["archiveNormal"] for x in aout)
print(json.dumps(out,ensure_ascii=False,separators=(',',':')))
