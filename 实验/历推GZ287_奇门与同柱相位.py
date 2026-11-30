# Python 3 / pyswisseph 2.10.03. Fixed UT 0; proleptic Gregorian.
import swisseph as s, datetime as dt, collections
flags=s.FLG_MOSEPH|s.FLG_SPEED
P=[s.SUN,s.MOON,s.MERCURY,s.VENUS,s.MARS,s.JUPITER,s.SATURN]
B=[1,2,3,8,9,1,3,4,5,4,5,6,9,8,7,2,1,9,7,6,5,6,5,4]
def wrap(n): return (n-1)%9+1
def jd(d): return s.julday(d.year,d.month,d.day,0)
def lon(j,p=s.SUN): return s.calc_ut(j,p,flags)[0][0]
def term(l): return int(((l-270)%360)//15)
def day(j): return (int(j+.5)+49)%60
def sy(d,l): return d.year-int(d.month<=2 and 270<=l<315)
def key(d,j,l): return (sy(d,l)%60,int(((l-315)%360)//30),day(j))
def q(t,u): return (t//12,wrap(B[t]+(-3 if t<12 else 3)*u))
def white(y): return wrap(1-(y-1864))
def dist(a,b): return abs((a-b+180)%360-180)
def test(d,e):
 j,k=jd(d),jd(e); a,b=lon(j),lon(k)
 assert key(d,j,a)==key(e,k,b)
 u=day(j)%15//5
 return (str(d),str(e),term(a),term(b),q(term(a),u),q(term(b),u),white(sy(d,a)),white(sy(e,b)),[round(dist(lon(j,p),lon(k,p)),3) for p in P])
print(s.version,collections.Counter(q(t,u) for t in range(24) for u in range(3)))
for i,y in enumerate(range(1904,2005,10)):
 d=dt.date(y,2+i%10,25);print(test(d,d+dt.timedelta(days=21900)))
C=collections.Counter()
for y in range(1904,2005,10):
 d=dt.date(y,1,1)
 while d.year==y:
  e=d+dt.timedelta(days=21900);j,k=jd(d),jd(e);a,b=lon(j),lon(k)
  if key(d,j,a)==key(e,k,b):
   t,v=term(a),term(b);u=day(j)%15//5
   C['pairs']+=1;C['same_term']+=t==v;C['same_q']+=q(t,u)==q(v,u);C['same_yearwhite']+=white(sy(d,a))==white(sy(e,b))
  d+=dt.timedelta(days=1)
print(C)
d=dt.date(1304,5,25);print(test(d,d+dt.timedelta(days=262980)))
F=0;leaps=[];errors=[]
for k in range(1,481):
 F+=15;A=k*365.25/24
 if k%12==0 and A-F>=9: leaps.append(k);F+=15
 errors.append(A-F)
print(leaps,F,min(errors),max(errors))
