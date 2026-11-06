#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推73L：以《元史》卷56晷漏原文替换72L的任意黄昏h测试。

E1：只取古书原表秋分/寒露的日出分1296.96/1366.14和
昏明分130.75、日法5230，算出h_dusk=(5230-R+130.75)/5230。
冻结61L、72L已得到1297-09-25上弦入转第26日；原61L太阳表
在这次上弦经时输入上属于“秋分”气（index=18）约第11.538日。
将两个气初日出表值构成**单调性假设下的条件包络**，不可
冒充已算完每日陟降递推，更不能把基准晷漏等同寻斯干城实测。
原史同时有四方所在漏刻及“里差”两种不同地理转换机制。
不能将地理里差和历日的绝对纪日锚任意相加、重复算一次。

参数与文本：
元史56: https://zh.wikisource.org/wiki/元史/卷056
  步晷漏术: 昏明分一百三十分七十五秒；日法五千二百三十；
  秋分日出分1296.96、寒露1366.14；
  求每日日出入晨昏半昼分：R入=5230-R出,
      晨分=R出-130.75, 昏分=R入+130.75；
  求四方所在漏刻：本地冬/夏至夜刻与50刻对比，黄道内外度，
      再算当地夜刻：**缺寻斯干城本地实测冬夏夜刻**；
  求朔弦望中日：里差=相去地里×4359／10／10000古分；
      以东加之以西减之；**缺目标地点到寻斯干城原书所用里数**。
同目录冻结61L与72L，用Fraction E1完整精确复算。
"""
from fractions import Fraction as F
import importlib.util
from pathlib import Path

DAY=F(5230)
TWILIGHT=F("130.75")
R_BAILU=F("1232.27")
R_QIUFEN=F("1296.96")
R_HANLU=F("1366.14")

def sibling(name):
    p=Path(__file__).with_name(name)
    if not p.is_file(): raise FileNotFoundError("缺少冻结依赖: "+str(p))
    spec=importlib.util.spec_from_file_location("frozen_"+str(abs(hash(name))),p)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def clock(R):
    """古日法分：晨前时刻、昏后时刻，以夜半为零点，忽略实际时区."""
    assert 0<R<DAY/2
    sunrise=R
    sunset=DAY-R
    dawn=sunrise-TWILIGHT
    dusk=sunset+TWILIGHT
    assert dawn+ dusk ==DAY
    assert 0<dawn<sunrise<DAY/2<sunset<dusk<DAY
    return {"sunrise":sunrise,"sunset":sunset,
            "dawn":dawn,"dusk":dusk,
            "h_dawn":dawn/DAY,"h_dusk":dusk/DAY}

def li_shift(li):
    """以寻斯干城为基准的古文水平距离→地方里差古分；
    正负的东加西减应由外层提供，不能与JDN锚重复计时。
    """
    assert li>=0
    return F(li)*4359/100000

def main():
    a=sibling("历推61L_1201至1300百年望月_古交距临界阈值反证_chatgpt.py")
    b=sibling("历推72L_1297四相定望时刻_双昏双晨区间与C26C27错字端点灵敏度_chatgpt.py")
    stages=b.make_stages(a)
    q=stages[1]
    assert q["date"]==(1297,9,25) and q["corrected_turn_day"]==26
    phase=(q["mean"]-(a.EPOCH+1297-1220)*a.YEAR)%a.YEAR
    qi=int(phase//(F(a.YEAR)/24))
    qi_age=(phase-qi*(F(a.YEAR)/24))/DAY
    assert qi==18 and 11<qi_age<12
    print("FROZEN_QUARTER",q["date"],"qi",a.SUN[qi][0],
          "qi_age_mean_days",float(qi_age),
          "no-local-clock-correction")

    # Consecutive table column values produce a conditional sunrise bracket,
    # NOT a proof the daily rate/latitude is already recovered.
    rlo,rhi=R_QIUFEN,R_HANLU
    hlo=clock(rhi)["h_dusk"]
    hhi=clock(rlo)["h_dusk"]
    assert F(3,4)<hlo<hhi<F(4,5)
    print("TABLE_CONDITIONAL_R_RANGE",float(rlo),float(rhi))
    print("TABLE_CONDITIONAL_DUSK_H_RANGE",float(hlo),float(hhi))
    for title,R in (("白露",R_BAILU),("秋分",R_QIUFEN),("寒露",R_HANLU)):
        c=clock(R)
        print("CLIMATE_TABLE",title,"sunrise",float(c["sunrise"]),
              "dawn",float(c["dawn"]),"dusk",float(c["dusk"]),
              "h_dusk",float(c["h_dusk"]),"h_dawn",float(c["h_dawn"]))
    outcomes=[]
    for title,h in (("寒露端",hlo),("秋分端",hhi)):
        n,p0,pq,kleft=b.endpoint_shift(stages[0],stages[1],h,a)
        n2,pq2,p2,kright=b.endpoint_shift(stages[1],stages[2],h,a)
        assert n==n2==7
        assert p0[2]==p2[2]==0 and pq[2]==pq2[2]
        assert pq[0]==26 and pq[2]>0
        assert kleft<0 and kright>0 and kleft==-kright
        outcomes.append((pq[2],kleft,kright))
        print("DAILY_SHIFT_CONDITIONAL",title,"h",float(h),
              "e_upper_quarter",float(pq[2]),
              "sunset_stages",float(kleft),float(kright))
    assert outcomes[0][0]<outcomes[1][0]
    assert abs(float(outcomes[0][1])+0.013391046774105436)<1e-13
    assert abs(float(outcomes[1][1])+0.013787872777929528)<1e-13
    assert all(x[0]>0 for x in outcomes)
    print("RESULT: under table bracket and fixed T, negative-positive sign robust")
    print("LIMIT: daily 陟降 not executed; place-specific leakage and T still missing")

    # Two alternative geographical parametrizations must not be collapsed.
    assert li_shift(0)==0
    assert li_shift(10000)==F("435.9")
    assert li_shift(20000)==F("871.8")
    print("LI_PARAM_EXAMPLE_NOT_HISTORICAL_INPUT",
          "10k li ->",float(li_shift(10000)/DAY*24),"hours",
          "20k li ->",float(li_shift(20000)/DAY*24),"hours")
    # 版本学新负控：通行本“寻斯干城”，清四库数字录文“塔实罕城”；
    # 清代《皇舆西域图志》另把“塔什罕”与“赛玛尔堪”分成两座城。
    # 原刻原叶未核字前不得当二者为同一地理坐标。
    SITE_BASE_VARIANTS={
        "元史56通行点校":"寻斯干城",
        "元史56四库在线录文":"塔实罕城"}
    assert SITE_BASE_VARIANTS["元史56通行点校"]!=SITE_BASE_VARIANTS["元史56四库在线录文"]
    # 图志有西去七百余里；这里700里仅用作假设敏感度测试，
    # 不是元代实测距离，也不是两地点身份已经确证。
    assert li_shift(700)==F("30.513")
    print("TEXT_VARIANT_OPEN_GLYPH",SITE_BASE_VARIANTS)
    print("HYPOTHETICAL_700_LI",float(li_shift(700)),"parts",
          float(li_shift(700)/DAY*24*60),"minutes")
    print("QING_IMAGE_SEEN: Yuan 56 leaf 31a WYG0293-0146c reads 塔實罕城; Ming Hongwu remains OPEN")
    print("HOLD: variant-name historical origin and early Ming plate glyph")
    print("HOLD: autumn day-one rate 4.29 in Siku transcription vs 4.39 in critical text (leaf 24b image not yet directly checked)")
    print("HOLD: original historical actual 里数; local solstice night-刻 and latitude")
    print("HOLD: sun daily 陟降 exact table application/rounding, 定历进退, full T")
    print("HOLD: chronological 61L JDN anchor must not receive duplicate 里差")
    print("HOLD: Yuan Qing 30b day26/27 fine glyphs recheck; Ming print 8 cells 0/8")
if __name__=="__main__":
    main()
