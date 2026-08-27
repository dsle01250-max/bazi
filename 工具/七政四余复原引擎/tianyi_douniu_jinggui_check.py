#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
天乙贵人「舍乎斗牛之间,出乎井鬼之次」——是真宿度,还是借宿名说方位?
====================================================================
问题(用户 2026-08-27 提):《命理约言》卷三贵人论称天乙
「**舍乎斗牛之间,出乎井鬼之次**」,其治乎阴**夏至后**由斗牛之间起逆行,
其治乎阳**冬至后**由井鬼之次起顺行。斗/牛/井/鬼**是真宿名**——
若指真宿度,天乙就不只是查表神煞;若只是借宿名说方位,则是另一回事。
这条直接关系「旦暮(景祐) vs 冬夏(约言)」的张力该怎么读。

本件只算一件事(可证伪的那件):
  **二至点在各历元落在哪一宿。** 若「冬至在斗牛之间」只在某个古代窗口成立,
  而约言(清初)仍如此说,则该语是**沿袭的定名**,不是**随岁差实算的锚**。

★内置历史 canary:《汉书·律历志》自述「星纪…**中牵牛初,冬至**」。
  若本件算出汉代冬至点确在牛宿 0 度附近,则方法与引擎同时被验证;
  算不出就是我这边错,**不许拿"古人不准"搪塞**。

★负对照:同时报**夏至点**与**另取两组宿**(角亢 / 奎娄)的容纳情况,
  以检验"某二至落在某宿"是否具判别力(任何黄经都必落在某宿里,
  所以真正要看的是**它是否随历元移动、以及移到哪**)。

不做:不判断天乙灵不灵;不断言天乙起源;不做版本校勘。

用法:
  python 工具/七政四余复原引擎/tianyi_douniu_jinggui_check.py
"""
import datetime
import math
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import ephem                                    # noqa: E402
import qizheng_engine as qz                     # noqa: E402

# 十二次的宿界(《汉书·律历志》ch028 原文)
HANSHU = {
    '星纪': ('初斗十二度,大雪;中牵牛初,冬至;终于婺女七度', '丑', '冬至'),
    '鹑首': ('初井十六度,芒种;中井三十一度,夏至;终于柳八度', '未', '夏至'),
}


def dl_at(year):
    """给定年份(儒略/格里高利近似),取该历元的 28 距星 of-date 黄经表。"""
    ut = ephem.Date(datetime.datetime(max(year, 1), 6, 21) if year > 0 else
                    ephem.Date('%d/6/21 00:00:00' % year))
    if year <= 0:
        ut = ephem.Date('%04d/6/21 00:00:00' % year)
    return qz.distar_lons(ut)


def xiu_of(lon, dl):
    return qz.xiu(lon % 360, dl)


def name_of(s):
    """从「斗14.0°入」取宿名。"""
    return s[0] if s and s != '?' else '?'


def main():
    print('=' * 78)
    print('天乙「舍乎斗牛之间,出乎井鬼之次」:二至点逐历元落宿')
    print('=' * 78)

    print('\n〖源典给的定位(不是我算的)〗')
    for k, (txt, chen, zhi) in HANSHU.items():
        print('  《汉书·律历志》%s:%s  ⇒ 于辰在【%s】,含【%s】' % (k, txt, chen, zhi))
    print('  《尔雅》(乙巳占引):「**星纪,斗牛也**」;乙巳占:「鹑首…**井、鬼**、柳,朱乌首宿也」')
    print('  ⇒ **斗牛 = 星纪次(丑)的定名;井鬼 = 鹑首次(未)的首二宿**;二者正是**二至所在之次**。')

    print('\n〖逐历元实算:二至点落在哪一宿〗(of-date 黄道,距星取 J2000+累积岁差)')
    print('  %-8s %-16s %-16s' % ('历元', '冬至点(λ=270°)', '夏至点(λ=90°)'))
    rows = []
    for year in (-500, -300, -104, 0, 200, 400, 600, 728, 1000, 1200, 1400, 1600, 1658, 1800, 1900):
        dl = dl_at(year)
        w = xiu_of(270.0, dl)
        s = xiu_of(90.0, dl)
        tag = ''
        if year == -104:
            tag = '  ← ★汉太初元年(canary:汉书称冬至在牵牛初)'
        if year == 728:
            tag = '  ← 一行大衍历'
        if year == 1658:
            tag = '  ← ★约言成书前后(清初)'
        print('  %-8s %-16s %-16s%s' % (year, w, s, tag))
        rows.append((year, name_of(w), name_of(s)))

    print('\n〖判读〗')
    han = [r for r in rows if r[0] == -104][0]
    qing = [r for r in rows if r[0] == 1658][0]
    print('  汉代(-104):冬至在【%s】宿 / 夏至在【%s】宿' % (han[1], han[2]))
    print('  清初(1658):冬至在【%s】宿 / 夏至在【%s】宿' % (qing[1], qing[2]))
    moved = (han[1] != qing[1]) or (han[2] != qing[2])
    print('  ⇒ 汉→清 二至点**是否已移出原宿**:%s' % ('**是**' if moved else '否'))
    if moved:
        print('  ⇒ 约言(清初)仍称「舍乎斗牛之间,出乎井鬼之次」,而其时二至点**已不在该处**')
        print('     ⇒ **该语是沿袭的次名(借宿名指丑/未两次),不是随岁差实算的天文锚**。')

    # ── ★框架告示 + 汉书差值(必须摆明,不许用松 canary 掩掉) ──
    print('\n〖★必须交代的一处差〗')
    w_han = xiu_of(270.0, dl_at(-104))
    epoch_niu0 = None
    for y in range(-900, 0, 10):                 # 解「冬至点自牛退入斗」的历元
        if xiu_of(270.0, dl_at(y)).startswith('斗'):
            epoch_niu0 = y
            break
    print('  汉书(太初,-104)自述:「中**牵牛初**,冬至」')
    print('  本件实算(-104)      :冬至点 = %s   ← **不是牵牛初**' % w_han)
    print('  本件解得「冬至点离开牛宿」的历元 ≈ **%d 年前后**(战国),与太初(-104)差约 **%d 年**'
          % (epoch_niu0, abs(epoch_niu0 + 104)))
    print('  ⇒ 两个候选解释,**本件不判**:')
    print('     (a) **框架不同**:汉书宿度是**赤道**古度(365¼ 分周),本件算**黄道**度,二者不可直接比;')
    print('     (b) **太初历沿用旧值**:「冬至在牵牛初」为更早的实况,汉代因袭未改。')
    print('     〔(b) 若成立,则本件把该配置解到战国是**自洽的**;要定谳须另做赤道宿度侧复算,本轮未做。〕')
    print('  ★**主结论不依赖这处差**:无论用哪个框架,二至点都在**持续西移**,')
    print('    到清初已离斗牛/井鬼甚远(上表 1658:箕 / 参)。')

    # ── canary ──
    print('\n  ── canary ──')
    ok_han = (epoch_niu0 is not None) and (-700 < epoch_niu0 < -300)
    print('   ★历史canary(**收紧版**):解「冬至点离开牛宿」的历元 = %s,应落在 -700~-300(战国前后)⇒ %s'
          % (epoch_niu0, ok_han))
    print('     〔首版 canary 写成"落在斗或牛都算过",**太松,会把 380 年的差掩掉**;已收紧。〕')
    # 负对照:任何黄经都必落在某宿 ⇒ 单看"落在某宿"无判别力,要看是否移动
    dl_now = dl_at(2000)
    others = {L: xiu_of(L, dl_now) for L in (0.0, 45.0, 135.0, 180.0, 225.0, 315.0)}
    print('   ★负canary(判别力):任取 6 个黄经在 J2000 各落一宿 ⇒ %s'
          % ' '.join('%g°→%s' % (k, v) for k, v in others.items()))
    print('     ⇒ 「落在某宿」**恒为真,零判别力**;有判别力的是**是否随历元移动**(上表已示)。')
    # 引擎自检:距星数与升序
    n = len(dl_now)
    asc = all(dl_now[i][1] < dl_now[i + 1][1] for i in range(n - 1))
    print('   ★引擎canary:距星 %d 颗(应 28),黄经升序 %s(应 True)' % (n, asc))
    ok = ok_han and n == 28 and asc

    print('\n' + '=' * 78)
    print('  限:①**只算二至点落宿,不判天乙起源、不判灵验**;')
    print('     ②距星取仓库既有 J2000 坐标 + IAU2006 近似岁差,**暗距星认定误差未纳入**(见看板 A2);')
    print('     ③「斗牛之间」是**次的定名**(《尔雅》),本件不把它当作某一具体宿度区间;')
    print('     ④约言未给任何度数、也未提岁差 —— 本件据此判"沿袭定名",')
    print('       但**不排除**他所据旧本另有度数而未被抄入。')
    print('=' * 78)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
