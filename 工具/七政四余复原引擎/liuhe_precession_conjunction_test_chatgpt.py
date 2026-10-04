#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
六合—月建—十二次岁差实验（ChatGPT-Web, v2, 2026-10-05）

修复说明：
- v1 用 Swiss Ephemeris 自定义 fixed-star 文件，部分环境无法正确检索自定义星名。
- v2 改为：距星 J2000 RA/Dec + Meeus/IAU1976 precession 直接进动到目标历元，
  避免外部星表文件依赖；太阳/月亮仍用 pyswisseph。
- 重点是千年尺度岁差主效应与历史相位，不做毫角秒级恒星自行研究。

用途：
1. 《汉书》十二次固定宿度边界 vs 月建节界/中气的漂移；
2. 真合朔在理论六合次中的命中率；
3. 对沈括时代（约1080）给出中气到真实次界的逐月残差。
"""
from __future__ import annotations
import math, statistics
import swisseph as swe

BR='子丑寅卯辰巳午未申酉戌亥'
U=360/365.25

STARS={
'Dou':(281.414,-26.991),'Nu':(311.918,-9.496),'WeiDanger':(331.446,-0.320),'Kui':(11.835,24.267),
'WeiStomach':(40.864,27.707),'Bi':(68.980,16.509),'Jing':(95.740,22.514),'Liu':(129.413,5.704),
'Zhang':(147.867,-14.847),'Zhen':(183.952,-17.542),'Di':(222.720,-16.042),'WeiTail':(252.967,-38.048)
}
CI=[
('星纪','丑',1,'Dou',12),('玄枵','子',0,'Nu',8),('诹訾','亥',11,'WeiDanger',16),('降娄','戌',10,'Kui',5),
('大梁','酉',9,'WeiStomach',7),('实沈','申',8,'Bi',12),('鹑首','未',7,'Jing',16),('鹑火','午',6,'Liu',9),
('鹑尾','巳',5,'Zhang',18),('寿星','辰',4,'Zhen',12),('大火','卯',3,'Di',5),('析木','寅',2,'WeiTail',10)
]

def precess_ra_dec(ra_deg,dec_deg,jd):
    """J2000 -> target date; Meeus/IAU1976 precession."""
    T=(jd-2451545.0)/36525.0
    zeta=(2306.2181*T+0.30188*T*T+0.017998*T*T*T)/3600.0
    z=(2306.2181*T+1.09468*T*T+0.018203*T*T*T)/3600.0
    theta=(2004.3109*T-0.42665*T*T-0.041833*T*T*T)/3600.0
    a=math.radians(ra_deg); d=math.radians(dec_deg)
    ze=math.radians(zeta); zz=math.radians(z); th=math.radians(theta)
    A=math.cos(d)*math.sin(a+ze)
    B=math.cos(th)*math.cos(d)*math.cos(a+ze)-math.sin(th)*math.sin(d)
    C=math.sin(th)*math.cos(d)*math.cos(a+ze)+math.cos(th)*math.sin(d)
    ap=(math.atan2(A,B)+zz)%(2*math.pi)
    return math.degrees(ap), math.degrees(math.asin(C))

def sun_lon(jd):
    return swe.calc_ut(jd,swe.SUN,swe.FLG_SWIEPH)[0][0]%360
def moon_lon(jd):
    return swe.calc_ut(jd,swe.MOON,swe.FLG_SWIEPH)[0][0]%360
def sun_ra(jd):
    return swe.calc_ut(jd,swe.SUN,swe.FLG_SWIEPH|swe.FLG_EQUATORIAL)[0][0]%360

def ci_boundaries(jd):
    out=[]
    for ci,br,idx,star,off in CI:
        ra,_=precess_ra_dec(*STARS[star],jd)
        out.append({'ra':(ra+off*U)%360,'ci':ci,'br':br,'idx':idx})
    return sorted(out,key=lambda x:x['ra'])

def expected_ci(jd,idx):
    bs=ci_boundaries(jd)
    for i,row in enumerate(bs):
        if row['idx']==idx:
            nxt=bs[(i+1)%12]
            return row['ra'],(nxt['ra']-row['ra'])%360,row['ci']
    raise RuntimeError(idx)

def observed_ci(jd,ra):
    bs=ci_boundaries(jd)
    for i,row in enumerate(bs):
        span=(bs[(i+1)%12]['ra']-row['ra'])%360
        if (ra-row['ra'])%360<span:
            return row
    raise RuntimeError

def solar_crossing(y,target):
    j0=swe.julday(y,1,1,0,swe.GREG_CAL)
    j1=swe.julday(y+1,1,1,0,swe.GREG_CAL)
    a=j0; la=sun_lon(a); x=a+1
    while x<=j1+1:
        lx=sun_lon(x); step=(lx-la)%360; need=(target-la)%360
        if need<=step+1e-10:
            lo=a; hi=x
            for _ in range(50):
                m=(lo+hi)/2
                if need <= (sun_lon(m)-la)%360: hi=m
                else: lo=m
            return (lo+hi)/2
        a=x; la=lx; x+=1
    raise RuntimeError((y,target))

def boundary_mean(y,plus15=False):
    vals=[]
    for b in range(12):
        target=(315+30*((b-2)%12)+(15 if plus15 else 0))%360
        jd=solar_crossing(y,target)
        g=(1-b)%12
        start,_,_=expected_ci(jd,g)
        vals.append((sun_ra(jd)-start+180)%360-180)
    return statistics.mean(vals),statistics.pstdev(vals)

def phase(jd):
    return (moon_lon(jd)-sun_lon(jd)+180)%360-180

def new_moons(j0,j1):
    out=[]; step=.5
    a=j0; fa=phase(a); x=a+step
    while x<=j1+step:
        fx=phase(x)
        if fa<0<=fx and (fx-fa)<60:
            lo=x-step; hi=x
            for _ in range(50):
                m=(lo+hi)/2
                if phase(m)>=0: hi=m
                else: lo=m
            out.append((lo+hi)/2)
        a=x; fa=fx; x+=step
    return out

def build_from_sun(lon,start=315):
    return (int(((lon-start)%360)//30)+2)%12

def center_residual(ra,start,span):
    center=(start+span/2)%360
    return (ra-center+180)%360-180

def conjunction_window(center,half=5):
    hits=0; n=0; residual=[]
    for y in range(center-half,center+half+1):
        j0=swe.julday(y,1,1,0,swe.GREG_CAL)
        j1=swe.julday(y+1,1,1,0,swe.GREG_CAL)
        for jd in new_moons(j0,j1):
            b=build_from_sun(sun_lon(jd))
            g=(1-b)%12
            ra=sun_ra(jd)
            obs=observed_ci(jd,ra)
            start,span,_=expected_ci(jd,g)
            hits+=int(obs['idx']==g); n+=1
            residual.append(center_residual(ra,start,span))
    return hits,n,hits/n,statistics.mean(residual)

def shenkuo_check(y=1080):
    out=[]
    for b in (2,3,4):  # 寅卯辰
        mid=(315+30*((b-2)%12)+15)%360
        jd=solar_crossing(y,mid)
        g=(1-b)%12
        start,_,ci=expected_ci(jd,g)
        r=(sun_ra(jd)-start+180)%360-180
        out.append((BR[b],ci,r))
    return out

if __name__=='__main__':
    print('=== 月建节界 vs 固定十二次界 ===')
    for y in (-600,-500,-300,-140,0,200,600,1034,1080,1500,2000):
        m,s=boundary_mean(y,False)
        print(f'{y:>5}: start mean={m:+7.3f}° sd={s:5.3f}°')

    print('\n=== 中气 vs 固定十二次界 ===')
    for y in (0,600,1034,1080):
        m,s=boundary_mean(y,True)
        print(f'{y:>5}: mid mean={m:+7.3f}° sd={s:5.3f}°')

    print('\n=== 合朔六合命中率（±5年） ===')
    for y in (-140,600,1034):
        h,n,r,c=conjunction_window(y,5)
        print(f'{y:>5}: {h}/{n}={r:.3%}, mean-center={c:+.3f}°')

    print('\n=== 沈括时代约1080：中气时尚未入次的残差 ===')
    for build,ci,r in shenkuo_check(1080):
        print(f'建{build} / {ci}: {r:+.3f}°  (负值=中气时尚未越界)')
