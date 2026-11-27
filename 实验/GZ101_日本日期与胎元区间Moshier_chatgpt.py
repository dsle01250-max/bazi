# GZ101: independent date/phase and fetal-month sensitivity. Requires pyswisseph/scipy.
import swisseph as s
from scipy.optimize import brentq
from math import sqrt
import json
n="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"; n27=n.replace("牛","")
st="甲乙丙丁戊己庚辛壬癸"; br="子丑寅卯辰巳午未申酉戌亥"
def gan(j):
 i=(j+49)%60
 return st[i%10]+br[i%12]
def sl(j,p=s.SUN):return s.calc_ut(j,p,s.FLG_MOSEPH)[0][0]
def wrap(x):return (x+180)%360-180
cases=[]
for name,j,m,d,daj in [("P4071",2061016,9,9,"翼"),("5722",2148701,9,17,"箕"),("Japan",2127595,12,25,"井")]:
 w="翼角氐心箕女室娄昴觜鬼星"[m-1]
 cases.append([name,j,gan(j),n[(j+11)%28],n[(10+2*(m-1)+d-1)%28],n27[(n27.index(w)+d-15)%27],daj])
ref=[302.64,245.08,103.79,153.96,342.28,307.33,321.38,.97,181.16]
japan=[]
for day,cal in [(14,s.JUL_CAL),(15,s.JUL_CAL),(15,s.GREG_CAL)]:
 j=int(s.julday(1113,1,day,12,cal));jd=j-.5+(2-9)/24
 a=[sl(jd,p) for p in [s.SUN,s.MOON,s.JUPITER,s.MARS,s.SATURN,s.VENUS,s.MERCURY,s.MEAN_NODE,s.MEAN_APOG]]
 e=[wrap(x-y) for x,y in zip(a,ref)]
 japan.append(dict(day=day,cal=cal,j=j,gan=gan(j),week=j%7,lodge=n[(j+11)%28],epoch=s.revjul(j-165428,s.JUL_CAL),positions=a,errors=e,rmse=sqrt(sum(x*x for x in e)/9)))
r=brentq(lambda x:sl(x)-330,s.julday(660,2,14,0,s.JUL_CAL),s.julday(660,2,17,0,s.JUL_CAL))
b=2148701;jan=int(s.julday(1170,1,19,12,s.JUL_CAL));feb=int(s.julday(1170,2,18,12,s.JUL_CAL))
q1=brentq(lambda x:sl(x)-315,s.julday(1170,1,27,0,s.JUL_CAL),s.julday(1170,1,31,0,s.JUL_CAL))
q2=brentq(lambda x:sl(x)-345,s.julday(1170,2,25,0,s.JUL_CAL),s.julday(1170,3,5,0,s.JUL_CAL))
lunar=set(range(b-feb+1,b-jan+1));solar={k for k in range(200,350) if 315<=sl(b-.5-k)<345}
assert (min(lunar),max(lunar),min(solar),max(solar),len(lunar&solar))==(253,282,243,272,20)
assert japan[0]["gan"]=="戊申" and japan[1]["gan"]=="己酉"
print(json.dumps(dict(cases=cases,japan=japan,rainwater=s.revjul(r,s.JUL_CAL),solarBoundaries=[s.revjul(q+8/24,s.JUL_CAL) for q in [q1,q2]],lunar=sorted(lunar),solar=sorted(solar),overlap=sorted(lunar&solar)),ensure_ascii=False,indent=2))
