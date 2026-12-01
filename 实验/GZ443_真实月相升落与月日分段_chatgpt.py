import math,json,swisseph as swe
F=swe.FLG_MOSEPH
E=swe.CALC_RISE; S=swe.CALC_SET
C=swe.BIT_DISC_CENTER|swe.BIT_NO_REFRACTION
lon=114.0; tz=lon/15
def phase(j):return (swe.calc_ut(j,swe.MOON,F)[0][0]-swe.calc_ut(j,swe.SUN,F)[0][0])%360
def root(a,b):
    for _ in range(42):
        m=(a+b)/2
        if phase(m)>180:a=m
        else:b=m
    return (a+b)/2
def nextnew(a):
    p=phase(a)
    for i in range(1,36):
        b=a+i
        q=phase(b)
        if q<p and p>180:return root(b-1,b)
        p=q
    raise ValueError(a)
def midnight(j):return math.floor(j+.5+tz/24)-.5-tz/24
def event(j,body,kind,lat):
    rc,t=swe.rise_trans(j,body,kind|C,(lon,lat,0),0,10,F)
    return t[0] if rc==0 else None
def binhour(j):return int((((j+.5+tz/24)%1)*24+1)%24//2)
def dist(a,b):return abs((a-b+180)%360-180)
targets={1:[0],15:[180],10:[120],20:[240],5:[60],6:[60],25:[300],26:[300],2:[30],3:[30],28:[330],29:[330]}
groups={"conj":[1],"opp":[15],"trine":[10,20],"clip60":[5,6,25,26],"clip30":[2,3,28,29]}
def table(d):return (9+2*(d-1)//5)%12
def tithi(j):return int(phase(j)//12)+1
def run():
    rows=[]; lun=[]
    for y in [1550,2025]:
        for season,mo,day in [("spring",3,20),("summer",6,21),("autumn",9,23),("winter",12,21)]:
            nm=nextnew(swe.julday(y,mo,day,0,swe.GREG_CAL))
            end=nextnew(nm+2)
            a=midnight(nm); b=midnight(end); n=round(b-a)
            lun.append({"year":y,"season":season,"new":round(nm,6),"days":n,"newLocal":list(swe.revjul(nm+tz/24,swe.GREG_CAL))})
            for lat in [0,20,40,55]:
                for i in range(n):
                    j=a+i; d=i+1
                    sr=event(j,swe.SUN,E,lat); ss=event(j,swe.SUN,S,lat)
                    mr=event(j,swe.MOON,E,lat); ms=event(j,swe.MOON,S,lat)
                    def same(x):return x is not None and x<j+1
                    br=binhour(mr) if same(mr) else None; bs=binhour(ms) if same(ms) else None
                    ti=tithi(sr) if same(sr) else None
                    # Indian text: bright-half setting, dark-half rising, after sunset. Actual tithi at sunset determines half.
                    ti_ss=tithi(ss)
                    choice=S if ti_ss<=15 else E
                    aft=event(ss,swe.MOON,choice,lat)
                    lag=(aft-ss)*24 if aft is not None else None
                    bb=binhour(aft) if aft is not None and 0<=lag<24 else None
                    # phase at civil noon and closest of hourly samples over that day
                    noon=phase(j+.5)
                    e0=min(dist(noon,x) for x in targets[d]) if d in targets else None
                    e1=min(dist(phase(j+k/24),x) for k in range(25) for x in targets[d]) if d in targets else None
                    rows.append({"year":y,"season":season,"lat":lat,"day":d,"table":table(d),"rise":br,"set":bs,"mixed":bb,"mixedKind":"set" if choice==S else "rise","tithiSunrise":ti,"tithiSunset":ti_ss,"noonError":e0,"dayError":e1,"phaseNoon":noon})
    def score(rs,key,tk="table"):
        v=[r for r in rs if r[key] is not None and (tk!="tithi" or r["tithiSunrise"] is not None)]
        errs=[min((r[key]-(r["table"] if tk=="table" else table(r["tithiSunrise"])))%12,((r["table"] if tk=="table" else table(r["tithiSunrise"]))-r[key])%12) for r in v]
        return {"n":len(v),"hit":errs.count(0),"within1":sum(e<=1 for e in errs),"mae":round(sum(errs)/len(errs),6)}
    def stat(rs):return {k:score(rs,k) for k in ["rise","set","mixed"]}|{"setTithi":score(rs,"set","tithi"),"tithiSame":sum(r["tithiSunrise"]==r["day"] for r in rs),"n":len(rs)}
    # Phase geometrical quantities independent of latitude, count each date only once.
    rs=[r for r in rows if r["lat"]==0]
    ph={}
    for label,ds in groups.items():
        v=[r for r in rs if r["day"] in ds]
        ph[label]={"n":len(v),"noonMAE":round(sum(r["noonError"] for r in v)/len(v),6),"noonWithin6":sum(r["noonError"]<=6 for r in v),"dayWithin1":sum(r["dayError"]<=1 for r in v),"dayWithin6":sum(r["dayError"]<=6 for r in v),"dayMAE":round(sum(r["dayError"] for r in v)/len(v),6)}
    out={"version":swe.version,"lunations":lun,"total":stat(rows),"byYear":{str(y):stat([r for r in rows if r["year"]==y]) for y in [1550,2025]},"byLat":{str(l):stat([r for r in rows if r["lat"]==l]) for l in [0,20,40,55]},"byHalf":{k:stat([r for r in rows if (r["day"]<=15)==(k=="bright")]) for k in ["bright","dark"]},"phase":ph}
    return out
if __name__=="__main__":print(json.dumps(run(),ensure_ascii=False,indent=2))
