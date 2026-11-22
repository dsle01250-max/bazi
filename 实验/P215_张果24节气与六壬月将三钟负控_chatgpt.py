#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P215 E1 controlled projection. The lodge-palace input comes from E2 electronic
Zhangguo Xingzong; NOT a direct original-print glyph or historic ephemeris test."""
from math import floor
import json
BR="子丑寅卯辰巳午未申酉戌亥"
TERM=[
("立春",315,"虚一","子"),("雨水",330,"危九","子"),
("惊蛰",345,"室六","亥"),("春分",0,"壁三","亥"),
("清明",15,"奎九","戌"),("谷雨",30,"娄六","戌"),
("立夏",45,"胃八","酉"),("小满",60,"昴八","酉"),
("芒种",75,"毕十一","申"),("夏至",90,"参九","申"),
("小暑",105,"井十三","未"),("大暑",120,"井廿九","未"),
("立秋",135,"柳十","午"),("处暑",150,"张五","午"),
("白露",165,"翼二","巳"),("秋分",180,"翼十七","巳"),
("寒露",195,"轸十三","辰"),("霜降",210,"角十","辰"),
("立冬",225,"氐二","卯"),("小雪",240,"房二","卯"),
("大雪",255,"尾六","寅"),("冬至",270,"箕四","寅"),
("小寒",285,"斗十","丑"),("大寒",300,"牛二","丑")
]
LH=dict(zip(BR,"丑子亥戌酉申未午巳辰卯寅"))
assert all(LH[LH[x]]==x for x in BR)
def z(l,offset=0):return BR[(10-floor(((l-offset)%360)/30))%12]
def b(l):return BR[(2+floor(((l-315)%360)/30))%12]
def j(l):return BR[(11-floor(((l-330)%360)/30))%12]
def run():
  assert len(TERM)==24
  zero=sum(z(l)==pal for name,l,star,pal in TERM)
  assert zero==12 and all((z(l)==pal)==(i%2==0) for i,(name,l,star,pal) in enumerate(TERM))
  shifts={str(d):sum(z(l,d)==pal for name,l,star,pal in TERM) for d in (0,.01,7.5,15,15.01)}
  assert shifts=={"0":12,"0.01":24,"7.5":24,"15":24,"15.01":12}
  grid=[i/2 for i in range(720)]
  assert sum(z(l)==j(l) for l in grid)==720
  assert sum(LH[b(l)]==j(l) for l in grid)==360
  quarters={}
  for name,l,star,pal in TERM:
    if name in ("春分","夏至","秋分","冬至"):
      quarters[name]={"ecliptic_longitude_deg":l,"solar_lodge":star,"zhangguo_palace":pal,"tropical_palace":z(l),"month_build":b(l),"liuhe_build":LH[b(l)],"month_general":j(l)}
  assert quarters["春分"]=={"ecliptic_longitude_deg":0,"solar_lodge":"壁三","zhangguo_palace":"亥","tropical_palace":"戌","month_build":"卯","liuhe_build":"戌","month_general":"戌"}
  return {"status":"PASS_E1_CONDITIONAL","24_term_count":24,"zero_offset_matches":zero,"shift_tests":shifts,"offset_interval_degrees":"0<delta<=15 NOT POINT IDENTIFIED","grid_count":720,"month_general_equals_tropical":720,"month_build_liuhe_equals_general":360,"quarters":quarters,"historic_month_style":"OPEN","original_page_double_read":"NOT_DONE","E3":0,"E4":0,"E5":"OPEN"}
if __name__=="__main__":print(json.dumps(run(),ensure_ascii=False,indent=2))
