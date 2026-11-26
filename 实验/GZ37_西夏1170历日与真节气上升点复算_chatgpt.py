import swisseph as s
import math
def lon(j,p): return s.calc_ut(j,p,s.FLG_MOSEPH)[0][0]
def wrap(x): return (x+180)%360-180
def root(a,b,f):
    assert f(a)*f(b)<0
    for _ in range(60):
        m=(a+b)/2
        if f(a)*f(m)<=0: b=m
        else: a=m
    return (a+b)/2
days=[(d,s.julday(1170,10,d,12,s.JUL_CAL)) for d in range(15,32) if (int(s.julday(1170,10,d,12,s.JUL_CAL))+49)%60==30]
assert days==[(28,2148701.0)]
j=s.julday(1170,10,28,0,s.JUL_CAL)
new=root(j-18,j-14,lambda x:wrap(lon(x,s.MOON)-lon(x,s.SUN)))
li=root(j,j+5,lambda x:wrap(lon(x,s.SUN)-225))
print(s.version,days,s.revjul(j,s.GREG_CAL),new,s.revjul(new,s.JUL_CAL),li,s.revjul(li,s.JUL_CAL))
ps=[s.SUN,s.MOON,s.MERCURY,s.VENUS,s.MARS,s.JUPITER,s.SATURN,s.MEAN_NODE,s.TRUE_NODE,s.MEAN_APOG]
s.set_sid_mode(s.SIDM_LAHIRI)
for off in [7,8]:
    for h in [7,8,9]:
        t=j+(h-off)/24
        print(off,h,li-t,(li-t)*365.2422/3,s.get_ayanamsa_ut(t),[round(lon(t,p),4) for p in ps])
roots=[]
for i in range(-330,90):
    a=j+i;b=a+1
    fa=wrap(lon(a,s.MOON)-lon(a,s.SUN));fb=wrap(lon(b,s.MOON)-lon(b,s.SUN))
    if fa<0<=fb and fb-fa<30: roots.append(root(a,b,lambda x:wrap(lon(x,s.MOON)-lon(x,s.SUN))))
for k,x in enumerate(roots):
    print(k,s.revjul(x+8/24,s.JUL_CAL)[:3],round(lon(x,s.SUN),2),round(lon(roots[k+1],s.SUN),2) if k+1<len(roots) else None)
for label,lat,long in [('黑水城代理',41.76,101.14),('兴庆府代理',38.47,106.27),('长安代理',34.26,108.94)]:
    for h in (7,8,9):
        t=j+(h-long/15)/24
        asc=s.houses_ex(t,lat,long,b'W')[1][0]
        print(label,h,round(asc,4),(10-int(asc//30))%12,round(s.azalt(t,s.ECL2HOR,(long,lat,0),0,0,s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][:3])[1],3))
