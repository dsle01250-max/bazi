import math, json, swisseph as s
from pathlib import Path
I=json.loads((Path(__file__).resolve().parent.parent/"原始证据/GZ1171_光化900金星见伏预报观测分层与崇玄名义接口输入_chatgpt.json").read_text())
R=math.pi/180
lon,lat=I['site']['lon'],I['site']['lat']
flags=s.FLG_MOSEPH|s.FLG_NONUT|s.FLG_SPEED
jd=s.julday(*I['events'][0]['date'],0,s.JUL_CAL)
def root(f,a,b):
 fa=f(a);assert fa*f(b)<=0
 for _ in range(45):
  m=(a+b)/2
  if f(m)*fa>0:a=m;fa=f(a)
  else:b=m
 return (a+b)/2
def alt(t,p):
 e=s.calc_ut(t,p,flags|s.FLG_EQUATORIAL)[0]
 H=(s.sidtime(t)*15+lon-e[0])*R
 return math.asin(math.sin(lat*R)*math.sin(e[1]*R)+math.cos(lat*R)*math.cos(e[1]*R)*math.cos(H))/R
def noon_dl(d):
 t=jd+d+.5-lon/360
 return (s.calc_ut(t,s.VENUS,flags)[0][0]-s.calc_ut(t,s.SUN,flags)[0][0]+180)%360-180
def row(d):
 t=jd+d+.5-lon/360
 e=s.calc_ut(t,s.VENUS,flags)[0];u=s.calc_ut(t,s.SUN,flags)[0];dl=noon_dl(d)
 sep=math.acos(math.cos(e[1]*R)*math.cos(u[1]*R)*math.cos(dl*R)+math.sin(e[1]*R)*math.sin(u[1]*R))/R
 dusk=[alt(root(lambda x:alt(x,s.SUN)-h,t,t+.5),s.VENUS) for h in I['sunAlt']]
 dawn=alt(root(lambda x:alt(x,s.SUN)+6,t-.5,t),s.VENUS)
 return [d,dl,sep,e[1],e[3]-u[3],s.pheno_ut(t,s.VENUS,s.FLG_MOSEPH)[4],*dusk,dawn]
def run():
 rows=[row(d) for d in range(I['grid'][0],I['grid'][1]+1)]
 th=I['thresholds']['venus']*360/I['C'];z=root(lambda d:noon_dl(d)-th,-60,0)
 gates=[[h,ah,next((r[0] for r in rows if r[6+k]>=ah),None)] for k,h in enumerate(I['sunAlt']) for ah in I['planetAlt']]
 return {'version':s.version,'jd':jd,'gz':[(int(jd+.5)+49)%60,(int(jd+15+.5)+49)%60],'root':{'threshold':th,'relativeDay':z,'UT':jd+z+.5-lon/360,'LMT':s.revjul(jd+z+.5,s.JUL_CAL)},'rows':rows,'gates':gates}
if __name__=='__main__':print(json.dumps(run(),indent=2))
