#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历推72L：以冻结61L生成1297年相邻朔/上弦/望/下弦/次朔的
有理数相位骨架，然后依据《元史》56的“朔昏→上弦昏→望昏；
望晨→下弦晨→次朔晨”四段规则做条件性误差灵敏度分析。

重点：这不是恢复全部元史古刻程序。61L只有无里差的朔望时间相位和
日月朓朒近似；**没有**“寻斯干城”相对经度的里差/历史官历进退日、
逐日晨昏分、各朔弦望太阳黄道宿度的逐古位计算、
每段真的“定程”T与中途舍位。故这里的历日/端点都是
61L冻结模型的条件性结果，不是1297官方历日实录。

特别地：第26/27日转积度旧字C26=-0.01、C27=+0.20，
在只用这些C的相邻日线性内插(反事实路径)时，端点误差函数
e(phase)=(1-f)e_n+f e_(n+1)，且用定程T固定时段平均校正
差k_old-k_crit=-(e_end-e_start)/N。这个是原文“日差”结构的
条件消融，不是元人实际如何从三列选输入的证明。若C只在
日率基准被直接/间接使用，真实依赖仍须历史程序考证。

参照：《元史》卷56 求朔弦望定日、求晨昏月度、
求朔弦望晨昏定程、求每日轉定度
https://zh.wikisource.org/wiki/元史/卷056
"""
import importlib.util
from pathlib import Path
from fractions import Fraction as F

def sibling(filename):
    p=Path(__file__).with_name(filename)
    if not p.exists():
        raise FileNotFoundError("Frozen dependency missing: "+str(p))
    spec=importlib.util.spec_from_file_location("frozen_"+str(abs(hash(filename))),p)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def make_stages(s61):
    full=[(m,d) for m,d in s61.all_mean_full_moons() if d==(1297,10,2)]
    assert len(full)==1,full
    m=full[0][0]
    P=F(s61.SYNODIC,4)
    offsets=[F(-2),F(-1),F(0),F(1),F(2)]
    names=("朔","上弦","望","下弦","次朔")
    # Only year 1297 is used by solar_correction; all five points fall in 1297.
    root=s61.EPOCH*s61.YEAR
    ref=root-root%s61.SYNODIC+s61.STEP
    out=[]
    for name,o in zip(names,offsets):
        mean=m+o*P
        mean_date=s61.julian_from_jdn(
          s61.JDN_ANCHOR + mean//s61.DAY -ref//s61.DAY)
        assert mean_date[0]==1297
        S,qi=s61.solar_correction(mean,mean_date[0])
        A,mean_day=s61.lunar_correction(mean)
        corrected=mean+S+A
        date=s61.julian_from_jdn(
          s61.JDN_ANCHOR + corrected//s61.DAY -ref//s61.DAY)
        lunar_day=int((corrected%s61.TURN)//s61.DAY)+1
        out.append(dict(name=name,mean=mean,corrected=corrected,
                        date=date,qi=qi,mean_turn_day=mean_day,
                        corrected_turn_day=lunar_day,S=S,A=A,
                        day_index=int(corrected//s61.DAY),
                        fraction=(corrected%s61.DAY)/s61.DAY))
    assert [x["date"] for x in out]==[
        (1297,9,18),(1297,9,25),(1297,10,2),(1297,10,9),(1297,10,17)]
    assert [x["corrected_turn_day"] for x in out]==[18,26,5,13,21]
    # This is only the date-index spacing in the 61L anchor; an official
    # calendrical date may be deliberately advanced/retarded by separate rules.
    assert [b["day_index"]-a["day_index"]
            for a,b in zip(out,out[1:])]==[7,7,7,8]
    for a in out:
        print("FROZEN_TIME_SKELETON",a["name"],a["date"],
              "turn_day",a["corrected_turn_day"],
              "day_frac",float(a["fraction"]),
              "delta_mean_days",float((a["corrected"]-a["mean"])/s61.DAY),
              "special_mean_turn_day",a["mean_turn_day"] in (7,14,21))
    for a,b in zip(out,out[1:]):
        print("CORRECTED_EVENT_INTERVAL",a["name"],b["name"],
              "days",float((b["corrected"]-a["corrected"])/s61.DAY))
    return out

def e_phase(instant,s61):
    """Difference in *accumulated C* at instant, only as a numeric interpolation model."""
    days=(instant%s61.TURN)/s61.DAY
    d=int(days)+1
    f=days-int(days)
    e={26:F("-0.01"),27:F("0.20")}
    return d,f,(1-f)*e.get(d,F(0))+f*e.get(d+1,F(0))

def endpoint_shift(a,b,h,s61):
    assert 0<=h<1
    n=b["day_index"]-a["day_index"]
    assert n>0
    pa=e_phase(s61.DAY*(a["day_index"]+h),s61)
    pb=e_phase(s61.DAY*(b["day_index"]+h),s61)
    k=-(pb[2]-pa[2])/n
    return n,pa,pb,k

def check():
    s=sibling("历推61L_1201至1300百年望月_古交距临界阈值反证_chatgpt.py")
    tab=sibling("历推65L_庚午月行28日双精度基准_全表恒等与三月食内插负控_chatgpt.py")
    # Validate exact baseline tables, no ungrounded new parameters:
    tab.source_checks()
    stages=make_stages(s)
    for h in (F(1,4),F(1,2),F(3,4),F(7,8)):
        _,p0,p1,k0=endpoint_shift(stages[0],stages[1],h,s)
        _,q1,q2,k1=endpoint_shift(stages[1],stages[2],h,s)
        assert p0[2]==q2[2]==0
        assert p1[2]==q1[2]
        assert k0==-k1
        print("CONDITIONAL_EVENING",float(h),
              "new_to_quarter k",float(k0),"quarter_to_full k",float(k1),
              "quarter turn day",p1[0],"fraction",float(p1[1]),
              "endpoint old-minus-edited error",float(p1[2]))
    expected=F(593878903,6537500000)
    n,pnew,pq,k=endpoint_shift(stages[0],stages[1],F(3,4),s)
    assert n==7 and pq[0]==26 and pq[2]==expected
    assert k==-expected/7
    assert abs(float(k)+0.012977413886916143)<1e-14
    # Mirror-image opposite rates across the adjacent 7-day evening intervals.
    n2,pq2,pfull,k2=endpoint_shift(stages[1],stages[2],F(3,4),s)
    assert n2==7 and pq2[2]==expected and pfull[2]==0 and k2==-k
    # Dawn branches use a different test clock fraction and do not touch C26/27.
    for i in (2,3):
        n,pstart,pend,kd=endpoint_shift(stages[i],stages[i+1],F(1,4),s)
        assert kd==0 and pstart[2]==pend[2]==0
        print("CONDITIONAL_MORNING",i,n,"k",float(kd))
    # IMPORTANT sensitivity: the *sign* changes across dusk choices,
    # so an unspecified ancient day boundary cannot yield a unique k.
    lo=endpoint_shift(stages[0],stages[1],F(1,4),s)[3]
    hi=endpoint_shift(stages[0],stages[1],F(1,2),s)[3]
    assert lo>0 and hi<0
    print("PASS conditional genuine phase skeleton and opposite dusk distributions")
    print("HOLD historical 里差, 晨昏分, 真实定程T, 朔弦望进退日, 原式分秒微截位")
    print("HOLD Yuan56 Qing 30b day26/day27 small glyphs only provisional")
    print("HOLD no historical actual daily-moon track was reconstructed")
    return True

if __name__=="__main__":
    check()
