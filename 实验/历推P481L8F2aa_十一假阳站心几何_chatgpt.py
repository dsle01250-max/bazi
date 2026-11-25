# P481L8F2aa: actual Python core, saved CLI independently NOT_RUN
import math,json
import swisseph as swe
assert swe.version=="2.10.03"
swe.set_delta_t_userdef(swe.DELTAT_AUTOMATIC)
geo=(113+8/60+44/3600,34+23/60+52/3600,0)
fps=[2024184,2033545,2035612,2036144,2036852,2037355,2037531,2039274,2039776,2040308,2045859]
def loc(lon,lat):
    t=swe.julday(822,1,1,0,swe.JUL_CAL);end=swe.julday(893,1,1,0,swe.JUL_CAL);rows=[]
    while True:
        f,ts,a=swe.sol_eclipse_when_loc(t,(lon,lat,0),swe.FLG_MOSEPH)
        if ts[0]>=end: break
        y,m,d,h=swe.revjul(ts[0],swe.JUL_CAL)
        rows.append((f"{y:04d}-{m:02d}-{d:02d}",ts[0],a[8],a[5],f))
        t=ts[0]+3
    return rows
A=loc(*geo[:2]);C=loc(108.94,34.27)
assert len(A)==26 and len(C)==27
def gap_at(t):
    ss=swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH|swe.FLG_TOPOCTR|swe.FLG_EQUATORIAL)[0]
    mm=swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH|swe.FLG_TOPOCTR|swe.FLG_EQUATORIAL)[0]
    a,b,c,d=map(math.radians,[ss[0],ss[1],mm[0],mm[1]])
    sep=math.degrees(math.acos(max(-1,min(1,math.sin(b)*math.sin(d)+math.cos(b)*math.cos(d)*math.cos(a-c)))))
    r1=math.degrees(math.asin(695700/(ss[2]*149597870.7)))
    r2=math.degrees(math.asin(1737.4/(mm[2]*149597870.7)))
    alt=swe.azalt(t,swe.EQU2HOR,geo,0,15,ss[:3])[1]
    return sep-r1-r2,alt
rows=[]
for j in fps:
    fl,ts=swe.sol_eclipse_when_glob(j-2,swe.FLG_MOSEPH)
    t=ts[0]
    assert abs(t-(j-.5))<2
    # CRITICAL: global eclipse function changes internal topocentric location.
    swe.set_topo(*geo)
    samples=[(t+i/1440,*gap_at(t+i/1440)) for i in range(-360,361)]
    v=min(samples,key=lambda v:v[1])
    vh=min((v for v in samples if v[2]>=0),key=lambda v:v[1])
    y,m,d=swe.revjul(j-.5,swe.JUL_CAL)[:3]
    rows.append([j,f"{y:04d}-{m:02d}-{d:02d}",round(v[1],6),round(v[2],4),round(vh[1],6),round(vh[2],4)])
assert sum(r[2]>0 for r in rows)==7
assert sum(r[2]<=0 and r[4]>0 for r in rows)==4
print(json.dumps({"yangcheng":A,"changan":C,"geometry":rows},ensure_ascii=False,indent=2))
