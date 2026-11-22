#!/usr/bin/env python3
"""P247 E1 test of E2 lunar headers (NLC 1599 original page 2/3), plus
Xing Yunlu vol43: DA_TONG vs SHOU_SHI solar ingress dates. Strict original
ink audit still needs raw scan bytes/hash and a separate blind reader.
No E3 birth, E4 natal-body chart, E5 transmission claim.
"""
from datetime import date,timedelta
ST='甲乙丙丁戊己庚辛壬癸'; BR='子丑寅卯辰巳午未申酉戌亥'
MS=[('正',1,29),('二',2,29),('三',3,30),('四',4,29),('闰四',4,29),
    ('五',5,30),('六',6,30),('七',7,29),('八',8,30),('九',9,30),
    ('十',10,29),('十一',11,30),('十二',12,30)]
def jdn(d):
 a=(14-d.month)//12;y=d.year+4800-a;m=d.month+12*a-3
 return d.day+(153*m+2)//5+365*y+y//4-y//100+y//400-32045
def gz(d):
 i=(jdn(d)+49)%60
 return ST[i%10]+BR[i%12]
start=date(1599,1,27); spans=[];cursor=start
for label,num,length in MS:
 spans.append((label,num,cursor,length));cursor+=timedelta(days=length)
 assert 29<=length<=30
assert len(spans)==13 and sum(t[2] for t in MS)==384
assert cursor==date(1600,2,15)
def lunar(d):
 for label,num,beg,length in spans:
  if beg<=d<beg+timedelta(days=length):return label,num,(d-beg).days+1
 raise AssertionError(d)
for label,expect in [('八',date(1599,9,19)),('九',date(1599,10,19)),
                     ('十',date(1599,11,18))]:
 assert next(beg for name,_,beg,_ in spans if name==label)==expect
print('1599_NLC PASS leap_fourth, year=384d, month_8=09-19 丁丑, month_9=10-19 丁未, month_10=11-18 丁丑')
EVENTS={
 'DA_TONG': [('巳','辰',date(1599,10,3),'辛卯','酉正三'),
             ('辰','卯',date(1599,11,4),'癸亥','午正一')],
 'SHOU_SHI':[('巳','辰',date(1599,10,4),'壬辰','申初一'),
             ('辰','卯',date(1599,11,5),'甲子','丑初初')]
}
for model,events in EVENTS.items():
 for before,after,d,claimed_gz,time in events:
  assert gz(d)==claimed_gz
  label,number,lday=lunar(d)
  print('INGRESS',model,d,claimed_gz,time,before+'>'+after,label+str(lday))
assert [(a[2]-b[2]).days for a,b in zip(EVENTS['SHOU_SHI'],EVENTS['DA_TONG'])]==[1,1]
print('SOURCE_CORRECTION PASS Xing SHOU_SHI dates +1 civil day relative to his DA_TONG calculations')
OBS={
 'SOLAR_FIRST':[(date(1599,10,2),0,0), (date(1599,10,10),1,0),
                (date(1599,10,21),1,1)],
 'LUNAR_FIRST':[(date(1599,10,10),0,0), (date(1599,10,21),0,1),
                (date(1599,11,8),1,1)]
}
for model,ingresses in EVENTS.items():
 def sun(d):
  return BR.index('巳' if d<ingresses[0][2] else
                  '辰' if d<ingresses[1][2] else '卯')
 all_cells=set()
 for window,series in OBS.items():
  S0=sun(series[0][0]);m0=lunar(series[0][0])[1]
  base=(S0+m0-1)%12
  for d,crossed,month_plus in series:
   label,m,lday=lunar(d);S=sun(d)
   assert (S-S0)%12==(11 if crossed else 0)
   assert m-m0==month_plus
   delta=((S+m-1)-base)%12
   assert delta==(month_plus-crossed)%12
   all_cells.add((crossed,month_plus))
   print('PAIRED',model,window,d,label+str(lday),BR[S],
         f'solar={crossed}',f'month={month_plus}',f'residual_mod12={delta}')
 assert all_cells=={(0,0),(1,0),(0,1),(1,1)}
 print('RELATIVE_FACTORIAL PASS',model,'four local cells, two opposite event orders in ONE year')
print('GATES: printed almanac moon headers visual original read; PDF bytes/2nd blind reader not done;')
print('       mZ=published lunar month only a conditional ZIWEI interface;')
print('       Xing DA_TONG predicted ingress not directly recorded by 1599 issued almanac;')
print('       two windows share one lunar boundary; E3/E4 historical births=0; E5 transmission OPEN')
