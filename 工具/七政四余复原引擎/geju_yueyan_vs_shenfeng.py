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
YY = os.path.join(BOOKS, '命理约言', 'ch006.txt')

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
}


def norm(s):
    s = s.strip()
    s = re.sub('^(附[·・]?|论|看)', '', s)                # 去前缀
    s = re.sub('(格论|论|格)$', '', s)                    # ★不剥「法」
    s = re.sub('[一二三四五六七八九十]+$', '', s)
    return s.strip()


def names_of(title):
    """一个篇题可能覆盖多个格:主名 + 括注内的名 + ALIAS 展开。"""
    inner = re.findall('[（(【]([^）)】]*)[）)】]', title)
    main = norm(re.sub('[（(【][^）)】]*[）)】]', '', title))
    out = {main} if main else set()
    for x in inner:
        for piece in re.split('[、,，附]', x):
            n = norm(piece)
            if len(n) >= 2:
                out.add(n)
    for n in list(out):
        out.update(ALIAS.get(n, []))
    return {x for x in out if x}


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


def yueyan_sections():
    """约言卷三:篇题为独立短行,取 (归一名, 原题, 正文)。"""
    t = io.open(YY, encoding='utf-8', errors='replace').read()
    ps = [p.strip() for p in re.split('\n\\s*\n', t) if p.strip()]
    out = {}
    for k, p in enumerate(ps):
        if len(p) <= 12 and not p.startswith('#') and k + 1 < len(ps) and len(ps[k + 1]) > 40:
            for n in names_of(p):
                out.setdefault(n, []).append((p, ps[k + 1]))
    return out


def verdict(body):
    c = [x for x in CUT if re.search(x, body)]
    g = [x for x in NEG if re.search(x, body)]
    if c:
        return '削/辟', c[0]
    if g:
        return '否', g[0]
    return '未检出', ''


def main():
    sf = shenfeng_gejus()
    yy = yueyan_sections()
    print('=' * 84)
    print('逐格对账:《神峰通考》ch013-063 收的格 vs 《命理约言》卷三的裁决')
    print('=' * 84)
    print('  神峰格名(归一后)= **%d**;约言卷三篇目(归一后)= **%d**' % (len(sf), len(yy)))

    both = sorted(set(sf) & set(yy))
    only_sf = sorted(set(sf) - set(yy))
    only_yy = sorted(set(yy) - set(sf))
    print('  两书同名 = **%d**;仅神峰有 = %d;仅约言有 = %d' % (len(both), len(only_sf), len(only_yy)))

    print('\n① ★两书同名者:约言的裁决(**机械判**)')
    buckets = {'削/辟': [], '否': [], '未检出': []}
    for n in both:
        title, body = yy[n][0]
        v, hit = verdict(body)
        buckets[v].append((n, title, sf[n][0][0], hit))
    for v in ('削/辟', '否', '未检出'):
        print('   ── %s(%d)──' % (v, len(buckets[v])))
        for n, title, ch, hit in buckets[v]:
            print('      %-12s 约言《%-12s》 / 神峰 %s   %s'
                  % (n, title, ch, ('命中「%s」' % hit) if hit else ''))
    tot = sum(len(v) for v in buckets.values())
    print('   ⇒ 合计 %d,应为 %d,闭合 %s' % (tot, len(both), tot == len(both)))
    assert tot == len(both), 'P2 分类计数不闭合'

    print('\n② 仅神峰有(约言卷三无同名篇 —— 可能未论,也可能篇名不同)')
    for n in only_sf:
        print('   %-14s %s' % (n, sf[n][0][0]))

    print('\n③ 仅约言卷三有(神峰 ch013-063 无同名章)')
    print('   ', ' '.join(only_yy))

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
