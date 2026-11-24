import swisseph as swe, numpy as np, datetime as dt
from collections import Counter,defaultdict
from scipy.optimize import brentq
R=[12.1,9.2,16.3,5.6,6.5,19.1,10.4,25.2,7.2,11.35,8.9575,15.4,17.1,8.6,16.6,11.8,15.6,11.3,17.4,.05,11.1,33.3,2.2,13.3,6.3,17.25,18.75,17.3]
Y=[12.87,9.56,16.4,5.48,6.27,17.95,9.59,23.47,6.9,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.5,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75]
names=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
for label,v in [('赤',R),('黄',Y)]:
    C=sum(v); a=np.r_[0,np.cumsum(v)]
    assert abs(C-365.2575)<1e-8
    x=a[7]+19;y=a[25]+1;z=(x+C/2)%C;i=np.searchsorted(a,z,side='right')-1
    print(label,C,x,y,(y-x)%C,(y-x)%C-C/2,names[i],z-a[i],((y-x)%C-C/2)*360/C)
print(swe.version)
start=dt.date(1987,6,26); end=dt.date(1987,9,23)
leap=dt.date(1987,7,26); nxt=dt.date(1987,8,24)
counts=defaultdict(Counter); sets=defaultdict(set)
examples=[]
def sg(x):return int(x%360//30)
def moonsun(t):
    return [swe.calc_ut(t,b,swe.FLG_MOSEPH)[0][0] for b in [swe.SUN,swe.MOON]]
def mterm(s):return 1+int((s-315)%360//30)
def myuan(s):return 1+int((s-300)%360//30)
for i in range((end-start).days):
    date=start+dt.timedelta(days=i); block='regular6' if date<leap else 'leap6' if date<nxt else 'regular7'
    m=7 if date>=nxt else 6
    d=(date-(nxt if date>=nxt else leap if date>=leap else start)).days+1
    for h in range(12):
        t=swe.julday(date.year,date.month,date.day,2*h)-8/24
        s,l=moonsun(t); ss,ls=sg(s),sg(l)
        A=(ss+h-3)%12; Q=(ls+h-9)%12
        assert (Q-A)%12==(ls-ss-6)%12
        z=(4-myuan(s)-h)%12; assert A==(10-z)%12
        choices=[m,m+int(block=='leap6'),m+int(block=='leap6' and d>=16)]
        B=[(5+(x+1+h)%12)%12 for x in choices]
        for k,x in zip(['base','next','half'],B):
            counts[block][k]+=x==Q
        counts[block]['n']+=1
        counts[block]['direct']+=ls==Q
        counts[block]['term_yuan']+=mterm(s)==myuan(s)
        counts[block]['term_base']+=mterm(s)==m
        counts[block]['yuan_base']+=myuan(s)==m
        sets[(block,h)].add(Q)
        if h==3 and date in [start,leap,dt.date(1987,8,9),nxt,dt.date(1987,8,23)]:
            examples.append((str(date),d,round(s,3),round(l,3),Q,B,mterm(s),myuan(s)))
print('counts',dict(counts))
print('sets',{b:sorted(len(sets[b,h]) for h in range(12)) for b in counts})
print('examples',examples)
for mo,da,angle in [(8,8,135),(8,24,150),(9,8,165)]:
    jd=swe.julday(1987,mo,da,0)-8/24
    root=brentq(lambda t:(moonsun(t)[0]-angle+180)%360-180,jd-1,jd+2,xtol=1e-9)
    print(angle,swe.revjul(root+8/24),[(mterm(moonsun(root+x/86400)[0]),myuan(moonsun(root+x/86400)[0])) for x in [-1,1]])
