# -*- coding: utf-8 -*-
"""分日两范式:守恒与成员稳定性核对  作者 Claude-A 2026-09-16(二一四续)
接用户提出的两个下一步:①巳月是否因「丙戊同禄」而成为 M 表唯一模板例外;②把各表的成员集合剥离日数,
看成员是否比时长稳定。另加两项本轮自提的检验:醉醒子反对分日的理由可直接用算术核;《玉井》数字自身不闭合。

材料(电子转录,未核影印;出处见常量注释):
  M = 《三命通会》卷二〈论人元司事〉逐月日数
  Z = 醉醒子分日(仓库《命理探原》ch037:13「立春之后，则用阳木三十六日……戊土十八日」)
  醉醒子批评原文三句 = 《钦定古今图书集成·艺术典》第596卷(星命部汇考三十二《三命通會四·論人元司事》)
  J = 《渊海》ch061 节气歌;O = 民国石印《評註淵海子平》卷四候诗诀眉批旧本(二〇八续关键页)
一、醉醒子自己也分日(主气 36/36、土 18),他反对的是给客气分日 ⇒ 分歧不在量化与否
二、守恒检验:醉醒子说「何以见春木夏火各旺七十二日之数耶」——逐表算年度五行日数,看谁守 72
三、成员集合 vs 日数:同月跨表的成员重合度与日数重合度,各自对照月序打乱的零假设
四、巳月:M 唯一模板例外;丙戊同禄是否只在巳;跨表看巳之土日数方向是否一致
五、《玉井》:甲丙庚壬各35、乙丁辛癸各35、戊己各50,自称共360,实为380;最小订正为「戊己各四十日」
"""
import sys, os, random
from itertools import combinations

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def txt(*p):
    with open(os.path.join(ROOT, *p), encoding='utf-8') as f:
        return f.read()

Z12 = '子丑寅卯辰巳午未申酉戌亥'
EL = ['木', '火', '土', '金', '水']
ROLE = {b: ('孟' if b in '寅巳申亥' else '仲' if b in '子卯午酉' else '季') for b in Z12}

# 逐表:月 -> {五行: 日数}
M = {'寅': {'土': 5, '火': 5, '木': 20}, '卯': {'木': 30}, '辰': {'木': 7, '水': 5, '土': 18},
     '巳': {'土': 7, '金': 5, '火': 18}, '午': {'火': 30}, '未': {'火': 7, '木': 5, '土': 18},
     '申': {'土': 5, '水': 5, '金': 20}, '酉': {'金': 30}, '戌': {'金': 7, '火': 5, '土': 18},
     '亥': {'土': 5, '木': 5, '水': 20}, '子': {'水': 30}, '丑': {'水': 7, '金': 5, '土': 18}}
J = {'寅': {'土': 7, '火': 7, '木': 16}, '卯': {'木': 30}, '辰': {'木': 9, '水': 3, '土': 18},
     '巳': {'金': 9, '火': 16, '土': 5}, '午': {'火': 20, '土': 9}, '未': {'火': 9, '木': 3, '土': 18},
     '申': {'土': 10, '水': 3, '金': 17}, '酉': {'金': 30}, '戌': {'金': 9, '火': 3, '土': 18},
     '亥': {'土': 7, '木': 5, '水': 18}, '子': {'水': 30}, '丑': {'水': 9, '金': 3, '土': 18}}
O = {'寅': {'木': 22, '土': 3, '火': 5}, '辰': {'土': 18, '水': 5, '木': 7}, '巳': {'火': 22, '金': 5, '木': 3},
     '午': {'火': 29}, '未': {'土': 18, '火': 7, '水': 5}, '申': {'金': 22, '水': 5, '土': 2},
     '酉': {'金': 29, '火': 0.5, '土': 0.5}, '戌': {'土': 18, '金': 7, '火': 5},
     '亥': {'金': 3, '木': 5, '水': 22}, '子': {'水': 30}, '丑': {'水': 7, '金': 5, '土': 18}}   # 卯月无日数
TABLES = {'M 三命通会': M, 'J 节气歌': J, 'O 旧本眉批': O}
# 醉醒子:每行阳干36＋阴干36=72;土四季各18
ZUI = {'木': 72, '火': 72, '金': 72, '水': 72, '土': 72}
ZUI_TEXT = '立春之后，则用阳木三十六日'
CRIT = ['則本宮主氣之數，未嘗不缺而虧矣', '何以見春木夏火，一氣流行，各旺七十二日之數耶',
        '乃主有納客之數，客無勝主之理', '自有初中末三氣之淺深，用之者特宜較量輕重言耳',
        '又豈可以三五七日為限哉']
YUJING = {'甲丙庚壬': (4, 35), '乙丁辛癸': (4, 35), '戊己': (2, 50)}
YUJING_CLAIM = 360

def annual(tab):
    out = {e: 0 for e in EL}
    for b, d in tab.items():
        for e, v in d.items():
            out[e] += v
    return out

def section1():
    t = txt('书籍', '命理探原', 'ch037.txt')
    has = ZUI_TEXT in t and '戊土十八日' in t
    print('一、醉醒子自己给出的日数(探原 ch037:13 在库):%s ⇒ 阳干36＋阴干36=72/行,土四季各18=72,合360' % has)
    print('   他反对的原句:「%s」「%s」' % (CRIT[4], CRIT[2]))
    print('   ⇒ 分歧不在「量化与否」,在「客气(余气/长生/墓库/分野)是否占用主气的日数」')
    return has and sum(ZUI.values()) == 360

def section2():
    print('二、年度五行日数(守恒检验;醉醒子判据=各行 72 日):')
    res = {}
    for name, tab in (('醉醒子 Z', None), ('M 三命通会', M), ('J 节气歌', J)):
        a = ZUI if tab is None else annual(tab)
        tot = sum(a.values())
        dev = {e: a[e] - 72 for e in EL}
        short = -sum(v for v in dev.values() if v < 0)
        over = sum(v for v in dev.values() if v > 0)
        res[name] = (a, tot, dev, short, over)
        print('   %-8s %s 合计%s | 与72之差%s | 短缺合计%s、超出合计%s' % (name, a, tot, dev, short, over))
    print('   ⇒ 两张分日表都把土抬到 72 以上,超出量正由其余四行的短缺支付;醉醒子的反对是算术上成立的')
    okM = res['M 三命通会'][2]['土'] > 0 and all(res['M 三命通会'][2][e] < 0 for e in ('木', '火', '金', '水'))
    okJ = res['J 节气歌'][2]['土'] > 0 and all(res['J 节气歌'][2][e] < 0 for e in ('木', '火', '金', '水'))
    return (res['醉醒子 Z'][3] == res['醉醒子 Z'][4] == 0 and okM and okJ
            and res['M 三命通会'][1] == 360 and res['J 节气歌'][1] == 359)

def jac(a, b):
    a, b = set(a), set(b)
    return len(a & b) / len(a | b) if (a | b) else 1.0

def tvsim(da, db):
    ta, tb = sum(da.values()), sum(db.values())
    return 1 - 0.5 * sum(abs(da.get(e, 0) / ta - db.get(e, 0) / tb) for e in EL)

def pair_scores(tabs, order=None):
    """order: {表名: {月: 取用的月}} 用于打乱"""
    ms, ds = [], []
    for (na, ta), (nb, tb) in combinations(tabs.items(), 2):
        common = [b for b in Z12 if b in ta and b in tb]
        for b in common:
            ba = order[na][b] if order else b
            bb = order[nb][b] if order else b
            if ba not in ta or bb not in tb:
                continue
            ms.append(jac(ta[ba], tb[bb]))
            ds.append(tvsim(ta[ba], tb[bb]))
    return sum(ms) / len(ms), sum(ds) / len(ds)

BENQI_EL = {'寅': '木', '卯': '木', '辰': '土', '巳': '火', '午': '火', '未': '土',
            '申': '金', '酉': '金', '戌': '土', '亥': '水', '子': '水', '丑': '土'}

def section3():
    """第一种算法(整月分布)与第二种算法(把本气与客气分开)并报。
    第一种把主成分算进去,结论会被本气压住;第二种才是「成员先于日数」这一主张该测的形状。"""
    obs_m, obs_d = pair_scores(TABLES)
    rnd = random.Random(20260916)
    nm, nd = [], []
    for _ in range(2000):
        order = {}
        for name in TABLES:
            months = [b for b in Z12 if b in TABLES[name]]
            perm = months[:]; rnd.shuffle(perm)
            order[name] = dict(zip(months, perm))
        a, b = pair_scores(TABLES, order)
        nm.append(a); nd.append(b)
    nm_mean, nd_mean = sum(nm) / len(nm), sum(nd) / len(nd)
    print('三、跨表同月比较(三表两两、共有之月):')
    print('   〔算法一·整月〕成员 Jaccard 实测 %.3f(打乱 %.3f,高出 %.3f) | 日数 1−总变差 实测 %.3f(打乱 %.3f,高出 %.3f)'
          % (obs_m, nm_mean, obs_m - nm_mean, obs_d, nd_mean, obs_d - nd_mean))
    print('   ★算法一不能用来判「成员比日数稳」:1−总变差被本气(占月中六至十成)压高,Jaccard 则把一个小成员之差算作整档失配。')
    # 算法二:本气与客气分开
    gm, gd, ratios = [], [], []
    for (na, ta), (nb, tb) in combinations(TABLES.items(), 2):
        for b in [x for x in Z12 if x in ta and x in tb]:
            ga = {e: v for e, v in ta[b].items() if e != BENQI_EL[b]}
            gb = {e: v for e, v in tb[b].items() if e != BENQI_EL[b]}
            if not ga and not gb:
                continue
            gm.append(jac(ga, gb))
            shared = set(ga) & set(gb)
            for e in shared:
                hi, lo = max(ga[e], gb[e]), min(ga[e], gb[e])
                ratios.append(hi / lo if lo else float('inf'))
            if shared:
                gd.append(sum(1 for e in shared if ga[e] == gb[e]) / len(shared))
    guest_jac = sum(gm) / len(gm)
    same_days = sum(gd) / len(gd)
    mean_ratio = sum(ratios) / len(ratios)
    print('   〔算法二·只看客气(去本气)〕成员 Jaccard %.3f;同成员而日数完全相同的比例 %.3f;同成员日数之比均值 %.2f 倍(最大 %.1f 倍)'
          % (guest_jac, same_days, mean_ratio, max(ratios)))
    print('   ⇒ 客气层:成员几乎共享(%.0f%%),日数却多半不同(仅 %.0f%% 相同,常差 %.1f 倍)——这才是「成员先于日数」该有的形状'
          % (guest_jac * 100, same_days * 100, mean_ratio))
    # 阈值只是把当次实测钉住的守卫,不是预先的判据;实测值一律照打印
    return (0.65 < guest_jac < 0.80 and 0.30 < same_days < 0.45 and 1.4 < mean_ratio < 1.6
            and max(ratios) >= 3 and obs_d > obs_m)

# ── 四 ── 十干层运位(火土同宫/水土同宫)
G = '甲乙丙丁戊己庚辛壬癸'; YANG = set('甲丙戊庚壬')
STAGE = ['长生', '沐浴', '冠带', '临官', '帝旺', '衰', '病', '死', '墓', '绝', '胎', '养']
CS_HUO = {'甲': '亥', '丙': '寅', '戊': '寅', '庚': '巳', '壬': '申', '乙': '午', '丁': '酉', '己': '酉', '辛': '子', '癸': '卯'}
CS_SHUI = dict(CS_HUO, **{'戊': '申', '己': '卯'})
def stage(g, z, route=CS_HUO):
    i0, i = Z12.index(route[g]), Z12.index(z)
    return STAGE[((i - i0) % 12) if g in YANG else ((i0 - i) % 12)]

M_TU = {'寅': '戊', '巳': '戊', '申': '己', '亥': '戊'}      # M 孟月首段所记之土(艮土→戊、坤土→己)
TU_DAYS = {'M 三命通会': {'寅': 5, '巳': 7, '申': 5, '亥': 5}, 'J 节气歌': {'寅': 7, '巳': 5, '申': 10, '亥': 7},
           'O 旧本眉批': {'寅': 3, '巳': 0, '申': 2, '亥': 0}, 'N 神峰': {'寅': 0, '巳': 5, '申': 5, '亥': 0}}

def section4():
    pat = {b: tuple(sorted(M[b].values(), reverse=True)) for b in '寅巳申亥'}
    odd = [b for b in '寅巳申亥' if pat[b] != pat['寅']]
    huo = {b: stage(M_TU[b], b) for b in '寅巳申亥'}
    shui = {b: stage(M_TU[b], b, CS_SHUI) for b in '寅巳申亥'}
    lu_huo = [b for b in '寅巳申亥' if huo[b] == '临官']
    lu_shui = [b for b in '寅巳申亥' if shui[b] == '临官']
    # 巳之土日数相对同表其他孟月:多/少/同
    direction = {}
    for t, d in TU_DAYS.items():
        others = [d[b] for b in '寅申亥' if d[b] > 0]
        direction[t] = '无土' if d['巳'] == 0 else ('多' if all(d['巳'] > o for o in others) else
                                                   ('少' if all(d['巳'] < o for o in others) else '同/混'))
    print('四、M 孟月模板:%s ⇒ 例外月:%s' % (pat, odd))
    print('   M 孟月之土的运位 火土同宫:%s(临官者 %s) | 水土同宫:%s(临官者 %s)' % (huo, lu_huo, shui, lu_shui))
    print('   ★两条土路线各只有一个孟月之土居禄,且不是同一个月(火土在巳、水土在亥)⇒「巳独有双禄」只在火土同宫这条路线上成立')
    print('   各表巳月之土日数相对本表其他孟月:%s ⇒ 方向不一致,「丙戊同禄」不预言日数' % direction)
    return (odd == ['巳'] and lu_huo == ['巳'] and lu_shui == ['亥']
            and direction['M 三命通会'] == '多' and direction['J 节气歌'] == '少')

def section5():
    tot = sum(n * d for n, d in YUJING.values())
    fix = (YUJING_CLAIM - (4 * 35 + 4 * 35)) / 2
    print('五、《玉井》:%s 自称共 %d 日,实算 %d 日(差 %d)' % (YUJING, YUJING_CLAIM, tot, tot - YUJING_CLAIM))
    print('   最小订正:戊己各 %d 日 ⇒ 4×35＋4×35＋2×%d = %d;土合 %d 日(非七十二)' % (fix, fix, 4 * 35 + 4 * 35 + 2 * fix, 2 * fix))
    print('   ⇒ 影印核字之前,这组数字不得用于任何推导')
    return tot == 380 and fix == 40

if __name__ == '__main__':
    ok = [section1(), section2(), section3(), section4(), section5()]
    if not all(ok):
        print('✗ 与备忘记录不符', ok); sys.exit(1)
    print('✓ 与备忘记录一致')
