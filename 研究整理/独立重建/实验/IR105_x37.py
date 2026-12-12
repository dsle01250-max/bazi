from fractions import Fraction as F
from math import floor
from itertools import accumulate
import json

def jdn(y,m,d):
    a=(14-m)//12; yy=y+4800-a; mm=m+12*a-3
    return d+(153*mm+2)//5+365*yy+yy//4-32083

S='甲乙丙丁戊己庚辛壬癸'; B='子丑寅卯辰巳午未申酉戌亥'
H='角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸'
Y=F('365.245'); zero=1962168; base=jdn(1094,1,19)
starts=[base+i for i in (0,30,59,89)]
months=[]
for i,(d,g,h) in enumerate(zip(starts,['癸酉','癸卯','壬申','壬寅'],'斗女虚室'),1):
    k=(d+49)%60
    months.append(dict(month=i,jdn=d,observed_gz=g,predicted_gz=S[k%10]+B[k%12],observed_lodge=h,predicted_lodge=H[(H.index('虚')+d-2180051)%28],source='first month photo; later months editorial reconstruction'))
assert base-zero==158492 and all(r['predicted_gz']==r['observed_gz'] and r['predicted_lodge']==r['observed_lodge'] for r in months)
events=[('春分',2,2,27,None),('清明',3,3,14,(5,7)),('谷雨',4,3,29,None),('立夏候选',5,4,14,(15,17))]
models={'counter_zero':F(zero),'lunar_first':F(zero+1),'nominal_rain':F(1962171),'solar_raw':F('1962170.8515'),'solar_emended':F('1962170.8535')}
results={}
for name,E in models.items():
    rows=[]; lower=[]; upper=[]
    for label,n,m,d,hours in events:
        target=starts[m-1]+d-1; p=E+434*Y+n*Y/24
        lo=F(target); hi=lo+1
        if hours: lo+=F(hours[0],24); hi=F(target)+F(hours[1],24)
        lower.append(lo-p); upper.append(hi-p)
        rows.append(dict(event=label,observed_day=target,predicted_day=floor(p),predicted_local_coordinate=float(p),residual_days=floor(p)-target,shift_range_hours=[float((lo-p)*24),float((hi-p)*24)]))
    results[name]=dict(rows=rows,strict_date_matches=sum(r['residual_days']==0 for r in rows[:3]),including_inferred_matches=sum(r['residual_days']==0 for r in rows),common_shift_range_hours=[float(max(lower)*24),float(min(upper)*24)],common_shift_feasible=max(lower)<min(upper))
assert results['solar_emended']['strict_date_matches']==1
print(json.dumps(dict(scope='X37 photograph and editorial reconstruction; fixed IR078/077/104 anchors; local day labels not UT',accumulated_days=base-zero,months=months,solar=results),ensure_ascii=False,indent=2))
