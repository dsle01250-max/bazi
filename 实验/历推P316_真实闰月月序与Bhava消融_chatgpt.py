# P316 core: actual daily ephemeris, frozen-sun synthetic clock, historic arithmetic replay.
import swisseph as swe
import datetime as dt
import math, collections, json, itertools
from fractions import Fraction as F
import numpy as np

def analyze():
    results={}
    for start,N,m in [(dt.date(1925,5,22),30,4),(dt.date(1987,7,26),29,6)]:
        counts=collections.Counter(); rows=[]
        for i in range(N):
            d=start+dt.timedelta(days=i); jd=swe.julday(d.year,d.month,d.day,4)
            lam=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH)[0][0]
            ms=lambda a:int((lam-a)%360//30)+1
            p={'great_cold':ms(300),'rain_water':ms(330),'jie':ms(315)}
            z={'repeat':m,'next':m+1,'half':m+(i>=15)}
            for a,x in p.items():
                for b,y in z.items(): counts[a+'/'+b]+=x==y
            rows.append([str(d),i+1,round(lam,6),*p.values(),*z.values()])
        results[str(start)]={'N':N,'counts':dict(counts),'runs':[{'from':v[0][0],'to':v[-1][0],'n':len(v),'labels':k} for k,g in itertools.groupby(rows,key=lambda x:tuple(x[3:])) if (v:=list(g))], 'rows':rows}
    return results

def phase_test(res):
    out={}
    t=np.arange(1440)+.5
    h=np.floor((t+60)/120).astype(int)%12
    labels=['great_cold','rain_water','jie','repeat','next','half']
    for phi in [0,20,40,55]:
        cnt={k:0 for k in labels}; neg={k:0 for k in labels}
        for case in res.values():
            for row in case['rows']:
                L=row[2]; dec=math.asin(math.sin(math.radians(L))*math.sin(math.radians(23.44)))
                R=720-720*math.acos(-math.tan(math.radians(phi))*math.tan(dec))/math.pi
                B=np.floor((L+(t-R)/4)/30).astype(int)%12
                baseline=(row[3]+h+6)%12
                for name,m in zip(labels,row[3:]):
                    z=(m+h+6)%12
                    cnt[name]+=int(np.sum(z==B))
                    if name!='great_cold':
                        neg[name]+=int(np.sum((z==B)&(baseline!=B)))
        out[phi]={'n':59*1440,'match':cnt,'rescued':neg}
    return out

if __name__=='__main__':
    res=analyze()
    out=phase_test(res)
    r=(F('10.0599')-F('9.41244979'))/F('1.006979')*1440
    hist={'minutes':float(r),'centike':float(r/F('14.4')),'different':sum(F(2*i+1,2)<r for i in range(1440))}
    assert sum(v['counts']['great_cold/next'] for v in res.values())==59
    assert sum(v['counts']['rain_water/repeat'] for v in res.values())==59
    assert sum(v['counts']['jie/half'] for v in res.values())==56
    assert [out[p]['match']['great_cold'] for p in [0,20,40,55]]==[64920,59652,36660,10224]
    assert hist['different']==926
    print(json.dumps({'version':swe.version,'calendar':res,'phase':out,'historical':hist},ensure_ascii=False,indent=2))
