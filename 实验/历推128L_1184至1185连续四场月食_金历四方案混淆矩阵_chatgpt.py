#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""128L: 1184-1185 NASA chronological holdout. Exact Fraction; no parameter retuning.
Current electronic Jinshi 21/22 only; ancient original folio/Jin court execution UNKNOWN.
"""
from fractions import Fraction as Q
from collections import Counter
D,Y,L=Q(5230),Q(1910224),Q(154445)
BASE=88639656
TURN,NODE=Q('144110.6066'),Q('142319.9368')
H=NODE/2
# solar qi index (winter solstice=0): name, correction sign, initial magnitude, daily rate, rate difference
SOLAR={
 8:('谷雨',1,Q(828),Q('7.3359'),Q('.2159')),
 10:('小满',1,Q(508),Q('13.8940'),Q('.19')),
 20:('霜降',-1,Q(828),Q('7.3359'),Q('.2159')),
 22:('小雪',-1,Q(508),Q('13.8940'),Q('.19')),
}
# lunar turn day: 朓 sign −1 / 朒 sign +1; initial magnitude, daily difference
MOON={1:(Q(0),Q(513),-1),3:(Q(982),Q(411),-1),
      13:(Q(884),-Q(481),-1),18:(Q(1479),Q(309),1)}
CASES=[
 ('1184-05-27',1184,6,'N',10,18), # 127L heldout
 ('1184-10-21',1184,11,'N',20,1),
 ('1184-11-19',1184,12,'N',22,3),
 ('1185-04-16',1185,4,'P',8,13),
]
def old_event(year,n,expect_q,expect_m):
 t=(BASE+year-1180)*Y
 z=t-t%L+n*L+L/2
 q=int((z-t)//(Y/24))%24
 age=(z-t)%(Y/24)
 days=int(age//D); rem=age%D
 label,sign,initial,rate,diff=SOLAR[q]
 sun=initial-sum((rate+i*diff for i in range(days)),Q(0))-(rate+days*diff)*rem/D
 md=int((z%TURN)//D)+1
 base,dr,msign=MOON[md]
 moon=base+dr*(z%TURN%D)/D
 C=z+sign*sun+Q(10,127)*msign*moon
 k=int((C/H+Q(1,2))//1)
 r=C-k*H
 assert (q,md)==(expect_q,expect_m)
 return k,r,q,md,sun,moon
def old_june(year):
 n=6;t=(BASE+year-1180)*Y;z=t-t%L+n*L+L/2
 q=int((z-t)//(Y/24))
 age=(z-t)%(Y/24);days=int(age//D);rem=age%D
 md=int((z%TURN)//D)+1; mr=z%TURN%D
 if year==1182:
  assert (q,md)==(12,26)
  s=sum((Q('19.4864')-i*Q('.19') for i in range(days)),Q(0))
  s+=(Q('19.4864')-days*Q('.19'))*rem/D
  m=Q(1224)-Q(438)*mr/D
  corr=-s+Q(10,127)*m
 else:
  assert (year,q,md)==(1183,11,22)
  s=Q(276)-sum((Q('16.7852')+i*Q('.19') for i in range(days)),Q(0))
  s-=(Q('16.7852')+days*Q('.19'))*rem/D
  m=Q(2140)-Q(86)*mr/D
  corr=s+Q(10,127)*m
 C=z+corr;k=int((C/H+Q(1,2))//1)
 return k,C-k*H
def classify(r):
 return 'T' if abs(r)<=1700 else ('P' if abs(r)<5100 else 'N')
def main():
 ka,a=old_june(1182);kb,b=old_june(1183)
 assert (ka,kb)==(2379450228,2379450254)
 ef=(b-a-3400)/13; af=-(a+b)/2
 ej=(b-1700)/13; aj=-Q(13,2)*ej
 ed=Q(2)*(b-1700)/13
 cases={'old':(Q(0),Q(0)),'free_anchor':(ef,af),
        'fixed_Jun1182':(ej,aj),'fixed_Dec1182':(ed,Q(0))}
 events={}
 for name,y,n,truth,expected_q,md in CASES:
  k,r,q,monthday,sun,moon=old_event(y,n,expected_q,md)
  events[name]=(truth,k,r)
  print(name,'q=',q,'moon=',monthday,'sun=',float(sun),'lunar=',float(moon),
        'k=',k,'old_r=',float(r))
 assert events['1184-05-27'][1]==2379450280
 assert abs(float(events['1184-05-27'][2])-5198.092418867527)<1e-8
 assert [(events[d][1]) for d in ('1184-10-21','1184-11-19','1185-04-16')]==[2379450291,2379450293,2379450304]
 for key,(eps,alpha) in cases.items():
  count=Counter()
  print(key,'epsilon=',float(eps),'alpha=',float(alpha))
  for name,truth,k,r in [(name,*events[name]) for name,_,_,_,_,_ in CASES]:
   rt=r+alpha-Q(k-2379450241,2)*eps
   predicted=classify(rt)
   count[(truth,predicted)]+=1
   print(' ',name,'NASA=',truth,'prediction=',predicted,'r=',float(rt))
  print('matrix',dict(count))
  if key=='old': assert count=={('N','N'):3,('P','P'):1}
  else: assert count=={('N','P'):1,('N','N'):2,('P','P'):1}
 print('PASS: four-event chronological window; original vs 3 frozen counterfactuals')
 print('Historical Jin execution / original Jinshi22 leaf UNKNOWN; remote CI not run.')
if __name__=='__main__': main()
