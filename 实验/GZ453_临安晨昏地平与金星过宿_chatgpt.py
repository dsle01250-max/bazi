import math,json,swisseph as s
LON,LAT=120.155,30.274
G=(LON,LAT,0)
P=[s.MERCURY,s.VENUS,s.MARS,s.JUPITER,s.SATURN]
def jd(y,m,d):return s.julday(y,m,d,0,s.JUL_CAL)-LON/360
def date(j):return [*s.revjul(j+LON/360,s.JUL_CAL)[:3],round(s.revjul(j+LON/360,s.JUL_CAL)[3],5)]
def pos(j,p,eq=False):return s.calc_ut(j,p,s.FLG_MOSEPH|s.FLG_NONUT|(s.FLG_EQUATORIAL if eq else 0))[0]
def alt(j,p):return s.azalt(j,s.ECL2HOR,G,0,10,pos(j,p)[:3])[1]
def zero(a,b,fn):
    f=fn(a)
    assert f*fn(b)<=0
    for _ in range(42):
        c=(a+b)/2
        if f*fn(c)>0:a=c
        else:b=c
    return (a+b)/2
def precess(ra,dec,j):
    T=-2.56;t=(j-(2451545-256*365.25))/36525
    ze,z,th=map(lambda x:math.radians(x/3600),[(2306.2181+1.39656*T-.000139*T*T)*t+(.30188-.000344*T)*t*t+.017998*t**3,(2306.2181+1.39656*T-.000139*T*T)*t+(1.09468+.000066*T)*t*t+.018203*t**3,(2004.3109-.85330*T-.000217*T*T)*t-(.42665+.000217*T)*t*t-.041833*t**3])
    a,d=map(math.radians,[ra,dec])
    return math.degrees(math.atan2(math.cos(d)*math.sin(a+ze),math.cos(th)*math.cos(d)*math.cos(a+ze)-math.sin(th)*math.sin(d))+z)%360
ST={"井":(91.86750,22.61556),"鬼":(124.24000,18.93750),"角":(197.93556,-9.81611),"亢":(209.81722,-9.06806),"氐":(219.19139,-14.96000),"房":(235.85528,-25.35167),"心":(241.41944,-24.95167)}
def mansion(j,p):
    a=pos(j,p,True)[0]
    for x,y in [("井","鬼"),("角","亢"),("亢","氐"),("氐","房"),("房","心")]:
        l,r=precess(*ST[x],j),precess(*ST[y],j)
        if l<=a<r:return x
    return "other"
def twilight(j,ps,dawn=False):
    a,b=(j,j+.5) if dawn else (j+.5,j+1)
    out=[]
    for h in ([ -18,-12,-9,-6,0] if dawn else [0,-6,-9,-12,-18]):
        t=zero(a,b,lambda u:alt(u,s.SUN)-h)
        out.append({"sunAlt":h,"hour":date(t)[3],"alt":[round(alt(t,p),4) for p in ps],"ra":[round(pos(t,p,True)[0],4) for p in ps],"mansion":[mansion(t,p) for p in ps],"mag":[round(s.pheno_ut(t,p,s.FLG_MOSEPH)[4],3) for p in ps]})
    return out
def phase(j,p):return (pos(j,p)[0]-pos(j,s.SUN)[0]+180)%360-180
def run():
    d=jd(1185,5,24);merc=twilight(d,P[:2]);t=zero(d+.78,d+.85,lambda j:alt(j,s.MERCURY)-15*360/365.25)
    a=jd(1185,7,29);sat=[]
    for i in range(14):
        j=a+i;row=twilight(j,[s.SATURN]);sat.append({"date":date(j)[:3],"elong":round(phase(j+.75,s.SATURN),4),"duskAlt":[v["alt"][0] for v in row]})
    full=zero(a+11,a+17,lambda j:math.sin(math.radians(phase(j,s.MOON))))
    a=jd(1185,8,27);ven=[]
    for i in range(30):
        j=a+i;u=zero(j+.5,j+1,lambda z:alt(z,s.SUN)+6)
        ven.append({"date":date(j)[:3],"day":i+1,"ra":round(pos(u,s.VENUS,True)[0],4),"mansion":mansion(u,s.VENUS),"alt":round(alt(u,s.VENUS),4)})
    fq=zero(a+4,a+10,lambda j:phase(j,s.MOON)-90);lq=zero(a+19,a+26,lambda j:phase(j,s.MOON)+90)
    crossing={}
    for k,l,h in [("氐",5,14),("房",23,29)]:
        u=zero(a+l,a+h,lambda j:pos(j,s.VENUS,True)[0]-precess(*ST[k],j));crossing[k]=date(u)
    others=[]
    for y,m,d in [(1186,8,29),(1186,8,30),(1186,9,15)]:
        j=jd(y,m,d)
        others.append({"date":[y,m,d],"dusk":twilight(j,P),"dawn":twilight(j,P,True)})
    return {"version":s.version,"location":G,"merc":merc,"mercAnchors":{k:round(precess(*ST[k],jd(1185,5,24)),4) for k in ["井","鬼"]},"sat":sat,"ven":ven,"firstQuarter":date(fq),"lastQuarter":date(lq),"full":date(full),"venusCross":crossing,"venusAtFirstQuarter":{"ra":pos(fq,s.VENUS,True)[0],"mansion":mansion(fq,s.VENUS)},"mercury15Old":{"time":date(t),"sunAlt":alt(t,s.SUN)},"others":others}
if __name__=="__main__":print(json.dumps(run(),ensure_ascii=False,indent=2))
