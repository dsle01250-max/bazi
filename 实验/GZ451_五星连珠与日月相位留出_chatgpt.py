import math,json,swisseph as s
P=[s.MERCURY,s.VENUS,s.MARS,s.JUPITER,s.SATURN]
B="戌酉申未午巳辰卯寅丑子亥"
s.set_sid_mode(s.SIDM_LAHIRI)
def jd(y,m,d):return s.julday(y,m,d,0,s.JUL_CAL)-1/3
def pos(j,p,flags=0):return s.calc_ut(j,p,s.FLG_MOSEPH|s.FLG_NONUT|flags)[0][0]
def diff(a,b):return (a-b+180)%360-180
def span(l):
 a=sorted(l);return 360-max([b-a for a,b in zip(a,a[1:])]+[a[0]+360-a[-1]])
def labels(l,offset=0):return "".join(B[int((x-offset)%360//30)] for x in l)
def precess(ra,dec,j):
 T=-2.56;t=(j-(2451545-256*365.25))/36525
 zeta=math.radians(((2306.2181+1.39656*T-.000139*T*T)*t+(.30188-.000344*T)*t*t+.017998*t**3)/3600)
 z=math.radians(((2306.2181+1.39656*T-.000139*T*T)*t+(1.09468+.000066*T)*t*t+.018203*t**3)/3600)
 th=math.radians(((2004.3109-.85330*T-.000217*T*T)*t-(.42665+.000217*T)*t*t-.041833*t**3)/3600)
 a,d=map(math.radians,[ra,dec]);A=math.cos(d)*math.sin(a+zeta);C=math.sin(th)*math.cos(d)*math.cos(a+zeta)+math.cos(th)*math.sin(d);D=math.cos(th)*math.cos(d)*math.cos(a+zeta)-math.sin(th)*math.sin(d)
 return math.degrees(math.atan2(A,D)+z)%360,math.degrees(math.asin(C))
def point(j):
 l=[pos(j,p) for p in P];sun=pos(j,s.SUN);moon=pos(j,s.MOON)
 ra=[pos(j,p,s.FLG_EQUATORIAL) for p in P+[s.SUN,s.MOON]]
 z=precess(180.66944,-16.11861,j)[0];a=precess(197.93556,-9.81611,j)[0]
 return dict(date=list(s.revjul(j+1/3,s.JUL_CAL)),lon=l,sun=sun,moon=moon,span=span(l),seven=span(l+[sun,moon]),trop=labels(l),lahiri=labels([pos(j,p,s.FLG_SIDEREAL) for p in P]),ayanamsa=s.get_ayanamsa_ut(j),ra=ra,zhen=[z,a],zhenCount=sum(z<=x<a for x in ra),elong=[abs(diff(x,sun)) for x in l])
def scan(a,b):return [point(a+i/24) for i in range(round((b-a)*24))]
def best_shift(l,target):
 cuts=sorted(set([0,360]+[(x-30*k)%360 for x in l for k in range(12)]))
 return max(sum(a==b for a,b in zip(labels(l,(u+v)/2),target)) for u,v in zip(cuts,cuts[1:]))
a=scan(jd(1186,8,17),jd(1186,9,15));b=scan(jd(1186,9,15),jd(1186,9,16));c=scan(jd(1168,12,31),jd(1169,1,30))
d=[x for x in scan(jd(1168,12,20),jd(1169,2,5)) if 285<=x["sun"]<315]
target="申酉戌亥丑"
def stat(x):
 return dict(n=len(x),minspan=min(x,key=lambda v:v["span"]),tropicalSame=sum(len(set(v["trop"]))==1 for v in x),tropicalVirgo=sum(v["trop"]=="巳"*5 for v in x),lahiriVirgo=sum(v["lahiri"]=="巳"*5 for v in x))
def match(x):
 return dict(n=len(x),trop=max(sum(a==b for a,b in zip(v["trop"],target)) for v in x),lahiri=max(sum(a==b for a,b in zip(v["lahiri"],target)) for v in x),arbitraryShift=max(best_shift(v["lon"],target) for v in x),minMercuryVenus=min(abs(diff(v["lon"][0],v["lon"][1])) for v in x),maxMercuryVenus=max(abs(diff(v["lon"][0],v["lon"][1])) for v in x),minspan=min(v["span"] for v in x))
def lunar(y,m,d,old):
 j=jd(y,m,d);rs=[diff(pos(j+h/24,s.MOON),pos(j+h/24,s.SUN)) for h in range(24)];t=old*360/365.25
 return dict(date=[y,m,d],historicalOld=old,historicalDeg=t,modern0=rs[0],min=min(rs),max=max(rs),nearest=min(abs(v-t) for v in rs))
out=dict(version=s.version,leap7=stat(a),eighthFirst=stat(b),sevenMin=min(b,key=lambda v:v["seven"]),sevenZhenMax=max(v["zhenCount"] for v in b),records=[point(jd(1186,8,29)),point(jd(1186,8,30)),point(jd(1186,9,15))],lunar12=match(c),solarChou=match(d),moon=[lunar(1134,11,18,3),lunar(1211,1,17,2-7.25-6),lunar(1211,1,17,2-7-6)])
out["sevenZhenHours"]=sum(v["zhenCount"]==7 for v in b)
out["windows"]={}
for label,f in [('trop',lambda x:len(set(x['trop']))==1),('lahiri',lambda x:x['lahiri']=='巳'*5)]:
 z=[v['date'] for v in a if f(v)];out["windows"][label]=[z[0],z[-1],len(z)]
out["raPhase"]=[]
for y,m,day in [(1134,11,18),(1211,1,17)]:
 j=jd(y,m,day);rs=[diff(pos(j+h/24,s.MOON,s.FLG_EQUATORIAL),pos(j+h/24,s.SUN,s.FLG_EQUATORIAL)) for h in range(24)]
 out["raPhase"].append([y,rs[0],min(rs),max(rs)])
if __name__=="__main__":print(json.dumps(out,ensure_ascii=False,indent=2))
