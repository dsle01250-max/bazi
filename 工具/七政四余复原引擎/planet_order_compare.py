#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
五星各序比对 (planet_order_compare) v0.1
=========================================
诚实检验用户命题「天干星序 与 迦勒底星序 相反」(可证伪)。
纯符号比对(无天文计算):把 天干五行序 / 迦勒底序 / 周日序 / 五行相克序 摆齐,
逐位+逆序+循环移位检验"相反"是否成立。守 R5(勿硬凑相反/同源)。

结论(运行即见):天干序 ≠ 迦勒底逆序 ≠ 任何单纯循环移位 → "相反"不成立(已证伪);
真实关系=金水(Venus→Mercury)同尾 + 超行星三星差(迦勒底=距离 土木火 / 天干=相生 木火土)
        → 两不同【组织原则】(距离/速度 vs 五行相生),非同一环的反向traversal。
"""
import sys
try:                                   # GBK 控制台下强制 utf-8 输出,避免 ✓✗ 编码崩溃
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

P = {'土':'Sat','木':'Jup','火':'Mars','金':'Ven','水':'Merc','日':'Sun','月':'Moon'}

def show(name, seq):
    print(f"{name:20s} {' '.join(seq):14s} = {' '.join(P[x] for x in seq)}")


# ============================================================================
# 五行序对照:生成序 ↔ 相生序 (v0.2 增补,2026-06-22 Claude-A)
# ----------------------------------------------------------------------------
# 命题(孔庆典博论ch8 + 项目天干SOFT线):十月历原始月名用【生成序】(河图天地
# 生成数:天一生水/地二生火/天三生木/地四生金/天五生土),后套上十二月四季方位
# 时改用【相生序】(木火土金水=春夏季夏秋冬)。天干五行(甲乙木…壬癸水)=相生序。
# 本演示:把两序摆齐,逐位+逆序+循环移位检验关系——结论=两不同【组织原则】
# (河图生成数 vs 生→生循环),非同一环的反向/移位 traversal。守 R5(勿硬凑同源)。
# ============================================================================
# 河图生成数:生数1-5 配 水火木金土;成数6-10 配同行(地六成水…)。
HETU_SHENG = [('水', 1, 6), ('火', 2, 7), ('木', 3, 8), ('金', 4, 9), ('土', 5, 10)]
SHENGCHENG = [x[0] for x in HETU_SHENG]   # 生成序: 水 火 木 金 土
XIANGSHENG = ['木', '火', '土', '金', '水']  # 相生序: 木生火生土生金生水 (=天干五行序/四季)
XIANGKE    = ['木', '土', '水', '火', '金']  # 相克序: 木克土克水克火克金
# 四季方位(相生序的天文/物候载体):春木 夏火 季夏(中央)土 秋金 冬水
SEASON = {'木': '春/东', '火': '夏/南', '土': '季夏/中央', '金': '秋/西', '水': '冬/北'}


def wuxing_orders():
    print("=== 五行两序对照:生成序 ↔ 相生序 ===")
    print("生成序(河图生成数)  " + " ".join(SHENGCHENG) +
          "   <- 天一生水 地二生火 天三生木 地四生金 天五生土")
    for e, sheng, cheng in HETU_SHENG:
        print(f"    {e}: 生数{sheng} / 成数{cheng}")
    print("相生序(生→生/四季)  " + " ".join(XIANGSHENG) +
          "   <- " + " 生 ".join(XIANGSHENG) + " 生(木)")
    for e in XIANGSHENG:
        print(f"    {e}: {SEASON[e]}")
    print("相克序(克→克)        " + " ".join(XIANGKE) +
          "   <- " + " 克 ".join(XIANGKE) + " 克(木)")

    print("\n--- 生成序 vs 相生序 关系检验 ---")
    print(f"相生 = 生成的逆序? {' '.join(reversed(SHENGCHENG))} vs {' '.join(XIANGSHENG)} →",
          "逆序✓" if list(reversed(SHENGCHENG)) == XIANGSHENG else "非逆序✗")
    rot = [k for k in range(5) if SHENGCHENG[k:] + SHENGCHENG[:k] == XIANGSHENG]
    print(f"相生 = 生成的循环移位? {'rot'+str(rot[0]) if rot else '无任何移位匹配(非循环移位)'}")
    # 各元素从生成序位置 -> 相生序位置 的置换
    perm = {e: (SHENGCHENG.index(e), XIANGSHENG.index(e)) for e in SHENGCHENG}
    print("位置置换(生成序idx -> 相生序idx):",
          "  ".join(f"{e}:{a}->{b}" for e, (a, b) in perm.items()))
    print("→ 裁决:相生序≠生成序的逆序/移位;两者是两套【组织原则】——")
    print("  生成序=宇宙发生论(河图天地生成数,水为始);相生序=生克循环套四季方位(木为始,春生)。")
    print("  转换发生点=五行从'生成数标签'被【投射到十二月四季方位】时(春木夏火…),")
    print("  自然涌现 木火土金水;天干五行(甲乙木…)即采相生序。守R5:转换=功能重置非反向同环。")

# 天干五行星序:甲乙木 丙丁火 戊己土 庚辛金 壬癸水 → 木火土金水(=五行相生序)
tg = ['木','火','土','金','水']
# 迦勒底序(距离/速度降序):土木火[日]金水[月];五星=去日月
chald5 = ['土','木','火','金','水']
# 七曜直日/周日序:日月火水木金土;五星=火水木金土
week5  = ['火','水','木','金','土']
# 五行相克序:木克土克水克火克金 → 木土水火金
ke = ['木','土','水','火','金']

if __name__ == '__main__':
    print("=== 五星各序 ===")
    show("天干五行序(相生)", tg)
    show("迦勒底序(距离)",   chald5)
    show("周日/直日序",      week5)
    show("五行相克序",        ke)

    print("\n=== '相反'命题检验(天干 vs 迦勒底) ===")
    print(f"迦勒底逆序 = {' '.join(reversed(chald5))}  vs 天干 = {' '.join(tg)}  →",
          "相反✓" if list(reversed(chald5)) == tg else "非相反✗")
    hit = [k for k in range(5) if chald5[k:]+chald5[:k] == tg]
    print(f"天干 = 迦勒底的循环移位? {'rot'+str(hit[0]) if hit else '无任何移位匹配(非循环移位)'}")
    print(f"共同尾巴: 天干末两={tg[-2:]} 迦勒底末两={chald5[-2:]} →",
          "金水同尾(Venus→Mercury)" if tg[-2:] == chald5[-2:] else "尾不同")
    print("差异: 迦勒底[土木火]=距离序(Saturn最远在首) vs 天干[木火土]=相生序(木生火生土)")
    print("→ 裁决:非相反;两不同组织原则(距离 vs 相生),非同一环反向traversal。守R5。")

    print()
    wuxing_orders()
