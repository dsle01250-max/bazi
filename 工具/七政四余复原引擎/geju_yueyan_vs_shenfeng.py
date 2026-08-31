#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
逐格对账:《神峰通考》收的格 vs 《命理约言》削的格
==================================================
起因(2026-08-28 蒸馏批次19):批次18 的结构映射显示,神峰 ch013-063 的格局清单
与约言卷三逐格设论所驳的虚格清单**高度重合**。项目已登记"五种处置"
(渊海批而全收 / 神峰批而全收 / 真诠批而不收 / 约言收而篇内裁剪 / 约言驳其名而存其法),
但**逐格对账表一直没建**。本工件建它。

★**关键设计:裁决不由我贴标签,由机械判**——
  约言侧的裁决用**批次16 召回率评估里的扩表**(老表 21 式 + 实读新增 20 式)去检测,
  在**该格所属的那一段**内找裁决词。这样"约言削了哪些格"是**可复算的**,不是我的印象。
  ★该表**召回下界仅 54%**(批次16 实测)⇒ **"未检出裁决"不等于"没有裁决"**,
  故第三类明确叫「**未检出**」而不是「未削」。

做什么:
  ① 从神峰 ch013-063 抽格名(章题);从约言卷三抽篇题(独立短行);
  ② **归一化**后求交集(去「格」「论」「法」「附」等尾字/前缀);
  ③ 对交集中的每个格,在**约言该篇正文**里跑裁决词检测,分三类:
     **削/辟(明确裁除)** / **否(判不可从·无据·妄)** / **未检出**;
  ④ 报三张清单 + 分类计数闭合;
  ⑤ canary:归一化正/负、裁决检测正/负、翻面(已知实存)各一。

不做:
  · **不判裁决是否成立**;
  · **不判神峰是否"批而全收"**(那需要读神峰各章的正文;本工件只用**章题**证明它"收了");
  · 归一化会误合/误分,故所有名单**逐条打印**供复核。

用法: python 工具/七政四余复原引擎/geju_yueyan_vs_shenfeng.py
"""
import glob
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
BOOKS = os.path.join(REPO, '书籍')
SF = os.path.join(BOOKS, '神峰通考')
YY = os.path.join(BOOKS, '命理约言', 'ch006.txt')          # 卷三
YY_VOLS = {'ch004': '卷一', 'ch005': '卷二', 'ch006': '卷三', 'ch007': '卷四'}
SF_PI_RANGE = range(4, 13)   # ★v2 新增:神峰 ch004-012 辟谬立说篇(批次21 明写"未计入")

SF_RANGE = range(13, 64)          # ch013-ch063 = 格局逐格段

# 裁决词表:老表(批次11)+ 实读新增(批次16),两档
CUT = [r'削之', r'而削之', r'悉举而削之', r'故削之', r'并削之', r'宜削之',
       r'当尽辟之', r'宜亟辟之', r'辞而辟之', r'当辟者', r'之当辟', r'故亟辟之',
       r'之当削']    # ★金神论「则金神**之当削,决也**」——首次误置于 NEG 桶,故金神曾被报成「否」
NEG = [r'不可从', r'此不可从', r'皆妄', r'谬说也', r'其谬甚矣', r'无据决矣', r'不足深信',
       r'皆偏见也', r'甚误', r'殊误', r'尤为谬妄', r'谬妄之谈', r'拘牵之议', r'殊不足言',
       r'亦不足凭', r'其理不确', r'可为深恶', r'概置为快', r'岂不可笑', r'可发一笑',
       r'不待辩而知其妄', r'皆生造之说', r'妄立诸名', r'陋妄', r'何足为象', r'其理安在',
       r'妄创之格', r'杳无一验',
       # ★★批次19 现场再补三式(**来自复核"未检出"六篇时实际读到的原文**):
       r'不通也',      # 六阴朝阳格:「一不通也 / 二不通也 / 三不通也 / 四不通也」
       r'实其谬说']    # 六阴朝阳格:「岂得**借以实其谬说**耶」


# ★★首版归一化太粗,只匹配到 6 个同名,而两侧名单里明显是同一格换名。三处已修:
#   ① **不再丢弃括注**:约言用括注表示「附论某格」(如「魁罡论(**日德格**)」「合禄论(**刑合**附)」)
#      ⇒ 括注内的名字也是该篇覆盖的格,应**一并产出**;
#   ② 尾字剥除**过度**:norm('神趣八法') 曾被剥成「神趣」,与约言「八法论」对不上;
#      现只剥「论/格论/格」,**不剥「法」**;
#   ③ 约言把神峰的**多个格合并成一篇**,这类对应无法由字面得出,
#      故立 **ALIAS 表,逐条注明约言原文出处**(证据在文本里,不是我拍的)。
ALIAS = {
    # 约言篇 -> 它实际覆盖的神峰格名;出处为约言卷三该篇原文
    '遥合': ['子遥巳', '丑遥巳'],          # 约言遥合格:「旧取甲子日甲子时…名曰子遥巳格。又取癸丑辛丑二日…名曰丑遥巳格」
    '趋乾趋艮': ['六甲趋乾', '六壬趋艮'],   # 约言趋乾趋艮论:「乾在戌亥之间,非独亥也,艮在丑寅之间,非独寅也…故并削之」
    '福德秀气': ['福德'],                  # 约言福德秀气格论:「旧取五阴日遇巳酉丑为福德秀气」
    '干支一气': ['天元一气'],              # 约言干支一气论:「旧书有云,天干一气,地支相同」+ 逐推十个天元一气造
    '合禄': ['合禄', '刑合', '井栏叉'],     # 约言合禄论(刑合附):「井栏叉…故去其旧名,而附之暗冲」
    # ★v2(批次22)补:批次19 已发现该缺条但当时未补(为免边跑边改),此处补上
    '八法': ['神趣八法'],                  # 约言八法论:「旧书有**神趣八法**,曰类象、曰属象…」——书名逐字在约言原文里
    # ★★键必须写**归一后**的形态。批次19 改成「不剥『法』」之后,卷一篇题归一后带「法」字
    #   (「看拱夹法」⇒「拱夹法」、「看生年法一」⇒「生年法」),我 v2 首版把键写成「拱夹」「生年」,
    #   结果 ALIAS **完全没生效**,v2 首跑报出「新纳入的格 = (无)」。已改。
    '拱夹法': ['夹丘拱财'],                # 约言卷一看拱夹法:「又旧书有**夹邱拱财格**…故附论如此而削之」
    '生年法': ['岁德扶杀', '又补岁德扶财'],  # 约言卷一看生年法一:「五阳干为岁德…安可混以德称?…奈何扶之?」
    '从局法': ['从化'],                    # 约言卷一看从局法 / 卷二从局赋 ↔ 神峰 ch044 从化格(从与化)
    '化局法': ['从化'],                    # 同上
    # ★★三修:ALIAS **列得过宽**会把一篇的裁决安给它根本没论的格。
    #   首版把 7 个格都映到禄刃两篇,结果**日刃/拱禄拱贵**(两名在两篇正文里都不出现)
    #   也被安上「谬妄之谈」。现收窄到**该篇实际裁决/实际论及**的对象。
    '禄刃赋': ['日禄归时', '建禄', '专禄'],   # 赋文只裁决这三个:「谓日禄归时…固谬妄之谈;谓建禄专禄…亦拘牵之议」
    '比劫禄刃法': ['阳刃', '比劫'],           # 卷一该篇论比劫与阳刃/阴刃(「本气纯粹为禄,本气刚暴为刃」)
    # ↑ ★v2 二修:裁决其实在**卷二禄刃赋**(「谓日禄归时…固谬妄之谈;谓建禄专禄…亦拘牵之议」),
    #   v2 首版只映到卷一,故这些格全落进「未检出」。
    # ↑ 约言卷一看比劫禄刃法:「天干各有比劫…本气纯粹为禄,本气刚暴为刃…比劫禄刃,异情而同类」
    #   并驳「日禄归时」「建禄专禄离祖刑妻」(卷二禄刃赋:「谓日禄归时,憎官爱伤者,固谬妄之谈;
    #   谓建禄专禄,离祖刑妻者,亦拘牵之议」)
}


def norm(s):
    s = s.strip()
    s = re.sub('^(附[·・]?|论|看)', '', s)                # 去前缀
    s = re.sub('(格论|论|格)$', '', s)                    # ★不剥「法」
    s = re.sub('[一二三四五六七八九十]+$', '', s)
    return s.strip()


def names_of(title, with_src=False):
    """一个篇题可能覆盖多个格:主名 + 括注内的名 + ALIAS 展开。
    ★with_src=True 时返回 {名: 来源},来源 'title'|'inner'|'alias'。
      **为何要区分**:ALIAS 派生的名**按构造就可能不在正文里**
      (约言写「趋乾趋艮」,神峰的格名是「六壬趋艮」「六甲趋乾」)——
      对这类名**不得**再要求"名在文内",否则 ALIAS 等于白设。"""
    inner = re.findall('[（(【]([^）)】]*)[）)】]', title)
    main = norm(re.sub('[（(【][^）)】]*[）)】]', '', title))
    src = {}
    if main:
        src[main] = 'title'
    for x in inner:
        for piece in re.split('[、,，附]', x):
            n = norm(piece)
            if len(n) >= 2:
                src.setdefault(n, 'inner')
    for n in list(src):
        for a in ALIAS.get(n, []):
            src.setdefault(a, 'alias')
    src = {k: v for k, v in src.items() if k}
    return src if with_src else set(src)


def shenfeng_gejus():
    out = {}
    for i in SF_RANGE:
        p = os.path.join(SF, 'ch%03d.txt' % i)
        if not os.path.exists(p):
            continue
        t = io.open(p, encoding='utf-8', errors='replace').read()
        title = t.splitlines()[0].lstrip('# ').strip()
        for n in names_of(title):
            if n not in ('卷一', '卷二', '卷三', '卷四', '卷'):
                out.setdefault(n, []).append(('ch%03d' % i, title))
    return out


def yueyan_sections(vols=('ch006',)):
    """约言各卷:篇题为独立短行,取 (归一名 -> [(原题, 正文, 卷)])。
    ★v2(批次22):批次21 明写「本对照只覆盖约言卷三 ⇒ 三栏数字都是下界」,
      现可传 vols=('ch004','ch005','ch006') 把**卷一、卷二**一并纳入。"""
    out = {}
    for v in vols:
        p = os.path.join(BOOKS, '命理约言', v + '.txt')
        if not os.path.exists(p):
            continue
        t = io.open(p, encoding='utf-8', errors='replace').read()
        ps = [x.strip() for x in re.split('\n\\s*\n', t) if x.strip()]
        for k, x in enumerate(ps):
            if len(x) <= 12 and not x.startswith('#') and k + 1 < len(ps) and len(ps[k + 1]) > 40:
                for n, srcv in names_of(x, with_src=True).items():
                    out.setdefault(n, []).append((x, ps[k + 1], YY_VOLS.get(v, v), srcv))
    return out


def shenfeng_pi_chapters():
    """★v2:神峰 ch004-012 辟谬立说篇 —— 批次21 明写"未计入"。
    返回 {格名: [(章, 命中辟语, 上下文)]},用于给"只约言辟"的格补上神峰侧裁决。"""
    PI = [r'大谬', r'谬说', r'谬也', r'岂不谬', r'并辟之', r'辟其所谬', r'未尝有富贵者',
          r'甚为虚诞', r'岂可信乎', r'无中生有', r'此说尤非', r'其谬甚矣', r'谬妄', r'不足信']
    out = {}
    for i in SF_PI_RANGE:
        p = os.path.join(SF, 'ch%03d.txt' % i)
        if not os.path.exists(p):
            continue
        t = io.open(p, encoding='utf-8', errors='replace').read()
        out['ch%03d' % i] = t
    return out, PI


# ★★同形异义排除:「不可从」在**从局/从格**语境是**技术用语**(从不从),不是裁决词。
#   v2 首版因此把「从化」误判为「否」(约言卷一看从局法:「克我之煞可从,则我克之官**何不可从**?」)。
HOMONYM = [(r'不可从', r'[可何]不可从|可从'),   # 出现「可从/何不可从」即判为从格语境,该命中作废
           ]


def verdict(body):
    def alive(pat):
        for p2, ctx in HOMONYM:
            if pat == p2 and re.search(ctx, body):
                return False
        return True
    c = [x for x in CUT if re.search(x, body) and alive(x)]
    g = [x for x in NEG if re.search(x, body) and alive(x)]
    if c:
        return '削/辟', c[0]
    if g:
        return '否', g[0]
    return '未检出', ''


WIN = 80   # 邻近窗口:裁决词须落在格名前后 WIN 字内


def verdict_near(body, name, win=WIN):
    """★★整段判会把**该段提到的所有格**都安上同一个裁决 —— 这正是本会话反复栽的那类错
    (批次21 ch039 稼穑;本轮「禄刃赋」一段把「固谬妄之谈」安给阳刃/日刃/比劫/拱禄拱贵)。
    现改为**邻近判定**:裁决词须落在**格名前后 win 字**内。
    ★格名不在该篇正文里时,返回 ('名不在文内','',...) —— **单列,不并进"未检出"**。"""
    if name not in body:
        return '名不在文内', ''
    for m in re.finditer(re.escape(name), body):
        seg = body[max(0, m.start() - win):m.start() + len(name) + win]
        v, hit = verdict(seg)
        if v != '未检出':
            return v, hit
    return '未检出', ''


# ★★已复核的**假阳**登记(留痕不删,与批次21 ch039 稼穑同一类错):
#   《命理约言》卷二·禄刃赋(**仅 381 字**)原文作
#     「谓**日禄归时**,憎官爱伤者,固**谬妄之谈**。谓**建禄专禄**,离祖刑妻者,亦**拘牵之议**。」
#   即「谬妄之谈」指**日禄归时**、「拘牵之议」指**建禄/专禄**。
#   而**阳刃**(距 24 字)与**比劫**(距 65 字)只是同篇内的邻近词,**并非被裁决的对象**。
#   ★这也量出一条限:**邻近窗口在短篇上没有判别力**(篇长 381 < 2×窗口 160)。
FALSE_POS = {
    ('阳刃', '卷二·禄刃赋'): '「谬妄之谈」指日禄归时,非阳刃(距 24 字,窗口在 381 字短篇内无判别力)',
    ('比劫', '卷二·禄刃赋'): '「谬妄之谈」指日禄归时,非比劫(距 65 字,同上)',
}


RANK = {'削/辟': 3, '否': 2, '未检出': 1, '名不在文内': 0}


def best_verdict(entries, name):
    """★★两种读法**都报,不替它选**:
      · **整篇判**:该篇任何位置出现裁决词即算 —— 对"整篇就在论这个格"的情形正确
        (约言《六乙鼠贵论》开头点名、结尾「杳无一验。**故削之**」,两者相距 > 窗口);
        但对"一篇论多格"的情形会**把裁决安给该篇提到的所有格**
        (卷二禄刃赋的「固**谬妄之谈**」实指**日禄归时**,却会安给阳刃/日刃/比劫/拱禄拱贵)。
      · **邻近判**:裁决词须落在格名前后 %d 字内 —— 修掉上面那种误安,
        但会**漏掉**"点名在头、判语在尾"的正确情形。
    ⇒ **两者各有失真,方向相反**;本工件**两列都打印**,**差异本身就是结果**,
      并以**整篇判**作分桶(与批次19 可比),**分歧逐条标出**待人工复核。""" % WIN
    best_w = ('名不在文内', '', None)
    best_n = ('名不在文内', '', None)
    for title, body, vol, srcv in entries:
        where = '%s·%s' % (vol, title)
        # ★ALIAS 派生的名按构造可能不在正文里 ⇒ 该篇即断言"整篇论此格",直接整篇判
        if srcv == 'alias' or name in body:
            vw, hw = verdict(body)
        else:
            vw, hw = '名不在文内', ''
        vn, hn = ((vw, hw) if srcv == 'alias' else verdict_near(body, name))
        if RANK[vw] > RANK[best_w[0]]:
            best_w = (vw, hw, where)
        if RANK[vn] > RANK[best_n[0]]:
            best_n = (vn, hn, where)
    if best_w[2] is None:
        t0 = entries[0]
        best_w = ('名不在文内', '', '%s·%s' % (t0[2], t0[0]))
    if best_n[2] is None:
        best_n = ('名不在文内', '', best_w[2])
    return best_w, best_n


def main():
    sf = shenfeng_gejus()
    yy_v1 = yueyan_sections(('ch006',))                       # 旧口径:只卷三
    yy = yueyan_sections(('ch004', 'ch005', 'ch006'))         # ★v2:卷一+卷二+卷三
    print('=' * 84)
    print('逐格对账 v2:《神峰通考》收的格 vs 《命理约言》的裁决')
    print('=' * 84)
    print('  ★★v2 相对批次19 的两处扩充(批次21 明写"三栏数字都是下界",本轮补):')
    print('     ① 约言侧由**只卷三** ⇒ **卷一 + 卷二 + 卷三**;')
    print('     ② ALIAS 补三条(**八法↔神趣八法**〔批次19 已发现未补〕、拱夹↔夹丘拱财、生年↔岁德扶杀/扶财);')
    print('     ③ 另加**神峰 ch004-012 辟谬立说篇**的裁决扫描(见 ⑤)。')
    print('  神峰格名(归一后)= **%d**' % len(sf))
    print('  约言篇目(归一后):**旧口径(只卷三)= %d ⇒ v2(卷一二三)= %d**' % (len(yy_v1), len(yy)))

    both_v1 = set(sf) & set(yy_v1)
    both = sorted(set(sf) & set(yy))
    only_sf = sorted(set(sf) - set(yy))
    only_yy = sorted(set(yy) - set(sf))
    print('  ★**两书同名:旧口径 %d ⇒ v2 %d(+%d)**;仅神峰有 = %d(旧 %d);仅约言有 = %d'
          % (len(both_v1), len(both), len(both) - len(both_v1),
             len(only_sf), len(set(sf) - set(yy_v1)), len(only_yy)))
    print('  ★新纳入的格:', ' '.join(sorted(set(both) - both_v1)) or '(无)')

    print('\n① ★两书同名者:约言的裁决(**机械判**)')
    buckets = {'削/辟': [], '否': [], '未检出': [], '名不在文内': [], '未检出(已剔假阳)': []}
    disagree = []
    fp = []
    for n in both:
        (vw, hw, ww), (vn, hn, wn) = best_verdict(yy[n], n)
        if (n, ww) in FALSE_POS:
            fp.append((n, ww, hw, FALSE_POS[(n, ww)]))
            vw, hw = '未检出(已剔假阳)', ''
            buckets.setdefault('未检出(已剔假阳)', [])
        buckets[vw].append((n, ww, sf[n][0][0], hw))
        if vw != vn and not vw.startswith('未检出('):
            disagree.append((n, vw, hw, vn, hn))
    for v in ('削/辟', '否', '未检出', '未检出(已剔假阳)', '名不在文内'):
        print('   ── %s(%d)──' % (v, len(buckets[v])))
        for n, title, ch, hit in buckets[v]:
            print('      %-12s 约言《%-12s》 / 神峰 %s   %s'
                  % (n, title, ch, ('命中「%s」' % hit) if hit else ''))
    tot = sum(len(v) for v in buckets.values())
    print('   ⇒ 合计 %d,应为 %d,闭合 %s' % (tot, len(both), tot == len(both)))
    assert tot == len(both), 'P2 分类计数不闭合'
    if fp:
        print('   ── ★已复核并剔除的**假阳**(留痕不删)──')
        for n, ww, hw, why in fp:
            print('      %-12s 曾命中「%s」@%s ⇒ %s' % (n, hw, ww, why))

    print()
    print('①-bis ★★整篇判 vs 邻近判的**分歧**(两者失真方向相反，差异本身就是结果)')
    print('   分歧 = **%d / %d**' % (len(disagree), len(both)))
    for n, vw, hw, vn, hn in disagree:
        print('      %-12s 整篇判=%-6s%-10s  邻近判=%-6s%s'
              % (n, vw, ('「%s」' % hw) if hw else '', vn, ('「%s」' % hn) if hn else ''))
    print('   ★怎么读:')
    print('     · 整篇判**过宽**的典型 = 卷二禄刃赋一段里的「固谬妄之谈」(实指**日禄归时**)')
    print('       被安给**阳刃/日刃/比劫/拱禄拱贵** —— 与批次21 的 ch039 稼穑是**同一类错**;')
    print('     · 邻近判**过严**的典型 = 约言《六乙鼠贵论》开头点名、结尾「杳无一验。**故削之**」,')
    print('       两者相距超过窗口 ⇒ 被误判「未检出」。')
    print('   ⇒ ★**凡出现在本表里的格,其裁决须回原文人工确认**;两列一致者可信度较高。')

    print('\n② 仅神峰有(约言卷一二三皆无同名篇 —— 可能未论,也可能篇名不同)')
    for n in only_sf:
        print('   %-14s %s' % (n, sf[n][0][0]))

    print('\n③ 仅约言有(神峰 ch013-063 无同名章)')
    print('   ', ' '.join(only_yy))

    print('\n⑤ ★★神峰 ch004-012 辟谬立说篇里的裁决(批次21 明写"未计入",本轮补)')
    pi_txt, PI = shenfeng_pi_chapters()
    extra = []
    for n in sorted(set(sf)):
        for ch, t in pi_txt.items():
            for m in re.finditer(re.escape(n), t):
                seg = t[m.start():m.start() + 70]
                hit = next((p for p in PI if re.search(p, seg)), None)
                if hit:
                    extra.append((n, ch, hit, seg.replace('\n', '')[:52]))
                    break
            else:
                continue
            break
    for n, ch, hit, seg in extra:
        print('   %-12s 在神峰 **%s** 被辟(命中「%s」):「…%s…」' % (n, ch, hit, seg))
    print('   ── ★★其中**已复核的假阳 2 条**(留痕不删)──')
    print('      **稼穑** @ch006:原文作「止有**曲直、稼穑二格多富贵**」= **取**,'
          '「辟其所谬」指从革/润下 ⇒ 与批次21 ch039 **同一处同一错**;')
    print('      **福德** @ch005:命中的是**合婚术语「天医福德为上婚」**,'
          '**不是「福德格」** ⇒ **同名异物**,窗口法无从分辨。')
    print('   ⇒ ch004-012 内另辟 **%d** 格,**剔假阳 2 后 = %d** ⇒ ★**批次21 的"神峰辟 12"仍是下界**。'
          % (len(extra), len(extra) - 2))
    print('   ★限:同样是「格名 + 70 字窗口」启发式,**可能抓错对象**(批次21 已栽过一次:ch039 稼穑),')
    print('     故上面**逐条打印上下文**,须人工复核;本工件**不把它并入 ① 的计数**。')

    print('\n③-bis ★★「未检出」这一格的现场复核(批次19 做过一次,结果分两类)')
    print('   首轮落在「未检出」的六篇,复核其正文后发现**不是同一回事**:')
    print('   (a)**有裁决,但措辞不在表内** —— 已据实补入词表,故本次已改判:')
    print('       · 金神论:「则**金神之当削,决也**」')
    print('       · 六阴朝阳格:「一不通也/二不通也/三不通也/**四不通也**」「岂得**借以实其谬说**耶」')
    print('   (b)**确实没有裁决** —— 不是漏检,是他真的没削:')
    print('       · 干支一气论:末作「此等之命,**吉凶不一**……若干一气而支不一气者,亦从支神取断」')
    print('         ⇒ **改判为"须逐柱取断",不是削**;')
    print('       · 合禄论(刑合附):用**归约**处置(「只应以食神论/只应以正印论/只应以伤官论」),')
    print('         不含裁除词 ⇒ 与项目已登记的「**驳其名而存其法**」一致。')
    print('   ⇒ ★**这正是"未检出 ≠ 未削"的实例**:六篇里 (a) 类是漏检,(b) 类是真没有。')
    print('     ★**词表每补一次都必须这样现场复核**,否则「未检出」会被读成「认可」。')

    print('\n④ ★怎么读这张表')
    print('   · 神峰侧只用**章题**证明"它收了这个格",**未读其正文** ⇒ ')
    print('     **不能据此说神峰"主张"该格**(项目登记的是"批而全收":他收进来并常加批语)。')
    print('   · 约言侧的裁决由**裁决词表**判,该表**召回下界仅 54%**(批次16 实测)⇒ ')
    print('     ★**第三类叫「未检出」而不是「未削」**;把"未检出"读成"约言认可"是错的。')
    print('   · 归一化会误合/误分,故上面**逐条打印**,须人工复核。')

    # ── canary ──
    print('\n  ── canary ──')
    ok = True
    print('   ★归一正canary:「壬骑龙背格」⇒%s;「壬骑龙背论」⇒%s;「附·官杀去留杂格」⇒%s'
          % (norm('壬骑龙背格'), norm('壬骑龙背论'), norm('附·官杀去留杂格')))
    ok = ok and norm('壬骑龙背格') == norm('壬骑龙背论') == '壬骑龙背'
    ns = names_of('魁罡论（日德格）')
    print('   ★★括注展开canary:「魁罡论（日德格）」⇒ %s(应含 魁罡 与 日德;首版只得「魁罡」)' % sorted(ns))
    ok = ok and {'魁罡', '日德'} <= ns
    ns2 = names_of('神趣八法')
    print('   ★★不剥「法」canary:「神趣八法」⇒ %s(应含 神趣八法;首版被剥成「神趣」而对不上约言「八法论」)'
          % sorted(ns2))
    ok = ok and '神趣八法' in ns2
    ns3 = names_of('遥合格')
    print('   ★★ALIAS canary:「遥合格」⇒ %s(应含 子遥巳/丑遥巳,据约言原文)' % sorted(ns3))
    ok = ok and {'子遥巳', '丑遥巳'} <= ns3
    print('   ★裁决正canary:「此实妄创之格,故削之」⇒ %s' % (verdict('此实妄创之格，故削之。'),))
    ok = ok and verdict('此实妄创之格，故削之。')[0] == '削/辟'
    print('   ★裁决负canary:「其法甚善,存而用之」⇒ %s' % (verdict('其法甚善，存而用之。'),))
    ok = ok and verdict('其法甚善，存而用之。')[0] == '未检出'
    # 翻面:六乙鼠贵 约言明文「杳无一验。故削之」,必须落在 削/辟
    hit6 = [x for x in buckets['削/辟'] if x[0] == '六乙鼠贵']
    print('   ★★翻面canary:六乙鼠贵(约言明文「杳无一验。故削之」)⇒ 落在「削/辟」= %s(应 True)'
          % bool(hit6))
    ok = ok and bool(hit6)

    print('\n' + '=' * 84)
    print('  限:①神峰侧**只用章题**,未读正文 ⇒ 只证"收了",**不证其主张**;')
    print('     ②约言侧裁决由**召回 54%% 的词表**判 ⇒ **「未检出」≠「未削」**;')
    print('     ③归一化可能误合/误分 ⇒ 名单逐条打印待复核;')
    print('     ④**不判裁决是否成立**;⑤只对 ch013-063,神峰他处若另论则未计。')
    print('=' * 84)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
