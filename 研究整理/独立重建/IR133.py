import json,math
from fractions import Fraction as F
import swisseph as s
U=16900; S=6172608; M=499067
Y=F(S,U); L=F(M,U); N=7848183
gz=lambda d:'甲乙丙丁戊己庚辛壬癸'[(d+49)%10]+'子丑寅卯辰巳午未申酉戌亥'[(d+49)%12]
rev=lambda j:s.revjul(float(j),s.JUL_CAL)
# Place modular historical cycle in absolute dates by nearby winter solstice, not target day.
def cycle(y):
 n=N+y-1207; total=S*n; day=(total//U)%60; near=math.floor(s.julday(y-1,12,15,12,s.JUL_CAL))
 B=near+(day-49-near+30)%60-30
 ws=F(2*B-1,2)+F(total%U,U)
 r=total%M; new=ws-F(r,U)
 return n,ws,r,new
n,ws,r,new=cycle(1224)
def newmoon(k):return new+k*L
p=newmoon(8)
J=math.floor(p+F(1,2)); assert gz(J)=='乙未'
# 1224 seven-month lunation selected by independent winter-solstice month count (no preceding leap).
# The published full historical producer says 丙申; its day is not used to shift the mean conjunction.
target=math.floor(s.julday(1224,7,18,12,s.JUL_CAL)); ann=target+1
assert (target-J,ann-J)==(1,2)
def modern_conj(t):
 lo=float(t)-3; hi=float(t)+3
 def f(x):
  a=s.calc_ut(x,s.MOON,s.FLG_MOSEPH)[0][0]; b=s.calc_ut(x,s.SUN,s.FLG_MOSEPH)[0][0]
  return (a-b+180)%360-180
 assert f(lo)<0<f(hi)
 for i in range(60):
  mid=(lo+hi)/2
  if f(mid)<0:lo=mid
  else:hi=mid
 return (lo+hi)/2
true=modern_conj(p)
assert math.floor(true+8/24+.5)==target
# Qin's mathematical worked example as an independent internal check of epoch modular constants.
assert (S*(N-3))%(60*U)==193440 and S*(N-3)%M==163771
assert S*N%(60*U)==459264 and S*N%M==216394
# Leaveouts from GZ291; not a new historical source or independent measurements.
hold=[]
for y,k,expected in [(1246,9,'壬申'),(1247,7,'丁未'),(1247,15,'己酉')]:
 _,v,_,_=cycle(y); t=v+k*Y/24
 d=gz(math.floor(t+F(1,2))); assert d==expected
 hold.append({'year':y,'k':k,'date_local':rev(t),'day':d})
term=ws+15*Y/24
out={'epoch':{'pre_advance':N-3,'advance':N,'pre_solar':193440,'pre_lunar':163771,'solar':459264,'lunar':216394},'1224':{'n':n,'winter_solstice_local':rev(ws),'lunar_remainder':r,'winter_month_mean_conj':rev(new),'month7_mean_conj_local':rev(p),'mean_day':gz(J),'modern_conj_UT':rev(true),'modern_conj_UTC8':rev(true+8/24),'modern_day':gz(math.floor(true+8/24+.5)),'mean_to_modern_days_mixed_proxy':true+8/24-float(p),'published_calendar_day':gz(target),'annals_day':gz(ann),'correction_window_days_for_published': [float(F(2*target-1,2)-p),float(F(2*target+1,2)-p)],'correction_window_days_for_annals':[float(F(2*ann-1,2)-p),float(F(2*ann+1,2)-p)],'start_of_autumn_mean_local':rev(term),'mean_term_correction_threshold_days_for_head':float(F(2*math.floor(s.julday(1224,7,31,12,s.JUL_CAL))-1,2)-term)},'GZ291_regression':hold,'swe_version':s.version,'scope':'mean historical arithmetic, modern physical comparison; no true Kaixi conjunction corrections or historical time-scale identification'}
print(json.dumps(out,ensure_ascii=False,sort_keys=True))
