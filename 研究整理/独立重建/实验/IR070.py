import swisseph as s, json, math
from datetime import date,timedelta
F=s.FLG_MOSEPH
start=date(1894,8,31)
obs=list(range(1,14))+[13,14,15]+list(range(16,22))+list(range(23,31))
assert len(obs)==30
# 60 gh is a no-ending sentinel, not an observed boundary.
times=[(43,59),(39,47),(36,31),(34,23),(33,26),(33,58),(35,29),(38,16),(42,9),(46,48),(51,43),(56,44),None,(1,23),(5,18),(8,11),(9,59),(10,30),(9,35),(7,26),(4,19),(0,16),(49,55),(44,9),(38,9),(32,9),(26,17),(20,45),(15,48),(11,40)]
P=73+55/60; L=75+46/60; lat=18.52

def phase(t):return (s.calc_ut(t,s.MOON,F)[0][0]-s.calc_ut(t,s.SUN,F)[0][0])%360

def signed(t,target):return (phase(t)-target+180)%360-180

def crossing(t,target):
 a,b=t-2,t+2
 assert signed(a,target)<0<signed(b,target)
 for _ in range(40):
  m=(a+b)/2
  if signed(m,target)<0:a=m
  else:b=m
 return (a+b)/2

def jd(d):return s.julday(d.year,d.month,d.day,0)
new0=crossing(jd(start),0);new1=crossing(new0+29.53,0)
models={}
for name,lon,app in [('poona_mean',P,False),('lanka_mean',L,False),('poona_apparent',P,True)]:
 rows=[]
 for i,label in enumerate(obs):
  d=start+timedelta(days=i);t=jd(d)+.25-lon/360
  if app:
   res,arr=s.rise_trans(jd(d)-lon/360,s.SUN,s.CALC_RISE,(lon,lat,0),1013.25,15,F);assert res==0;t=arr[0]
  p=phase(t);n=int(p//12)+1;u=int(math.floor(30*(t-new0)/(new1-new0)))%30+1
  pred=crossing(t,label*12%360);recorded=None if times[i] is None else (times[i][0]*60+times[i][1])*0.4
  residual=None if recorded is None else round((pred-t)*1440-recorded,3)
  rows.append([str(d),label,n,u,residual])
 models[name]={'labelHits':sum(r[1]==r[2] for r in rows),'uniformHits':sum(r[1]==r[3] for r in rows),'trueLabels':[r[2] for r in rows],'uniformLabels':[r[3] for r in rows],'boundaryResidualMin':[r[4] for r in rows],'errors':[r for r in rows if r[1]!=r[2]],'maxAbsBoundaryResidualMin':max(abs(r[4]) for r in rows if r[4] is not None)}
# Sewell's refined historical table gives tithi 13 end 6 min before Lanka mean sunrise; only longitude changed.
margin=-6+(L-P)*4
print(json.dumps({'version':s.version,'new_moons_jd_ut':[new0,new1],'models':models,'sewell_refined_margin_poona_min':margin,'source_table_margin_poona_min':(60+23)*.4},ensure_ascii=False,separators=(',',':'),sort_keys=True))
