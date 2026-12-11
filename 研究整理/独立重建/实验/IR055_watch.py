import json,swisseph as s
b=s.julday(434,9,4,0,s.JUL_CAL)
site=(118.78,32.03,0)
f=s.FLG_MOSEPH
ret,t=s.lun_eclipse_when(b-1,f)
assert ret&s.ECL_TOTAL
# Actual source dates, two contacts: U1 / U2. Fixed TT from library UT + library delta T.
tt=[(t[i]+s.deltat(t[i])-b)*24 for i in (2,4)]
assert 0<tt[0]<tt[1]<24
# local apparent time (hours measured from Julian 434-09-04 local midnight).
def lat(u):return (u-b)*24+site[0]/15+s.time_equ(u)*24
# Two solar-centre horizon events. No historical instrument or refraction assumed.
set_=s.rise_trans(b,s.SUN,s.CALC_SET|s.BIT_DISC_CENTER|s.BIT_NO_REFRACTION,site,flags=f)[1][0]
rise=s.rise_trans(set_,s.SUN,s.CALC_RISE|s.BIT_DISC_CENTER|s.BIT_NO_REFRACTION,site,flags=f)[1][0]
ss,sr=lat(set_),lat(rise)
# clock hypotheses: geometric sunset/sunrise, 36 min each side (later native rule proxy), fixed 12h, fixed 100-ke calls as negative control
# 4th watch, 2nd/4th call => zero-based slots 16 and 18. Midpoint convention; keep full intervals.
# 'chou initial' independent range [25,26] on local apparent time line; not used to fit anchor.
models=[('sunset_sunrise',ss,sr,25),('twilight_36min_proxy',ss+.6,sr-.6,25),('fixed_12h',18,30,25),('fixed_ke_negative',ss,ss+25*.24,25)]
rows=[]
for first in (2,3):
 for name,start,end,div in models:
    width=(end-start)/div
    bounds=[[start+j*width,start+(j+1)*width] for j in (14+first,18)]
    mid=[sum(v)/2 for v in bounds]
    # For interval-to-UT inversion, solve exact local apparent time using bisection.
    def ut(L):
        lo,hi=b,b+2
        for _ in range(45):
            m=(lo+hi)/2
            if lat(m)<L:lo=m
            else:hi=m
        return ((lo+hi)/2-b)*24
    dt=[[3600*(T-ut(v[1])),3600*(T-ut(v[0]))] for T,v in zip(tt,bounds)]
    dtmid=[3600*(T-ut(M)) for T,M in zip(tt,mid)]
    intersection=[max(v[0] for v in dt),min(v[1] for v in dt)]
    # refine first contact with independent chou range; do not infer precision from a preferred endpoint
    chou=[max(bounds[0][0],25),min(bounds[0][1],26)]
    chou_ok=chou[0]<=chou[1]
    refine=None
    if chou_ok:
        cdt=[3600*(tt[0]-ut(chou[1])),3600*(tt[0]-ut(chou[0]))]
        refine=[max(cdt[0],dt[1][0]),min(cdt[1],dt[1][1])]
    rows.append(dict(first_call=first,model=name,anchor=[start,end],call_minutes=width*60,local_intervals=bounds,local_midpoints=mid,mid_delta_t_seconds=dtmid,delta_t_intervals=dt,intersection=intersection,intersection_nonempty=intersection[0]<=intersection[1],chou_compatible=chou_ok,chou_refined_intersection=refine,chou_refined_nonempty=refine is not None and refine[0]<=refine[1],predicted_gap_minutes=(4-first)*width*60,allowed_gap_minutes=[(3-first)*width*60,(5-first)*width*60],physical_gap_minutes=(tt[1]-tt[0])*60))
assert len(rows)==8 and all(r['call_minutes']>0 for r in rows)
assert all(not r['intersection_nonempty'] for r in rows if r['first_call']==3)
assert sum(r['chou_refined_nonempty'] for r in rows if r['first_call']==2)==3
assert rows[-1]['chou_compatible']==False
print(json.dumps(dict(scope='modern TT + conditional historical clock interpretations; no original 5th century watch table or Delta T fit',version=s.version,site=site,tt_hours=tt,sunset_local=ss,sunrise_local=sr,library_delta_t_seconds=s.deltat(t[2])*86400,rows=rows),ensure_ascii=False,separators=(',',':')))
