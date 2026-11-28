# GZ177: reproduces the executed N77 decomposition and 53-event pilot.
# No modern ephemeris values enter I/J predictions.
from pathlib import Path
import runpy,json,numpy as np
from scipy.optimize import brentq
g=runpy.run_path(str(Path(__file__).with_name("GZ175_Swiss四相连续黄经及冻结宫界外验_chatgpt.py")))
Y,S,T,C,Q,M,k,BASE,p,q,lunar,v,solar,pos,wrap,stats,swe=[g[x] for x in ["Y","S","T","C","Q","M","k","BASE","p","q","lunar","v","solar","pos","wrap","stats","swe"]]
N=77;mid=N*(3652425-N//100)/1e4;Rp,U=20.205,13.0205;start=mid-(mid+Rp)%S
ts0=lambda i:start+i*S/4
d1=lambda i:ts0(i)+.082*(solar(ts0(i)-mid)+lunar(ts0(i)+U))/v(ts0(i)+U)
corr=lambda t:(2+29/60)*np.sin(2*np.pi*(t-start)/S)*np.cos(2*np.pi*((t-start)/S-(t+U)/T))
def at(i):
    t=ts0(i);tt=d1(i)
    if i%2==0:return tt
    f=lambda x:(x-t)*360/S-(solar(x-mid)+lunar(x+U))*k
    return brentq(lambda x:f(x)-f(tt)+corr(x),t-.9,t+.9)
ia=np.arange(4,9);ats=np.array([at(i) for i in ia])
tr=np.array([brentq(lambda x:wrap(pos(x,swe.MOON)-pos(x,swe.SUN)-90*i),t-1.5,t+1.5) for i,t in zip(ia,ats)])
solerr=np.array([wrap(270+(t-mid+solar(t-mid))*k-pos(t,swe.SUN)) for t in ats])
anchorerr=np.array([wrap(270+(t-mid+solar(t-mid)+i*Q)*k-pos(t,swe.MOON)) for i,t in zip(ia,ats)])
shape=lambda t:M*t-lunar(t+U)
def model(times, solar_true=False,wave=False):
    def sh(t):return shape(t)+(corr(t)/k if wave else 0)
    off=np.array([((t-mid+solar(t-mid))*k if not solar_true else (t-mid+solar(t-mid))*k-wrap(270+(t-mid+solar(t-mid))*k-pos(t,swe.SUN)))+i*90-sh(t)*k for i,t in zip(ia,times)])
    return lambda t:270+sh(t)*k+np.interp(t,times,off)
mods={name:model(tr if name[0]=='T' else ats,name[1]=='S',name[2]=='W') for name in ['E00','ES0','T00','TS0','E0W','TSW']}
rows=np.array(json.loads(Path(__file__).with_name("GZ176_N77及N128全年候选宫界核对_chatgpt.json").read_text(encoding="utf-8"))[0]['rows'],dtype=float)
rows=rows[(rows[:,3]>=ats[0]-mid-3)&(rows[:,3]<ats[-1]-mid+3)]
root=np.array([brentq(lambda x:wrap(pos(x,swe.MOON)-h),mid+t-1.5,mid+t+1.5) for z,r,h,t,gg,j in rows])
mask=(root>=tr[0])&(root<tr[-1]);t=rows[mask,3]+mid;h=rows[mask,2];truth=np.array([pos(x,swe.MOON) for x in t])
cont=np.array([mods['E00'](x) for x in t]);total=wrap(h-truth);daily=wrap(h-cont);continuous=wrap(cont-truth)
ts=np.linspace(tr[0],tr[-1],241);truth=np.array([pos(x,swe.MOON) for x in ts])
out=dict(swiss=swe.version,anchors=np.c_[ats-mid,tr-mid,(ats-tr)*1440,solerr,anchorerr].tolist(),decomposition=dict(total=stats(total),daily=stats(daily),continuous=stats(continuous),residual=float(max(abs(total-daily-continuous))),correlation=float(np.corrcoef(daily,continuous)[0,1])),continuous={name:stats(wrap(np.array([m(x) for x in ts])-truth)) for name,m in mods.items()},events=np.c_[rows[mask,0],root[mask]-mid,(rows[mask,3:]+mid-root[mask,None])*1440,total,daily,continuous].tolist())
pool=[];pilot_out=[]
for item in json.loads(Path(__file__).with_name("GZ177_四留出首月EI J冻结宫界_chatgpt.json".replace("EI J","EIJ")).read_text(encoding="utf-8")):
    md=item['mid'];phase=lambda t:wrap(pos(t,swe.MOON)-pos(t,swe.SUN))
    a,b=[brentq(phase,md+x-1.5,md+x+1.5) for x in [item['lo'],item['hi']]]
    rs=np.array(item['rows']);rr=np.array([brentq(lambda x:wrap(pos(x,swe.MOON)-h),md+t-1.5,md+t+1.5) for z,h,t,_,_ in rs])
    sel=(rr>=a)&(rr<b);e=(rs[sel,2:]+md-rr[sel,None])*1440;pool.extend(e)
    pilot_out.append(dict(N=item['N'],stats=[stats(e[:,j]) for j in range(3)],missing_extra=[(int(sum(sel&~((rs[:,j]+md>=a)&(rs[:,j]+md<b)))),int(sum(~sel&((rs[:,j]+md>=a)&(rs[:,j]+md<b))))) for j in range(2,5)]))
out['pilot']=pilot_out;out['pool']=[stats(np.array(pool)[:,j]) for j in range(3)]
print(json.dumps(out,ensure_ascii=False,indent=2))
