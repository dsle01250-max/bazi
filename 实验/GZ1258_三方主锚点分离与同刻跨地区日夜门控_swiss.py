import swisseph as swe, math, json
B=["子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥"]
Z=["白羊","金牛","双子","巨蟹","狮子","室女","天秤","天蝎","人马","摩羯","宝瓶","双鱼"]
ZB={"白羊":"戌","金牛":"酉","双子":"申","巨蟹":"未","狮子":"午","室女":"巳","天秤":"辰","天蝎":"卯","人马":"寅","摩羯":"丑","宝瓶":"子","双鱼":"亥"}
BI={x:i for i,x in enumerate(B)}
T={"火":{"s":["白羊","狮子","人马"],"d":"日木土","n":"木日土"},"土":{"s":["金牛","室女","摩羯"],"d":"金月火","n":"月金火"},"风":{"s":["双子","天秤","宝瓶"],"d":"土水木","n":"水土木"},"水":{"s":["巨蟹","天蝎","双鱼"],"d":"金火月","n":"火金月"}}
def sign(x): return Z[int((x%360)//30)]
def elem(s): return next(k for k,v in T.items() if s in v["s"])
def tri(s,day): return T[elem(s)]["d" if day else "n"]
def hb(t): return B[int(math.floor(((t+1)%24)/2))%12]
def pred(s,h): return next(z for z,b in ZB.items() if b==B[(BI[ZB[s]]+BI["卯"]-BI[h])%12])
def dist(a,b):
 d=(BI[ZB[a]]-BI[ZB[b]])%12
 return min(d,12-d)
def state(jd,lat,lon):
 su,_=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH);mo,_=swe.calc_ut(jd,swe.MOON,swe.FLG_MOSEPH);eq,_=swe.calc_ut(jd,swe.SUN,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL)
 lst=(swe.sidtime(jd)+lon/15)%24;H=((lst-eq[0]/15+12)%24)-12;t=(12+H)%24
 alt=math.degrees(math.asin(math.sin(math.radians(lat))*math.sin(math.radians(eq[1]))+math.cos(math.radians(lat))*math.cos(math.radians(eq[1]))*math.cos(math.radians(H*15))))
 asc=swe.houses_ex(jd,lat,lon,b'P',swe.FLG_MOSEPH)[1][0]%360
 return {"sun":sign(su[0]),"moon":sign(mo[0]),"last":t,"hour":hb(t),"alt":alt,"day":alt>0,"asc":sign(asc),"sunlon":su[0]%360,"moonlon":mo[0]%360,"asclon":asc}
def calc(jd,lat,lon):
 r=state(jd,lat,lon);p=pred(r["sun"],r["hour"]);sect=r["sun"] if r["day"] else r["moon"]
 return {**r,"pred":p,"err":dist(p,r["asc"]),"sect_anchor":sect,"sect_lords":tri(sect,r["day"]),"asc_lords":tri(r["asc"],r["day"])}
jd=swe.julday(930,10,3,9+41/60+21/3600,swe.JUL_CAL)
grid=[calc(jd,lat,lon) for lat in (25,40.14,55) for lon in (-60,0,60,94.66,120,150)]
jd2=swe.julday(930,10,3,14,swe.JUL_CAL)
sites=[("Alexandria",31.2001,29.9187),("Baghdad",33.3152,44.3661),("Ujjain",23.1765,75.7885),("Dunhuang",40.14,94.66),("Chang'an/Xi'an",34.3416,108.9398),("Kyoto",35.0116,135.7681),("Samarkand",39.6542,66.9597),("Athens",37.9838,23.7275)]
cities=[{"site":n,**calc(jd2,lat,lon)} for n,lat,lon in sites]
candidates=[]
for local in (8,16):
 r=calc(swe.julday(930,10,3,local-94.66/15,swe.JUL_CAL),40.14,94.66)
 r["local_mean_hour"]=local;r["recorded"]="金火月"
 r["recorded_matches_asc"]=r["asc_lords"]==r["recorded"];r["recorded_matches_sect"]=r["sect_lords"]==r["recorded"];candidates.append(r)
distn=lambda rs:{str(k):sum(x["err"]==k for x in rs) for k in (0,1,2,3,4,5,6)}
out={"ephemeris":"Swiss Ephemeris "+str(swe.version)+", Moshier","grid":{"n":len(grid),"day":sum(x["day"] for x in grid),"night":sum(not x["day"] for x in grid),"matches":sum(x["err"]==0 for x in grid),"errors":distn(grid)},"cities":{"n":len(cities),"day":sum(x["day"] for x in cities),"night":sum(not x["day"] for x in cities),"matches":sum(x["err"]==0 for x in cities),"errors":distn(cities)},"candidates":candidates}
assert out["grid"]["day"]==9 and out["grid"]["night"]==9 and out["grid"]["matches"]==9 and out["grid"]["errors"]["0"]==9 and out["grid"]["errors"]["1"]==9
assert out["cities"]["day"]==3 and out["cities"]["night"]==5 and out["cities"]["matches"]==5
assert all(x["day"] and x["pred"]==x["asc"] and x["recorded_matches_asc"] and not x["recorded_matches_sect"] for x in candidates)
print(json.dumps(out,ensure_ascii=False,indent=2))
