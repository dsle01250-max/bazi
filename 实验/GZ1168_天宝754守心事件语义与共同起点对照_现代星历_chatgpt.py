import math, json, swisseph as s
from pathlib import Path
I=json.loads((Path(__file__).resolve().parent.parent/"原始证据/GZ1168_天宝754守心事件语义与共同起点对照输入_chatgpt.json").read_text())
R=math.pi/180
jd=s.julday(*I['calendar']['date'],0,s.JUL_CAL)-I['calendar']['longitude']/360+.5
flags=s.FLG_MOSEPH|s.FLG_NONUT|s.FLG_SPEED
def star(a,d,t):
 T=(t-2451545)/36525;a*=R;d*=R
 zeta=(2306.2181*T+.30188*T*T+.017998*T**3)/3600*R
 z=(2306.2181*T+1.09468*T*T+.018203*T**3)/3600*R
 th=(2004.3109*T-.42665*T*T-.041833*T**3)/3600*R
 A=math.cos(d)*math.sin(a+zeta);B=math.cos(th)*math.cos(d)*math.cos(a+zeta)-math.sin(th)*math.sin(d);D=math.sin(th)*math.cos(d)*math.cos(a+zeta)+math.cos(th)*math.sin(d)
 return math.atan2(A,B)+z,math.asin(D)
def distance(t):
 e=s.calc_ut(t,s.MARS,flags|s.FLG_EQUATORIAL)[0];a,d=e[0]*R,e[1]*R
 return [math.acos(max(-1,min(1,math.sin(d)*math.sin(ds)+math.cos(d)*math.cos(ds)*math.cos(a-as_))))/R for as_,ds in [star(*v,t) for v in I['stars']]]
def run():
 ds=[distance(jd+i/4) for i in range(-120,401)]
 spans=[]
 for th in [1,2,3,4,5]:
  out={'threshold':th}
  for k,f in [('three',min),('alpha',lambda v:v[1])]:
   start=None;ss=[]
   for i,v in enumerate(ds+[[999]*3]):
    if f(v)<=th and start is None:start=i
    if f(v)>th and start is not None:
     ss.append([(start-120)/4,(i-1-120)/4,(i-1-start)/4]);start=None
   out[k]=ss
  spans.append(out)
 rows=[]
 for d in [0,10,20,25,28,30,40,50]:
  e=s.calc_ut(jd+d,s.MARS,flags)[0];rows.append([d,e[0],e[3]])
 return {'version':s.version,'jd':jd,'rows':rows,'spans':spans}
if __name__=='__main__':print(json.dumps(run(),indent=2))
