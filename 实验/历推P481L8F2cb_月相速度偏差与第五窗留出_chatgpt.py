# P481L8F2cb. Core independently executed with Python / Swiss 2.10.03.
# This saved entry uses F2by/F2bc upstream; assembled CLI not independently run.
from pathlib import Path
from scipy.optimize import brentq
p=Path(__file__).with_name("历推P481L8F2by_定望入交与全球月食外验_chatgpt.py")
exec(compile(p.read_text(encoding="utf-8").split("if __name__=='__main__':")[0],str(p),"exec"))
V1=[1012,1026,1042,1060,1078,1096,1115,1134,1153,1172,1191,1209,1223,1234]
V2=[1234,1220,1203,1185,1167,1149,1131,1112,1093,1074,1056,1039,1024,1012]
Z=F(920446199,2520000);fac=360/float(Z);AU=149597870.7
xs=[];vs=[];widths=[]
for i,ar in enumerate([V1,V2]):
    start=i*A/(2*DAY)
    for j,r in enumerate(ar):
        width=min(1,A/(2*DAY)-j)
        xs.append(start+j+width/2);vs.append(r/84*fac);widths.append(width)
xs=np.array(xs);vs=np.array(vs);widths=np.array(widths);aper=A/DAY
def vstep(t):
    p=t%A;s=int(p>=A//2);return [V1,V2][s][min(13,(p-s*A//2)//DAY)]/84*fac
def vinterp(t):return np.interp((t%A)/DAY,xs,vs,period=aper)
vmean=np.average(vs,weights=widths);norm=np.average(np.sqrt(vmean/vs),weights=widths)
def pos(t):
    m=swe.calc_ut(t,swe.MOON,swe.FLG_MOSEPH|swe.FLG_SPEED)[0]
    s=swe.calc_ut(t,swe.SUN,swe.FLG_MOSEPH|swe.FLG_SPEED)[0]
    return (m[0]-s[0])%360-180,m,s
def collect(w,phase=2):
    out=[]
    for k in range((N+71*w)*Y//P,(N+71*(w+1))*Y//P):
        t=k*P+phase*P//4;sm=lerp(solar,t%Y);lm=lerp(mt,t%A);dt=t+sm+lm
        z=(t+sm+trunc(lm*202,2573))%J;p=z%(J//2);d=min(p,J//2-p)/S
        u=dt/DAY+off-.5-lon/360
        fn=lambda j:(pos(j)[0]+360-phase*90)%360-180
        g=brentq(fn,u-2,u+2,xtol=1e-9)
        _,m,s=pos(g)
        m0=swe.calc_ut(g-.5,swe.MOON,swe.FLG_MOSEPH)[0][0];m1=swe.calc_ut(g+.5,swe.MOON,swe.FLG_MOSEPH)[0][0]
        avg=(m1-m0)%360
        out.append([w,k,t,dt,z,d,u,g,m[1]+s[1] if phase==2 else m[1]-s[1],m[2]*AU,m[3],avg,vstep(t),vstep(dt),vinterp(t),vinterp(dt)])
    return np.array(out)
def metric(a,b):return [float(np.mean(abs(a-b))),float(np.mean(a-b)),float(np.corrcoef(a,b)[0,1])]
def speedstats(r):
    return {k:{'instant':metric(r[:,i],r[:,10]),'24h':metric(r[:,i],r[:,11])} for k,i in [('step_mean',12),('step_true',13),('interp_mean',14),('interp_true',15)]}
def distance(r):
    a=384400*np.sqrt(vmean/r[:,12])/norm;b=384400*np.sqrt(vmean/r[:,14])/norm
    return [float(np.mean(abs(384400-r[:,9]))),metric(a,r[:,9]),metric(b,r[:,9])]
ac=np.r_[0,np.cumsum([187,171,147,115,75,27])]
b=np.array([193,181,161,133,97,53,1])/15
assert ac[-1]==722
def tbl(x):
    x=np.clip(x,0,90);i=np.minimum(5,(x//15).astype(int));t=x-15*i
    return ac[i]+b[i]*t+(b[i+1]-b[i])*t*t/30
def latstats(a):
    d=a[:,5];sg=np.where(a[:,4]>=J//2,1,-1);theta=d*360/(J/S)
    vals=[sg*np.degrees(np.arcsin(np.sin(np.radians(5.145))*np.sin(np.radians(theta)))),sg*tbl(theta)*fac/120,sg*tbl(d*11/7303)*fac/120,sg*tbl(theta)*5.145/722,sg*tbl(d*11/7303)*5.145/722]
    mask=d<9737.1744
    return {'n':len(a),'gate':int(mask.sum()),'all':[float(np.mean(abs(v-a[:,8]))) for v in vals],'gate_mae':[float(np.mean(abs(v[mask]-a[mask,8]))) for v in vals]}
if __name__=='__main__':
    r=np.concatenate([collect(w) for w in [-1,0,1,2,3]])
    old=r[r[:,0]<3];new=r[r[:,0]==3]
    assert len(old)==3513 and len(new)==878
    phases=[collect(3,p) for p in range(4)]
    print(json.dumps(dict(vmean=float(vmean),norm=float(norm),old=dict(speed=speedstats(old),distance=distance(old),latitude=latstats(old)),new=dict(speed=speedstats(new),distance=distance(new),latitude=latstats(new)),phases=[dict(n=len(q),mean_speed=float(np.mean(q[:,10])),rates=speedstats(q)) for q in phases],peak=float(F(722,120)*360/Z)),indent=2))
