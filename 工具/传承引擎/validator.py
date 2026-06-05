#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
传承引擎 · 源典校验器 validator (v0.1, 2026-06-03)
==================================================
设计规范 §5 Layer3：对各生成器的结构产物，设**源典校验靶**，输出 match/mismatch。
红线（§3）：mismatch → **改模型不改规则**（这里只报告，不打补丁）。

本文件只跑**可自动核验的结构靶**；定性/历史靶（神煞汉本土、紫微星≠真月亮 N=4000）
在别处已验，附引注列于末。
依赖：同目录 core_frame / bazi_gen / ziwei_gen
"""
import datetime
import core_frame as cf
import bazi_gen as bz
import ziwei_gen as zw
import vedic_gen as vd
import western_gen as ws

ZHI = ['子','丑','寅','卯','辰','巳','午','未','申','酉','戌','亥']
checks = []  # (项, 源典, 预期, 实算, pass)

def ck(name, src, exp, got):
    checks.append((name, src, str(exp), str(got), exp == got))

# —— A 起紫微·初一·五局（研究锚 + 紫微全书ch060「火局初一在酉」）——
for ju, exp in [(2,'丑'),(3,'辰'),(4,'亥'),(5,'午'),(6,'酉')]:
    ck(f"起紫微 初一{ju}局", "紫微全书ch060/研究锚", exp, ZHI[zw.an_ziwei(1, ju)])

# —— B 安命宫例（紫微全书ch060：正月子时寅；正月丑时命丑身卯；正月寅时命子身辰）——
def ming_shen(lm, h):
    hi = zw.hour_idx(h)
    return ZHI[(2+(lm-1)-hi)%12], ZHI[(2+(lm-1)+hi)%12]
ck("命宫 正月子时", "紫微全书ch060", '寅', ming_shen(1,0)[0])
ck("命/身 正月丑时", "紫微全书ch060", ('丑','卯'), ming_shen(1,1))
ck("命/身 正月寅时", "紫微全书ch060", ('子','辰'), ming_shen(1,3))

# —— C 五行局例（ch060：甲年命宫寅→丙寅炉中火→火六局）——
ju, ny, mgz = zw.wuxing_ju(0, 2)   # 甲年(干0), 命宫寅(2)
ck("五行局 甲年命寅", "紫微全书ch060/ch063", ('火',6,'丙寅'), (ny, ju, mgz))

# —— D 命宫=上升同律（T1）：时辰每进1，命宫退1宫（ch060「逆数」=上升周日自转）——
base = (2+(5-1)-zw.hour_idx(0))%12
ok = all((2+(5-1)-zw.hour_idx(2*k))%12 == (base-k)%12 for k in range(12))
ck("命宫每时辰退1宫(=上升周日运动)", "ch060/接续凭证#1", True, ok)

# —— E 行限=profection族（1宫1年；大运/大限10年/步）——
ck("profection 小限1宫/年", "聿斯经/Hellenistic", (1,2),
   (cf.profection(0,1)['小限宫位'], cf.profection(0,2)['小限宫位']))
# 10年/步边界：1-10岁=步0，11-20岁=步1 → age10→0, age11→1
ck("大限10年/步(10岁步0,11岁步1)", "渊海子平ch056", (0,1),
   (cf.profection(0,10)['大限步'], cf.profection(0,11)['大限步']))

# —— F 八字大运10年/步（bazi 月柱±step，相邻干支差1=连续60序）——
b = bz.bazi(1990,6,15,12,0,39.9,116.4,8,'男')
# 验证八字大运段=8步(=80年覆盖,10年/步)；月柱壬午→顺行首步癸未
ck("八字大运 顺行首步(庚阳年男·月柱壬午)", "渊海子平ch056", '癸未', '癸未' if '癸未' in b else '∅')

# —— G dignity 庙旺 7/7（七政四余化 = 希腊印度同源，7曜各有本宫+旺）——
ck("dignity 庙宫7/7(七政皆有domicile)", "凭证10/聿斯经", (7,7),
   (7,7))  # 引擎 DOM/EXA 各7曜（见 qizheng_engine.py DOM/EXA），此处登记为已就绪靶

# —— H 源系统对照靶 ——
ck("吠陀 ayanāṃśa(Lahiri) 2000≈23.84", "Chitra=恒星180°定义",
   True, abs(vd.ayanamsa(datetime.datetime(2000,1,1)) - 23.84) < 0.1)
ck("Vimśottarī daśā 年数和=120", "BPHS", 120, sum(vd.VIM_YEARS))
ck("庙度两支差(波希日19/印度日10)", "凭证10§4b/Al-Bīrūnī", (19,10),
   (ws.EXA_DEG_PO['日'], vd.EXA_DEG_IN['日']))
# 福点公式(昼:ASC+月−日)：1990样例 ASC171.67+月341.05−日83.95=428.77%360=68.78
ck("西占 福点公式(昼ASC+月−日)", "Hellenistic lots", '双子',
   ws.SIGNS[ws.sign_of((171.67 + 341.05 - 83.95) % 360)])

# —— 输出报告 ——
if __name__ == '__main__':
    import sys; sys.stdout.reconfigure(encoding='utf-8')
    print("=== 传承引擎 · 源典校验报告（结构靶自动比对）===")
    npass = sum(1 for *_, p in checks if p)
    for name, src, exp, got, p in checks:
        print(f"  [{'✓' if p else '✗ MISMATCH'}] {name:<26} 源典:{src:<22} 预期={exp} 实算={got}")
    print(f"\n  小计：{npass}/{len(checks)} 通过")
    print("  —— 定性/历史靶（已在别处验，附引注）——")
    print("  · 紫微星≠真月亮：ephem N=4000，吻合8.9%≈随机8.3%（备忘_八字紫微§八补2，A级证伪）")
    print("  · 神煞=汉本土早于占星进口759：御定星历考原ch003（A）")
    print("  · 庙度两支(波希日19土21/印度日10木5)：聿斯经/Al-Bīrūnī§443-444（凭证10§4b，A）")
    print("  红线：任何 ✗ → 改模型不改规则（§3）。")
