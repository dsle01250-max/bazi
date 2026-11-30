# GZ322 reproduce: pip install pyswisseph (executed with 2.10.03)
import math, json
import swisseph as swe
def lon(t,p):
    return swe.calc_ut(t,p,swe.FLG_MOSEPH)[0][0]
def wrap(x): return (x+180)%360-180
def angle(t): return wrap(lon(t,swe.MOON)-lon(t,swe.SUN))
def newmoons(y,m,d,span):
    a=swe.julday(y,m,d,0,swe.JUL_CAL)
    out=[]
    for i in range(span*2):
        l=a+i*.5;r=l+.5
        if angle(l)<0<=angle(r) and angle(r)-angle(l)<30:
            for _ in range(40):
                mid=(l+r)/2
                if angle(mid)<0:l=mid
                else:r=mid
            t=(l+r)/2
            local=t+8/24
            n=math.floor(local+.5)
            out.append([t,swe.revjul(t,swe.JUL_CAL),swe.revjul(local,swe.JUL_CAL),n,(n+49)%60,(n+1)%7])
    return out
def solstice(y):
    a=swe.julday(y,12,1,0,swe.JUL_CAL);b=a+31
    for _ in range(50):
        m=(a+b)/2
        if wrap(lon(m,swe.SUN)-270)<0:a=m
        else:b=m
    return (a+b)/2
a,b=solstice(829),solstice(909)
ps=[("sun",swe.SUN),("moon",swe.MOON),("mercury",swe.MERCURY),("venus",swe.VENUS),("mars",swe.MARS),("jupiter",swe.JUPITER),("saturn",swe.SATURN)]
print(json.dumps(dict(version=swe.version,solstices=[a,b,b-a,b-a-29220],planets=[[n,lon(a,p),lon(a+29220,p),lon(b,p),wrap(lon(b,p)-lon(a,p))] for n,p in ps],newmoons829=newmoons(829,12,1,95),newmoons834=newmoons(834,1,1,90),model=[[y,y*5.25,y*365.25,(y*365.25)%60,(y*365.25)%7] for y in (20,40,60,80)],civil=[[y,m,d,int(swe.julday(y,m,d,12,swe.JUL_CAL)),(int(swe.julday(y,m,d,12,swe.JUL_CAL))+49)%60,(int(swe.julday(y,m,d,12,swe.JUL_CAL))+1)%7] for y,m,d in ((829,12,29),(834,2,12))]),indent=2))
