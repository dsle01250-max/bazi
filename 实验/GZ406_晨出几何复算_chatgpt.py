# GZ406: geometrical heliacal-rising proxy, not visibility or original lunar-calendar date.
import swisseph as s, math, collections, json
from scipy.optimize import brentq
flag=s.FLG_MOSEPH
def sun_jup(jd):
    return (s.calc_ut(jd,s.SUN,flag)[0][0],s.calc_ut(jd,s.JUPITER,flag)[0][0])
def west(jd):
    a,b=sun_jup(jd)
    return (a-b+180)%360-180
start=s.julday(-300,1,1,0,s.JUL_CAL)
end=s.julday(-49,1,1,0,s.JUL_CAL)
grid=[(start+5*i,west(start+5*i)) for i in range(math.ceil((end-start)/5)+1)]
def events(el):
    out=[]
    for (a,x),(b,y) in zip(grid,grid[1:]):
        if x<el<=y:
            t=brentq(lambda z:west(z)-el,a,b,xtol=1e-8)
            lon,jup=sun_jup(t)
            yy,mm,dd,hh=s.revjul(t,s.JUL_CAL)
            sy=yy-(mm<=2 and lon<315)
            month=int(((lon-315)%360)//30)+1
            i=(sy-4-2)%12
            out.append(dict(jd=t,date=[yy,mm,dd,hh],sy=sy,lon=lon,jup=jup,month=month,phase=(month-i-1)%12))
    return out
def summary(out,a,b):
    r=[x for x in out if a<=x["sy"]<=b]
    hist=[sum(x["phase"]==k for x in r) for k in range(12)]
    yy=collections.Counter(x["sy"] for x in r)
    return dict(N=len(r),missing=[i for i in range(a,b+1) if not yy[i]],double=[i for i in range(a,b+1) if yy[i]>1],hist=hist,S=hist[0],H=hist[10])
out={}
for el in [9,11,15]:
    rr=events(el)
    out[str(el)]={"total":len(rr),"windows":{f"{a}:{b}":summary(rr,a,b) for a,b in [(-245,-216),(-138,-109),(-103,-74),(-245,-103)]},"meanInterval":(rr[-1]["jd"]-rr[0]["jd"])/(len(rr)-1),"events":rr}
print(json.dumps(out,ensure_ascii=False,indent=2))
