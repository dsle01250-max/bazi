# GZ304 -- retrospective modern ephemeris, not an ancient rule
import swisseph as s, numpy as np, json
def samples(y0,y1,cal):
    days=np.arange(s.julday(y0,1,1,0,cal),s.julday(y1,1,1,0,cal))
    sun=np.array([s.calc_ut(float(j),s.SUN,s.FLG_MOSEPH|s.FLG_SPEED)[0] for j in days])
    out={}
    for p in [s.MERCURY,s.VENUS,s.MARS,s.JUPITER,s.SATURN]:
        a=np.array([s.calc_ut(float(j),p,s.FLG_MOSEPH|s.FLG_SPEED)[0] for j in days])
        out[s.get_planet_name(p)]=(np.abs((a[:,0]-sun[:,0]+180)%360-180),a[:,2]<sun[:,2],a[:,3]<0)
    return out
train=samples(100,125,s.JUL_CAL); test=samples(2020,2025,s.GREG_CAL)
def stats(pred,y):
    tp=int((pred&y).sum());fp=int((pred&~y).sum());fn=int((~pred&y).sum());tn=int((~pred&~y).sum())
    return [tp,fp,fn,tn]
def ba(c):
    tp,fp,fn,tn=c
    return .5*(tp/(tp+fn)+tn/(tn+fp))
out={}
for name,(e,d,y) in train.items():
    inner=name in ['Mercury','Venus']
    results={}
    for gate in ([False,True] if inner else [False]):
        def pred(e,d,t):return ((e<=t) & (d if gate else True)) if inner else e>=t
        t=max(range(181),key=lambda t:ba(stats(pred(e,d,t),y)))
        a=stats(pred(e,d,t),y); ee,dd,yy=test[name];b=stats(pred(ee,dd,t),yy)
        results[str(gate)]={'threshold':t,'train':a,'holdout':b,'BA_train':ba(a),'BA_holdout':ba(b)}
    out[name]=results
print(json.dumps(out,indent=2))
