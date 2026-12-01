# GZ401 - Python / pyswisseph 2.10.03 Moshier, Lahiri fixed
# Source case Bhat 1971-03-27; fixed Gregorian March 27 proxy, not historical year starts.
import swisseph as s, collections, json
from fractions import Fraction as F
s.set_sid_mode(s.SIDM_LAHIRI)
def I(n,c=8589): return n+(44*n+c)//3750
def qvals(n):
    a=I(n); j=a%60
    return {'A':F(9*(j%12)), 'B':F(9*j+j//12),'C':9*j+F(j,12),'B_total':F(9*a+a//12),'C_total':9*a+F(a,12)}
def lon(q): return (F(88)+q)%108*F(10,3)
def err(x,y): return abs((float(x)-y+180)%360-180)
out={}
for mode,flag in [('geo',0),('helio',s.FLG_HELCTR)]:
    for shift in [-1,0,1]:
        rows=collections.defaultdict(list)
        for y in range(1900,2051):
            date=s.julday(y,3,27,12)
            actual=s.calc_ut(date,s.JUPITER,s.FLG_MOSEPH|s.FLG_SIDEREAL|flag)[0][0]
            for k,q in qvals(y-78+shift).items():
                p=lon(q)
                rows[k].append([int(p//F(40,3))==int(actual/(40/3)),int(p//F(10,3))==int(actual/(10/3)),err(p,actual)])
        out[f'{mode}_{shift}']={k:{'mansion':sum(r[0] for r in v),'quarter':sum(r[1] for r in v),'mean_abs_deg':round(sum(r[2] for r in v)/len(v),6)} for k,v in rows.items()}
out['offset_diff']=[n for n in range(1875) if I(n)!=I(n,8626)]
out['case1971']={}
for mode,flag in [('geo',0),('helio',s.FLG_HELCTR)]:
    p=s.calc_ut(s.julday(1971,3,27,12),s.JUPITER,s.FLG_MOSEPH|s.FLG_SIDEREAL|flag)[0][0]
    out['case1971'][mode]={'actual':p,'models':{k:[float(lon(q)),err(lon(q),p)] for k,q in qvals(1893).items()}}
print(json.dumps(out,indent=2))
