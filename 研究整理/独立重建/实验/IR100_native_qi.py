# IR100: exact rational qi / mean conjunction; not official calendar reconstruction.
from fractions import Fraction as F
import swisseph as s
import json
def jdn(y,m,d):return int(s.julday(y,m,d,0,s.JUL_CAL)+.5)
def date(x):return list(s.revjul(float(x),s.JUL_CAL))
def sex(x):return (int(x+F(1,2))+49)%60
def run(name,epoch,n,y,den,p):
    n+=930-epoch
    w=F(n*y,den); q=w//1
    anchor=jdn(929,12,21)
    delta=(q-(anchor+49)+30)%60-30
    winter=F(anchor+delta)-F(1,2)+(w%1)
    cold=winter+19*F(y,den*24)
    mean=winter-F(n*y%p,den)+10*F(p,den)
    result=dict(name=name,year_count=n,year_days=str(F(y,den)),winter=date(winter),winter_day_index=q%60,cold=date(cold),mean_moon=date(mean),mean_moon_index=sex(mean),source_new_moon_index=57,mean_moon_civil_match=sex(mean)==57,birth_lunar_day=jdn(930,10,3)-int(mean+F(1,2))+1,soil_offset_days=float(F(y,den*30)),soil_duration_days=float(F(y,den*20)))
    if name=='宣明':result['corrected_qi_limit']=date(cold+F(19800,den))
    assert sex(winter)==q%60
    return result
rows=[run('宣明',822,7070138,3068055,8400,248057),run('崇玄',892,53947308,4930801,13500,398663)]
birth=s.julday(930,10,3,9,s.JUL_CAL)
a,b=birth,birth+1
for _ in range(42):
    m=(a+b)/2
    if s.calc_ut(m,s.SUN,s.FLG_MOSEPH)[0][0]<195:a=m
    else:b=m
out=dict(rows=rows,source_birth_day_index=sex(F(jdn(930,10,3))-F(1,2)),modern=dict(version=s.version,sun=s.calc_ut(birth,s.SUN,s.FLG_MOSEPH)[0][0],cold_ut=date((a+b)/2),hours_after_birth=((a+b)/2-birth)*24))
assert out['source_birth_day_index']==5 and all(r['mean_moon_civil_match'] for r in rows)
print(json.dumps(out,ensure_ascii=False,indent=2))
