import json, math
from fractions import Fraction as F
import swisseph as s
B='子丑寅卯辰巳午未申酉戌亥'; S='甲乙丙丁戊己庚辛壬癸'; SEQ='戊己庚辛壬癸丁丙乙'; R=[1,8,3,4,9,2,7,6]
w=lambda x:(x-1)%9+1
gz=lambda i:S[i%10]+B[i%12]
idx=lambda p:next(i for i in range(60) if gz(i)==p)
J=lambda y,m,d:math.floor(s.julday(y,m,d,12,s.JUL_CAL))
rev=lambda t:s.revjul(float(t),s.JUL_CAL)
# External calendar table (Julian dates), Shilu two month starts, NLC 06492 page 3 ordinary month length and Xiaohan label.
months=[('十二月',J(1517,12,13),'壬寅'),('閏十二月',J(1518,1,12),'壬申')]
assert months[1][1]-months[0][1]==30
rows=[]
for name,start,raw in months:
    assert gz(start+49)==raw
    day=start+12; i=(day+49)%60; hour=((i%10)%5*12+2)%60
    rows.append(dict(month=name,month_start=raw,day_JDN=day,julian=rev(day-.5),gregorian=s.revjul(day-.5,s.GREG_CAL),day=gz(i),hour=gz(hour),head=gz(i-i%5)))
assert (rows[0]['day'],rows[0]['hour'])==('甲寅','丙寅')
assert rows[1]['day']=='甲申'
# Datong mean qi, epoch year 1281; same absolute epoch anchor as upstream source.
U=10000; Y=3652425; qi=550600
near=J(1280,12,14); anchor=near+((qi//U-49-near+30)%60-30); off=anchor-qi//U
assert gz(anchor+49)=='己未'
ws=F(2*off-1,2)+F((1518-1281)*Y+qi,U)
mean=[ws+k*F(Y,24*U) for k in range(4)]
modern=[s.solcross_ut(a,s.julday(1517,12,1,0,s.JUL_CAL),s.FLG_MOSEPH)+8/24 for a in (270,285,300,315)]
work=F(2*rows[0]['day_JDN']-1,2)+F(4,24)
assert gz(math.floor(mean[1]+F(1,2))+49)=='丙辰'
assert math.floor(mean[1]+F(1,2))-months[0][1]+1==15
assert mean[0]<work<mean[1] and modern[0]<float(work)<modern[1]
# Source's stipulated Xiaohan middle ju8 versus chronological Dongzhi middle ju7.
# Palace-center physical placement is a model parameter, not an inferred historical fact.
def plate(ju,host):
    e={k:w(ju+i) for i,k in enumerate(SEQ)}
    p=lambda k:host if k==5 else k
    shift=lambda x,a,b:R[(R.index(p(x))+R.index(p(b))-R.index(p(a)))%8]
    target=w(e['戊']+2) # 丙寅 third hour of 甲子旬; 阳顺
    result={'ju':ju,'center_host':host,'earth_bing':e['丙'],'earth_ding':e['丁'],'heaven_jiazi':p(e['丙']),'door_target':target,'rest_door':shift(1,e['戊'],target),'heaven_ding':shift(e['丁'],e['戊'],e['丙'])}
    result['exact_target_matches']=sum(result[k]==v for k,v in {'earth_bing':6,'heaven_jiazi':6,'rest_door':6,'heaven_ding':4}.items())
    return result
plates=[plate(j,h) for j in (8,7) for h in (2,8)]
assert plates[0]['exact_target_matches']==4 and plates[1]['exact_target_matches']==3
assert all(p['exact_target_matches']<4 for p in plates[2:])
# Year/month sequence examples; same text preceding lines explicitly prescribe cyclical forward flying.
fly=lambda origin,dest:w(5+(idx(dest)-idx(origin))%60)
assert fly('丁丑','乙酉')==4 and fly('丁丑','丁亥')==6 and fly('癸丑','辛酉')==4
out={'dates':rows,'datong_mean_local':[rev(t) for t in mean],'modern_UTC8':[rev(t) for t in modern],'xiaohan_after_work_days_mean':round(float(mean[1]-work),8),'xiaohan_after_work_days_modern':round(modern[1]-float(work),8),'plates':plates,'fly':{'year_noble_乙酉':4,'year_丁亥_candidate':6,'month_birth_辛酉':4},'scope':'Month starts external, historical printed Xiaohan day checked; mean qi arithmetic only, no full Tonggui new moon or dynamic super-jie state; stipulated ju and center-host comparison, not independent predictive validation'}
print(json.dumps(out,ensure_ascii=False,sort_keys=True,separators=(',',':')))
