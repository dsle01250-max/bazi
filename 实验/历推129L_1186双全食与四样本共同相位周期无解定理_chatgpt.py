#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推129L：1186双全食原生Fraction复算+四事件两参数全域不可行定理。
Current electronic Jinshi 21/22 mathematical model; not historical court execution.
Modern labels: NASA LE 1101-1200 events 07681,07685,07686,07687.
"""
from fractions import Fraction as Q
D,Y,L=Q(5230),Q(1910224),Q(154445)
BASE=88639656
TURN,NODE=Q('144110.6066'),Q('142319.9368')
H=NODE/2
LIMIT_T,LIMIT_UMBRA=Q(1700),Q(5100)
SOLAR={
 7:('清明',1,Q(911),Q('3.8576'),Q('.2245')),
 10:('小满',1,Q(508),Q('13.8940'),Q('.19')),
 19:('寒露',-1,Q(911),Q('3.8576'),Q('.2245')),
}
MOON={
 9:('朓',Q(2085),-Q(164)),
 18:('朒',Q(1479),Q(309)),
 21:('朒',Q(2124),Q(27)),
 24:('朒',Q(1870),-Q(278)),
}
def ordinary(year,n,expected_q,expected_m):
 t=(BASE+year-1180)*Y
 z=t-t%L+n*L+L/2
 qi=int((z-t)//(Y/24))%24
 age=(z-t)%(Y/24); days=int(age//D);rem=age%D
 qname,ssign,init,rate,diff=SOLAR[qi]
 sun=init-sum((rate+i*diff for i in range(days)),Q(0))-(rate+days*diff)*rem/D
 md=int((z%TURN)//D)+1
 mr=z%TURN%D
 mname,base,dr=MOON[md]
 if md==21:
  # 四七日变率特殊分段：21日初数3483，初益27；本例落第一段。
  assert mr<Q(3483)
  moon=base+dr*mr/Q(3483)
 else:
  moon=base+dr*mr/D
 msign=1 if mname=='朒' else -1
 corrected=z+ssign*sun+Q(10,127)*msign*moon
 k=int((corrected/H+Q(1,2))//1)
 r=corrected-k*H
 assert (qi,md)==(expected_q,expected_m)
 return dict(year=year,n=n,term=qname,moon_day=md,
             sun=sun,moon=moon,k=k,r=r)

def june(year):
 assert year in (1182,1183)
 t=(BASE+year-1180)*Y
 z=t-t%L+6*L+L/2
 q=int((z-t)//(Y/24))
 age=(z-t)%(Y/24); days=int(age//D);rem=age%D
 md=int((z%TURN)//D)+1;mr=z%TURN%D
 if year==1182:
  assert (q,md)==(12,26)
  s=sum((Q('19.4864')-i*Q('.19') for i in range(days)),Q(0))
  s+=(Q('19.4864')-days*Q('.19'))*rem/D
  m=Q(1224)-Q(438)*mr/D
  corr=-s+Q(10,127)*m
 else:
  assert (q,md)==(11,22)
  s=Q(276)-sum((Q('16.7852')+i*Q('.19') for i in range(days)),Q(0))
  s-=(Q('16.7852')+days*Q('.19'))*rem/D
  m=Q(2140)-Q(86)*mr/D
  corr=s+Q(10,127)*m
 corrected=z+corr
 k=int((corrected/H+Q(1,2))//1)
 return k,corrected-k*H

def kind(r):
 return 'T' if abs(r)<=LIMIT_T else ('P' if abs(r)<LIMIT_UMBRA else 'N')

def main():
 k82,a=june(1182);k83,c=june(1183)
 may=ordinary(1184,6,10,18)
 oct85=ordinary(1185,10,19,24)
 apr=ordinary(1186,4,7,9)
 sep=ordinary(1186,10,19,21)
 assert [k82,k83,may['k'],oct85['k'],apr['k'],sep['k']]==[
  2379450228,2379450254,2379450280,2379450317,2379450330,2379450343]
 assert abs(float(a)-(-1612.710902110477))<1e-8
 assert abs(float(c)-1859.578010852692)<1e-8
 assert abs(float(may['r'])-5198.092418867527)<1e-8
 assert abs(float(oct85['r'])-(-3359.938050621816))<1e-8
 assert abs(float(apr['r'])-(-317.8402060381255))<1e-8
 assert abs(float(sep['r'])-(-194.38501504562453))<1e-8
 # 冻结125L三候选；k_ref1182Dec，模型相位，不是观测锚。
 eps_free=(c-a-2*LIMIT_T)/13
 alpha_free=-(a+c)/2
 eps_june=(c-LIMIT_T)/13
 alpha_june=-Q(13,2)*eps_june
 eps_dec=2*eps_june
 configs={'old':(Q(0),Q(0)), 'free_anchor':(eps_free,alpha_free),
          'fix_1182June':(eps_june,alpha_june),
          'fix_1182December':(eps_dec,Q(0))}
 cases=[('1185-10-10','P',oct85),('1186-04-05','T',apr),
        ('1186-09-30','T',sep)]
 for name,(eps,alpha) in configs.items():
  print(name,'eps',float(eps),'alpha',float(alpha))
  for when,truth,event in cases:
   r=event['r']+alpha-Q(event['k']-2379450241,2)*eps
   assert kind(r)==truth,(name,when,r)
   print(' ',when,'q',event['term'],'turn_day',event['moon_day'],
         'sun',float(event['sun']),'moon',float(event['moon']),
         'k',event['k'],'r',float(r),'kind',kind(r))
  m=may['r']+alpha-Q(may['k']-2379450241,2)*eps
  assert kind(m)==('N' if name=='old' else 'P')
 # 不仅三个具体参数点：对所有 alpha,epsilon 的连续可行域作定理。
 # 1182Jun与1183Jun同时T -> epsilon >= eps_free。
 # 1183Jun与1186Apr同时T -> epsilon <= (3400+(rApr-r83))/38。
 eps_upper_apr=(2*LIMIT_T+apr['r']-c)/38
 # 1186Sep额外T强化上界，但定理不需要21日特殊分段。
 eps_upper_sep=(2*LIMIT_T+sep['r']-c)/Q(89,2)
 # 1184May−1183Jun: (rMay−r83)−13*epsilon，alpha抵消。
 # r83 in [-1700,1700] implies interval below, entirely within umbra.
 may_lower=-LIMIT_T+(may['r']-c)-13*eps_upper_apr
 may_upper=LIMIT_T+(may['r']-c)-13*eps_free
 assert 0<eps_free<eps_upper_sep<eps_upper_apr<35
 assert -LIMIT_UMBRA<may_lower<may_upper<LIMIT_UMBRA
 print('ALL_ALPHA_EPSILON theorem: eps interval',float(eps_free),float(eps_upper_apr))
 print('1184May forced signed r interval',float(may_lower),float(may_upper))
 print('1186Sep optional tighter eps max',float(eps_upper_sep))
 print('PASS: 129L 3 NASA classes, 127L May false positives, 4-event theorem')
 print('Historical court model, early Jinshi folios and Julian day-boundary modules UNKNOWN.')
if __name__=='__main__':main()
