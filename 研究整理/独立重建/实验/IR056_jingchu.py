from fractions import Fraction as F
import json
C=F(673150,1843); L=F(134630,4559)
W=dict(zip('斗牛女虛危室壁奎婁胃昴畢觜參井鬼柳星張翼軫角亢氐房心尾箕',[26+F(455,1843),8,12,10,17,16,9,16,12,14,11,16,2,9,33,4,15,7,18,18,17,12,9,15,5,5,18,11]))
A={}; z=F(0)
for k,w in W.items(): A[k]=z; z+=w
O=W['斗']-5
floor=lambda x:x.numerator//x.denominator
num=lambda x:round(float(x),9)
def pos(k,v):return A[k]+F(v)
def label(x):
 x%=C
 for k,w in W.items():
  if x<w:return [k,num(x)]
  x-=w
raise_if=lambda x: (_ for _ in ()).throw(ValueError(x))
def diff(x,y):return (x-y+C/2)%C-C/2
def year_index(y):return 4046+y-237-1
def months(n):
 m=floor(F(n*235,19)); end=floor(F((n+1)*235,19)); k=11
 for j in range(m,end):
  a=floor(j*L); b=floor((j+1)*L)
  q=[i for i in range(12) if a<=floor(n*C+i*C/12)<b]
  if j!=m and q:k=k%12+1
  yield k,not q,a,j,b-a

def solar(y,m,d):
 n=year_index(y)+(m>=11)
 candidates=[a for k,leap,a,j,w in months(n) if k==m and not leap]
 assert len(candidates)==1
 return (O+candidates[0]+d-1)%C
# Song shu vol.12, lines 596–597: transmitted data; no inferred observation date substituted.
wsdays=[7,18,29,11,21,2,13,25,6,16]
shadow=[None,(11,15),(11,26),None,(11,18),(10,29),(11,10),(11,21),(11,3),None]
wrows=[]
for y,reported,sh in zip(range(434,444),wsdays,shadow):
 n=year_index(y)+1; m=floor(F(n*235,19)); p=floor(m*L)
 day=floor(n*C)-p+1; prev=p-floor((m-1)*L)
 alt=n-1; alt_day=floor(alt*C)-floor(floor(F(alt*235,19))*L)+1
 gap=None if sh is None else day-sh[1]+(prev if sh[0]==10 else 0)
 wrows.append(dict(year=y,reported=reported,computed=day,prior_winter_control=alt_day,previous_month_days=prev,shadow=sh,shadow_gap_days=gap))
# Date candidates explicitly retained; the 437 correction is the edition's, not a new inference.
cases=[(434,7,[15,16],'軫',3),(436,12,[16],'女',3),(437,12,[16],'斗',25),(437,11,[16],'斗',25),(438,5,[15],'井',24),(440,9,[15,16],'房',2)]
solarrows=[dict(year=y,month=m,day=d,old_report=[k,v],computed=label(solar(y,m,d)),residual=num(diff(solar(y,m,d),pos(k,v)))) for y,m,ds,k,v in cases for d in ds]
# Transmitted opposition and explicit editorial alternatives (notes 60–63).
raw=[('室',15,'翼',15.5,'軫',3),('鬼',4,'牛',6.5,'女',3),('井',38,'斗',22.5,'斗',25),('斗',16,'井',20,'井',24),('昴',1.5,'氐',13.5,'房',2)]
corrected=[('室',16,'翼',16.5,'軫',3),raw[1],('井',26,'斗',21.5,'斗',25),raw[3],raw[4]]
def opp(rows):
 out=[]
 for mk,mv,sk,sv,ok,ov in rows:
  m,s,o=pos(mk,mv),pos(sk,sv),pos(ok,ov)
  out.append(dict(moon=[mk,mv],sun_inferred=[sk,sv],sun_old=[ok,ov],moon_address_valid=0<=mv<=W[mk],half_turn=label(m+C/2),half_turn_residual=num(diff(s,m+C/2)),source_182_5_residual=num(diff(s,m+F(365,2))),old_minus_inferred=num(diff(o,s))))
 return out
r0,r1=opp(raw),opp(corrected)
checks={'width_sum_exact':z==C,'all_ten_old_winter_dates':all(r['reported']==r['computed'] for r in wrows),'prior_winter_control_rejected':all(r['reported']!=r['prior_winter_control'] for r in wrows),'shadow_six_three_one_four':sorted(r['shadow_gap_days'] for r in wrows if r['shadow'] is not None)==[3]*6+[4],'invalid_raw_jing38':not r0[2]['moon_address_valid'],'corrected_half_turn_near':all(abs(r['half_turn_residual'])<=F(1,2) for r in r1),'raw_437_wrong_month':abs(solarrows[3]['residual'])>20,'corrected_437_near':abs(solarrows[4]['residual'])<1}
print(json.dumps(dict(scope='native mean Jingchu calendar arithmetic; historical shadow dates not newly observed; editorial alternatives separate',year_days=num(C),lunation_days=num(L),half_turn=num(C/2),winter=wrows,solar=solarrows,opposition_raw=r0,opposition_editorial=r1,checks=checks),ensure_ascii=False,separators=(',',':')))
assert all(checks.values()),checks
