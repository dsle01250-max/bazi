import swisseph as swe, math
from collections import Counter,defaultdict
import datetime as dt
print(swe.version)
def na(q): return "金火木水土"[((4*((q%30)//2))%15)//3]
def B(y,b):
    s=(2*y+2+(b-2)%12)%10
    q=next(q for q in range(60) if q%10==s and q%12==b)
    return dict(水=2,木=3,金=4,土=5,火=6)[na(q)]
def Z(k,d):
    c=(d+k-1)//k; r=c*k-d
    return (1+c+(-1)**r*r)%12
start=dt.date(1987,6,26)
starts=[start,dt.date(1987,7,26),dt.date(1987,8,24)]
per=defaultdict(Counter)
for i in range(89):
    date=start+dt.timedelta(days=i)
    j=max(j for j,t in enumerate(starts) if t<=date)
    d=(date-starts[j]).days+1
    m=6 if j<2 else 7
    for h in range(12):
        t=swe.julday(date.year,date.month,date.day,2*h)-8/24
        sun,moon=[swe.calc_ut(t,b,swe.FLG_MOSEPH)[0][0] for b in [swe.SUN,swe.MOON]]
        s=int(sun//30); l=int(moon//30)
        z=Z(B(3,(m+1-h)%12),d)
        vs=(10-(z-3)%12)%12; vm=(10-(5-z)%12)%12
        r=per[j];r['n']+=1;r['sun']+=s==vs;r['moon']+=l==vm;r['both']+=s==vs and l==vm;r['diff']+=(l-s)%12==(vm-vs)%12;r['odd']+=(l-s)%2==1
print(dict(per))
print(sum(per.values(),Counter()))
