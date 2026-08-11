#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
甘石星经 去极度 → 战国历元校验 (ganshi_quji_epoch_check) v0.1
=============================================================
问题:能否用《通占大象历星经》(甘石/石氏星经)的去极度数值校验 qizheng_engine 的岁差框架+定年?
数据(通占大象历星经.txt·古度=周天365.25):
  - 天枢αUMa「枢…去北辰十八度」(line195)
  - 玉衡εUMa「衡去极十五度」(line195·"衡")
  - 角αVir 「角…去北辰九十一度」(line251)
做法:ephem 算各距星赤纬→去极度(NPD=90−dec),对战国(-300)vs现代(2000),看哪个历元对得上。
结论(运行即见):★天枢=战国-300仅差0.2°(现代偏10°)=近乎完美;角/衡较松(Δ3.8°/6.1°·距星认定or OCR)
  但三星全是【战国远胜现代】→①甘石坐标=真战国(前4世纪)实测·岁差定年;②qizheng所用ephem岁差框架被
  甘石战国去极度独立交叉验证。守悬置(纯天文坐标·不涉占辞)。
注:通占无干净完整28宿【距度】表(石氏式入宿度+去极度散在百星·只象限总数如东方七宿75度);
   全28宿距度表须intake《汉书·律历志》古度/《开元占经》引石氏(不在库)。本脚本=去极度锚spot校验。
"""
import ephem, math

GU = 365.25 / 360.0   # 古度↔现代度:X古度 = X/GU modern°,Y modern° = Y*GU 古度

# (星名, ephem星表名, 通占去极度古度值 或 None)
ANCHORS = [
    ('天枢 Dubhe αUMa「枢去北辰十八度」', 'Dubhe',  18),
    ('玉衡 Alioth εUMa「衡去极十五度」',  'Alioth', 15),
    ('摇光 Alkaid ηUMa(参考)',          'Alkaid', None),
    ('角  Spica αVir「角去北辰九十一度」', 'Spica',  91),
]

def npd(catname, epoch):
    obs = ephem.Observer(); obs.date = ephem.Date(epoch)
    s = ephem.star(catname); s.compute(obs)
    dec = math.degrees(float(s.dec))
    return 90.0 - dec          # 去极度(北极距, modern°)

if __name__ == '__main__':
    print("甘石星经 去极度 → 历元校验  (NPD=去极度; 古度=周天365.25)")
    print(f"{'星(通占记载)':34s}{'战国-300去极':>12}{'现代2000去极':>12}{'通占值':>9}{'战国Δ':>8}{'现代Δ':>8}")
    print('-' * 86)
    for label, cat, tz in ANCHORS:
        n300 = npd(cat, '-300/4/1'); n2000 = npd(cat, '2000/1/1')
        tzmod = tz / GU if tz else None     # 通占古度→现代°
        if tzmod is not None:
            d300 = n300 - tzmod; d2000 = n2000 - tzmod
            print(f"{label:34s}{n300:9.1f}°{'':2s}{n2000:9.1f}°{'':2s}{tz:>5}古度{d300:>+7.1f}°{d2000:>+7.1f}°")
        else:
            print(f"{label:34s}{n300:9.1f}°{'':2s}{n2000:9.1f}°{'':2s}{'—':>7}{'—':>8}{'—':>8}")
    print('-' * 86)
    print("→ 天枢战国Δ≈0.2°(现代偏~10°)=甘石坐标=真战国实测(岁差定年)+qizheng岁差框架被独立交叉验证。")
    print("  角/衡较松(距星认定or OCR),但三星皆战国远胜现代。全28宿距度表须intake汉书律历志/开元占经。")
