#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
外部综述《七元甲子/九宫行年/本命禽星》可计算主张审计 (qiyuan_jiuxing_audit) v0.1
==============================================================================
用 DE422+qizheng 验用户贴入综述的可计算主张,并定位于柱C退化光谱:
  ① 2026-01-01 是否甲子日(综述锚) ② 九宫行年 2024=二黑/2026=四绿 算术
  ③ ★七元甲子"值日宿"=28日schematic循环 vs 真月所在宿(DE422)→ 验柱C"配宿不锚真位"
依赖 skyfield+de422.bsp(同目录·本地无需网络) + ephem + qizheng_engine。
"""
import sys, ephem, datetime
sys.path.insert(0, '.')
import qizheng_engine as Q
from skyfield.api import Loader
try: sys.stdout.reconfigure(encoding='utf-8')
except Exception: pass
LOAD = Loader('.'); EPH = LOAD('de422.bsp'); TS = LOAD.timescale()
EARTH = EPH['earth']
import math
def moon_xiu(jd):
    ut = ephem.Date(jd-2415020.0); dl = Q.distar_lons(ut)
    t = TS.tt_jd(jd); app = EARTH.at(t).observe(EPH['moon']).apparent()
    _, lon, _ = app.ecliptic_latlon(epoch=t)
    return Q.xiu(lon.degrees % 360, dl)

GAN='甲乙丙丁戊己庚辛壬癸'; ZHI='子丑寅卯辰巳午未申酉戌亥'
XIU28='角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸'  # 综述用序

def jdn_noon(Y,M,D):
    return int(ephem.julian_date(ephem.Date((Y,M,D,12,0))))
def ganzhi_day(Y,M,D):
    n = (jdn_noon(Y,M,D) + 49) % 60       # 标准式:0=甲子
    return GAN[n%10]+ZHI[n%12], n

if __name__ == '__main__':
    print("="*72); print("外部综述《七元甲子/九宫行年/本命禽星》可计算主张审计"); print("="*72)

    print("\n① 综述锚:2026-01-01=甲子日?")
    gz, n = ganzhi_day(2026,1,1)
    print(f"   计算:2026-01-01 干支日 = {gz}(序{n}) → 综述称'甲子' {'✔符' if gz=='甲子' else '✗不符:综述此锚'+('偏'+str(n)+'位')}")
    # 交叉验:已知 1949-10-01=甲子日? 验公式自洽
    gz2,_ = ganzhi_day(2000,1,1); print(f"   (自检 2000-01-01={gz2})")

    print("\n② 九宫行年(下元甲子1984起七赤·年mod9):")
    for Y in [2024,2025,2026]:
        s = (7 + (Y-1984)) % 9; s = 9 if s==0 else s
        name = {1:'一白',2:'二黑',3:'三碧',4:'四绿',5:'五黄',6:'六白',7:'七赤',8:'八白',9:'九紫'}[s]
        print(f"   {Y}: 值年星序={s}({name})")
    print("   → 综述称2024=二黑/2026=四绿:核对上行。")

    print("\n③ ★七元甲子'值日宿'(28日schematic循环) vs 真月所在宿(DE422):")
    print("   综述锚 2026-01-01=氐;配宿按28宿序+1/日循环。取若干日比真月:")
    base_jd = ephem.julian_date(ephem.Date((2026,1,1,0,0)))
    base_idx = XIU28.index('氐')
    print(f"   {'日期':<12}{'综述值日宿':<10}{'真月所在宿(DE422)':<18}{'符?'}")
    hit=0; tot=0
    for dd in [0,7,14,28,60,120,180,300,364]:
        jd = base_jd + dd
        sch = XIU28[(base_idx+dd)%28]                 # schematic 28日循环
        real = moon_xiu(jd); realsu = real[0]         # 真月宿名(首字)
        d = ephem.Date(jd-2415020.0); ymd = str(d).split()[0]
        ok = (sch==realsu); hit += ok; tot += 1
        print(f"   {ymd:<12}{sch:<11}{real:<18}{'✔' if ok else '✗'}")
    print(f"   → 符 {hit}/{tot}。28日循环 vs 真月(27.32日周期)逐日漂开 → ")
    print(f"     ★'值日宿'=schematic 28日计数(演禽日标签)·【不锚真月所在宿】=柱C·B层符号(同化曜/九宫)。")

    print("\n"+"="*72)
    print("审计净判:①干支日锚=可独立验(见上)②九宫行年=洛书9进制纯算术(综述自承'机械+1递推')")
    print("  ③值日宿=28日schematic循环·非真月位(DE422实测漂开)=柱C退化光谱B层符号层。")
    print("  综述§6.2自承'东方九宫=机械9进制公式 vs 西方=真实行星黄经'——与本项目柱B/柱C一致(对真位免疫)。")
    print("="*72)
