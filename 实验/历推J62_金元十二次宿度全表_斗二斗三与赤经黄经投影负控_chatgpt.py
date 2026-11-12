#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J62: Jin/Yuan 12 stellar-division old mansion lengths; alternative 斗二/斗三; RA projection.
NO Song 1044 original cusps, historical authorship, E3 old original paper or CI claims.
Run: python3 实验/历推J62_金元十二次宿度全表_斗二斗三与赤经黄经投影负控_chatgpt.py
"""
import json
from math import sin,cos,atan2,radians,degrees,sqrt
NAMES="角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸".split()
JIN=[12.75,9.75,16.25,5.75,6,18.25,9.5,23,7,11,9.2568,16,18.25,9.5,17.75,12.75,15.5,11,16.5,.5,9.75,30.5,2.5,13.25,6.75,17.75,20,18.5]
YUAN=[12.87,9.56,16.4,5.48,6.27,17.95,9.59,23.47,6.9,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.5,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75]
TERM="雨水 春分 谷雨 小满 夏至 大暑 处暑 秋分 霜降 小雪 冬至 大寒".split()
BRANCH="亥 戌 酉 申 未 午 巳 辰 卯 寅 丑 子".split()
HOST="危 奎 胃 毕 井 柳 张 轸 氐 尾 斗 女".split()
DIV="娵訾 降娄 大梁 实沈 鹑首 鹑火 鹑尾 寿星 大火 析木 星纪 玄枵".split()
JC=[13.3959,2.3585,4.2433,7.9606,9.4710,4.9526,15.5635,10.4405,1.7777,3.9792,4.3662,2.9191]
Y2=[12.6491,1.7363,3.7456,6.8805,8.3494,3.8680,15.2606,10.0797,1.1452,3.0115,2.7685,2.0638]
def bounds(vals,cusps):
    start={};whole=0
    for name,length in zip(NAMES,vals):start[name]=whole;whole+=length
    return [start[n]+d for n,d in zip(HOST,cusps)],whole
def widths(vals,cusps):
    b,t=bounds(vals,cusps)
    return [((b[(i+1)%12]-b[i])%t) for i in range(12)],t
def rmse(x,y):return sqrt(sum((a-b)**2 for a,b in zip(x,y))/len(x))
def eq_RA_projected(t,ep=23.5,phase=330):
    ra=[phase+i*30 for i in range(13)]
    e=[degrees(atan2(sin(radians(a))/cos(radians(ep)),cos(radians(a))))%360 for a in ra]
    return [((e[i+1]-e[i])%360)*t/360 for i in range(12)]
def main():
    y3=Y2.copy();y3[10]+=1
    j,jt=widths(JIN,JC);y2,yt=widths(YUAN,Y2);y3w,_=widths(YUAN,y3)
    assert len(j)==len(y2)==len(y3w)==12
    assert abs(jt-365.2568)<1e-8 and abs(yt-365.2575)<1e-8
    assert abs(sum(j)-jt)<1e-8 and abs(sum(y2)-yt)<1e-8
    assert abs(y3w[9]-y2[9]-1)<1e-9
    assert abs(y3w[10]-y2[10]+1)<1e-9
    pair2=rmse(j,y2);pair3=rmse(j,y3w)
    assert abs(pair2-0.41743443097888655)<1e-8
    assert abs(pair3-0.12457195042758534)<1e-8
    assert max(abs(a-b) for a,b in zip(j,y3w))<.2
    outcomes={}
    for name,w,total in [("Jin",j,jt),("Yuan_dou2",y2,yt),("Yuan_dou3",y3w,yt)]:
        even=rmse(w,[total/12]*12)
        projected=rmse(w,eq_RA_projected(total))
        outcomes[name]={"equal_old_ecliptic_RMSE":round(even,6),
                       "fixed_equal_RA_projected_RMSE":round(projected,6),
                       "width_min":round(min(w),4),"width_max":round(max(w),4)}
    assert abs(outcomes["Jin"]["fixed_equal_RA_projected_RMSE"]-.217758)<1e-5
    assert abs(outcomes["Yuan_dou2"]["fixed_equal_RA_projected_RMSE"]-.564152)<1e-5
    assert abs(outcomes["Yuan_dou3"]["fixed_equal_RA_projected_RMSE"]-.300362)<1e-5
    altered=JC.copy()
    for i,value in [(0,13.3950),(5,4.9516),(10,4.3666)]:altered[i]=value
    alt,_=widths(JIN,altered)
    assert max(abs(a-b) for a,b in zip(j,alt))<.002
    result={"evidence":"E1_ON_LATER_TEXTS_NOT_OLD_AUTOGRAPH",
      "jin_28mansion_total":round(jt,4),"yuan_28mansion_total":round(yt,4),
      "twelve_cusps":[{"term":term,"division":division,"branch":branch,"host":host,
          "jin_cusp_old_degree":jc,"yuan_dou2":c2,"yuan_dou3":c3,
          "jin_segment":round(ww,4),"yuan_dou2_segment":round(v2,4),
          "yuan_dou3_segment":round(v3,4)}
        for term,division,branch,host,jc,c2,c3,ww,v2,v3 in zip(
        TERM,DIV,BRANCH,HOST,JC,Y2,y3,j,y2,y3w)],
      "whole_curve_Jin_Yuan_RMSE":{"dou2":round(pair2,6),"dou3":round(pair3,6)},
      "no_fitted_parameter_controls":outcomes,
      "hypothesis":"12 equal 30deg right-ascension intervals projected through 23.5deg obliquity from RA330deg; NOT proven historical rule",
      "warnings":["斗二/斗三 text witnesses not fully classified by early manuscript","old degree ≈365.25 parts per full circle NOT modern 360","太 in Yuan 虚九分空太 is 0.0075 old degree, NOT 0.75","Jin and Yuan original historical paper not inspected","Song 1044 12 cusp values still UNKNOWN","no GitHub Actions CI"]}
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
