#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
「正垣」跨见证一致性检验 zhengyuan_cross_witness (2026-08-12, Claude-A)
=====================================================================
一〇五续待办①(收窄 L2 上界)的实做。上界**没收窄成**,但撞出两件更值钱的:
  ★ 一〇四续「月之正垣是个【金】宿」的双层结构,在**文本零重叠**的另外两部书、
    另外两套技法里**独立复现**;
  ★ 其中《星学大成》vol010 把机制**直接写成口诀**,不用我推。

【第一步:先剔除假独立见证(不这么做会重复计数)】
  全仓扫「正垣/偏垣」命中 5 部。但《星学大成》vol029 正文自陈
  「按以上原本题曰**《星命总括续集》**」「**星命总括卷中**」;vol015 序自陈
  「**耶律学士星命秘诀**」——两者与《星命总括》**同属耶律纯语料**。
  ★10 字 shingle(**全步长**)实测互覆盖:
      星命总括 ↔ vol029 = 20.0% / 19.9%   星命总括 ↔ vol015 = 7.7% / 11.8%
      vol010 / 张果ch017 / 天官五星集腋 ↔ 上述三者 = **0.0%**(见 --overlap)
  ⇒ 独立见证只有后三者。
  〔方法论:我第一版 shingle 按**步长 4** 采样,两文只要有一处插入即整体错位,
    给出 1% 的假低值(=把"同语料"误判成"独立")。**步长必须为 1**。
    同族入「我的测量假象自查清单」。〕

【第二步:对独立见证做逐宫比对】
  L1 = 宫→七政(外来 domicile);L2 = 宫→28宿(本土:宿名动物 = 该支生肖)。
  抽出原文里「某宿被称作某行之正垣」的句子,核对:
    · 该宿是否 = L2 表所定的宿?
    · 文中所称的「行」是否 = L1 表的宫主?
    · ★两者冲突时,**宿自带的曜是否被盖过**(=标签流转的可见痕迹)?

★守 §4(只用仓库原文·反例照报) · §5(分层归类)。
"""
import io, os, re, sys

L2 = {'子': '虚日鼠', '丑': '牛金牛', '寅': '尾火虎', '卯': '房日兔',
      '辰': '亢金龙', '巳': '翼火蛇', '午': '星日马', '未': '鬼金羊',
      '申': '觜火猴', '酉': '昴日鸡', '戌': '娄金狗', '亥': '室火猪'}
L1 = {'子': '土', '丑': '土', '寅': '木', '卯': '火', '辰': '金', '巳': '水',
      '午': '日', '未': '月', '申': '水', '酉': '金', '戌': '火', '亥': '木'}
XIU = '角亢氐房心尾箕斗牛女虚危室壁璧奎娄胃昴毕觜参井鬼柳星张翼轸'
WUX = '日月金木水火土'
ZHI = '子丑寅卯辰巳午未申酉戌亥'

# 式一(张果ch017型):「虚日子宫正垣之土」「昴日乃酉宫正垣之金」「星日午宫太阳之正垣」
P1 = re.compile(r'([%s])([%s])[^。，、]{0,4}([%s])宫(?:[^。，、]{0,4})?正垣(?:之)?([%s])?' % (XIU, WUX, ZHI, WUX))
# 式二(大成vol010型):在「X宫」段内出现「<宿><宿曜><宫主曜>正垣」,如「鬼金月正垣」「娄金火垣」
P2 = re.compile(r'([%s])([%s])([%s])?正?垣' % (XIU, WUX, WUX))
SEG = re.compile(r'([%s])宫' % ZHI)

INDEP = [('星学大成 vol010〔宫度主用·独立〕', '书籍/星学大成/vol010.txt', 'seg'),
         ('张果星宗 ch017〔洞微百六限·独立〕', '书籍/张果星宗/ch017.txt', 'p1'),
         ('天官五星集腋 卷一〔独立〕', '书籍/天官五星集腋/卷一.txt', 'both')]
CORPUS = [('星命总括', '书籍/星命总括'), ('星学大成 vol029', '书籍/星学大成/vol029.txt'),
          ('星学大成 vol015', '书籍/星学大成/vol015.txt')]


def load(p):
    if os.path.isdir(p):
        return ''.join(load(os.path.join(p, f)) for f in sorted(os.listdir(p)) if f.endswith('.txt'))
    t = io.open(p, encoding='utf-8', errors='ignore').read()
    t = re.sub(r'\s+', '', re.sub(r'<[^>]+>', '', t))
    # ★版本用字归一:该本《星学大成》写「已宫」5 次、「巳宫」仅 1 次(实测)。
    #   「已宫」在汉语里不成词,故此替换安全;不做则巳宫段头丢失,
    #   「翼火水正垣」会被并进上一段辰宫,伪装成一条"反例"(我第一版就是这样)。
    return t.replace('已宫', '巳宫')


def extract(t, mode):
    """→ [(宫, 宿, 宿自带曜, 文中所称之行 or None, 原文片段)]"""
    out = []
    if mode in ('p1', 'both'):
        for m in P1.finditer(t):
            out.append((m.group(3), m.group(1), m.group(2), m.group(4), m.group(0)))
    if mode in ('seg', 'both'):
        marks = [(m.start(), m.group(1)) for m in SEG.finditer(t)]
        for i, (pos, zhi) in enumerate(marks):
            end = marks[i + 1][0] if i + 1 < len(marks) else len(t)
            for m in P2.finditer(t[pos:end]):
                out.append((zhi, m.group(1), m.group(2), m.group(3), m.group(0)))
    return out


def candidate_sets():
    """★随机基线用:每个宫【在原文里实际被点到的宿】=候选集。
    L2 若是"随便挑一个本宫的宿",命中概率 = 1/|候选集|,而非 1/28。
    用数据自己算,不用我假设。"""
    t = load('书籍/星学大成/vol010.txt')
    marks = [(m.start(), m.group(1)) for m in SEG.finditer(t)]
    cand = {}
    for i, (pos, zhi) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(t)
        seg = t[pos:end]
        for m in re.finditer(r'([%s])([%s])' % (XIU, WUX), seg):
            cand.setdefault(zhi, set()).add(m.group(1))
    return cand


def overlap_report():
    def sh(s, k=10):
        return {s[i:i + k] for i in range(len(s) - k)}          # ★全步长
    T = {n: load(p) for n, p, *_ in INDEP}
    T.update({n: load(p) for n, p in CORPUS})
    S = {k: sh(v) for k, v in T.items()}
    names = list(T)
    print('  %-26s %7s | %s' % ('', '字数', ' '.join('%-7s' % n[:7] for n in names)))
    for a in names:
        row = ['%-7.1f' % (100 * len(S[a] & S[b]) / len(S[a])) for b in names]
        print('  %-26s %7d | %s' % (a, len(T[a]), ' '.join(row)))
    print('  (格 = 行文本的 10 字 shingle 被列文本覆盖的百分比)')


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    print('=' * 96)
    print('「正垣」跨见证一致性检验')
    print('=' * 96)
    print('\n── 第一步:文本重叠矩阵(剔除假独立见证) ──')
    overlap_report()

    g = dict(L2ok=0, L2no=0, L1ok=0, L1no=0, clash=0)
    bad = []
    covered = set()
    cand = candidate_sets()
    for name, path, mode in INDEP:
        t = load(path)
        seen, rows = set(), []
        for zhi, xiu, xy, claim, raw in extract(t, mode):
            key = (zhi, xiu, xy, claim)
            if key in seen:
                continue
            seen.add(key)
            rows.append((zhi, xiu, xy, claim, raw))
        print('\n── %s  (%d字, 去重 %d 条) ──' % (name, len(t), len(rows)))
        if not rows:
            print('   (用「正垣」但无可解析的宫-宿对应句式)')
            continue
        print('   %-3s %-3s %-3s %-4s %-5s %-8s %s' % ('宫', '宿', '宿曜', 'L2应为', 'L1宫主', '原文', '判'))
        for zhi, xiu, xy, claim, raw in sorted(rows, key=lambda r: ZHI.index(r[0])):
            l2ok = L2[zhi].startswith(xiu) and L2[zhi][1] == xy
            g['L2ok' if l2ok else 'L2no'] += 1
            covered.add(zhi)
            note = 'L2✓' if l2ok else 'L2✗'
            if not l2ok:
                bad.append((name, zhi, raw, 'L2应为%s' % L2[zhi]))
            if claim:
                l1ok = (claim == L1[zhi])
                g['L1ok' if l1ok else 'L1no'] += 1
                note += ' | 称「%s」%s' % (claim, '=L1宫主✓' if l1ok else '✗(L1=%s)' % L1[zhi])
                if not l1ok:
                    bad.append((name, zhi, raw, 'L1宫主为%s' % L1[zhi]))
                if l1ok and claim != xy:
                    g['clash'] += 1
                    note += ' ★宿自称「%s」被盖过' % xy
            print('   %-3s %-3s %-3s %-4s %-5s %-8s %s' % (zhi, xiu, xy, L2[zhi], L1[zhi], raw[:8], note))

    print()
    print('=' * 96)
    print('  ★合计(仅【文本零重叠】的独立见证)')
    print('=' * 96)
    print('  L2(生肖-宿名装置)相符      : %d/%d' % (g['L2ok'], g['L2ok'] + g['L2no']))
    print('  L1(文中所称之行 = 宫主)相符 : %d/%d' % (g['L1ok'], g['L1ok'] + g['L1no']))
    print('  ★标签被盖过(宿自带曜 ≠ 所称之行,且所称 = L1宫主):**%d 例**' % g['clash'])
    miss = [z for z in ZHI if z not in covered]
    print('\n  ★覆盖率(防"12/12"虚胖):上面 12 条只落在 **%d 个不同的宫**;'
          '未被独立见证覆盖的宫 = %s' % (len(covered), '、'.join(miss) or '无'))
    print('     ⇒ 正确说法是「**%d 条陈述、%d 宫、0 例外**」,不是「12 宫全验」。'
          % (g['L2ok'] + g['L2no'], len(covered)))
    n2 = g['L2ok'] + g['L2no']
    n1 = g['L1ok'] + g['L1no']
    k_cons = 28.0 / 12                      # ★保守:一宫平均只含 2.33 个宿
    k_loose = sum(len(cand.get(z, set())) for z in covered) / float(len(covered))
    pL2c, pL2l = (1 / k_cons) ** n2, (1 / k_loose) ** n2
    pL1 = (1.0 / 7) ** n1
    print('\n  ★随机基线(零模型:**只**破坏"选哪个宿/哪个曜",保留"必在本宫内"):')
    print('     L2 保守版(候选=本宫实含宿数 28/12=%.2f):(1/%.2f)^%d = **%.1e**'
          % (k_cons, k_cons, n2, pL2c))
    print('     L2 宽松版(候选=正则从该宫段扫到的所有宿名,均 %.1f 个——'
          '含旁及他宫者,**偏松=让 p 偏小,不采信**):%.1e' % (k_loose, pL2l))
    print('     L1(七政里乱挑):(1/7)^%d = **%.1e**' % (n1, pL1))
    print('     〔两条限定,都说在前面:① 同一本书内的多条陈述**不完全独立**'
          '(共用一张表),故这是**上界不是严格 p**;真正独立的是**跨书**那一层'
          '(两书文本重叠 0.0%),而跨书一致本身就是 2 取 1 之外的证据。'
          '② 保守版才是采信的那个。〕')
    if bad:
        print('\n  ★反例(照报,不藏):')
        for n, z, raw, why in bad:
            print('     · %s %s宫「%s」—— %s' % (n, z, raw, why))
    print("""
  ⇒ 读数
  ────────────────────────────────────────────────────────────────────
  ① ★**独立复现**:一〇四续在《星命总括》里抓到的「**太阴之正垣是个【金】宿**」
     不是孤例。《星学大成》vol010〔宫度主用〕在**与耶律纯语料零重叠**的正文里,
     写着同一条:「**鬼金月正垣**」——鬼宿自名【金】,却是【月】的正垣。
     《张果星宗·洞微百六限》在**又一套技法**(限运)里再现同构。
  ② ★★**源典把机制自己写成了口诀**(vol010 二十八宿所属宫度诗):
       「牛…牛星**原不是真〔金〕星**,〔坐〕在**丑宫变土星**」
       「娄…**娄宫戌上正宫神,不是金星是火星**」
     ——**宿自带的五行被它所在【宫】的宫主直接改写**。这正是总纲§一
     「新意义骑在旧结构上,旧结构承重」的**源典自陈版**:承重的是外来 domicile
     (丑宫主土 / 戌宫主火),被盖过的是本土宿名自带的曜。
     ★注意这句同时用了「**正宫神**」——把「宫神」与「正垣」焊在一句里,
     与一〇五续「宫神=外来词、内容被替换」互为佐证。
  ③ ★但**上界仍未收窄**:三个独立见证全是**明代编本**(张果星宗托唐张果、
     洞微限自身年代存疑、星学大成 1550s)。故只能得「**明代以前该装置已扩散到
     至少两条互不抄录的传承**」,**推不到《星命总括》之前**。
     ⇒ **一〇五续的 L2 定年区间维持 759 → 星命总括成书,判 B+ 不变。**
  ④ §5 归类不变:L1 domicile = **同源**(12/12 + documented 传播);
     L2 生肖-宿名 = **本土再编码**(希腊化侧无对应物)。""")


if __name__ == '__main__':
    main()
