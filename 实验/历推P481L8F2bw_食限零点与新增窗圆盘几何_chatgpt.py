# F2bw: independently reconstructed Python core actually executed, assembled CLI NOT_RUN.
from pathlib import Path
p=Path(__file__).with_name("历推P481L8F2bv_气刻加差与同刻视差分离_chatgpt.py")
exec(compile(p.read_text(encoding="utf-8").split("rows=[]")[0],str(p),"exec"))
def mag(q):return max(0,min(q/2640,(8700-q)/6060))
def sym(q):return max(0,1-abs(q-4350)/4350)
def geommag(d,rs,rm):return max(0,min(1,(rs+rm-d)/(2*rs)))
def pos(t,topo=False):
    flags=swe.FLG_MOSEPH|(swe.FLG_TOPOCTR if topo else 0)
    return np.array(swe.calc_ut(t,swe.MOON,flags)[0]),np.array(swe.calc_ut(t,swe.SUN,flags)[0])
def difference(m,s):return np.array([(m[0]-s[0]+180)%360-180,m[1]-s[1]])
def sep(m,s):
    a,b,c,d=np.radians([m[0],m[1],s[0],s[1]])
    return math.degrees(2*math.asin(min(1,math.sqrt(math.sin((b-d)/2)**2+math.cos(b)*math.cos(d)*math.sin((a-c)/2)**2))))
def getrows(w):
    rows=[]
    for dt,z,di,after,t in ev(w):
        if di>preA:continue
        x,h,_,_=qf(dt);rday=dt%DAY/S-4200
        sh=147/h*(rday if rday<=0 else 2*rday)/84
        tt=dt+int(round(sh*S));x,h,g,c=qf(tt);a=-winter(tt%Y)*max(x,0)
        q=(1 if z>=J//2 else -1)*float(di)+g+c+a
        stamp=dt/DAY+off-.5-lon/360+sh/8400
        m,s=pos(stamp);mtop,stop=pos(stamp,True);gp=difference(m,s);tp=difference(mtop,stop);dp=tp-gp
        sun=swe.calc_ut(stamp,swe.SUN,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL|swe.FLG_TOPOCTR)[0]
        alt=swe.azalt(stamp,swe.EQU2HOR,(lon,lat,0),0,0,sun[:3])[1]
        rs=math.degrees(math.asin(695700/(stop[2]*149597870.7)))
        rm=math.degrees(math.asin(1737.4/(mtop[2]*149597870.7)))
        rows.append(dict(w=w,q=q,alt=alt,geo=gp[1],top=tp[1],dp=dp[1],cor=(g+c+a)*scale,rs=rs,rm=rm,sep=sep(mtop,stop)))
    return rows
def metrics(rr):
    def avg(f):return float(np.mean([f(r) for r in rr]))
    def mae(f,target):return avg(lambda r:abs(f(r)-target(r)))
    phys=lambda r:geommag(abs(r['top']),r['rs'],r['rm'])
    full=lambda r:geommag(r['sep'],r['rs'],r['rm'])
    preds={'ancient':lambda r:mag(r['q']),'symmetric_mid':lambda r:sym(r['q']),
           'geom_q_B0':lambda r:geommag(abs(scale*r['q']+b0),r['rs'],r['rm']),
           'geom_q_peak2640':lambda r:geommag(abs(scale*(r['q']-2640)),r['rs'],r['rm']),
           'geom_q_mid4350':lambda r:geommag(abs(scale*(r['q']-4350)),r['rs'],r['rm']),
           'geom_piecewise':lambda r:geommag(abs(r['q']-2640)*((r['rs']+r['rm'])/(2640 if r['q']<=2640 else 6060)),r['rs'],r['rm'])}
    return dict(n=len(rr),rs_mean=avg(lambda r:r['rs']),rm_mean=avg(lambda r:r['rm']),
                parallax_B0=mae(lambda r:b0,lambda r:r['dp']),parallax_B0_gca=mae(lambda r:b0+r['cor'],lambda r:r['dp']),
                parallax_center2640=mae(lambda r:-2640*scale+r['cor'],lambda r:r['dp']),
                parallax_center4350=mae(lambda r:-4350*scale+r['cor'],lambda r:r['dp']),
                lat_only_MAE={k:mae(f,phys) for k,f in preds.items()},full_MAE={k:mae(f,full) for k,f in preds.items()},
                latitude_vs_full=mae(phys,full),positive_meridian=int(sum(phys(r)>0 for r in rr)),positive_full=int(sum(full(r)>0 for r in rr)),
                q_geo_mae=mae(lambda r:scale*r['q']+b0,lambda r:r['top']))
if __name__=='__main__':
    assert [mag(x) for x in [0,2640,8700]]==[0,1,0]
    rows=[getrows(w) for w in [-1,0,1,2]]
    assert [len(r) for r in rows]==[151,151,152,152]
    assert [sum(v['alt']>=0 for v in r) for r in rows]==[62,64,75,70]
    print(json.dumps({"windows":[dict(n=len(r),day=metrics([v for v in r if v['alt']>=0])) for r in rows],"frozen_all":metrics(sum(rows[:3],[])),"frozen_day":metrics([v for r in rows[:3] for v in r if v['alt']>=0]),"new_day":metrics([v for v in rows[3] if v['alt']>=0])},indent=2))
