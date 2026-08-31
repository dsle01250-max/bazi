#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
轴(a)专测：命宫公式该用【月建(节)】还是【月将(中气)】定生月?
================================================================
研究定位：纯历法/天文验证(守 CLAUDE.md §1/§2)。只比对【真实地平上升点】与
          两个版本的【八字命宫公式】(月支按节 vs 按中气)，不做任何命运解读。
设计：固定北京(lat39.9,lon116.4,tz8)。扫一整年(2025)逐日 × 12个时辰中心时刻。
      每个样本算:真太阳黄经→节月建/中气月将; 真实上升支(engine同款几何);
                节版公式命宫支; 中气版公式命宫支。
      重点统计:①两版整体命中真上升的命中率;②在【节→中气窗】(两版相异处)各自命中率;
                ③失配偏移分布。→ 判轴(a):命宫到底要不要中气校正。
公式(04纪要):命宫寅起序 = 14 − 月支寅起序 − 时支寅起序 (越界mod12)。
"""
import ephem, math, datetime
import sys
sys.stdout.reconfigure(encoding='utf-8')   # 2026-08-28 Claude-A 修:
# 末尾打印 ✓ 在 GBK 控制台下抛 UnicodeEncodeError 致 exit 1,数字其实已全部算出。

ZHI=['子','丑','寅','丑'.replace('丑','卯'),'辰','巳','午','未','申','酉','戌','亥']
ZHI=['子','丑','寅','卯','辰','巳','午','未','申','酉','戌','亥']  # 子起

def sun_lon(ut):
    return math.degrees(ephem.Ecliptic(ephem.Sun(ut)).lon)%360

def true_asc_zhi(ut,lat,lon):
    obs=ephem.Observer(); obs.lat=str(lat); obs.lon=str(lon); obs.date=ut
    lst=float(obs.sidereal_time()); eps=math.radians(23.4373); phi=math.radians(lat)
    asc=math.degrees(math.atan2(math.cos(lst),-(math.sin(lst)*math.cos(eps)+math.tan(phi)*math.sin(eps))))%360
    s=int(asc%360//30)                       # 0=白羊..11=双鱼
    return (10-s)%12, asc                     # 子起地支index (engine zhi 同款)

def yuejian_zhiqi(slon):
    """返回(节月建 子起idx, 中气月将月 子起idx)。
    节边界:立春315°=建寅; 中气边界:雨水330°=月切寅(中气版)。
    寅的子起idx=2。"""
    # 节版:寅 for [315,345)
    k_jie=int((((slon-315)%360))//30)         # 0=寅,1=卯,...
    jian=(2+k_jie)%12
    # 中气版:寅 for [330,360)
    k_zq =int((((slon-330)%360))//30)
    jiang=(2+k_zq)%12
    return jian,jiang

def yin_seq(zi_idx):                           # 子起idx → 寅起序(寅=1..丑=12)
    return ((zi_idx-2)%12)+1
def yin_seq_to_zi(j):                          # 寅起序 → 子起idx
    return (j+1)%12

def shichen_zi(h):                             # 时(0-23) → 时支子起idx
    return ((h+1)//2)%12

def minggong_zhi(month_zi, hour_zi):
    mj=yin_seq(month_zi); hj=yin_seq(hour_zi)
    mg=((14-mj-hj)-1)%12+1                      # 命宫寅起序
    return yin_seq_to_zi(mg)

def midqi_half(slon):
    """该真太阳黄经落在其节-月的前半(节→中气)还是后半(中气→下节)。
    节-月起点=315+30k; 中气在该月+15°。前半=[节,节+15)。"""
    off=((slon-315)%360)%30
    return 'first(节→中气)' if off<15 else 'second(中气→节)'

LAT,LON,TZ=39.9,116.4,8
hours=list(range(0,24,2))                       # 12个时辰中心(0,2,...,22)
n=0; jie_hit=0; zq_hit=0
win_n=0; win_jie=0; win_zq=0                     # 节→中气窗(两版相异)
half_stat={'first(节→中气)':[0,0,0],'second(中气→节)':[0,0,0]} # [n,jie_hit,zq_hit]
off_dist={}
sample_rows=[]
d0=datetime.date(2025,1,1)
for dd in range(365):
    day=d0+datetime.timedelta(days=dd)
    for h in hours:
        ut=datetime.datetime(day.year,day.month,day.day,h,0)-datetime.timedelta(hours=TZ)
        slon=sun_lon(ut)
        asc_zi,asc_deg=true_asc_zhi(ut,LAT,LON)
        jian,jiang=yuejian_zhiqi(slon)
        hz=shichen_zi(h)
        mg_jie=minggong_zhi(jian,hz)
        mg_zq =minggong_zhi(jiang,hz)
        n+=1
        hj = (mg_jie==asc_zi); hz_=(mg_zq==asc_zi)
        jie_hit+=hj; zq_hit+=hz_
        half=midqi_half(slon)
        half_stat[half][0]+=1; half_stat[half][1]+=hj; half_stat[half][2]+=hz_
        if mg_jie!=mg_zq:                        # 节→中气窗:两版分叉
            win_n+=1; win_jie+=hj; win_zq+=hz_
        off=(asc_zi-mg_jie)%12
        off_dist[off]=off_dist.get(off,0)+1
        if dd%30==0 and h in (8,12,16):         # 抽样打印
            sample_rows.append((day,h,round(slon,1),ZHI[jian],ZHI[jiang],half[:5],
                                ZHI[mg_jie],ZHI[mg_zq],ZHI[asc_zi],round(asc_deg,1),
                                '节✓' if hj else '', '中气✓' if hz_ else ''))

print(f"=== 轴(a)专测 北京 2025全年×12时辰中心, 样本N={n} ===")
print(f"【整体命中真上升】 节版(月建)={jie_hit}/{n}={jie_hit/n:.1%}   中气版(月将)={zq_hit}/{n}={zq_hit/n:.1%}")
print(f"【节→中气窗(两版分叉,N={win_n})】 节版={win_jie}/{win_n}={win_jie/max(win_n,1):.1%}   中气版={win_zq}/{win_n}={win_zq/max(win_n,1):.1%}")
print("【按节-月前/后半分桶】 half : N  节版命中%  中气版命中%")
for k,(N,J,Z) in half_stat.items():
    print(f"   {k:16s}: {N:5d}  节{J/max(N,1):.1%}  中气{Z/max(N,1):.1%}")
print("【节版失配偏移分布】(真上升支 - 节版命宫支) mod12 : 计数  (0=命中,1或11=差一宫)")
for o in sorted(off_dist):
    bar='█'*(off_dist[o]*40//n)
    print(f"   偏移{o:2d}: {off_dist[o]:5d} {bar}")
print("\n抽样行: 日期 时 太阳° 节月建 中气将 半 | 节命宫 中气命宫 真上升支(°) | 命中")
for r in sample_rows:
    print("  ",*r)
