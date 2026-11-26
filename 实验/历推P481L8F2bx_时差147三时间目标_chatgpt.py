# F2bx: independent Python core actually run with Swiss 2.10.03.
# This assembled CLI imports frozen F2bc, not independently run.
from pathlib import Path
from scipy.optimize import brentq, minimize_scalar
p=Path(__file__).with_name("历推P481L8F2bc_宣明定用刻与日级地平门禁_chatgpt.py")
exec(compile(p.read_text(encoding="utf-8").split("data=[catalog(w)")[0],str(p),"exec"))
def pos(t,topo=False):
    f=swe.FLG_MOSEPH|(swe.FLG_TOPOCTR if topo else 0)
    m=swe.calc_ut(t,swe.MOON,f)[0];s=swe.calc_ut(t,swe.SUN,f)[0]
    return (m[0]-s[0]+180)%360-180,m[1]-s[1],m,s
def sep2(t):
    _,_,m,s=pos(t,True)
    a,b,c,d=np.radians([m[0],m[1],s[0],s[1]])
    return math.sin((b-d)/2)**2+math.cos(b)*math.cos(d)*math.sin((a-c)/2)**2
def alt(t):
    s=swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL|swe.FLG_TOPOCTR)[0]
    return swe.azalt(t,swe.EQU2HOR,(lon,lat,0),0,0,s[:3])[1]
def calc():
    rows=[]
    for w in [-1,0,1,2]:
        for dt,z,di,after,t in ev(w):
            if di>preA:continue
            x,h,_,_=qf(dt);rday=dt%DAY/S-4200
            sh=147/h*(rday if rday<=0 else 2*rday)/84
            u=dt/DAY+off-.5-lon/360;stamp=u+sh/8400
            g=brentq(lambda j:pos(j)[0],u-2,u+2,xtol=1e-9)
            tr=brentq(lambda j:pos(j,True)[0],u-2,u+2,xtol=1e-9)
            opt=minimize_scalar(lambda d:sep2(tr+d),bounds=(-.35,.35),method='bounded',options={'xatol':1e-9})
            mn=tr+opt.x
            assert opt.success and abs(opt.x)<.349
            assert min(sep2(tr+d) for d in np.linspace(-.35,.35,33))>=sep2(mn)-1e-12
            rows.append(dict(w=w,u=u,g=g,tr=tr,mn=mn,sh=sh/8400,day=alt(stamp)>=0,actual_day=alt(mn)>=0,h=h,x=x,
                geo_lon=pos(stamp)[0],top_lon=pos(stamp,True)[0],delta_lon=pos(stamp,True)[0]-pos(stamp)[0],
                speed=(pos(stamp+.0001)[0]-pos(stamp-.0001)[0])/.0002,
                sep_stamp=math.degrees(2*math.asin(math.sqrt(sep2(stamp)))),sep_min=math.degrees(2*math.asin(math.sqrt(sep2(mn))))))
    return rows
def summary(rs):
    def mae(a,b):return float(np.mean(np.abs(np.array(a)-np.array(b)))*1440)
    def corr(a,b):return float(np.corrcoef(a,b)[0,1])
    p=np.array([r['sh'] for r in rs]);u=np.array([r['u'] for r in rs]);g=np.array([r['g'] for r in rs]);tr=np.array([r['tr'] for r in rs]);mn=np.array([r['mn'] for r in rs])
    h=np.array([r['h'] for r in rs])
    modes={'zero':0*p,'147':p,'symmetric':p/np.where(p>0,2,1),'reverse':-p,'half':p/2,'double':2*p,'denom100':p*84/100,'h_plus2.5':p*h/(h+2.5)}
    return dict(n=len(rs),shift_range_min=[float(p.min()*1440),float(p.max()*1440)],geocentric_error=mae(u,g),topo_minus_geo=mae(tr,g),min_minus_topo=mae(mn,tr),min_minus_topo_max=float(max(abs(mn-tr))*1440),corr_shift_topo=corr(p,tr-g),corr_shift_min=corr(p,mn-g),
        targets={k:[mae(v,tr-g),mae(v,mn-g),mae(u+v,tr),mae(u+v,mn)] for k,v in modes.items()},
        mean_sep_at_proxy=float(np.mean([r['sep_stamp'] for r in rs])),mean_sep_min=float(np.mean([r['sep_min'] for r in rs])),
        mean_geo_lon=float(np.mean([abs(r['geo_lon']) for r in rs])),mean_top_lon=float(np.mean([abs(r['top_lon']) for r in rs])))
if __name__=='__main__':
    rows=calc();day=[r for r in rows if r['day']]
    assert [sum(r['w']==w for r in rows) for w in [-1,0,1,2]]==[151,151,152,152]
    assert [sum(r['w']==w for r in day) for w in [-1,0,1,2]]==[62,64,75,70]
    print(json.dumps(dict(all=summary(rows),day=summary(day),old_day=summary([r for r in day if r['w']!=2]),new_day=summary([r for r in day if r['w']==2]),morning=summary([r for r in day if r['sh']<=0]),afternoon=summary([r for r in day if r['sh']>0]),windows=[summary([r for r in day if r['w']==w]) for w in [-1,0,1,2]],minimum_day_count=sum(r['actual_day'] for r in rows)),indent=2))
