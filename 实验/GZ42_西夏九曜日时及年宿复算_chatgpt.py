import swisseph as s
import math
import numpy as np
names="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"
dates={5:(6,6),6:(7,5),7:(8,4),8:(9,2),9:(10,1),10:(10,31),11:(11,29),12:(12,29)}
rows={'日':[(5,7,14),(6,18,12),(7,16,10),(8,20,8),(9,23,6),(10,22,4),(11,25,2),(12,17,0)],'木':[(6,20,16)],'火':[(5,8,10),(6,7,10),(7,28,8)],'土':[(5,15,16),(6,27,14),(8,3,12),(9,3,10)],'金':[(5,2,16),(5,6,14),(7,7,14),(7,27,12),(8,13,6),(10,16,22)],'水':[(7,12,18),(7,26,8)]}
plan={'日':s.SUN,'木':s.JUPITER,'火':s.MARS,'土':s.SATURN,'金':s.VENUS,'水':s.MERCURY}
# 月5是残表最右无标题列的条件归属；排除十月火廿癸及八月金一辰二歧读。
def jd(m,d,h):return s.julday(1171,*dates[m],0,s.JUL_CAL)+d-1+(h-8)/24
wrap=lambda x:(x+15)%30-15
out=[]
for p,rr in rows.items():
    for m,d,h in rr:
        t=jd(m,d,h)
        lon,lat,_,speed,*_=s.calc_ut(t,plan[p],s.FLG_MOSEPH|s.FLG_SPEED)[0]
        ra=s.calc_ut(t,plan[p],s.FLG_MOSEPH|s.FLG_EQUATORIAL)[0][0]
        eps=s.calc_ut(t,s.ECL_NUT)[0][0]
        polar=math.degrees(math.atan2(math.sin(math.radians(ra))/math.cos(math.radians(eps)),math.cos(math.radians(ra))))%360
        out.append((p,m,d,h,lon,speed,polar))
        print(out[-1])
for subset in [out,[r for r in out if r[1]>=6]]:
    for col in [4,6]:
        shifts=np.arange(0,30,.01)
        err=[np.mean([wrap(r[col]-v)**2 for r in subset]) for v in shifts]
        i=np.argmin(err)
        print(len(subset),col,math.sqrt(err[0]),shifts[i],math.sqrt(err[i]))
for p in plan:
    rr=[r for r in out if r[0]==p]
    print(p,len(rr),math.sqrt(np.mean([wrap(r[4])**2 for r in rr])))
for p,m,d1,h1,d2,h2 in [('金',5,2,16,6,14),('金',7,7,14,27,12),('水',7,12,18,26,8)]:
    a,b=jd(m,d1,h1),jd(m,d2,h2)
    v=[s.calc_ut(a+(b-a)*k/1000,plan[p],s.FLG_MOSEPH|s.FLG_SPEED)[0][0] for k in range(1001)]
    print(p,m,v[0],v[-1],min(v),max(v),all(x<=y for x,y in zip(v,v[1:])),all(x>=y for x,y in zip(v,v[1:])))
for y,mo,da,target in [(1129,1,22,'柳'),(1133,2,7,'轸')]:
    j=int(s.julday(y,mo,da,12,s.JUL_CAL))
    h=names[(y-1504+6)%28]
    print(y,j,names[(j+11)%28],names[(j+10)%28],names[(j+12)%28],h,target)
    assert h==target
for y in [1129,1133,1170,1171,1504,1549,1553]:print(y,names[(y+14)%28])
j=2148701
assert (j+49)%60==30 and (j+11)%28==20 and j%7==2
print('5722 corrected weekday','月火水木金土日'[j%7],names[(j+11)%28])
