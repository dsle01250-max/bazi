import swisseph as s, math, collections, json
F=s.FLG_MOSEPH
def elong(t):
    return (s.calc_ut(t,s.MOON,F)[0][0]-s.calc_ut(t,s.SUN,F)[0][0])%360
def newmoons(y):
    a=s.julday(y,1,1,0); b=s.julday(y+1,2,5,0)
    t=a-35; out=[]
    while t<b:
        if elong(t)>330 and elong(t+1)<30:
            lo,hi=t,t+1
            for _ in range(40):
                mid=(lo+hi)/2
                if elong(mid)>180:lo=mid
                else:hi=mid
            out.append((lo+hi)/2)
        t+=1
    return out
def localday(t):return math.floor(t+0.5+8/24)-0.5-8/24
def dist(a,b):return abs((a-b+180)%360-180)
def run():
    rows=[]; months=[]
    for y in (1000,2025):
        ns=newmoons(y)
        for nm,nextnm in zip(ns,ns[1:]):
            d0=localday(nm)
            if not s.julday(y,1,1,0)<=d0+8/24<s.julday(y+1,1,1,0):continue
            length=round(localday(nextnm)-d0)
            months.append([y,nm,length])
            for lat in (20,35,50):
                geo=(114,lat,0)
                s.set_topo(*geo)
                for day,name,stem,card,evening in [(3,"震",255,270,True),(8,"兑",195,180,True),(15,"乾",75,90,True),(16,"巽",285,270,False),(23,"艮",165,180,False),(29,"坤29",105,90,False),(30,"坤30",105,90,False)]:
                    if day>length:continue
                    d=d0+day-1
                    status,times=s.rise_trans(d,s.SUN,(s.CALC_SET if evening else s.CALC_RISE),geo,0,15,F)
                    t=times[0]
                    if status!=0 or not d<=t<d+1:raise Exception((status,t,d))
                    ecl=s.calc_ut(t,s.MOON,F|s.FLG_TOPOCTR)[0]
                    az,alt,app=s.azalt(t,s.ECL2HOR,geo,0,15,ecl[:3]);az=(az+180)%360
                    ill=s.pheno_ut(t,s.MOON,F)[1]
                    rows.append(dict(year=y,lat=lat,month=nm,day=day,name=name,az=round(az,6),alt=round(alt,6),ill=round(ill,6),elong=round(elong(t),6),above=alt>0,card=dist(az,card)<=45,stem=dist(az,stem)<=7.5))
    result={}
    for name in ["震","兑","乾","巽","艮","坤29","坤30"]:
        a=[r for r in rows if r["name"]==name];v=[r for r in a if r["above"]]
        result[name]={"n":len(a),"above":len(v),"card_visible":sum(r["card"] for r in v),"stem_visible":sum(r["stem"] for r in v),"az_visible_minmax":[round(min(r["az"] for r in v),2),round(max(r["az"] for r in v),2)] if v else None,"ill_range":[min(r["ill"] for r in a),max(r["ill"] for r in a)],"elong_range":[min(r["elong"] for r in a),max(r["elong"] for r in a)]}
    return {"months":months,"summary":result,"rows":rows}
if __name__=="__main__":print(json.dumps(run(),ensure_ascii=False))
