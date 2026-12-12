import json
import swisseph as s

# Conditional calendar from IR105; no fitted date shift.
base=s.julday(1094,1,19,0,s.JUL_CAL)
starts=[0,30,59,89]
flags=s.FLG_MOSEPH|s.FLG_SPEED

def t(m,d): return base+starts[m-1]+d-1+5/24

def speed(p,x): return s.calc_ut(x,p,flags)[0][3]

rows=[]
for name,p,start,end,before,after,zheng,xuan in [
    ('木',s.JUPITER,(3,5),(4,3),1,-1,26,25),
    ('土',s.SATURN,(2,19),(3,28),-1,1,36,36)]:
    a,b=t(*start),t(*end)
    # Station root with prescribed direction within recorded transition interval.
    assert speed(p,a)*before>0 and speed(p,b)*after>0
    lo,hi=a,b
    for _ in range(45):
        m=(lo+hi)/2
        if speed(p,m)*before>0: lo=m
        else: hi=m
    root=(lo+hi)/2
    datespan=round(b-a)
    rows.append(dict(planet=name,span_days=datespan,root_offset_days=round(root-a,6),root_before_next_days=round(b-root,6),speed_start=round(speed(p,a),9),speed_end=round(speed(p,b),9),point_matches_day=0,interval_contains_root=a<=root<b,models={k:dict(nominal_days=n,residual_days=datespan-n,root_in_nominal_window=0<=root-a<n) for k,n in [('Zhengyuan',zheng),('Xuanming',xuan)]}))
assert all(r['interval_contains_root'] for r in rows)
print(json.dumps(dict(version=s.version,scope='editorial X37 labels, conditional local noon UT+7; stage duration comparison, not native ephemeris',rows=rows),ensure_ascii=False,indent=2))
