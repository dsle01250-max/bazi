#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推126L：两次预登记月偏食的相位外推和食分负控。
完整复算106L金史朓朒表与125L三条分类样本，现代NASA食分仅在预测后比对。
所有计算使用fractions.Fraction，金朝实际算法版本仍未校原叶。
"""
from fractions import Fraction as Q
D=Q(5230); Y=Q(1910224); L=Q(154445); BASE=88639656
TURN=Q('144110.6066'); NODE=Q('142319.9368'); H=NODE/2
TOTAL_LIMIT=Q(1700); ECLIPSE_LIMIT=Q(5100)
SOLAR={
 18:('秋分',Q(940),Q('0.2480'),Q('0.2332')),
 19:('寒露',Q(911),Q('3.8576'),Q('0.2245')),
 22:('小雪',Q(508),Q('13.8940'),Q('0.19')),
 23:('大雪',Q(276),Q('16.7852'),Q('0.19')),
}
MOON={
 6:('朓',Q(1968),Q(141),Q(1373)),
 10:('朓',Q(1921),-Q(258),Q(1271)),
 19:('朒',Q(1788),Q(219),Q(1281)),
 24:('朒',Q(1870),-Q(278),Q(1408)),
}
PARTIAL={
 (1183,12):{'term':23,'moon_day':6,'mag':Q('0.7013')},
 (1185,10):{'term':19,'moon_day':24,'mag':Q('0.5038')},
}
def old_partial(year,n):
 t=(BASE+year-1180)*Y
 m0=t-t%L
 z=m0+n*L+L/2
 q=int((z-t)//(Y/24))%24
 age=(z-t)%(Y/24)
 whole=int(age//D); remain=age%D
 term,init,rate,diff=SOLAR[q]
 sun=init-sum((rate+i*diff for i in range(whole)),Q(0))-(rate+whole*diff)*remain/D
 moon_day=int((z%TURN)//D)+1
 moon_type,init,change,speed=MOON[moon_day]
 moon=init+change*(z%TURN%D)/D
 corr=-sun+Q(10,127)*(moon if moon_type=='朒' else -moon)
 C=z+corr
 k=int((C/H+Q(1,2))//1)
 r=C-k*H
 assert (q,moon_day)==(PARTIAL[year,n]['term'],PARTIAL[year,n]['moon_day'])
 assert TOTAL_LIMIT<abs(r)<ECLIPSE_LIMIT
 return {'k':k,'r':r,'sun':sun,'moon':moon,'season':term,'day':moon_day}

def old_positive(year,n):
 t=(BASE+year-1180)*Y
 m0=t-t%L
 z=m0+n*L+L/2
 q=int((z-t)//(Y/24))
 age=(z-t)%(Y/24)
 whole=int(age//D); remain=age%D
 day=int((z%TURN)//D)+1
 mr=z%TURN%D
 if (year,n)==(1182,6):
  assert (q,day)==(12,26)
  sun=sum((Q('19.4864')-i*Q('0.19') for i in range(whole)),Q(0))
  sun+=(Q('19.4864')-whole*Q('0.19'))*remain/D
  moon=Q(1224)-Q(438)*mr/D
  corr=-sun+Q(10,127)*moon
 elif (year,n)==(1182,12):
  assert (q,day)==(23,10)
  sun=Q(276)-sum((Q('16.7852')+i*Q('0.19') for i in range(whole)),Q(0))
  sun-=(Q('16.7852')+whole*Q('0.19'))*remain/D
  moon=Q(1921)-Q(258)*mr/D
  corr=-sun-Q(10,127)*moon
 elif (year,n)==(1183,6):
  assert (q,day)==(11,22)
  sun=Q(276)-sum((Q('16.7852')+i*Q('0.19') for i in range(whole)),Q(0))
  sun-=(Q('16.7852')+whole*Q('0.19'))*remain/D
  moon=Q(2140)-Q(86)*mr/D
  corr=sun+Q(10,127)*moon
 else: raise ValueError((year,n))
 C=z+corr
 k=int((C/H+Q(1,2))//1)
 return {'k':k,'r':C-k*H}

def classification(r):
 if abs(r)<=TOTAL_LIMIT: return 'T'
 if abs(r)<ECLIPSE_LIMIT: return 'P'
 return 'N'

def magnitude(r):
 assert TOTAL_LIMIT<abs(r)<ECLIPSE_LIMIT
 return (ECLIPSE_LIMIT-abs(r))/Q(340)

def main():
 old={key:old_positive(*key) for key in [(1182,6),(1182,12),(1183,6)]}
 neg={key:old_partial(*key) for key in PARTIAL}
 assert [old[key]['k'] for key in [(1182,6),(1182,12),(1183,6)]]==[2379450228,2379450241,2379450254]
 assert [neg[key]['k'] for key in PARTIAL]==[2379450267,2379450317]
 a=old[1182,6]['r']; b=old[1182,12]['r']; c=old[1183,6]['r']; k_ref=old[1182,12]['k']
 e_min=(c-a-2*TOTAL_LIMIT)/13
 alpha_min=-(a+c)/2
 e_june=(c-TOTAL_LIMIT)/13
 alpha_june=-Q(13,2)*e_june
 e_dec=2*(c-TOTAL_LIMIT)/13
 configs={
  'original':(Q(0),Q(0)),
  'free_anchor_boundary':(e_min,alpha_min),
  'fixed_Jun1182_boundary':(e_june,alpha_june),
  'fixed_Dec1182_boundary':(e_dec,Q(0)),
 }
 def project(event,e,alpha):
  return event['r']+alpha-Q(event['k']-k_ref,2)*e
 for name,(e,alpha) in configs.items():
  result={}
  for key in PARTIAL:
   r=project(neg[key],e,alpha)
   result[key]=(r,magnitude(r))
   assert classification(r)=='P'
  for key in old:
   expected='P' if name=='original' and key==(1183,6) else 'T'
   got=classification(project(old[key],e,alpha))
   assert got==expected,(name,key,got,expected)
  errors=[abs(mag-10*PARTIAL[key]['mag']) for key,(r,mag) in result.items()]
  print(name,'eps=',float(e),'alpha=',float(alpha))
  for key,(r,mag) in result.items():
   print('  ',key,'k=',neg[key]['k'],'r=',float(r),'M_old=',float(mag),
         'M_NASA*10=',float(10*PARTIAL[key]['mag']),
         'signed_err=',float(mag-10*PARTIAL[key]['mag']))
  print('  MAX_ABS_ERROR=',float(max(errors)),'MAE=',float(sum(errors)/2))
 rd=neg[1183,12]['r']; ro=neg[1185,10]['r']
 td=ECLIPSE_LIMIT-340*PARTIAL[1183,12]['mag']*10
 to=-(ECLIPSE_LIMIT-340*PARTIAL[1185,10]['mag']*10)
 assert (neg[1185,10]['k']-neg[1183,12]['k'])==50
 eps_proxy=((ro-rd)-(to-td))/25
 assert Q(1)<eps_proxy<Q(2)<e_min
 print('NASA proxy neg-pair eps=',float(eps_proxy),'Jun total lower=',float(e_min))
 disparity=(ro-rd)-25*e_min-(to-td)
 minimax_lower=abs(disparity)/680
 assert minimax_lower>Q('0.16')
 print('At eps_min, partial-pair span discrepancy=',float(disparity),
       'freely optimized alpha max-M-residual lower bound=',float(minimax_lower))
 print('PASS: 3 positives + 2 held-out partials. Categories pass; magnitudes deteriorate.')
 print('HISTORY: Jin original execution/early folios UNKNOWN.')

if __name__=='__main__':
 main()
