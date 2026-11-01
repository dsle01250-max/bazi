# -*- coding: utf-8 -*-
"""历法推理16：2020—2026真实月相，上/下弦 vs 望月的时间分辨率与夜间可观测性。

用现代真实星历**反推技术上允许的信息精度**，不研究发明者/不解释命盘。
依赖: pyswisseph>=2.10, numpy; 运行:
 python 真实上弦望月下弦_月面亮度判别_28宿输入边界_20261101_chatgpt.py

定义:
 上弦 月日地心视黄经差=90°，望月=180°，下弦=270°（USNO标准）。
 月面照亮比例使用Swiss Ephemeris pheno_ut(MOON)[1]，因此亮面恰50%
 并不严格等于月日黄经差90/270°，望月也不严格100%亮。
 用f=50%±2/5百分点来表示假设能够“看出半月”，用f>=98/95%表示
 “看出近满月”；不是肉眼历史实测精度，更不是历书朔望真时输入。
 年份2020..2026，需各找到87次事件。事件真实时刻只用于生成基准；
 测试时只有合格的亮面窗口、当时观察的月球黄经及事件类别固定角可用。
 假设研究者可判明“上弦”与“下弦”，例如依照多夜盈亏变化；并非
 单次50%亮面照片必能无方位/观察历时区分二者。

 观测几何：示例地点35°N、110°E、海拔0m；太阳站心高度<=-6°、
 月亮站心高度>=15°；并未考虑天气、地形、满月月光影响识宿、
 古代宿内角度测量是否真实达到σ3°/10°，也未处理不等宽28宿界。
 用站心月球黄经为无视差修正观测代理；地心月球黄经为乐观改正对照。
 取样网格相对于事件[-3,+3]天，每0.025天(36分钟)一时刻；
 夜间窗口命中以离散网格判，非精确连续天文可见时长。
 相同可观测时刻分别加独立高斯月亮经度测角误差0/3/10°，
 每个时刻重复10次。输出条件太阳黄经MAE及30°节令月建一致率。
 如果一个事件没有合格观测则标记弃权，不挪作50%或100%准确率。
"""
import math
from collections import Counter
import numpy as np
import swisseph as swe

FLAGS=swe.FLG_MOSEPH
LAT,LON=35.,110.
PHASES={90:"上弦",180:"望月",270:"下弦"}
SAMPLES=10


def wrap(x):
    return (x+180.)%360.-180.


def coords(jd, body, flags=FLAGS):
    a,ret=swe.calc_ut(float(jd),body,flags)
    assert ret & swe.FLG_MOSEPH, (jd,body,ret)
    return a


def phase_delta(jd):
    return (coords(jd,swe.MOON)[0]-coords(jd,swe.SUN)[0])%360.


def phase_error(jd,target):
    return wrap(phase_delta(jd)-target)


def bisect(f,a,b):
    fa=f(a)
    fb=f(b)
    assert fa<0<=fb
    for _ in range(44):
        mid=(a+b)/2.
        if f(mid)<0: a=mid
        else: b=mid
    return (a+b)/2.


def events():
    start=swe.julday(2020,1,1,0)
    end=swe.julday(2027,1,1,0)
    d=start
    result=[]
    while d<end:
        nd=min(end,d+.75)
        for q in PHASES:
            x,y=phase_error(d,q),phase_error(nd,q)
            if x<0<=y and y-x<30.:
                jd=bisect(lambda t:phase_error(t,q),d,nd)
                result.append((jd,q))
        d=nd
    result.sort()
    assert Counter(q for _,q in result)=={90:87,180:87,270:87}
    return result


def altitude(jd,body):
    ra,dec=coords(jd,body,FLAGS|swe.FLG_EQUATORIAL|swe.FLG_TOPOCTR)[:2]
    hour=math.radians(wrap(swe.sidtime(float(jd))*15+LON-ra))
    lat=math.radians(LAT)
    de=math.radians(dec)
    sina=math.sin(lat)*math.sin(de)+math.cos(lat)*math.cos(de)*math.cos(hour)
    return math.degrees(math.asin(max(-1.,min(1.,sina))))


def month_branch(longitude):
    # 现代回归定气立春315°寅月。不能当作农历生月，也不是历史不等宽宿界。
    return (2+np.floor((np.asarray(longitude)-315.)%360./30.))%12


def gather(phase_events):
    swe.set_topo(LON,LAT,0.)
    rows=[]
    for eid,(jd,q) in enumerate(phase_events):
        f0=swe.pheno_ut(jd,swe.MOON,FLAGS)[1]
        for i in range(241):
            t=jd-3.+i*.025
            lit=swe.pheno_ut(t,swe.MOON,FLAGS)[1]
            # 只保留任何一档宽条件通过者；无需对每行都做坐标计算。
            if not ((lit>=.95) if q==180 else abs(lit-.5)<=.05):
                continue
            sun_geo=coords(t,swe.SUN)[0]
            moon_geo=coords(t,swe.MOON)[0]
            vis=altitude(t,swe.SUN)<=-6 and altitude(t,swe.MOON)>=15
            moon_topo=coords(t,swe.MOON,FLAGS|swe.FLG_TOPOCTR)[0] if vis else np.nan
            rows.append((eid,q,t,lit,sun_geo,moon_geo,moon_topo,vis,f0))
    return rows


def summarize(rows,tol):
    report=[]
    for q,name in PHASES.items():
        # 每个月相事件有独立的“是否至少有合格夜间观测”的分母。
        seq=[r for r in rows if r[1]==q and
             ((r[3]>=1-tol) if q==180 else abs(r[3]-.5)<=tol)]
        selected=np.asarray([[r[4],r[5],r[6],r[2],r[0]] for r in seq if r[7]],dtype=float)
        covered=len(set(int(r[0]) for r in seq if r[7]))
        widths=[]
        for eid in set(r[0] for r in seq):
            vals=[r[2] for r in seq if r[0]==eid]
            widths.append(24*(max(vals)-min(vals)))
        row=dict(phase=name,q=q,appearance_pp=tol*100,
                 available_events=f"{covered}/87",
                 event_coverage_pct=round(100*covered/87,2),
                 mean_appearance_width_hours=round(float(np.mean(widths)),2),
                 night_samples=len(selected))
        if len(selected)==0:
            report.append(row); continue
        for sig in (0,3,10):
            rng=np.random.default_rng(20261101+q+int(tol*10000)+sig)
            noise=rng.normal(0,sig,size=(len(selected),SAMPLES))
            true=selected[:,0:1]
            for label,index in (("geocentric",1),("topocentric",2)):
                pred=(selected[:,index:index+1]+noise-q)%360
                err=np.abs((pred-true+180)%360-180)
                predicted_month=month_branch(pred)
                true_month=month_branch(true)
                row[f"{label}_sigma{sig}_sun_MAE_deg"]=round(float(err.mean()),3)
                row[f"{label}_sigma{sig}_month_agreement_pct"]=round(
                    100*float(np.mean(predicted_month==true_month)),2)
        report.append(row)
    return report


def exact_event_illumination(phase_events):
    for q,name in PHASES.items():
        vals=[swe.pheno_ut(jd,swe.MOON,FLAGS)[1] for jd,p in phase_events if p==q]
        print("phase",name,"N",len(vals),"geocentric_illumination_pct_mean",
              round(100*np.mean(vals),5),"min",round(100*min(vals),5),
              "max",round(100*max(vals),5))



def ra_only_lunar_conversion_negative_control(phase_events):
    """二十八宿距星赤经近似下的故意错误逆算：
    已精确知道月亮赤经，仍假定月亮黄纬=0°，反算黄经。
    测试赤道/黄道位置不等价；不涉及历史宿界或真实测量精度。
    """
    for q,name in PHASES.items():
        errors,moon_latitudes=[],[]
        for jd,z in phase_events:
            if z!=q:continue
            ec=coords(jd,swe.MOON,FLAGS)
            eq=coords(jd,swe.MOON,FLAGS|swe.FLG_EQUATORIAL)
            eps=swe.calc_ut(jd,swe.ECL_NUT,FLAGS)[0][0]
            alpha=math.radians(eq[0])
            e=math.radians(eps)
            # 只有黄纬beta=0时才允许该赤经单变量逆映射。
            lambda_wrong=math.degrees(math.atan2(
               math.sin(alpha)/math.cos(e),math.cos(alpha)))%360.
            errors.append(abs(wrap(lambda_wrong-ec[0])))
            moon_latitudes.append(abs(ec[1]))
        print("RA-only-beta=0-negative-control",name,
              "moon_ecliptic_lat_mean_abs_deg",round(float(np.mean(moon_latitudes)),3),
              "longitude_MAE_deg",round(float(np.mean(errors)),3),
              "longitude_max_error_deg",round(float(max(errors)),3))
        assert max(errors)>1.


def main():
    print("SwissEphemeris",swe.version,"MOSEPH; geographic test site 35N 110E")
    phase_events=events()
    exact_event_illumination(phase_events)
    ra_only_lunar_conversion_negative_control(phase_events)
    data=gather(phase_events)
    for tol in (.02,.05):
        print("Appearance tolerance:",tol)
        result=summarize(data,tol)
        for row in result:
            print(row)
        assert all(r["night_samples"]>0 for r in result)
    print("WARNING: all visibility figures are geometry-only, not human ability to"
          " discriminate 2 percentage points of illuminated Moon.")
    print("WARNING: simulated Moon longitude means continuous measured angle."
          " A bare unequal-width 28-mansion label is NOT sigma3deg precision.")
    print("PASS: angle/visibility/info budget calculated; independent observations"
          " and real historical apparatus are not yet evidenced.")


if __name__=="__main__":
    main()
