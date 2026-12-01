# GZ419: reconstruct the actual executed experiment using the frozen GZ418 input module.
import math, bisect, json, collections, swisseph as swe, numpy as np
import importlib.util
from pathlib import Path
p=Path(__file__).with_name("GZ418_实际月球与细粗宫对抗_chatgpt.py")
sp=importlib.util.spec_from_file_location("g418",p)
g=importlib.util.module_from_spec(sp);sp.loader.exec_module(g)
N,w,cum,pal,ed,groups,br,obs,tables=g.N,g.w,g.cum,g.pal,g.ed,g.groups,g.br,g.obs,g.tables
names=list("角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸")
ra=[197.93556,209.81722,219.19139,235.85528,241.41944,248.64667,267.34250,277.41222,301.64972,308.44778,319.51472,328.15556,343.00639,.02083,10.89722,25.13833,37.12556,52.43194,63.42611,80.26639,81.96250,91.86750,124.24,126.02056,138.75083,144.79194,161.83056,180.66944]
dec=[-9.81611,-9.06806,-14.96,-25.35167,-24.95167,-37.57639,-30.39528,-27.22361,-15.56694,-10.41278,-6.68167,-1.55139,13.83361,13.75889,22.02889,19.54389,26.59917,23.28528,18.58639,9.73583,-2.10194,22.61556,18.93750,6.57639,-7.56333,-13.65806,-16.94167,-16.11861]
def prec(a,d,jd,epoch=1744.0):
    T=(epoch-2000)/100; t=(jd-(2451545+(epoch-2000)*365.25))/36525
    zeta=((2306.2181+1.39656*T-.000139*T*T)*t+(.30188-.000344*T)*t*t+.017998*t**3)/3600
    z=((2306.2181+1.39656*T-.000139*T*T)*t+(1.09468+.000066*T)*t*t+.018203*t**3)/3600
    th=((2004.3109-.85330*T-.000217*T*T)*t-(.42665+.000217*T)*t*t-.041833*t**3)/3600
    a,d,zeta,z,th=map(math.radians,(a,d,zeta,z,th))
    A=math.cos(d)*math.sin(a+zeta); B=math.cos(th)*math.cos(d)*math.cos(a+zeta)-math.sin(th)*math.sin(d); C=math.sin(th)*math.cos(d)*math.cos(a+zeta)+math.cos(th)*math.sin(d)
    return (math.degrees(math.atan2(A,B)+z)%360, math.degrees(math.asin(C)))
def coords(a,d,eps):
    return a,swe.cotrans((a,d,1),eps)[0],math.degrees(math.atan2(math.sin(math.radians(a))/math.cos(math.radians(eps)),math.cos(math.radians(a))))%360
def star_positions(jd):
    eps=swe.calc_ut(jd,swe.ECL_NUT)[0][1]
    return {n:coords(*prec(a,d,jd),eps) for n,a,d in zip(names,ra,dec)}
bounds=[cum[N.index(n)]+d for n,d in ed]
rel=[(x-bounds[0])%365 for x in bounds]
coarse={n:br[j] for j,z in enumerate(groups) for n in z}
def fine_x(x):return pal[bisect.bisect_right(rel,(x-bounds[0])%365)-1]
def classify(x,star,k):
    arr=sorted((v[k],n) for n,v in star.items() if n!="觜")
    i=bisect.bisect_right([v[0] for v in arr],x)-1
    a,n=arr[i];b=arr[(i+1)%len(arr)][0]
    u=(x-a)%360/((b-a)%360)
    idx=N.index(n)
    return coarse[n],fine_x(cum[idx]+u*(w[idx]+1))
def evaluate():
    cohorts=[]
    for yr in [600,1000,1500,1800]:
        a=swe.julday(yr,1,1,0,swe.JUL_CAL); b=swe.julday(yr+10,1,1,0,swe.JUL_CAL)
        nm=g.moons(a-35,b+35); stats=collections.Counter()
        for x,y in zip(nm,nm[1:]):
            if not a<=x<b:continue
            terms=g.month_at(x,y)
            if len(terms)!=1:
                stats['excluded_months']+=1;continue
            m=terms[0];stats['months']+=1
            day0=math.floor(x+.5+8/24)-8/24; next0=math.floor(y+.5+8/24)-8/24
            for d in range(1,round(next0-day0)+1):
                t=day0+d-1
                ml=g.lon(t,swe.MOON); fp=fine_x(((ml-315)%360)*365/360); ep=pal[(1+int((ml-330)%360//30))%12]
                star=star_positions(t)
                eq=swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL|swe.FLG_NONUT)[0][0]
                mlmean=swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH|swe.FLG_NONUT)[0][0]
                vals={"GZ418fine":fp,"GZ418equal":ep}
                for typ,xx,k in [('RA',eq,0),('lon',mlmean,1),('project',mlmean,2)]:
                    c,f=classify(xx,star,k);vals[typ+'_coarse']=c;vals[typ+'_fine']=f
                stats['days']+=1;stats['GZ418fine_equal']+=fp==ep
                for label in [p for p in obs if d in obs[p][m-1]]:
                    stats['labels']+=1
                    for k,tab in tables.items():stats[k+'_label']+=tab[m-1][d-1]==label
                    for k,v in vals.items():stats[k+'_label']+=v==label
                for k,tab in tables.items():
                    p=tab[m-1][d-1]
                    for key,v in vals.items():stats[k+'_'+key]+=p==v
        cohorts.append({"year":yr,"stats":dict(stats)})
    agg=collections.Counter()
    for r in cohorts:agg.update(r["stats"])
    return {"cohorts":cohorts,"aggregate":dict(agg)}
yuan=[12.87,9.56,16.4,5.48,6.27,17.95,9.59,23.47,6.90,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.50,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75]
def widths(p,k):return np.array([(p[names[(i+1)%28]][k]-p[n][k])%360 for i,n in enumerate(names)])*365.2575/360
def yuan_test():
    jd=swe.julday(1280,1,1,12,swe.JUL_CAL);p=star_positions(jd);alt=p.copy();eps=swe.calc_ut(jd,swe.ECL_NUT)[0][1]
    sex=lambda a,b,c:a+b/60+c/3600
    alt['觜']=coords(*prec(15*sex(5,34,49.23788),sex(9,29,22.5076),jd,2000),eps)
    alt['参']=coords(*prec(15*sex(5,32,.39972),-sex(0,17,56.7364),jd,2000),eps)
    result={}
    for label,z in [('1744',p),('oldPair',alt)]:
        result[label]=[]
        for k in range(3):
            a=widths(z,k)
            if label=='oldPair':a[19]=((z['参'][k]-z['觜'][k]+180)%360-180)*365.2575/360
            result[label].append(dict(rmse=float(np.sqrt(np.mean((a-yuan)**2))),maximum=float(max(abs(a-yuan))),zi=float(a[19]),sum=float(sum(a))))
    return result
if __name__=="__main__":
    print(json.dumps(dict(version=swe.version,**evaluate(),yuan=yuan_test()),ensure_ascii=False,indent=2))
