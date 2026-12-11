import swisseph as s, json, bisect, math
from datetime import date,timedelta
F=s.FLG_MOSEPH
IST=5.5/24
M=248057/8400

def jd(d): return s.julday(d.year,d.month,d.day,0)-IST

def phase(t):
    return (s.calc_ut(t,s.MOON,F)[0][0]-s.calc_ut(t,s.SUN,F)[0][0])%360

def root(fn,a,b):
    assert fn(a)<=0<=fn(b)
    for _ in range(36):
        m=(a+b)/2
        if fn(m)<0: a=m
        else: b=m
    return (a+b)/2

start=jd(date(2024,1,1)); new=[]
a=start
for i in range(1,1501):
    b=start+i/4
    if phase(a)>350 and phase(b)<10:
        new.append(root(lambda t:(phase(t)+180)%360-180,a,b))
    a=b
    if len(new)==13: break
assert len(new)==13
true=[]; uniform=[]
for a,b in zip(new,new[1:]):
    true.append(a); uniform.append(a)
    for k in range(1,30):
        uniform.append(a+(b-a)*k/30)
        def fn(t):
            p=phase(t); expected=360*(t-a)/(b-a)
            return p+360*round((expected-p)/360)-12*k
        true.append(root(fn,a,b))
true.append(new[-1]); uniform.append(new[-1])
fixed=[new[0]+k*M/30 for k in range(362)]
geo={'central':(82.5,23+11/60,0),'ujjain':(75.78,23.18,0)}
dates=[]; t=date(2024,1,1)
while jd(t)<=new[-1]:
    if jd(t)>new[0] and jd(t)+1<new[-1]: dates.append(t)
    t+=timedelta(days=1)
clocks={'midnight':[jd(d) for d in dates]}
for loc,g in geo.items():
    times=[]
    for d in dates:
        res,arr=s.rise_trans(jd(d),s.SUN,s.CALC_RISE,g,1013.25,15,F)
        assert res==0 and jd(d)<arr[0]<jd(d)+1
        times.append(arr[0])
    clocks[loc]=times
models={'true':true,'uniform':uniform,'fixed':fixed}
ranks={(m,c):[bisect.bisect_right(v,t)-1 for t in ts] for m,v in models.items() for c,ts in clocks.items()}
counts={}; anomalies={}
for (m,c),r in ranks.items():
    ds=[b-a for a,b in zip(r,r[1:])]; assert set(ds)<=set((0,1,2))
    counts[m+'/'+c]=[ds.count(i) for i in (0,1,2)]
    anomalies[m+'/'+c]=[str(dates[i]) for i,n in enumerate(ds) if n!=1]
def mismatch(a,b):
    x,y=ranks[a],ranks[b]
    dx=[v-u for u,v in zip(x,x[1:])];dy=[v-u for u,v in zip(y,y[1:])]
    return [sum(u!=v for u,v in zip(x,y)),sum(u!=v for u,v in zip(dx,dy))]
comparisons={}
for c in clocks:
    comparisons['true-uniform/'+c]=mismatch(('true',c),('uniform',c))
    comparisons['true-fixed/'+c]=mismatch(('true',c),('fixed',c))
for m in models:
    comparisons[m+'/midnight-central']=mismatch((m,'midnight'),(m,'central'))
    comparisons[m+'/central-ujjain']=mismatch((m,'central'),(m,'ujjain'))
examples=[]
for i,d in enumerate(dates[:-1]):
    a=ranks['true','central'];b=ranks['true','ujjain'];u=ranks['uniform','central'];z=ranks['true','midnight']
    if a[i+1]-a[i]!=b[i+1]-b[i] or (a[i+1]-a[i]==0 and len(examples)<4):
        examples.append([str(d),*[ [r[i]%30+1,r[i+1]%30+1,r[i+1]-r[i]] for r in (z,a,b,u)]])
    if len(examples)>=10:break
fmt=lambda t:round(t,8)
out={'version':s.version,'engine':'Moshier geocentric apparent ecliptic of date; UT; IST; sunrise upper limb with refraction 1013.25 hPa 15 C','new_moons_jd_ut':[fmt(t) for t in new],'date_range':[str(dates[0]),str(dates[-1])],'samples':len(dates),'intervals':len(dates)-1,'counts_0_1_2':counts,'mismatch_label_interval':comparisons,'true_tithi_hours_min_max':[round(min(b-a for a,b in zip(true,true[1:]))*24,5),round(max(b-a for a,b in zip(true,true[1:]))*24,5)],'uniform_tithi_hours_min_max':[round(min(b-a for a,b in zip(uniform,uniform[1:]))*24,5),round(max(b-a for a,b in zip(uniform,uniform[1:]))*24,5)],'max_true_uniform_boundary_hours':round(max(abs(a-b) for a,b in zip(true,uniform))*24,5),'max_fixed_new_moon_error_hours':round(max(abs(new[k]-fixed[k*30]) for k in range(13))*24,5),'examples_midnight_central_ujjain_uniformcentral':examples}
print(json.dumps(out,ensure_ascii=False,sort_keys=True,separators=(',',':')))
