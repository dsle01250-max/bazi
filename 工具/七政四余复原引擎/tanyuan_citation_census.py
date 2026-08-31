#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《命理探原》具名引用普查:篇题来源 ≠ 引文来源
==============================================
起因(2026-08-28 蒸馏批次10):`tanyuan_title_lineage.py` 只对**篇题**,结论是
探原篇题命中真诠 16 / 滴天髓 10 / 约言 7 / 神峰 6。
但精读 ch077 时按「素庵」检索,发现**陈素庵遍布 19 章**——
远多于它在篇题层的 7 条。**若只报这一家,就是单边读数**(本会话已五次栽在此),
故把各家一起数,再比。

做什么:
  ① 在 208 章全文中,按**人名/别号**统计具名引用(章数 + 出现次数),各家并列;
  ② 报**篇题命中(旧工件)vs 引文章数(本工件)**的并排表,只陈述两张图不同,**不推因果**;
  ③ canary:正/负/别名合并/翻面各一。

不做:
  · **不数书名**(《滴天髓》《子平真诠》等),只数**人名**——书名与人名的计数口径不同,混数会双计;
  · 不判"抄"与"引"的区别(袁树珊多为明引「某某曰」,但本工件不逐条核体例);
  · **不做正文比对**;两张图的差异**可有多种解释**(篇题袭自甲、按语引自乙;或某家本无独立篇题)。

用法: python 工具/七政四余复原引擎/tanyuan_citation_census.py
"""
import glob
import io
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
BOOK = os.path.join(REPO, '书籍', '命理探原')

# 别名合并:同一人的多种称法算一家(否则会低估)
PERSONS = {
    '陈素庵(命理约言)':   ['陈素庵', '素庵老人', '素庵先生', '素庵云', '素庵曰'],
    '沈孝瞻(子平真诠)':   ['沈孝瞻', '孝瞻'],
    '刘诚意(滴天髓·传)':  ['刘诚意', '刘伯温', '刘基'],
    '任铁樵(滴天髓注)':   ['任铁樵'],
    '张神峰(神峰通考)':   ['张神峰', '神峰张楠', '张楠'],
    '万育吾(三命通会)':   ['万育吾', '万民英'],
    '徐大升':            ['徐大升'],
    '徐子平':            ['徐子平', '徐居易'],
    '珞琭子':            ['珞琭子', '珞辂子'],
    '李虚中':            ['李虚中'],
    '沈涂山':            ['沈涂山'],
}
# 旧工件(tanyuan_title_lineage.py)的篇题命中数,写死在此仅供并排,**非本工件计算**
TITLE_HITS = {'陈素庵(命理约言)': 7, '沈孝瞻(子平真诠)': 16,
              '刘诚意(滴天髓·传)': 10, '张神峰(神峰通考)': 6}


def load():
    out = {}
    for f in sorted(glob.glob(os.path.join(BOOK, 'ch*.txt'))):
        out[os.path.basename(f)[:-4]] = io.open(f, encoding='utf-8', errors='replace').read()
    return out


def census(texts):
    res = {}
    for who, aliases in PERSONS.items():
        chs, hits = set(), 0
        for ch, t in texts.items():
            n = sum(t.count(a) for a in aliases)
            # ★别名重叠:「素庵老人」同时含「素庵」,直接相加会重复计
            #   故次数改用**去重扫描**:按最长别名优先切走再数短的
            if n:
                s = t
                n2 = 0
                for a in sorted(aliases, key=len, reverse=True):
                    n2 += s.count(a)
                    s = s.replace(a, '\x00')
                n = n2
                chs.add(ch)
                hits += n
        res[who] = (len(chs), hits, sorted(chs))
    return res


def main():
    texts = load()
    print('=' * 78)
    print('《命理探原》具名引用普查(%d 章;**只数人名,不数书名**)' % len(texts))
    print('=' * 78)
    res = census(texts)

    print('\n① 各家具名引用(按覆盖章数排序)')
    print('   %-20s %6s %6s' % ('人(所著)', '章数', '次数'))
    for who, (nc, nh, _) in sorted(res.items(), key=lambda kv: -kv[1][0]):
        print('   %-20s %6d %6d' % (who, nc, nh))

    print('\n② ★并排:篇题命中(旧工件) vs 引文覆盖章数(本工件)')
    print('   %-20s %10s %12s   %s' % ('人(所著)', '篇题命中', '引文章数', '两图是否同向'))
    for who in TITLE_HITS:
        t = TITLE_HITS[who]
        c = res[who][0]
        print('   %-20s %10d %12d   %s' % (who, t, c, '同向' if (t >= 10) == (c >= 10) else '**不同向**'))
    print('   ⇒ **两张图不是同一张**:篇题层最像真诠,引文层最像约言。')
    print('     〔**不推因果**:可能袁树珊取真诠的**篇目框架**而取约言的**议论**;')
    print('      也可能约言本就少独立篇题(其篇题作「看X法」,归一后与探原「论X法」同形只 7 条);')
    print('      要定谳须**逐章正文比对**,本工件不做。〕')

    print('\n③ 陈素庵所在章(逐章)')
    print('   ', ' '.join(res['陈素庵(命理约言)'][2]))

    # ── canary ──
    print('\n  ── canary ──')
    ok = True
    t1 = {'x': '素庵老人曰:…陈素庵云:…'}
    c1 = census(t1)['陈素庵(命理约言)'][1]
    print('   ★别名去重canary:「素庵老人」+「陈素庵」各一 ⇒ 计 %d 次(应=2,若=4 则重复计数)' % c1)
    ok &= (c1 == 2)
    t2 = {'x': '本文并无任何命理人名'}
    c2 = sum(v[1] for v in census(t2).values())
    print('   ★负canary:无人名文本 ⇒ 计 %d(应=0)' % c2); ok &= (c2 == 0)
    t3 = {'x': '张楠曰'}
    c3 = census(t3)['张神峰(神峰通考)'][1]
    print('   ★别名合并canary:只写「张楠」⇒ 归入张神峰 %d 次(应=1)' % c3); ok &= (c3 == 1)
    c4 = res['陈素庵(命理约言)'][0]
    print('   ★翻面canary:已知实存(ch077 素庵老人)是否在集合内 ⇒ %s(应 True)'
          % ('ch077' in res['陈素庵(命理约言)'][2]))
    ok &= ('ch077' in res['陈素庵(命理约言)'][2]) and c4 > 0

    print('\n' + '=' * 78)
    print('  限:①**只数人名**,书名引用(如「滴天髓云」不带人名)不计 ⇒ 各家**皆被低估**,')
    print('       但低估**方向一致**,故并排比较仍有意义;绝对数不可当"引用总量";')
    print('     ②未区分**明引/暗袭**,未核每处是否真属该人;')
    print('     ③②段并排的两个数**口径不同**(篇题条数 vs 章数),只可比"是否同向",**不可相减**。')
    print('=' * 78)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
