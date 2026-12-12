import json, math
import swisseph as s
# Source: Zhao 2022 X37 two editorial tables. Day/hour as written, unknown hours widened.
# Time convention is a conditional local mean time +7 h, not a recovered historical meridian.
rows=[('木','JUPITER',1,4,5,7,'寅','direct?'),('火','MARS',1,29,11,13,'未','unspecified'),('日','SUN',2,29,13,15,'戌','unspecified'),('金','VENUS',2,6,15,17,'戌','unspecified'),('金','VENUS',3,25,0,24,'酉','unspecified'),('金','VENUS',3,28,11,13,'申','unspecified'),('水','MERCURY',1,18,3,5,'丑','retro'),('水','MERCURY',1,25,7,9,'子','unspecified'),('水','MERCURY',2,20,13,15,'亥','unspecified'),('水','MERCURY',3,7,3,5,'戌','unspecified'),('水','MERCURY',3,20,21,23,'酉','unspecified')]
starts=[0,30,59,89]; base=s.julday(1094,1,19,0,s.JUL_CAL); zodiac='戌酉申未午巳辰卯寅丑子亥'
s.set_sid_mode(s.SIDM_LAHIRI)
flags=s.FLG_MOSEPH|s.FLG_SPEED
def calc(t,p,mode): return s.calc_ut(t,getattr(s,p),flags|(s.FLG_SIDEREAL if mode=='sidereal' else 0))[0]
def time(m,d,h):return base+starts[m-1]+d-1+(h-7)/24
res=[]
for name,p,m,d,a,b,br,status in rows:
 t=time(m,d,(a+b)/2); x=calc(t,p,'tropical'); y=calc(t,p,'sidereal'); low=30*zodiac.index(br)
 def inside(v):return (v-low)%360<30
 # ingress residual to lower edge for prograde; upper edge for explicit retrograde
 edge=(low+30 if status=='retro' else low)%360
 err=(x[0]-edge+180)%360-180
 # wider 1-day civil date uncertainty, entire written day, not historical fit
 robust={mode:any(inside(calc(time(m,d,h),p,mode)[0]) for h in range(-24,49)) for mode in ('tropical','sidereal')}
 res.append(dict(planet=name,month=m,day=d,target=br,tropical=round(x[0],6),sidereal=round(y[0],6),speed=round(x[3],6),tropical_match=inside(x[0]),sidereal_match=inside(y[0]),edge_residual_deg=round(err,6),wide=robust))
# Compare sign occupancy versus exact ingress: hypothetical common zodiac rotation.
# Integer tenths grid, interval containment, no use as historical calibration.
scores=[sum((r['tropical']-k/10-30*zodiac.index(r['target']))%360<30 for r in res) for k in range(-300,301)]
# Roots of stationary points around cited dates (unambiguous day, broad ±30 days).
stations=[]
for name,p,m,d,target in [('木','JUPITER',3,5,'station'),('木','JUPITER',4,3,'retro'),('土','SATURN',2,19,'station'),('土','SATURN',3,28,'direct')]:
 t=time(m,d,12); v=calc(t,p,'tropical')[3]; roots=[]
 for k in range(-30,30):
  a=t+k;b=a+1;va=calc(a,p,'tropical')[3];vb=calc(b,p,'tropical')[3]
  if va*vb>0:continue
  for _ in range(36):
   mid=(a+b)/2;vm=calc(mid,p,'tropical')[3]
   if va*vm<=0:b=mid
   else:a=mid;va=vm
  root=(a+b)/2;roots.append({'delta_days':round(root-t,6),'from': 'direct' if calc(root-.1,p,'tropical')[3]>0 else 'retro','to':'direct' if calc(root+.1,p,'tropical')[3]>0 else 'retro'})
 stations.append(dict(planet=name,month=m,day=d,target=target,speed=round(v,6),roots=roots))
out=dict(version=s.version,scope='modern conditional comparison; zodiac branch mapping from Ming source; historical coordinates/meridian/producer not recovered',rows=res,counts={k:sum(r[k] for r in res) for k in ('tropical_match','sidereal_match')},wide_counts={k:sum(r['wide'][k] for r in res) for k in ('tropical','sidereal')},rotation_scan={'max':max(scores),'best_offsets_deg':[k/10 for k,v in zip(range(-300,301),scores) if v==max(scores)]},stations=stations)
print(json.dumps(out,ensure_ascii=False,indent=2))
