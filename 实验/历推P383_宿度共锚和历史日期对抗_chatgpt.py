import swisseph as swe, numpy as np
from collections import Counter, defaultdict
from datetime import date, timedelta
from scipy.optimize import brentq
swe.set_sid_mode(swe.SIDM_LAHIRI)
n28=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
n27=[x for x in n28 if x!='牛']
a27=n27[n27.index('娄'):]+n27[:n27.index('娄')]
a28=n28[n28.index('娄'):]+n28[:n28.index('娄')]
Y=[12.87,9.56,16.4,5.48,6.27,17.95,9.59,23.47,6.9,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.5,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75]
C=365.2575
assert abs(sum(Y)-C)<1e-8
# common-Lou anchor for width-only stress test, not a historical celestial longitude.
edges=np.r_[0,np.cumsum([Y[n28.index(n)] for n in a28])]*360/C
def old_proxy(l): return a28[min(27,np.searchsorted(edges,l,side='right')-1)]
anchors=list("翼角氐心箕女室娄昴觜鬼星")
def table(m,d):return n27[(n27.index(anchors[m-1])+d-15)%27]
periods=[[(date(1987,6,26),6,False),(date(1987,7,26),6,True),(date(1987,8,24),7,False),(date(1987,9,23),8,False)],
[(date(2025,1,29),1,False),(date(2025,2,28),2,False),(date(2025,3,29),3,False),(date(2025,4,28),4,False),(date(2025,5,27),5,False),(date(2025,6,25),6,False),(date(2025,7,25),6,True),(date(2025,8,23),7,False),(date(2025,9,22),8,False),(date(2025,10,21),9,False),(date(2025,11,20),10,False),(date(2025,12,20),11,False),(date(2026,1,19),12,False),(date(2026,2,17),1,False)]]
def experiment(p):
    stats=Counter();diff=Counter();prev=None;step=Counter();per=defaultdict(Counter)
    for (dt,m,leap),(end,*_) in zip(p,p[1:]):
        for i in range((end-dt).days):
            day=dt+timedelta(days=i)
            J=int(swe.julday(day.year,day.month,day.day,12))
            # conditional H index=angle-zero; not an independently verified historic day-label.
            dc=n28[(J+11)%28]
            for h in range(12):
                t=swe.julday(day.year,day.month,day.day,2*h)-8/24
                l=swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH|swe.FLG_SIDEREAL)[0][0]
                x=a27[int(l//(360/27))];y=old_proxy(l)
                s=stats;s['n']+=1
                s['27=28proxy']+=x==y;s['牛proxy']+=y=='牛';s['27=28day']+=x==dc
                for pol,mm in [('same',m),('next',m+int(leap)),('half',m+int(leap and i>=15))]:
                    z=table(mm,i+1)
                    s[pol]+=z==x;s['table_proxy_'+pol]+=z==y;s['table_day_'+pol]+=z==dc
                    if pol=='same':diff[(n27.index(z)-n27.index(x))%27]+=1
                    if leap:per[pol]['n']+=1;per[pol]['match']+=z==x
                if h==6:
                    if prev is not None:step[(a27.index(x)-a27.index(prev))%27]+=1
                    prev=x
    return dict(stats),dict(diff),dict(step),dict(per)
print(swe.version)
for p in periods: print(experiment(p))
equal=np.arange(28)*360/27
all_edges=sorted(set(list(equal)+list(edges)))
over=Counter()
for a,b in zip(all_edges,all_edges[1:]):
    if b-a<1e-9:continue
    l=(a+b)/2
    if l>=360:continue
    x=a27[int(l//(360/27))];y=old_proxy(l)
    over['same' if x==y else 'different']+=b-a
    if y=='牛':over['牛']+=b-a
print('overlap',over)
stems="甲乙丙丁戊己庚辛壬癸";bs="子丑寅卯辰巳午未申酉戌亥";week="一二三四五六日"
def pair(q):return stems[q%10]+bs[q%12]
for cal in [swe.JUL_CAL,swe.GREG_CAL]:
    J=int(swe.julday(1113,1,15,12,cal))
    t=swe.julday(1113,1,15,2,cal)-9/24
    print(cal,J,pair((J+49)%60),week[J%7],swe.revjul(J-165428,swe.JUL_CAL),swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0][0])
for day in [14,15]:
    t=swe.julday(1113,1,day,2,swe.JUL_CAL)-9/24
    J=int(swe.julday(1113,1,day,12,swe.JUL_CAL))
    l=swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH)[0][0]
    ls=swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH|swe.FLG_SIDEREAL)[0][0]
    sun=swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0]
    print(day,J,pair((J+49)%60),week[J%7],swe.revjul(J,swe.GREG_CAL),sun,l,ls,a27[int(ls//(360/27))],swe.revjul(J-165428,swe.JUL_CAL),swe.revjul(J-165428+1,swe.JUL_CAL),table(12,25))
def sun(j):return swe.calc_ut(j,swe.SUN,swe.FLG_MOSEPH)[0][0]
r=brentq(lambda j:(sun(j)-330+180)%360-180,swe.julday(660,2,10,0,swe.JUL_CAL),swe.julday(660,2,25,0,swe.JUL_CAL),xtol=1e-9)
print('660 rainwater',swe.revjul(r,swe.JUL_CAL),swe.revjul(r+8/24,swe.JUL_CAL))
