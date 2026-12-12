import json, math
import swisseph as s
S='甲乙丙丁戊己庚辛壬癸'; B='子丑寅卯辰巳午未申酉戌亥'; E='木火土金水'
def gz(q): return S[q%10]+B[q%12]
def q(s): return next(i for i in range(60) if gz(i)==s)
def n(i): return '金火木水土'[(4*((i%30)//2)%15)//3]
def p(y,b): return next(i for i in range(60) if i%12==b and i%10==(2*(y%5)+b)%10)
def kills(a,b): return (E.index(b)-E.index(a))%5==2
# Rules from IR118 and newly read Yin Yang Bian Yi; preserve source labels.
four=['癸亥','甲子','甲申','乙亥']; ne=[n(q(x)) for x in four]
assert gz(p(q('癸亥'),0))=='壬子' # IR118 five-rat year anchor, distinct from standard month stem
assert gz(p(q('癸亥')+1,0))=='甲子'
assert gz(p(q('甲申'),11))=='乙亥'
old=p(q('癸亥'),1); new=p(q('癸亥')+1,1)
def state(i): return {'pillar':gz(i),'element':n(i),'controlling':[k for k,a in zip(['年','月','日','时'],ne) if kills(a,n(i))]}
# Modern ephemeris, proleptic Gregorian for all years; +8h fixed proxy.
def root(y,angle,m,d):
    lo=s.julday(y,m,d,0,s.GREG_CAL); hi=lo+16
    def v(t):return (s.calc_ut(t,s.SUN,s.FLG_MOSEPH)[0][0]-angle+180)%360-180
    assert v(lo)<0<v(hi)
    for _ in range(45):
        mid=(lo+hi)/2
        if v(mid)<0:lo=mid
        else:hi=mid
    return (lo+hi)/2

def date(t,cal):
    y,m,d,h=s.revjul(t+8/24,cal)
    return f'{y:04}-{m:02}-{d:02} {h:08.5f}h'
rows=[]
for y in [1383,1443,1503,1563,1623,1983]:
    snow=root(y,255,12,1); ws=root(y,270,12,14); cold=root(y+1,285,1,1)
    # civil-day index JDN of local midnight, 甲申 index20
    candidates=[]
    for day in range(math.floor(snow+.5+8/24)-1,math.floor(cold+.5+8/24)+2):
        if (day+49)%60!=q('甲申'):continue
        t0=day-.5-8/24+21/24;t1=t0+2/24
        if t1<=snow or t0>=cold:continue
        candidates.append({'gregorian':date(t0,s.GREG_CAL),'julian':date(t0,s.JUL_CAL),'distance_from_solstice_hours':[round((t0-ws)*24,6),round((t1-ws)*24,6)],'solstice_policy':'after' if t0>=ws else 'before' if t1<=ws else 'straddles','minor_cold_policy':'after' if t0>=cold else 'before' if t1<=cold else 'straddles'})
    rows.append({'year':y,'great_snow':date(snow,s.GREG_CAL),'winter_solstice':date(ws,s.GREG_CAL),'minor_cold':date(cold,s.GREG_CAL),'candidates':candidates})
# 60 annual labels, 4 fixed tomb addresses. Distinguish only-gold from all reset.
changes=[]
for y in range(60):
    by={b:[n(p(y,b)),n(p(y+1,b))] for b in [1,4,7,10]}
    annual=n(y)
    def flags(mode):return [b for b,(a,c) in by.items() if kills(annual,c if mode=='all' or (mode=='gold' and b==1) else a)]
    changes.append({'year':gz(y),'old':flags('none'),'gold':flags('gold'),'all':flags('all')})
out={'scope':'modern Moshier conditional dates, no historical calendar or place; not historical event identification','version':s.version,'four':dict(zip(four,ne)),'before':state(old),'after':state(new),'years':rows,'year_flags':{'gold_vs_none':sum(r['gold']!=r['old'] for r in changes),'all_vs_gold':sum(r['all']!=r['gold'] for r in changes),'gold_vs_none_binary':sum(bool(r['gold'])!=bool(r['old']) for r in changes),'all_vs_gold_binary':sum(bool(r['all'])!=bool(r['gold']) for r in changes)},'year_flag_rows':changes}
print(json.dumps(out,ensure_ascii=False,indent=2))
