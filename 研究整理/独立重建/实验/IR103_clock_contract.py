"""IR103: source-based arithmetic identities, NOT historical epoch calibration."""
from fractions import Fraction as F
from collections import Counter
from math import lcm
import json

# Ming shi 37: n denotes elapsed years after applying the source's minus-one.
# Raw quotient-derived weekday, before ambiguous additional leap adjustment.
def solar(n): return 365*n+(31*n+15)//128

def lunar(n): return 354*n+(11*n+194)//30-194//30

def sraw(n): return ((159*n+15)//128+5)%7

def lraw(n): return ((131*n+194)//30)%7

rows=[]
for n in range(0,129):
    rows.append(dict(n=n, solar_elapsed=solar(n), lunar_elapsed=lunar(n), gap=solar(n)-lunar(n), solar_phase=sraw(n), lunar_phase=lraw(n)))
assert all((r['solar_phase']-sraw(0))%7==r['solar_elapsed']%7 and (r['lunar_phase']-lraw(0))%7==r['lunar_elapsed']%7 for r in rows)
assert solar(128)==46751 and lunar(30)==10631
# Deliberately wrong: equal year number = equal day, rephase initial offsets.
wrong_year_hist=Counter(r['gap']%7 for r in rows)
# Same elapsed physical/civil-day coordinate, synthetic common zero. Invert labels.
def inverse(f,d):
    lo,hi=0,d+1
    while hi-lo>1:
        m=(lo+hi)//2
        if f(m)<=d:lo=m
        else:hi=m
    return lo,d-f(lo)
count=0
for d in range(solar(128)):
    sy,sd=inverse(solar,d); ly,ld=inverse(lunar,d)
    a=(sraw(sy)-sraw(0)+sd)%7
    b=(lraw(ly)-lraw(0)+ld)%7
    assert solar(sy)+sd==lunar(ly)+ld==d
    count+=a==b==d%7
assert count==46751
# Jiu zhi: 11 missing lunar days per 703 nominal lunar days; mean solar 12/900 removal.
# Floors with frozen synthetic zero phase; source constant text is ambiguous.
# Do NOT equate mean angular rank with actual calendar marked mo day.
N=692
solar_rank=lambda d: (74*d)//75
lunar_rank=lambda d: (703*d)//692
ranks=[dict(d=d,solar=solar_rank(d),lunar=lunar_rank(d)) for d in range(N+1)]
steps={k:dict(sorted(Counter(b[k]-a[k] for a,b in zip(ranks,ranks[1:])).items())) for k in ('solar','lunar')}
def scores(k,period):
    return [sum((r[k]+phase-r['d'])%period==0 for r in ranks) for phase in range(period)]
phase_scores={k:{str(p):{'zero':scores(k,p)[0],'best_any_offset':max(scores(k,p))} for p in (7,60)} for k in ('solar','lunar')}
assert steps['solar']=={0:10,1:682} and steps['lunar']=={1:681,2:11}
# Only a finite symbolic cycle, not a full physical epoch. Exact model phase recurrence
# for hypothetical independent 128/30-year cycle blocks; not the source's 1941-year statement.
result=dict(scope='source quotient identities and synthetic common-day controls; no historical epoch or phase fitted',ming=dict(solar_128_days=solar(128),lunar_30_days=lunar(30),raw_initial_phases=[sraw(0),lraw(0)],normalized_year_start_checks=len(rows),same_day_checks=count,wrong_equal_year_number=wrong_year_hist,examples=[rows[i] for i in (0,1,19,30,128)]),jiuzhi=dict(day_interval=N,steps=steps,end=ranks[-1],phase_scores=phase_scores,symbolic_period=lcm(7,60,28)))
print(json.dumps(result,ensure_ascii=False,indent=2,sort_keys=True))
