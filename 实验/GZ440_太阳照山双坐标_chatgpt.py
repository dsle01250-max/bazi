import math, json, swisseph as swe
from korean_lunar_calendar import KoreanLunarCalendar
M="子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬"
B="子丑寅卯辰巳午未申酉戌亥"
def dist(a,b):return abs((a-b+180)%360-180)
def lab(a):return M[int((a+7.5)%360//15)]
def branchrel(g,b):return {0:"同宫",6:"对宫",4:"山三合",8:"山三合",2:"向三合",10:"向三合"}.get((g-b)%12,"其他")
def point(jd):
    lon=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH)[0][0]
    eq=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)[0][:3]
    az,alt,_=swe.azalt(jd,swe.EQU2HOR,(126.98,37.56,0),0,10,eq)
    return lon,(az+180)%360,alt
def run():
    table="戌辛酉庚申坤未丁午丙巳巽辰乙卯甲寅艮丑癸子壬亥乾"
    rows=[]
    for y,m,d,h,s,tag in [(1830,8,4,0,"酉","三合"),(1835,4,26,16,"甲","照坐"),(1835,4,19,6,"乙",None)]:
        c=KoreanLunarCalendar();assert c.setLunarDate(y,m,d,False)
        jd=swe.julday(c.solarYear,c.solarMonth,c.solarDay,h-126.98/15)
        pts=[point(jd+(k-60)/1440) for k in range(121)]
        lon,az,alt=pts[60]; sit=M.index(s)*15
        z=(300-lon)%360; sec=M[(20-int(lon//15))%24]
        g=(10-int(lon//30))%12; sb=M.index(s)//2
        rows.append(dict(date=c.SolarIsoFormat(),h=h,sit=s,tag=tag,longitude=round(lon,6),annualExact=round(z,6),annualSector=sec,annualNearest=lab(z),monthGeneral=B[g],sitPairedBranch=B[sb],relation=branchrel(g,sb),az=round(az,6),alt=round(alt,6),azStart=round(pts[0][1],6),azEnd=round(pts[-1][1],6),altMin=round(min(p[2] for p in pts),6),altMax=round(max(p[2] for p in pts),6),visibleSit=sum(p[2]>0 and dist(p[1],sit)<=7.5 for p in pts),visibleFace=sum(p[2]>0 and dist(p[1],(sit+180)%360)<=7.5 for p in pts),visibleTrine=sum(p[2]>0 and any(dist(p[1],(sit+k)%360)<=7.5 for k in (120,240,60,300)) for p in pts),annualExactDifference=round(dist(z,sit),6)))
    phi=math.radians(39+55/60); dec=math.radians(23.5)
    def az_offset(H):return math.degrees(math.atan2(math.sin(H),math.sin(phi)*math.cos(H)-math.cos(phi)*math.tan(dec)))
    lo,hi=0,math.radians(20)
    for _ in range(70):
        mid=(lo+hi)/2
        if az_offset(mid)<7.5:lo=mid
        else:hi=mid
    H=math.degrees((lo+hi)/2)
    return dict(tableMatch=sum(table[i]==M[(20-i)%24] for i in range(24)),rows=rows,beijing=dict(latitude=39+55/60,declination=23.5,hourAngle=round(H,6),minutes=round(H*4,6),textAngle=2+26/60,textMinutes=10),notes="1-minute sampling LMT center ±1h, geometric altitude; symbolic paired branch mapping fixed to following clockwise stem, not historical universal")
o=run()
for x in o['rows']:
    i=M.index(x['sit']); g=B.index(x['monthGeneral'])
    x['doubleMountainBranch']=B[((i+1)//2)%12]
    x['doubleMountainRelation']=branchrel(g,((i+1)//2)%12)
    x['dayIndex']=(math.floor(swe.julday(*map(int,x['date'].split('-')),0)+.5)+49)%60
print(json.dumps(o,ensure_ascii=False,indent=2))
