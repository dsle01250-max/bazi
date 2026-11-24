import swisseph as swe, numpy as np, math, itertools, collections
dates=[(2025,3,20),(2025,6,21),(2025,9,22),(2025,12,21)]
lats=[0,20,40,55]; lons=[75.78,116.4,120,135]
def sgn(a): return int(a%360//30)
def err(a,b): return abs((a-b+180)%360-180)
def moon_month(jd,date):
    if date[1]==9:
        return 7 if jd+8/24<swe.julday(2025,9,22,0) else 8
    return {3:2,6:5,12:11}[date[1]]
def sun(t):return swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH)[0][0]
def asc(t,lat,lon):return swe.houses_ex(t,lat,lon,b'P')[1][0]
def hour(t):return int(math.floor((t+1)/2))%12
keys=["Y_LMT","Y_LAT","Y_rise","term_LAT","current_LAT","lunar_LAT","ZW_body","ZW_life","uniform_rise","uniform_6"]
res={lat:collections.Counter() for lat in lats}
angles={lat:[[],[]] for lat in lats}
rises=[];witness=[]
for date,lat,lon in itertools.product(dates,lats,lons):
    jd0=swe.julday(*date,0)-lon/360
    rc,tt=swe.rise_trans(jd0,swe.SUN,swe.CALC_RISE|swe.BIT_DISC_CENTER|swe.BIT_NO_REFRACTION,(lon,lat,0),0,0,swe.FLG_MOSEPH)
    assert rc==0
    r=tt[0]; rm=(r-jd0)*24; ra=rm+24*swe.time_equ(r)
    sr=sun(r); ar=asc(r,lat,lon); hr=hour(ra)
    rises.append((date,lat,lon,rm,ra,hr,err(sr,ar),sgn(sr)==sgn(ar), (sgn(sr)+hr-3)%12==sgn(ar)))
    for k in range(48):
        u=.25+.5*k; t=jd0+u/24
        a=asc(t,lat,lon); s=sun(t); p=sgn(a); sl=sgn(s)
        v=u+24*swe.time_equ(t)
        h=hour(v); hm=hour(u); hR=(3+int(math.floor(((t-r)*24+1)/2)))%12
        y=1+int((s-300)%360//30); j=1+int((s-315)%360//30); c=1+int((s-330)%360//30); m=moon_month(t,date)
        assert (6+y+h)%12==(sl+h-3)%12
        z=(4-y-h)%12; body=(m+1+h)%12; life=(m+1-h)%12
        assert (z+body)%12==(5+m-y)%12
        assert (10-z)%12==(5+((y+1+h)%12))%12
        ur=(sr+360*(t-r))%360; u6=(s+15*(v-6))%360
        vals=[(6+y+hm)%12,(6+y+h)%12,(6+y+hR)%12,(6+j+h)%12,(6+c+h)%12,(6+m+h)%12,(5+body)%12,(10-life)%12,sgn(ur),sgn(u6)]
        for name,x in zip(keys,vals):res[lat][name]+=x==p
        res[lat]["n"]+=1;res[lat]["h_diff"]+=hm!=h;res[lat]["month_diff"]+=m!=y
        angles[lat][0].append(err(ur,a));angles[lat][1].append(err(u6,a))
        if lon==120 and k in [11,23,35,47] and date[1] in [6,12] and lat==55:
            witness.append((date,k,u,round(v,4),h,sl,p,vals[1],vals[2],round(a,3)))
print(swe.version)
for lat in lats:
    print(lat, dict(res[lat]),[(float(np.mean(a)),float(max(a))) for a in angles[lat]])
print("total",sum(res.values(),collections.Counter()))
for lat in lats:
    subset=[x for x in rises if x[1]==lat]
    print("rise",lat,min(x[4] for x in subset),max(x[4] for x in subset),collections.Counter(x[5] for x in subset),max(x[6] for x in subset),sum(x[7] for x in subset),sum(x[8] for x in subset))
print("witness",witness)
hold={lat:collections.Counter() for lat in lats}
for month,lat in itertools.product(range(1,13),lats):
    jd0=swe.julday(2025,month,5,0)-120/360
    for k in range(96):
        u=(k+.5)/4;t=jd0+u/24;s=sun(t);a=asc(t,lat,120);p=sgn(a);v=u+24*swe.time_equ(t)
        hm=hour(u);h=hour(v);sl=sgn(s)
        hold[lat]["n"]+=1
        hold[lat]["h_diff"]+=hm!=h
        hold[lat]["Y_LMT"]+=(sl+hm-3)%12==p
        hold[lat]["Y_LAT"]+=(sl+h-3)%12==p
        hold[lat]["uniform_6"]+=sgn(s+15*(v-6))==p
        hold[lat]["term_LAT"]+=(6+1+int((s-315)%360//30)+h)%12==p
        hold[lat]["current_LAT"]+=(6+1+int((s-330)%360//30)+h)%12==p
for lat in lats:print(lat,dict(hold[lat]))
print(sum(hold.values(),collections.Counter()))
