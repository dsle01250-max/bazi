import json, math
from fractions import Fraction as F
import swisseph as s

def j(y,m,d): return int(s.julday(y,m,d,0,s.JUL_CAL)+.5)
def fmt(x, cal=s.JUL_CAL):
    y,m,d,h=s.revjul(float(x)-.5,cal)
    return f'{y:04d}-{m:02d}-{d:02d} {h:09.6f}h'
def gz(d):
    k=(int(d)+49)%60
    return '甲乙丙丁戊己庚辛壬癸'[k%10]+'子丑寅卯辰巳午未申酉戌亥'[k%12]
def root(angle, y,m,d):
    lo=s.julday(y,m,d,0,s.JUL_CAL); hi=lo+15
    def v(t): return (s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]-angle+180)%360-180
    assert v(lo)<0<v(hi)
    for _ in range(45):
        mid=(lo+hi)/2
        if v(mid)<0: lo=mid
        else: hi=mid
    return (lo+hi)/2+.5+7/24
# Song/Jin calendar table is a proxy for the unknown Western Xia civil calendar.
b=j(1170,10,12)+16; ny=[j(1171,2,7),j(1172,1,27),j(1173,1,16),j(1174,2,4),j(1175,1,25),j(1176,2,12)]
assert gz(b)=='甲午' and gz(b-16)=='戊寅'
# Qian Dao source: 1167 n=91645823, annual units 10957308/30000.
# Anchor the sexagenary day nearest expected 1169 winter solstice (Julian Dec 15), not the target age.
n=91645823+3; Y=F(10957308,30000); w=n*Y; k=math.floor(w)%60
winter_day=next(d for d in range(j(1169,12,15)-29,j(1169,12,15)+31) if (d+49)%60==k)
winter=F(winter_day)+w%1
# IR104 preserved effective rain-water origin, not independently verified in this run.
fy=F('365.245'); rain=F('1962170.8535')+510*fy
models={'Qiandao_mean':(float(winter+19*Y/24),float(winter+21*Y/24)), 'Futian_IR104_proxy':(float(rain+15*fy/24),float(rain+17*fy/24)), 'modern_true':(root(195,1170,9,28),root(225,1170,10,28)), 'civil_month_negative_control':(float(b-16),float(j(1170,11,10)))}
year_stem=(1170-4)%10
month_index=8 # Cold Dew-to-Start of Winter is the ninth solar month; civil control also ninth.
pillar='甲乙丙丁戊己庚辛壬癸'[(2*(year_stem%5)+2+month_index)%10]+'子丑寅卯辰巳午未申酉戌亥'[(2+month_index)%12]
assert pillar=='丙戌'
rows=[]
for name,(p,q) in models.items():
    hours=[]
    for h in (7,8,9):
        t=b+h/24; a=(q-t)/3
        projections={}
        for unit in (360,365.2422):
            x=t+a*unit; projections[str(unit)]={'date':fmt(x),'civil_year_age':1+sum(x>=z for z in ny)}
        hours.append({'hour':h,'gap_days':round(q-t,9),'age_index':round(a,9),'floor_plus_one':math.floor(a)+1,'ceil':math.ceil(a),'projections':projections})
    assert p<b+7/24<b+9/24<q
    rows.append({'model':name,'previous':fmt(p),'next':fmt(q),'hours':hours,'pillar':pillar})
out={'version':s.version,'scope':'conditional local civil coordinate JDN + fraction; modern UT+7; historical local day scale not recovered; projections are NOT exact traditional calendar conversion','birth':fmt(b+8/24),'birth_gregorian':fmt(b+8/24,s.GREG_CAL),'jdn':b,'day':gz(b),'hour_candidate':'戊辰','qiandao':{'n':n,'winter':fmt(winter),'winter_day_index':k,'winter_fraction':str(w%1),'year':str(Y)},'rows':rows}
print(json.dumps(out,ensure_ascii=False,indent=2))
