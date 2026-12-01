import swisseph as s,math,json,collections
from itertools import product
S="甲乙丙丁戊己庚辛壬癸"; B="子丑寅卯辰巳午未申酉戌亥"
def gz(j):return S[(j+49)%10]+B[(j+49)%12]
def pal(l):return (10-int((l%360)//30))%12
def gg(i):return B[i%12]
def calc(y,m,d,lat,lon,t):
    jd=s.julday(y,m,d,t-lon/15,s.JUL_CAL)
    for _ in range(4):jd=s.julday(y,m,d,t-lon/15-s.time_equ(jd)*24,s.JUL_CAL)
    sun=s.calc_ut(jd,s.SUN,s.FLG_MOSEPH)[0][0]
    moon=s.calc_ut(jd,s.MOON,s.FLG_MOSEPH)[0][0]
    asc=s.houses_ex(jd,lat,lon,b'P')[1][0]
    return dict(t=t,jd=jd,sun=sun,moon=moon,asc=asc,sunpal=gg(pal(sun)),moonpal=gg(pal(moon)),ascpal=gg(pal(asc)),descpal=gg(pal(asc+180)))
edges=[302.32393585347324,332.5946571938975,4.8212151701197286,36.596464138313365,66.18918708034744,94.08075398862445,122.32684339130606,152.58751155007087,184.81594217777865,216.59730190345167,246.1815486334983,274.07124289028974]
def hist(l,y):
    a=sorted(((x+(y-1280)*51/3600)%360,(-i)%12) for i,x in enumerate(edges))
    return next((j for v,j in reversed(a) if v<=l%360),a[-1][1])
cases=[dict(name="P4071",y=930,m=10,d=3,lat=40.14,lon=94.66,h=8,month=9,sourceSun="辰",sourceMoon="巳",sourceM="卯",sourceS="酉"),
       dict(name="Japan1113_Julian14",y=1113,m=1,d=14,lat=35.01,lon=135.77,h=1,month=12,sourceSun="丑",sourceMoon="寅",sourceM="卯",sourceS=None),
       dict(name="Japan1113_Julian15",y=1113,m=1,d=15,lat=35.01,lon=135.77,h=1,month=12,sourceSun="丑",sourceMoon="寅",sourceM="卯",sourceS=None)]
for a in cases:
    y,m,d,lat,lon,h=[a[k] for k in ['y','m','d','lat','lon','h']]
    a['jdn']=int(s.julday(y,m,d,12,s.JUL_CAL));a['dayGz']=gz(a['jdn']);a['weekdayIndexMon0']=a['jdn']%7
    a['sample']=[calc(y,m,d,lat,lon,t) for t in [2*h-1,2*h,2*h+1]]
    a['minuteCounts']=dict(collections.Counter(calc(y,m,d,lat,lon,2*h-1+(k+.5)/60)['ascpal'] for k in range(120)))
    q=a['sample'][1];m=a['month'];j=pal(q['sun']);k=pal(q['moon']);sj=hist(q['sun'],y);sk=hist(q['moon'],y)
    a['models']=dict(Jhistoric=gg(sj),Khistoric=gg(sk),historicAsc=gg(hist(q['asc'],y)),rotSun=gg(j+3-h),rotHistorical=gg(sj+3-h),sunSourceRot=gg(B.index(a['sourceSun'])+3-h),bodyOpp=gg(j+3-h+6),moonBody=gg(k),moonReverse=gg(k+h-9),moonReverseHistoric=gg(sk+h-9),sourceMoonReverse=gg(B.index(a['sourceMoon'])+h-9),ziweiM=gg(m+1-h),ziweiS=gg(m+1+h),baziRaw=gg(4-m-h))
r=[(m,h,(4-m-h)%12,(m+1-h)%12,(m+1+h)%12) for m,h in product(range(1,13),range(12))]
algebra=dict(n=len(r),reflected=sum(a==(5-sb)%12 for m,h,a,zm,sb in r),rawSameBody=sum(a==sb for m,h,a,zm,sb in r),rawSameMing=sum(a==zm for m,h,a,zm,sb in r),monthDiff=[(d,sum((4-m-h)%12==(5-((m+d+1+h)%12))%12 for m,h in product(range(1,13),range(12)))) for d in range(12)],body=dict(n=1728,opp=sum((k+h-9)%12==(j+3-h+6)%12 for j,k,h in product(range(12),repeat=3)),moon=sum((k+h-9)%12==k for j,k,h in product(range(12),repeat=3)),same=sum((k+h-9)%12==(j+3-h)%12 for j,k,h in product(range(12),repeat=3))))
print(json.dumps(dict(version=s.version,cases=cases,algebra=algebra),ensure_ascii=False,indent=2))
