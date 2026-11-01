# -*- coding: utf-8 -*-
"""历法推理15：真实望月的定时误差/地心-地表月差/可见性，以及至点二解判定。

依赖: pyswisseph, numpy; tested in Python 3 using swisseph 2.10.03.
运行: python 望月定时误差_月宿黄经_地平视差可见性_20261101_chatgpt.py

根本限制：本脚本只测试技术可行性，不证明唐宋/中亚任何传统拥有假定精度。
观测地仅为模型: 纬度35°N、经度110°E、海拔0m (不是用户位置)。
2020—2026每年夏至与冬至，目标太阳黄经90°/270°，各±1/3/7/14天；
每个目标条件从“距待判时刻之前、且足以保证可提前观测”的最近一个望月取样。
望月真正时刻由星历产生观测候选，但【不作为估计器输入】：
观测者在该时刻附近均匀[-W,+W]天目测接近圆满的月亮，并把当天
月相错误简化为精确望月（地心月日黄经差180°）。
观测月亮黄经采用地面topocentric位置，地平视差默认未校正；
对照允许完美视差改正的geocentric位置（乐观上限）。
太阳黄经估计=所观测月亮黄经-180°+回归年平均太阳日行量×
(待判时刻-该月观测时刻)，即不输入真实太阳黄经或真实至点时刻。
夜间有效读数: 太阳高度≤-6°、月亮高度≥15°；只是几何可见性，
未模拟晴雨、月光使背景星难辨、恒星宿度非等分、仪器读数和历元岁差。
同一场景的观测基数共享，按σ0/3°/10°注入独立正常误差。
无观测返回“弃权”，不将“可观测条件下的准确率”当全部日期正确率。
"""
from functools import lru_cache
import math
import numpy as np
import swisseph as swe

FLAGS = swe.FLG_MOSEPH
LAT, LON, ELEV_M = 35.0, 110.0, 0.0
YEARS = range(2020,2027)
SOLSTICES = (90.0,270.0)
OFFSETS = (1,3,7,14)
SAMPLES_PER_CONDITION = 700
ANGULAR_SPEED = 360.0/365.2422

def signed(x):
    return (x+180)%360-180

def longitude(jd,body,flags=FLAGS):
    a,ret=swe.calc_ut(jd,body,flags)
    assert (ret & swe.FLG_MOSEPH)!=0
    return a[0]

def elong_from_full(jd):
    return signed(longitude(jd,swe.MOON)-longitude(jd,swe.SUN)-180)

def root_solstice(year,target):
    center=swe.julday(year,6 if target==90 else 12,21,12)
    lo,hi=center-4,center+4
    assert signed(longitude(lo,swe.SUN)-target)<0
    assert signed(longitude(hi,swe.SUN)-target)>0
    for _ in range(38):
        mid=(lo+hi)/2
        if signed(longitude(mid,swe.SUN)-target)>0: hi=mid
        else: lo=mid
    return (lo+hi)/2

def full_moons_near(jd,span=52,step=.75):
    roots=[]
    left=jd-span
    prev=elong_from_full(left)
    while left<jd+span:
        right=left+step
        nxt=elong_from_full(right)
        if prev<=0<=nxt and abs(nxt-prev)<30:
            lo,hi=left,right
            for _ in range(36):
                m=(lo+hi)/2
                if elong_from_full(m)>0: hi=m
                else: lo=m
            roots.append((lo+hi)/2)
        left,prev=right,nxt
    return roots

@lru_cache(None)
def target_sun(jd):
    return longitude(jd,swe.SUN)

def altitude(jd,body):
    """太阳/月亮的站心赤经赤纬 + 当地恒星时，理想地平角。"""
    a,ret=swe.calc_ut(jd,body,
        FLAGS|swe.FLG_EQUATORIAL|swe.FLG_TOPOCTR)
    assert ret & swe.FLG_TOPOCTR
    ra,dec=a[:2]
    hour=math.radians(signed(swe.sidtime(jd)*15+LON-ra))
    lat=math.radians(LAT)
    sin_alt=math.sin(lat)*math.sin(math.radians(dec))+(
        math.cos(lat)*math.cos(math.radians(dec))*math.cos(hour))
    return math.degrees(math.asin(max(-1,min(1,sin_alt))))

def dataset():
    swe.set_topo(LON,LAT,ELEV_M)
    result=[]
    for year in YEARS:
        for target in SOLSTICES:
            sj=root_solstice(year,target)
            fulls=full_moons_near(sj)
            assert len(fulls)>=3
            for k in OFFSETS:
                for side in (-1,1):
                    result.append(dict(year=year,target=target,k=k,side=side,
                        query=sj+side*k,fulls=fulls))
    assert len(result)==112
    return result

def observations(rows,window_days,seed):
    """每个预登记测试点重复测一个近期既往望月的可观测候选。
    真实望月日期仅用于生成候选附近的主观“近满月”时刻；
    输入估计器的只有所观测时刻、站心月亮黄经及平均太阳运行速度。
    """
    rng=np.random.default_rng(seed)
    groups={k:[] for k in OFFSETS}
    for row in rows:
        q=row['query'];k=row['k'];W=window_days
        # 先验只允许已发生且候选窗口不延伸到判别日期之后的望月：
        f=max((x for x in row['fulls'] if x<=q-W),default=None)
        assert f is not None
        for off in rng.uniform(-W,W,SAMPLES_PER_CONDITION):
            t=f+off
            moon_geo=longitude(t,swe.MOON)
            moon_topo=longitude(t,swe.MOON,FLAGS|swe.FLG_TOPOCTR)
            solar=longitude(t,swe.SUN)
            can_see=(altitude(t,swe.MOON)>=15
                     and altitude(t,swe.SUN)<=-6)
            groups[k].append((t,q,moon_geo,moon_topo,solar,
                              row['target'],row['side'],int(can_see),
                              off,target_sun(q)))
    return {k:np.asarray(v,dtype=float) for k,v in groups.items()}

def summarize(groups,moon_sigma,seed=555,topo=True,visible_only=True):
    rng=np.random.default_rng(seed)
    result={}
    for k,D in groups.items():
        t=D[:,0];q=D[:,1]
        lunar=D[:,3] if topo else D[:,2]
        # “精确望月”的错误假定是本次待检验的主要噪声来源。
        proxy=(lunar-180.0+ANGULAR_SPEED*(q-t)
               +rng.normal(0,moon_sigma,len(D)))%360
        predicted=np.where((proxy-D[:,5]+180)%360-180>0,1,-1)
        truth=D[:,6]
        correct=predicted==truth
        vis=D[:,7].astype(bool)
        mask=vis if visible_only else np.ones(len(D),dtype=bool)
        assert mask.any()
        side_correct=float(correct[mask].mean())
        angle_error=np.abs((proxy[mask]-D[mask,9]+180)%360-180)
        par=np.abs((D[:,3]-D[:,2]+180)%360-180)
        phase=np.abs((D[:,2]-D[:,4]-180+180)%360-180)
        coverage=float(mask.mean())
        result[k]=dict(
            observations=int(mask.sum()),
            visibility_pct=round(100*float(vis.mean()),2),
            conditional_side_accuracy_pct=round(100*side_correct,2),
            if_unobserved_random_guess_pct=round(
                100*(correct[mask].sum()+.5*(~mask).sum())/len(mask),2),
            solar_longitude_MAE_deg=round(float(angle_error.mean()),3),
            lunar_parallax_MAE_deg=round(float(par.mean()),3),
            lunar_parallax_max_deg=round(float(par.max()),3),
            abs_phase_offset_mean_deg=round(float(phase.mean()),3),
        )
    return result

def main():
    print("Ephemeris:",swe.version,"MOSEPH; site=35N,110E; 112 tests × 700 draws")
    rows=dataset()
    for W in (.25,.5,1.):
        grp=observations(rows,W,220101+int(W*1000))
        for sd in (0,3,10):
            print("phase_window_days",W,"moon_sigma_deg",sd,
                  "TOPO visible",summarize(grp,sd,555,True,True))
        if W==.5:
            print("geo_corrected_0.5d_sigma3",summarize(grp,3,555,False,True))
            print("unfiltered_0.5d_sigma3",summarize(grp,3,555,True,False))
    print("Interpretation: phase timing offset and lunar topocentric parallax"
          " are separate. Visibility measures fraction of uniformly sampled"
          " candidate times, NOT fraction of lunations with a visible Moon.")
    print("PASS: observational reconstruction, not historical measurement accuracy.")
if __name__=="__main__":
    main()
