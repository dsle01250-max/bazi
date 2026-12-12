import json, math
from fractions import Fraction as F
import swisseph as s
B='子丑寅卯辰巳午未申酉戌亥'; S='甲乙丙丁戊己庚辛壬癸'
seq='戊己庚辛壬癸丁丙乙'; ring=[1,8,3,4,9,2,7,6]
w=lambda x:(x-1)%9+1
gz=lambda i:S[i%10]+B[i%12]
rev=lambda j:s.revjul(j,s.JUL_CAL)
# Calendar table July 18 (丙申); Songshi 40 July 丁酉朔 is one day later.
j0=s.julday(1224,7,18,0,s.JUL_CAL)
assert gz(math.floor(j0+.5)+49)=='丙申'
modern=s.solcross_ut(135,s.julday(1224,7,1,0,s.JUL_CAL),s.FLG_MOSEPH)
# Uncorrected Kaixi mean-term candidate, not a complete reconstruction of old calendar.
yr=F(6172608,16900); n=7848183+17; phase=n*yr%60
near=math.floor(s.julday(1223,12,15,12,s.JUL_CAL)); base=near+((int(phase)-49-near+30)%60-30)
ws=base-.5+float(phase%1); mean=ws+float(yr*F(15,24))
earth={k:w(2-i) for i,k in enumerate(seq)}
def run(offset):
 j=j0+14+offset; J=math.floor(j+.5); day=(J+49)%60; h=((day%10)%5*12+5)%60
 head=day-day%5; hs=j-day%5; t=j+F(10,24); ut=float(t-F(8,24))
 xun=h//10; step=h%10; z=earth[seq[xun]]; target=w(z-step); star_target=earth[S[h%10]]
 shift=lambda p,a,b:ring[(ring.index(p)+ring.index(b)-ring.index(a))%8]
 return {'julian':rev(j),'gregorian':s.revjul(j,s.GREG_CAL),'JDN':J,'day':gz(day),'hour':gz(h),'head':gz(head),'head_date':rev(hs),'days_from_modern_135':round(ut-modern,9),'days_from_mean_135':round(float(t)-mean,9),'modern_term_minus_head_days':round(modern+8/24-hs,9),'mean_term_minus_head_days':round(mean-hs,9),'earth_yi':earth['乙'],'hour_xun':gz(xun*10),'door_origin':z,'door_target':target,'rest_door':shift(1,z,target),'heaven_yi':shift(earth['乙'],z,star_target)}
a,b=run(0),run(1)
assert (a['day'],a['hour'],a['head'],a['earth_yi'],a['rest_door'])==('庚戌','辛巳','己酉',3,3)
assert (b['day'],b['hour'],b['rest_door'])==('辛亥','癸巳',1)
assert a['heaven_yi']!=3
print(json.dumps({'calendar_table':a,'songshi_40':b,'earth':earth,'kaixi_mean_135_local':rev(mean),'kaixi_uncorrected_ws_local':rev(ws),'modern_135_UT':rev(modern),'swe_version':s.version},ensure_ascii=False,sort_keys=True))
