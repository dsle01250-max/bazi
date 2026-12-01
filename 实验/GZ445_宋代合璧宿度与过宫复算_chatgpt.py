import math,json,swisseph as s
from math import sin,cos,atan2,asin,radians as rad,degrees as deg
stars={"箕":(267.34250,-30.39528),"斗":(277.41222,-27.22361),"牛":(301.64972,-15.56694),"女":(308.44778,-10.41278),"虚":(319.51472,-6.68167)}
def precess(ra,dec,j):
    # IAU 1976 precession, 1744.0 Julian epoch mean RA/dec, no proper motion
    T=(1744-2000)/100;t=(j-(2451545+(1744-2000)*365.25))/36525
    zeta=rad(((2306.2181+1.39656*T-.000139*T*T)*t+(.30188-.000344*T)*t*t+.017998*t**3)/3600)
    z=rad(((2306.2181+1.39656*T-.000139*T*T)*t+(1.09468+.000066*T)*t*t+.018203*t**3)/3600)
    th=rad(((2004.3109-.85330*T-.000217*T*T)*t-(.42665+.000217*T)*t*t-.041833*t**3)/3600)
    a,d=rad(ra),rad(dec)
    A=cos(d)*sin(a+zeta);B=cos(th)*cos(d)*cos(a+zeta)-sin(th)*sin(d);C=sin(th)*cos(d)*cos(a+zeta)+cos(th)*sin(d)
    return ((deg(atan2(A,B)+z))%360,deg(asin(C)))
def diff(a,b):return (a-b+180)%360-180
def pos(j,p,eq=False):
    return s.calc_ut(j,p,s.FLG_MOSEPH|s.FLG_NONUT|(s.FLG_EQUATORIAL if eq else 0))[0][0]
def phase(j):return diff(pos(j,s.MOON),pos(j,s.SUN))
def newmoon(j):
    a,b=j-2,j+2
    assert phase(a)<0<phase(b)
    for _ in range(45):
        c=(a+b)/2
        if phase(c)<0:a=c
        else:b=c
    return (a+b)/2
def f(x):return round(x,6)
def run():
    out=[]
    for y,m,d,observed,base,hyp in [(1134,11,18,[("斗",1),("斗",4)],True,"原文"),(1134,12,17,[("斗",1),("斗",4)],False,"下一朔诊断"),(1211,1,17,[("女",6),("牛",2)],True,"原文")]:
        j=s.julday(y,m,d,0,s.JUL_CAL);nm=newmoon(j);j0=j-120/360
        eps=rad(s.calc_ut(j,s.ECL_NUT)[0][1])
        anchors={}
        for k,(a,b) in stars.items():
            a,b=map(rad,precess(a,b,j))
            anchors[k]={"ra":f(deg(a)),"ecl":f(deg(atan2(sin(a)*cos(b)*cos(eps)+sin(b)*sin(eps),cos(a)*cos(b)))%360),"meridian":f(deg(atan2(sin(a)/cos(eps),cos(a)))%360)}
        samples=[]
        for h in [-6,0,6,12,18,24]:
            x=j0+h/24; vals={}
            for p,(star,k),label in zip([s.SUN,s.MOON],observed,["sun","moon"]):
                l=pos(x,p);a=pos(x,p,True)
                vals[label]={"lon":f(l),"ra":f(a),"relativeRA":f(diff(a,anchors[star]["ra"])*365.25/360),"relativeEcl":f(diff(l,anchors[star]["ecl"])*365.25/360),"relativeMeridian":f(diff(l,anchors[star]["meridian"])*365.25/360)}
            samples.append({"localHour":h,"phase":f(phase(x)),**vals})
        out.append({"julian":[y,m,d],"gregorian":list(s.revjul(j,s.GREG_CAL)[:3]),"ganzhi":(math.floor(j+.5)+49)%60,"hyp":hyp,"newmoonUT":list(s.revjul(nm,s.JUL_CAL)),"localHoursAfterMidnight":f((nm-j0)*24),"anchors":anchors,"samples":samples})
    return {"version":s.version,"rows":out}
def crossing(j,func,threshold):
    a,b=j-10,j+5
    assert diff(func(a),threshold)<0<diff(func(b),threshold)
    for _ in range(45):
        c=(a+b)/2
        if diff(func(c),threshold)<0:a=c
        else:b=c
    return (a+b)/2
def summary():
    obj=run()
    for x in obj["rows"]:
        y,m,d=x["julian"];j=s.julday(y,m,d,0,s.JUL_CAL);j0=j-120/360
        x["samples"]=[v for v in x["samples"] if v["localHour"] in [0,6,12,18]]
        for v in x["samples"]:
            for p in ["sun","moon"]:
                v[p]={k:v[p][k] for k in ["lon","relativeRA","relativeEcl","relativeMeridian"]}
        if y==1211:
            # 統天 thresholds as comparison, not a verified 開禧 rule.
            A=x["anchors"]["女"]
            targets={"tropical300":(300,False),"tongtian_RA":(A["ra"]+3.0318*360/365.25,True),"tongtian_ecliptic_star":(A["ecl"]+2.9507*360/365.25,False),"tongtian_ecliptic_meridian":(A["meridian"]+2.9507*360/365.25,False)}
            x["boundary"]={k:{"target":f(t),"localHours":f((crossing(j,lambda z:pos(z,s.SUN,eq),t)-j0)*24)} for k,(t,eq) in targets.items()}
            x["archiveCrossingDayWindow"]=[-72,-48]
    return obj
def report():
    o=summary()
    for x in o["rows"]:
        x["anchors"]={k:x["anchors"][k] for k in ["斗","牛","女"]}
        x["samples"]=[v for v in x["samples"] if v["localHour"] in [0,6,18]]
    return o
if __name__=="__main__":
    print(json.dumps(report(),ensure_ascii=False,indent=2))
