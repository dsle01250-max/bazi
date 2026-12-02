# GZ557 consolidation of actually executed Python blocks; not independently CLI-run.
import swisseph as s
import numpy as np
from collections import Counter
flags=s.FLG_MOSEPH|s.FLG_NONUT
def lon(t):return s.calc_ut(t,s.SUN,flags)[0][0]
def month(t):return int(((lon(t)-315)%360)//30)
def idx(t):
    y,m,d,h=s.revjul(t,s.GREG_CAL)
    if m<=2 and lon(t)<315:y-=1
    return (12*(y-1984)+month(t)+2)%60
stems="甲乙丙丁戊己庚辛壬癸";branches="子丑寅卯辰巳午未申酉戌亥"
def gz(n):return stems[n%10]+branches[n%12]
print(s.version)
for y in [930,1094,1268,1588,1987,2025,2026]:
    cal=s.JUL_CAL if y<1582 else s.GREG_CAL
    ts=np.arange(s.julday(y,1,1,12,cal),s.julday(y+1,1,1,12,cal))
    print(y,len(ts),Counter((idx(t)-idx(t-300))%60 for t in ts),sum(idx(t-300)==(idx(t)-9)%60 for t in ts))
assert all(((i-9)%10,(i-9)%12)==((i+1)%10,(i+3)%12) for i in range(60))
for y in range(1288,1589,60):
    for t in np.arange(s.julday(y,1,1,12,s.JUL_CAL),s.julday(y,4,1,12,s.JUL_CAL)):
        if gz(idx(t))=="甲寅" and gz((int(t)+49)%60)=="乙丑":
            print("candidate historical example",y,s.revjul(t,s.JUL_CAL),s.revjul(t-300,s.JUL_CAL),gz(idx(t-300)),gz((int(t-300)+49)%60),lon(t),lon(t-300))
for t in [s.julday(2026,2,4,12),s.julday(2026,3,4,12),s.julday(2026,8,20,12)]:
    print("example",s.revjul(t),lon(t),gz(idx(t)),gz(idx(t)-9),s.revjul(t-300),lon(t-300),gz(idx(t-300)),gz((int(t)+49)%60))
H=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
J=[h for h in H if h!="牛"];ful=list("翼角氐心箕女室娄昴觜鬼星")
pals=list("羊牛婬蟹狮女秤蝎弓摩瓶鱼")
feet=[h for h in J[J.index("星"):]+J[:J.index("星")] for _ in range(4)]
options={h:{(i//9+4)%12 for i,v in enumerate(feet) if v==h} for h in J}
for m,h in enumerate(ful):
    opp=(11+m+6)%12
    print(m+1,h,[pals[k] for k in sorted(options[h])],pals[opp],opp in options[h])
base=feet.index("翼");ranges=[]
for m,h in enumerate(ful):
    off=(feet.index(h)-9*m)%108
    off=(off-base+54)%108-54+base
    ranges.append((off,off+4))
print("ranges",list(zip(range(1,13),ful,ranges)),max(x for x,y in ranges),min(y for x,y in ranges))
for shift in range(12):
    print("palace shift",shift,sum((11+m+6+shift)%12 in options[h] for m,h in enumerate(ful)))
scores=[sum(feet[(k+9*m)%108]==h for m,h in enumerate(ful)) for k in range(108)]
print("foot shift",max(scores),[k for k,v in enumerate(scores) if v==max(scores)],Counter(scores))
# Modern tropical solar month as control only. No ancient lunar calendar reproduction or conception claim.
# All 108 foot phases enumerated; historical calendar month definitions not assumed equal to solar months.
