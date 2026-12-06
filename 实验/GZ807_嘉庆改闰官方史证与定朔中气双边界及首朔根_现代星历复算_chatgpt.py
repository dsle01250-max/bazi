import swisseph as s
from scipy.optimize import brentq
import json
start=s.julday(1812,11,1,0); end=s.julday(1815,2,1,0)
def lon(j,p):return s.calc_ut(j,p,s.FLG_MOSEPH)[0][0]
def f(j,l,moon):return ((lon(j,s.MOON)-lon(j,s.SUN) if moon else lon(j,s.SUN))-l+180)%360-180
def roots(l,moon=False):
 out=[]
 for i in range(int(end-start)):
  a=start+i;b=a+1;x,y=f(a,l,moon),f(b,l,moon)
  if x<=0<y and y-x<180:out.append(brentq(lambda j:f(j,l,moon),a,b,xtol=1e-9))
 return out
def civil(j,offs=116.4/360,lat=True):return int(j+.5+offs+(s.time_equ(j) if lat else 0))
def fields(j):return [civil(j),civil(j,lat=False),civil(j,8/24,False)]
moons=roots(0,True);terms=sorted((j,l) for l in range(0,360,30) for j in roots(l))
print(json.dumps(dict(moons=[[round((j-start)*86400),*fields(j)] for j in moons],terms=[[round((j-start)*86400),l,*fields(j)] for j,l in terms]),separators=(',',':')))
