# F2bz — Python core independently executed; exact saved CLI not separately run.
# Requires F2by and its frozen F2bc upstream. No fitted parameters.
from pathlib import Path
from scipy.optimize import brentq
p=Path(__file__).with_name("历推P481L8F2by_定望入交与全球月食外验_chatgpt.py")
exec(compile(p.read_text(encoding="utf-8").split("if __name__=='__main__':")[0],str(p),"exec"))
RE=6378.137; RM=1737.4; RS=695700; AU=149597870.7
def cone(t):
    flag=swe.FLG_MOSEPH|swe.FLG_XYZ
    m=np.array(swe.calc_ut(t,swe.MOON,flag)[0][:3])*AU
    s=np.array(swe.calc_ut(t,swe.SUN,flag)[0][:3])*AU
    ds=np.linalg.norm(s);axis=-s/ds;x=m@axis;v=m-x*axis
    return np.linalg.norm(v),RE-x*(RS-RE)/ds,RE+x*(RS+RE)/ds,x,v
def beta(d):
    return math.asin(math.sin(math.radians(5.145))*math.sin(2*math.pi*d/float(F(J,S))))
def thresholds(x,ds):
    ru=RE-x*(RS-RE)/ds;rp=RE+x*(RS+RE)/ds
    def dfrom(b):return math.asin(math.sin(math.atan(b/x))/math.sin(math.radians(5.145)))*float(F(J,S))/(2*math.pi)
    return ru,rp,[dfrom(v) for v in [ru-RM,ru+RM,rp+RM]]
def chord(b,radius,speed):
    return 2*math.sqrt(max(0,(radius+RM)**2-b*b))/speed*1440
def geommag(b,radius):
    return max(0,(radius+RM-b)/(2*RM))
def compare(rows,cats):
    data=[];full=[]
    ru0,rp0,ds0=thresholds(384400,AU)
    v0=384400*math.sqrt((2*math.pi/(P/DAY))**2+(math.sin(math.radians(5.145))*2*math.pi/(J/DAY))**2)
    for wi,(rs,cs) in enumerate(zip(rows,cats)):
        for i,r in enumerate(rs):
            c=cs.get(i);d=float(r["di"])
            trueU=bool(c and c[0]&(swe.ECL_TOTAL|swe.ECL_PARTIAL));trueT=bool(c and c[0]&swe.ECL_TOTAL);trueP=bool(c)
            b0=384400*math.tan(beta(d))
            _,ru,rp,x,_=cone(r["u"]);b=x*math.tan(beta(d))
            full.append(dict(w=wi,d=d,U=trueU,T=trueT,P=trueP,fixedU=b0<ru0+RM,fixedT=b0<ru0-RM,fixedP=b0<rp0+RM,dynU=b<ru+RM,dynT=b<ru-RM,dynP=b<rp+RM,fixedmag=min(1,geommag(b0,ru0)),fixedchord=chord(b0,ru0,v0),obs_mag=float(np.clip(c[2][0],0,1)) if trueU else None,obs_dur=(c[1][3]-c[1][2])*1440 if trueU else None))
            if c is None:continue
            flag,ts,attr=c;t=ts[0]
            rho,ru,rp,x,v=cone(t);speed=np.linalg.norm(cone(t+.0001)[4]-cone(t-.0001)[4])/.0002
            b=x*math.tan(beta(d))
            def contact(t0,which):
                rho,ru,rp,*_=cone(t0)
                return rho-(ru+RM if which=="U" else rp+RM if which=="P" else ru-RM)
            def interval(which):
                if contact(t,which)>=0:return None
                a=brentq(lambda j:contact(j,which),t-.4,t,xtol=1e-9)
                b=brentq(lambda j:contact(j,which),t,t+.4,xtol=1e-9)
                return (b-a)*1440
            data.append(dict(w=wi,d=d,umbral=trueU,total=trueT,obs=attr[0],ru=ru,rp=rp,x=x,rho=rho,b=b,speed=speed,geom_U=rho<ru+RM,geom_T=rho<ru-RM,geom_P=rho<rp+RM,anc_U=b<ru+RM,anc_T=b<ru-RM,anc_P=b<rp+RM,mag_geom=geommag(rho,ru),mag_ancgeom=geommag(b,ru),u_obs=(ts[3]-ts[2])*1440 if trueU else None,p_obs=(ts[7]-ts[6])*1440,t_obs=(ts[5]-ts[4])*1440 if trueT else None,exactU=interval("U"),exactP=interval("P"),exactT=interval("T"),chord=chord(rho,ru,speed),ancchord=chord(b,ru,speed),duration=duration(r["di"]),dplus=duration(r["di"])*(1+rate(r["t"])/U),dminus=duration(r["di"])*(1-rate(r["t"])/U)))
    def metric(rr,k,obs):
        rr=[r for r in rr if r[k] is not None and r[obs] is not None]
        return [len(rr),st.mean(abs(r[k]-r[obs]) for r in rr),st.mean(r[k]-r[obs] for r in rr)]
    def counts(rr,pred,truth):
        return [int(sum(r[pred] and r[truth] for r in rr)),int(sum(r[pred] and not r[truth] for r in rr)),int(sum(not r[pred] and r[truth] for r in rr))]
    return dict(n=[len(full),len(data)],fixed_thresholds=ds0,ru=ru0,rp=rp0,v0=v0,mean_ru_ratio=st.mean(r["ru"]/RM for r in data),anc_ratio=(9737.1744+2147)/(9737.1744-2147),ru_range=[min(r["ru"] for r in data),max(r["ru"] for r in data)],all_counts={m+k:counts(full,m+k,k) for m in ["fixed","dyn"] for k in ["U","T","P"]},catalog_counts={m+k:counts(data,m+"_"+k,truth) for m in ["geom","anc"] for k,truth in [("U","umbral"),("T","total")]},catalog_P={m:int(sum(r[m+"_P"] for r in data)) for m in ["geom","anc"]},durations={k:metric(data,k,"u_obs") for k in ["duration","dplus","dminus","chord","ancchord","exactU"]},exactP=metric(data,"exactP","p_obs"),exactT=metric(data,"exactT","t_obs"),fixed_duration=metric(full,"fixedchord","obs_dur"),fixed_mag=metric(full,"fixedmag","obs_mag"),catalog_mag={k:st.mean(abs(min(1,r[k])-min(1,r["obs"])) for r in data if r["umbral"]) for k in ["mag_geom","mag_ancgeom"]})
if __name__=="__main__":
    rows=[fullrows(w) for w in [-1,0,1,2]];cats=[catalogue(r) for r in rows]
    assert [len(r) for r in rows]==[878,878,878,879]
    assert [len(c) for c in cats]==[167,161,161,169]
    print(json.dumps(compare(rows,cats),indent=2))
