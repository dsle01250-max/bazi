# F2bv: independently executed notebook core (Python Swiss 2.10.03).
# Saved assembly uses frozen F2bc input; this exact CLI not independently run.
from pathlib import Path
p=Path(__file__).with_name("历推P481L8F2bc_宣明定用刻与日级地平门禁_chatgpt.py")
exec(compile(p.read_text(encoding="utf-8").split("data=[catalog(w)")[0],str(p),"exec"))
scale=5.145*193/15/722*11/7303
pi0=math.degrees(math.asin(6378.137/384400)-math.asin(6378.137/149597870.7))
b0=-pi0*math.sin(math.radians(lat))*math.cos(math.radians(23.44))
rows=[]
for w in [-1,0,1]:
    for k,(dt,z,di,after,t) in enumerate(ev(w),start=(N+71*w)*Y//P):
        if di>preA:continue
        x,h,_,_=qf(dt);rday=dt%DAY/S-4200
        sh=147/h*(rday if rday<=0 else 2*rday)/84
        tt=dt+int(round(sh*S));x,h,g,c=qf(tt);a=-winter(tt%Y)*max(x,0)
        u=dt/DAY+off-.5-lon/360;stamp=u+sh/8400
        geo=np.array(positions(stamp));top=np.array(positions(stamp,True));dp=top-geo;dp[0]=(dp[0]+180)%360-180
        sun=swe.calc_ut(stamp,swe.SUN,swe.FLG_MOSEPH|swe.FLG_EQUATORIAL|swe.FLG_TOPOCTR)[0]
        alt=swe.azalt(stamp,swe.EQU2HOR,(lon,lat,0),0,0,sun[:3])[1]
        ep=math.radians(swe.calc_ut(stamp,swe.ECL_NUT)[0][0]);th=math.radians((swe.sidtime(stamp)*15+lon)%360);ph=math.radians(lat)
        zproj=math.sin(ph)*math.cos(ep)-math.cos(ph)*math.sin(th)*math.sin(ep)
        v=(positions(stamp+.0001)[0]-positions(stamp-.0001)[0])/.0002
        rows.append(dict(w=w,k=k,x=x,h=h,g=g,c=c,a=a,sh=sh,dp_lon=dp[0],dp_lat=dp[1],alt=alt,day=abs(x)<=h,zproj=zproj,rate_shift=v*sh/8400))
assert [sum(r['w']==w for r in rows) for w in [-1,0,1]]==[151,151,152]
def summary(rs):
    y=np.array([r['dp_lat'] for r in rs]);G=np.array([r['g'] for r in rs])*scale;C=np.array([r['c'] for r in rs])*scale;A0=np.array([r['a'] for r in rs])*scale
    l=np.array([r['dp_lon'] for r in rs]);vs=np.array([r['rate_shift'] for r in rs])
    def m(p,t=y):return [float(np.mean(abs(p-t))),float(np.mean(p-t)),float(np.corrcoef(p,t)[0,1]) if np.std(p)>1e-10 else None]
    return dict(n=len(rs),lat_range=[float(y.min()),float(y.max())],lat_mean=float(y.mean()),lon_range=[float(l.min()),float(l.max())],no=m(0*y),baseline=m(0*y+b0),g=m(b0+G),c=m(b0+C),a=m(b0+A0),gc=m(b0+G+C),gca=m(b0+G+C+A0),reverse_g=m(b0-G+C+A0),reverse_c=m(b0+G-C+A0),reverse_a=m(b0+G+C-A0),reverse_all=m(b0-G-C-A0),unbased=m(G+C+A0),projection=m(-pi0*np.array([r['zproj'] for r in rs])),lon_shift=m(-vs,l),lon_reverse=m(vs,l),lon_zero=m(0*l,l))
if __name__=='__main__':
    print(json.dumps(dict(scale=scale,pi0=pi0,b0=b0,all=summary(rows),proxy_daylight=summary([r for r in rows if r['day']]),modern_daylight=summary([r for r in rows if r['alt']>=0]),windows=[dict(all=summary([r for r in rows if r['w']==w]),modern_daylight=summary([r for r in rows if r['w']==w and r['alt']>=0])) for w in [-1,0,1]]),indent=2))
