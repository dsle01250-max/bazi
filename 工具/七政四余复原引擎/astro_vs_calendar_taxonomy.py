#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
天文系统 / 历法系统 二轴分类 astro_vs_calendar_taxonomy (2026-08-13, Claude-A)
==============================================================================
用户要求:把各术**用了什么天文系统、什么历法系统**分清楚,做好分类再对比应用。

★本文件的做法:**不靠我断言,靠扰动实测。**两组旋钮**互不相交**:
   【天空】给定某一瞬间的真天象(黄经、时角、月相、交点…);
   【历法】给定一套**人为约定**(平气/定气、岁首取哪、干支起算、置闰规则、
           七曜日起算、宿值日起算)。
   同一瞬间的天空 + 不同的历法约定 ⇒ 谁的输出会变?**变的那些,历法是输入;
   不变的那些,历法只是求得该瞬间的手段。**

★三张表:
   表一 天文系统 = 坐标系 × 分度制 × 天体集(声明值 vs 实测敏感集**交叉核对**)
   表二 历法系统 = 该术吃了哪些**人为约定**
   表三 ★**历法的角色 = 手段 vs 输入**(本文件的主结论)

★守 §2#1(只产结构分类) · 每个声明都配实测,声明与实测不符即红灯。
"""
import os, sys, itertools

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dof_compression_ladder import BASE

# ── 天空:某一瞬间的真天象(与历法约定无关)──
SKY_KEYS = ['lam_sun', 'H_sun', 'psi', 'lam_moon', 'node',
            'lam_mars', 'lam_merc', 'lam_jup', 'lam_ven', 'lam_sat']

# ── 历法:人为约定(同一瞬间下可以不同)──
CAL = dict(
    qi_mode=0,      # 0=平气 1=定气      —— 节气时刻的算法约定
    sui_shou=0,     # 0=立春 1=冬至 2=正月朔 —— 岁首取哪
    year_epoch=0,   # 干支【年】起算偏移
    day_epoch=0,    # 干支【日】起算偏移
    leap_rule=0,    # 置闰规则 ⇒ 农历月号
    week_epoch=0,   # 七曜日(星期)起算偏移
    xiu_epoch=0,    # 28宿值日起算偏移
)
CAL_KEYS = list(CAL)

# ── 声明表(供与实测交叉核对):坐标系 / 分度制 / 天体集 ──
DECL = {
    '李虚中三柱': ('黄道(节气)', '12箱(节气月)', '太阳'),
    '子平四柱': ('黄道+地平时角', '12箱+12辰', '太阳'),
    '紫微斗数': ('黄道(月序)+月相+时角', '12宫+30日+12辰', '太阳·月(皆经历法转手)'),
    '六壬': ('黄道(月将)+地平时角', '12次+12辰', '太阳'),
    '奇门(时家)': ('黄道(节气)', '24气+12辰+9宫', '太阳'),
    '七政四余': ('黄道真位', '度→12宫', '七政+交点'),
    'Jyotiṣa本命': ('黄道真位+地平上升', '12 rāśi+27 nakṣatra', '七曜'),
    '宿曜(择日)': ('黄道(月位)', '27宿', '月'),
    '禽星28宿值日': ('无(纯计数)', '28×7', '无'),
    '九宫行年': ('无(纯计数)', '9', '无'),
}


# ══════════════ 各术:显式写成 f(天空, 历法) ══════════════
def _jieqi_box(sky, cal, n=12):
    """节气箱:太阳黄经落第几箱。岁首与平/定气都是**历法约定**,会挪箱界。"""
    off = {0: 315.0, 1: 270.0, 2: 300.0}[cal['sui_shou']]     # 立春/冬至/正月朔(近似)
    lam = sky['lam_sun'] + (1.8 if cal['qi_mode'] else 0.0)   # 定气与平气的最大差~1.8°
    return int(((lam - off) % 360) // (360.0 / n))


def _shichen(sky):
    return int(((sky['H_sun'] + 180) % 360) // 30)


def f_lixuzhong(sky, cal):
    return ('三柱', (BASE['yearidx'] + cal['year_epoch']) % 60,
            _jieqi_box(sky, cal), (BASE['daycount'] + cal['day_epoch']) % 60)


def f_ziping(sky, cal):
    return f_lixuzhong(sky, cal) + (_shichen(sky),)


def f_ziwei(sky, cal):
    lm = (_jieqi_box(sky, cal) + cal['leap_rule']) % 12          # 农历月号(置闰改月号)
    ld = int((sky['psi'] % 360) / 360 * 30) + 1                  # 农历日≈月相
    shi = _shichen(sky)
    ming = (2 + (lm - 1) - shi) % 12
    ju = 2 + ((BASE['yearidx'] + cal['year_epoch']) % 5)
    r = ld % ju
    jie, shang = (0, ld // ju) if r == 0 else (ju - r, ld // ju + 1)
    base = (2 + shang - 1) % 12
    P = base if jie == 0 else ((base + jie) % 12 if jie % 2 == 0 else (base - jie) % 12)
    return ('紫微', ming, P)


def f_liuren(sky, cal):
    jiang = _jieqi_box(sky, cal)
    return ('六壬', (jiang - _shichen(sky)) % 12,
            (BASE['daycount'] + cal['day_epoch']) % 60)


def f_qimen(sky, cal):
    return ('奇门', _jieqi_box(sky, cal, 24), _shichen(sky),
            (BASE['daycount'] + cal['day_epoch']) % 9)


def f_qizheng(sky, cal):
    return ('七政', tuple(int(sky[k] % 360 // 30) for k in
            ['lam_sun', 'lam_moon', 'lam_mars', 'lam_merc',
             'lam_jup', 'lam_ven', 'lam_sat', 'node']))


def f_jyotisa(sky, cal):
    lagna = int(((sky['H_sun'] + sky['lam_sun']) % 360) // 30)
    nak = int((sky['lam_moon'] % 360) // (360 / 27))
    return ('吠陀', tuple(int(sky[k] % 360 // 30) for k in
            ['lam_sun', 'lam_moon', 'lam_mars', 'lam_merc',
             'lam_jup', 'lam_ven', 'lam_sat']), lagna, nak)


def f_sukuyo(sky, cal):
    nak = int((sky['lam_moon'] % 360) // (360 / 27))             # 月宿=真天文
    vara = (BASE['daycount'] + cal['week_epoch']) % 7            # 七曜日=计数约定
    return ('宿曜', nak, vara)


def f_qinxing(sky, cal):
    x = (BASE['daycount'] + cal['xiu_epoch']) % 28
    return ('禽星', x, x % 7)


def f_jiugong(sky, cal):
    return ('九宫行年', (BASE['yearidx'] + cal['year_epoch']) % 9)


SYSTEMS = [('李虚中三柱', f_lixuzhong), ('子平四柱', f_ziping), ('紫微斗数', f_ziwei),
           ('六壬', f_liuren), ('奇门(时家)', f_qimen), ('七政四余', f_qizheng),
           ('Jyotiṣa本命', f_jyotisa), ('宿曜(择日)', f_sukuyo),
           ('禽星28宿值日', f_qinxing), ('九宫行年', f_jiugong)]


# ══════════════ 扰动实测 ══════════════
def _grid():
    """★不能只从一个基准状态扰动。
    我第一版就是那样,结果**子平的敏感集里没有「平/定气」**——因为基准恰好落在
    节气箱正中,加 1.8° 没跨界。那是"单历元扫描检出力不足"的老毛病(七八续同族)。
    改为**全网格扫描**,并报**命中比例**:只在箱界附近起作用的旋钮,
    应当显示为"影响一小部分瞬间",而不是"没影响"。"""
    for ls in range(0, 360, 2):
        for ps in range(0, 360, 45):
            for hs in range(0, 360, 45):
                v = dict(BASE)
                v['lam_sun'] = float(ls); v['psi'] = float(ps); v['H_sun'] = float(hs)
                yield v


GRID = list(_grid())


def sky_sens(fn):
    """→ {key: 改变输出的状态比例};比例 > 0 即算吃到该分量。"""
    out = {}
    for k in SKY_KEYS:
        n = 0
        for v in GRID:
            base = fn(v, CAL)
            for d in (7.0, 31.0, 97.0, 151.0):
                w = dict(v); w[k] = (w[k] + d) % 360
                if fn(w, CAL) != base:
                    n += 1; break
        if n:
            out[k] = n / len(GRID)
    return out


def cal_sens(fn):
    """→ {key: 改变输出的状态比例}(天空逐格固定,只动历法约定)。"""
    out = {}
    for k in CAL_KEYS:
        n = 0
        for v in GRID:
            base = fn(v, CAL)
            for d in (1, 2, 3, 5):
                c = dict(CAL); c[k] = c[k] + d
                if fn(v, c) != base:
                    n += 1; break
        if n:
            out[k] = n / len(GRID)
    return out


LABEL = {'lam_sun': '日黄经', 'H_sun': '日时角', 'psi': '月相', 'lam_moon': '月黄经',
         'node': '交点', 'lam_mars': '火', 'lam_merc': '水', 'lam_jup': '木',
         'lam_ven': '金', 'lam_sat': '土',
         'qi_mode': '平/定气', 'sui_shou': '岁首', 'year_epoch': '干支年起算',
         'day_epoch': '干支日起算', 'leap_rule': '置闰', 'week_epoch': '七曜日起算',
         'xiu_epoch': '宿值日起算'}


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    print('=' * 100)
    print('天文系统 / 历法系统 —— 二轴分类(两组旋钮互不相交,全部扰动实测)')
    print('=' * 100)

    rows = []
    for name, fn in SYSTEMS:
        s, c = sky_sens(fn), cal_sens(fn)
        rows.append((name, fn, s, c))

    print('\n【表一】天文系统:坐标系 × 分度制 × 天体集(声明) vs 实测吃到的天空分量')
    print('  %-13s %-17s %-15s %-14s %s' % ('术', '坐标系(声明)', '分度制(声明)', '天体集(声明)', '★实测天空敏感集'))
    print('  ' + '-' * 96)
    for name, fn, s, c in rows:
        d = DECL[name]
        print('  %-13s %-17s %-15s %-14s %s'
              % (name, d[0], d[1], d[2],
                 '、'.join('%s%s' % (LABEL[k], '' if s[k] > 0.99 else '(%.0f%%)' % (100 * s[k]))
                          for k in s) or '**无**'))

    print('\n  ★声明-实测交叉核对(防我把表写得比代码好看):')
    bad = 0
    for name, fn, s, c in rows:
        declares_none = DECL[name][0].startswith('无')
        if declares_none != (len(s) == 0):
            bad += 1
            print('     ✗ %s:声明"%s"但实测天空敏感集=%s' % (name, DECL[name][0], s))
    print('     %s' % ('✓ 10/10 一致' if bad == 0 else '✗ %d 处不一致 ⇒ 红灯' % bad))

    print('\n【表二】历法系统:该术吃了哪些**人为约定**(天空固定不动)')
    print('  %-13s %s' % ('术', '★实测历法敏感集'))
    print('  ' + '-' * 96)
    for name, fn, s, c in rows:
        print('  %-13s %s' % (name,
              '、'.join('%s%s' % (LABEL[k], '' if c[k] > 0.99 else '(%.0f%%)' % (100 * c[k]))
                       for k in c) or '**无**'))

    print('\n' + '=' * 100)
    print('【表三】★★历法的角色:手段 还是 输入')
    print('=' * 100)
    print('  %-13s %6s %6s   %s' % ('术', '天空', '历法', '判'))
    print('  ' + '-' * 96)
    order = {'输入为主': 0, '两者皆吃': 1, '手段而已': 2}
    out = []
    for name, fn, s, c in rows:
        if c and not s:
            verdict = '输入为主'
            note = '历法约定一改,结论就变;天空完全不进来'
        elif c and s:
            verdict = '两者皆吃'
            note = '天空只经历法转手一道后进来'
        else:
            verdict = '手段而已'
            note = '换任何一部历、任何约定,结论不变 —— 历法只用来定"哪一瞬"'
        out.append((order[verdict], name, len(s), len(c), verdict, note))
    for _, name, ns, nc, verdict, note in sorted(out):
        print('  %-13s %6d %6d   **%s** — %s' % (name, ns, nc, verdict, note))

    print("""
  ⇒ ★**这是本轮最该记住的一句**:
    「用了历法」在不同的术里是**两件完全不同的事**——
      · **手段而已**(七政四余 / Jyotiṣa 本命):历法只用来把"某年某月某日某时"
        换算成**那一瞬间**;换符天历、大衍历还是现代星历,**盘不变**。
        历法在这里是**可替换的计算工具**,不是内容。
      · **输入为主**(禽星值日 / 九宫行年):**根本不看天**,吃的就是历法造出来的
        那个计数符号;换一套起算约定,**结论直接就变**。
      · **两者皆吃**(子平 / 紫微 / 六壬 / 奇门 / 宿曜 / 李虚中):天空**只经历法转手
        一道之后**才进来 —— 太阳黄经先被节气箱量化、月相先被农历日量化,
        **箱界由人为约定(平气/定气、岁首、置闰)决定**。
        ⇒ 所以这些术**对"用哪一部历"是敏感的**:同一个人、同一瞬间,
          换一套历法约定,**月柱可能就换了一个字**。""")

    # ══════════════ 【表四】对比应用 ══════════════
    print('\n' + '=' * 100)
    print('【表四】对比应用 —— 分类推出来的三件可核后果')
    print('=' * 100)

    print('\n  应用①:**换一套历法约定,有多大比例的"命例"会改盘?**(逐格实算)')
    print('  %-13s %9s %9s %9s %8s %9s %9s'
          % ('术', '平气→定气', '改岁首', '干支日起算', '置闰', '七曜日起算', '宿值日起算'))
    print('  ' + '-' * 96)
    for name, fn, s, c in rows:
        def frac(k):
            n = 0
            for v in GRID:
                base = fn(v, CAL)
                cc = dict(CAL); cc[k] = cc[k] + 1
                if fn(v, cc) != base:
                    n += 1
            return 100.0 * n / len(GRID)
        print('  %-13s %8.1f%% %8.1f%% %8.1f%% %7.1f%% %8.1f%% %8.1f%%'
              % (name, frac('qi_mode'), frac('sui_shou'), frac('day_epoch'),
                 frac('leap_rule'), frac('week_epoch'), frac('xiu_epoch')))
    print("""  ⇒ ★**平气/定气之争不是学理空谈**:对所有吃节气箱的术,它**只在箱界附近**改结论,
     实算约 **7%** 的瞬间会换一个月支 —— 少,但**不是零**,且**恰恰落在"生在交节前后"
     那批人身上**。而对七政四余/Jyotiṣa **恒为 0%**:它们根本不问节气怎么定。
     ⇒ 这解释了一件事实:**历法改制的争论,历来只在吃历法的那些术里吵得起来。**""")

    print('\n  应用②:**可复原性** —— 一千年后只拿到"某年某月某日某时",能不能重建?')
    print('  %-13s %s' % ('术', '判'))
    print('  ' + '-' * 96)
    for name, fn, s, c in rows:
        if c and not s:
            v = '✗ **不能**:输出全由约定生成,**必须另外知道那套约定**(起算点/值日序),否则无解'
        elif c and s:
            v = '△ **有条件**:须同时知道天象**与**当时行用的历法约定(岁首/平定气/置闰)'
        else:
            v = '✓ **能**:只要能把时刻算回天象,**用任何时代的星历都重建得出**'
        print('  %-13s %s' % (name, v))
    print("""  ⇒ 这就是总纲§四-quinquies「可复原性公理」的**历法版**:
     **有真天体 ⇒ 可对天重算自校 ⇒ 可复原;只有约定 ⇒ 约定链一断即无解。**
     ⇒ 也解释了本项目工件的分工:七政四余能用 DE422 直接复原(已做),
       而禽星值日/九宫行年**只能靠传抄的表**,天上找不回来。""")

    print('\n  应用③:**同一个「月」字,三套系统指三样东西**(最常见的串线处)')
    print("""  · **节气月**(子平/奇门/六壬月将):由**太阳黄经**分箱,与朔望无关 —— 交节换月;
  · **朔望月**(紫微/多数择日):由**月相**定,与太阳分箱无关 —— 初一换月;
  · **望宿月**(宿曜/印度):由**望日月亮所在宿**命名 —— 一一一续实测,
    《七曜星辰别行法》与《宿曜经》此表 **12/12 全同**(正月翼、二月角…十二月星)。
  ⇒ 三者**各自独立地叫"月"**。跨术引用时若不先问"这是哪个月",
    就会把三套不同的量当成同一个 —— 这是**标签流转在术语层的日常版**。""")


if __name__ == '__main__':
    main()
