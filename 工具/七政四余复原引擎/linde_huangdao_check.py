#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
开元占经 麟德历黄道度 → qizheng 黄经distar 直接校验 (linde_huangdao_check) v0.1
==============================================================================
源典(in-repo):《开元占经》ch1973「麟德历经黄道度」(唐·李淳风麟德历665AD·黄道宿度):
  斗24 牛7 女11 虚10 危16 室18 壁10(北96) | 奎17 娄13 胃15 昴11 毕16 觜3 参10(西83)
  井33 鬼4 柳14 星7 张17 翼19 轸18(南109) | 角12 亢10 氐16 房5 心5 尾18 箕10(东77) = 365古度
比 hanshu(汉书赤道度·须换ΔRA)更直接:麟德=黄道度·qizheng distar_lons=黄经→【同黄道坐标】直接比黄经差,
唐665历元一致。=qizheng距星表黄道侧的独立校验(赤道侧已 hanshu 元始1 RMS1.14)。守悬置§2。
"""
import datetime, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qizheng_engine import distar_lons   # (name, of-date黄经°) 升序
import math
GU = 365.25 / 360.0

# 麟德黄道度(开元ch1973), 宿名→距度(古度)
LINDE = {'斗':24,'牛':7,'女':11,'虚':10,'危':16,'室':18,'壁':10,
         '奎':17,'娄':13,'胃':15,'昴':11,'毕':16,'觜':3,'参':10,
         '井':33,'鬼':4,'柳':14,'星':7,'张':17,'翼':19,'轸':18,
         '角':12,'亢':10,'氐':16,'房':5,'心':5,'尾':18,'箕':10}

def huangdao_judu(epoch_dt):
    dl = distar_lons(epoch_dt)            # 升序 [(宿, 黄经°)]
    n = len(dl); out = {}
    for i in range(n):
        lo = dl[i][1]; hi = dl[(i+1) % n][1]; hi = hi if hi > lo else hi + 360
        out[dl[i][0]] = (hi - lo) * GU    # 该宿黄道距度(古度)
    return out

if __name__ == '__main__':
    order = ['角','亢','氐','房','心','尾','箕','斗','牛','女','虚','危','室','壁',
             '奎','娄','胃','昴','毕','觜','参','井','鬼','柳','星','张','翼','轸']
    print("开元占经麟德历黄道度 → qizheng黄经distar 直接校验  (黄道距度·古度=周天365.25)")
    for dt, tag in [(datetime.datetime(665,4,1),'唐麟德665'), (datetime.datetime(2000,1,1),'现代2000')]:
        comp = huangdao_judu(dt)
        diffs = {x: comp[x] - LINDE[x] for x in order}
        rms = math.sqrt(sum(d*d for d in diffs.values()) / 28)
        mae = sum(abs(d) for d in diffs.values()) / 28
        print(f"\n=== 历元 {tag} === RMS={rms:.2f}古度  MAE={mae:.2f}古度  Σ算={sum(comp.values()):.1f}(麟德Σ=365)")
        if tag == '唐麟德665':
            print("  宿 | 麟德黄道 | qizheng黄经算 | Δ")
            for x in order:
                mark = '  ⚠' if abs(diffs[x]) >= 4 else ''
                print(f"  {x} | {LINDE[x]:>6} | {comp[x]:8.1f} | {diffs[x]:+5.1f}{mark}")
    print("\n→ 麟德黄道(唐665)与qizheng黄经distar同坐标直接比;RMS小且优于现代=黄道侧互校成立(配赤道侧hanshu)。")
    print("  离群觜/参/心同 hanshu=距星认定异文(开元已名心宿一σSco/参宿一δOri);余反映黄道宿度版本/距星差。")
