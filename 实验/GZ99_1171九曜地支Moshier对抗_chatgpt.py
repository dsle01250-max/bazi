# GZ99 reproducible; requires pyswisseph (tested 2.10.03)
import swisseph as swe
import math, json
months=dict(zip(range(6,13),[2148951,2148981,2149010,2149039,2149069,2149098,2149128]))
ids={"日":swe.SUN,"木":swe.JUPITER,"火":swe.MARS,"土":swe.SATURN,"金":swe.VENUS,"水":swe.MERCURY}
rows=[["日",6,18,6],["日",7,16,5],["日",8,20,4],["日",9,23,3],["日",10,22,2],["日",11,20,1],["日",12,17,0],["木",6,20,8],["火",6,7,5],["火",7,28,4],["土",6,27,7],["土",8,3,6],["土",9,3,5],["金",7,7,7],["金",7,27,6],["金",8,13,3],["金",10,16,11],["水",7,12,9],["水",7,26,4]]
def wrap(x): return (x+180)%360-180
def calc(name,m,d,b,offset=0,planet=None):
    jd=months[m]+d-1-.5+(2*b-8)/24+offset
    x,flag=swe.calc_ut(jd,ids[name] if planet is None else planet,swe.FLG_MOSEPH|swe.FLG_SPEED)
    assert flag&swe.FLG_MOSEPH
    return x[0],x[3],flag
out=[]
for name,m,d,b in rows:
    x,v,f=calc(name,m,d,b)
    target=(10-b)%12*30
    out.append([name,m,d,b,x,v,wrap(x-target)])
sat=[r for r in rows if r[0]=="土"]
sens=[[calc(*r,offset=o)[0] for o in [-1,0,1]] for r in sat]
alt=[]
for p in [swe.SUN,swe.MERCURY,swe.VENUS,swe.MARS,swe.JUPITER,swe.SATURN,swe.MOON]:
    a=[calc(*r,planet=p)[0] for r in sat]
    dif=[wrap(x-a[0]) for x in a]
    err=[math.sqrt(sum(wrap(d-s*t)**2 for d,t in zip(dif,[0,30,60]))/3) for s in [1,-1]]
    alt.append([swe.get_planet_name(p),dif,err])
assert len(out)==19 and abs(wrap(sens[2][1]-sens[0][1])+4.5169271945276)<1e-5
print(json.dumps({"version":swe.version,"rows":out,"saturn_sensitivity":sens,"alternative_planet_relative":alt},ensure_ascii=False,indent=2))
