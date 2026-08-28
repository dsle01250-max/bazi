#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
核《神峰通考》是否照它自陈的三档执行:「合理者取之,背理者辟之,未及者附陈备考」
================================================================================
起因(2026-08-28 蒸馏批次21):批次20 读到神峰 ch012 末的**自陈体例**——
  「以上诸格,**楠于合理者取之,背理者辟之矣**。以后各格,**楠所未及者,附陈于后,以备参考**。」
当时明写「★**未逐格核他是否照此执行**」。本工件核。

★**可机械化的原因**:神峰每章的体例是「引旧说 + 命例 + **「楠断曰」/「楠曰」自己的判语**」,
  故「有无判语」与「判语是取还是辟」都可由文本判。

做什么:
  ① 扫 ch013-063,逐章记 **「楠断曰/楠曰/楠云」出现次数**;
  ② 有判语者:在**最后一处判语之后的文字**里检测**辟语**,分「**辟**」/「**未见辟语**」;
  ③ ★**跨章判语检测**:无判语的章,其**格名**是否在**别章**被连带辟
     (实例:ch054 勾陈得位无楠断,却在 **ch055 玄武当权**被「**故予并辟之**」连带辟);
  ④ 三档计数闭合,与自陈对照;⑤ canary:正/负/翻面/跨章各一。

不做:
  · **不判他辟得对不对**;
  · 「未见辟语」**不等于「他主张该格」**——他可能只是没在该章下判语(第三档),
    也可能判语措辞不在表内(**词表是封闭清单**);
  · 不做与约言的对读(那是批次19 的逐格对账)。

用法: python 工具/七政四余复原引擎/shenfeng_nanduan_audit.py
"""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
SF = os.path.join(REPO, '书籍', '神峰通考')
RANGE = range(13, 64)

NAN = re.compile('楠[断]?[曰云]')
# 辟语:全部来自本轮实读的神峰原文,逐条注出处
PI = [
    (r'大谬', 'ch051 魁罡「此亦子平书之**大谬**也」;ch053 六甲趋乾「此说是子平之**大谬**也」'),
    (r'谬说', 'ch049 日德「此不是子平中**谬说**乎?」;ch050 日贵「**谬说**无疑也」'),
    (r'谬也', 'ch052 六壬趋艮「吾恐**谬也**」'),
    (r'岂不谬', 'ch055 玄武当权「若以勾陈得位为美,**岂不谬乎**!」'),
    (r'并辟之', 'ch055「玄武当权,与此相同,**故予并辟之**」'),
    (r'辟其所谬', 'ch042 从革「由是尊其所正,而**辟其所谬**也」'),
    (r'未尝有富贵者', 'ch042 从革「此格吾见多矣,**未尝有富贵者**」(★基率式)'),
    (r'甚为虚诞', 'ch050 日贵「独以贵人为主,**甚为虚诞**」'),
    (r'岂可信乎', 'ch050 日贵「不根理出,**岂可信乎**?」'),
    (r'无中生有', 'ch052 六壬趋艮「俱是**无中生有**之说」'),
    (r'此说尤非', 'ch052「**此说尤非**,故以谬名之也」'),
]


def load():
    out = {}
    for i in RANGE:
        p = os.path.join(SF, 'ch%03d.txt' % i)
        if os.path.exists(p):
            t = io.open(p, encoding='utf-8', errors='replace').read()
            out['ch%03d' % i] = (t.splitlines()[0].lstrip('# ').strip(), t)
    return out


def norm_name(title):
    s = re.sub('^附[·・]?', '', title.strip())
    return re.sub('(格|论)$', '', s)


def main():
    books = load()
    print('=' * 84)
    print('核神峰是否照自陈三档执行:「合理者取之,背理者辟之;未及者附陈备考」')
    print('=' * 84)
    print('  扫 ch013-063,共 **%d** 章' % len(books))

    has, none = [], []
    for ch, (title, t) in books.items():
        ms = list(NAN.finditer(t))
        (has if ms else none).append((ch, title, t, ms))

    print('\n① 有无「楠断曰/楠曰」')
    print('   **有判语 = %d 章;无判语 = %d 章**' % (len(has), len(none)))
    print('   无判语者:', ' '.join('%s(%s)' % (c, norm_name(ti)) for c, ti, _, _ in none))

    print('\n② 有判语者:最后一处判语之后是否含辟语')
    pi_hit, pi_no = [], []
    for ch, title, t, ms in has:
        tail = t[ms[-1].start():]
        hit = next((p for p, _ in PI if re.search(p, tail)), None)
        (pi_hit if hit else pi_no).append((ch, title, hit))
    print('   **辟 = %d 章**(★**必须连上下文看:辟的未必是"该格本身"**):' % len(pi_hit))
    for ch, title, hit in pi_hit:
        t = books[ch][1]
        m = re.search(hit, t[list(NAN.finditer(t))[-1].start():])
        base = list(NAN.finditer(t))[-1].start()
        seg = t[max(0, base + m.start() - 34):base + m.start() + 6].replace('\n', '')
        print('      %s %-14s 命中「%s」  …%s' % (ch, norm_name(title)[:14], hit, seg))
    print('      ★★**实例**:ch027 的「岂不谬也」辟的**不是「杂气财官印绶格」本身**,')
    print('        而是「**书之中概以冲开为美**」这一条,并给条件「**惟身旺有财官,方喜冲开**」;')
    print('        ★而**神峰自己在 ch007 动静说里正说「故曰杂气财官喜见冲,正此意也」**(无条件)')
    print('        ⇒ **ch027 给 ch007 加了条件**;引用时必须指明**辟的是哪一句**。')
    print('   **未见辟语 = %d 章**(★不等于"他主张该格",见④)' % len(pi_no))
    print('      ', ' '.join('%s(%s)' % (c, norm_name(ti)) for c, ti, _ in pi_no))

    print('\n③ ★★跨章判语:某格是否在**别章**被连带辟')
    print('   ★首版只扫「无判语」的章,漏掉了 **ch034 六乙鼠贵**')
    print('     (它**有**楠断但其中无辟语,而 **ch050 日贵**写着「**六乙鼠贵格,亦同此例,谬说无疑也**」)。')
    print('   现改为:**凡本章未检出辟语者(无判语 + 有判语但未见辟语)一律做跨章扫描**。')
    cross = []
    whole = {c: t for c, (_, t) in books.items()}
    for ch, title, t, _ in none + [(c, ti, books[c][1], None) for c, ti, _ in pi_no]:
        name = norm_name(title)
        for c2, t2 in whole.items():
            if c2 == ch or name not in t2:
                continue
            for m in re.finditer(re.escape(name), t2):
                seg = t2[m.start():m.start() + 60]
                hit = next((p for p, _ in PI if re.search(p, seg)), None)
                if hit:
                    cross.append((ch, name, c2, hit, seg.replace('\n', '')[:46]))
                    break
            else:
                continue
            break
    # ★★窗口启发式会抓错对象:ch042 说「止有**曲直稼穑二格,多富贵**……由是**尊其所正**,
    #   而辟其所谬也」——稼穑在**"取"那一组**,「辟其所谬」指的是从革/润下。
    #   这是**假阳**,须剔除并**留痕**(不是悄悄删掉)。
    FALSE_POS = {('ch039', 'ch042'): '稼穑在 ch042 属「尊其所正」的取组,「辟其所谬」指从革/润下,非稼穑'}
    kept, dropped = [], []
    for r in cross:
        (dropped if (r[0], r[2]) in FALSE_POS else kept).append(r)
    for ch, name, c2, hit, seg in kept:
        print('   %s(%s)本章未检出辟语,但在 **%s** 被辟:「…%s…」(命中「%s」)' % (ch, name, c2, seg, hit))
    if dropped:
        print('   ── ★剔除的**假阳**(窗口抓错对象,留痕不删)──')
        for ch, name, c2, hit, seg in dropped:
            print('      %s(%s)@%s 命中「%s」:%s' % (ch, name, c2, hit, FALSE_POS[(ch, c2)]))
            print('         原文:「…%s…」' % seg)
    cross = kept
    print('   ⇒ 跨章被辟 = **%d** 章(已剔假阳 %d)⇒ ★**「无楠断」不等于「未评」**。'
          % (len(cross), len(dropped)))

    print('\n④ ★三档计数闭合(与其自陈对照)')
    crossed = {c for c, _, _, _, _ in cross}
    none_ch = {c for c, _, _, _ in none}
    tier_pi = len(pi_hit) + len(crossed)
    tier_none = len(none_ch - crossed)
    tier_qu = len(pi_no) - len(crossed - none_ch)
    tot = tier_pi + tier_qu + tier_none
    print('   **辟(章内判语含辟语 %d + 跨章被辟 %d)= %d**' % (len(pi_hit), len(crossed), tier_pi))
    print('   **有判语但未见辟语 = %d**(可能是"取",也可能措辞不在表内)' % tier_qu)
    print('   **无判语且未见跨章辟 = %d**(对应其自陈的"附陈备考")' % tier_none)
    print('   ⇒ 合计 %d,应为 %d,闭合 %s' % (tot, len(books), tot == len(books)))
    assert tot == len(books), 'P2 分类计数不闭合'
    print('   ⇒ ★**三档在文本里确实都存在**;但★**"取"这一档无法由本工件确认**——')
    print('     "未见辟语"里既有真"取"、也有"措辞不在表内"、还有"只评细节未评该格"。')

    # ── canary ──
    print('\n  ── canary ──')
    ok = True
    print('   ★判语正canary:「楠断曰」「楠曰」「楠云」⇒ 各命中 %s(应均 True)'
          % [bool(NAN.search(x)) for x in ('楠断曰', '楠曰', '楠云')])
    ok = ok and all(NAN.search(x) for x in ('楠断曰', '楠曰', '楠云'))
    print('   ★判语负canary:「张楠者」⇒ 命中 %s(应 False,不得把人名当判语)'
          % bool(NAN.search('张楠者')))
    ok = ok and not NAN.search('张楠者')
    print('   ★辟语正canary:「此亦子平书之大谬也」⇒ %s(应 True)'
          % bool(next((p for p, _ in PI if re.search(p, '此亦子平书之大谬也')), None)))
    ok = ok and bool(next((p for p, _ in PI if re.search(p, '此亦子平书之大谬也')), None))
    print('   ★辟语负canary:「其理然也,真贵人也」⇒ %s(应 None)'
          % next((p for p, _ in PI if re.search(p, '其理然也，真贵人也')), None))
    ok = ok and next((p for p, _ in PI if re.search(p, '其理然也，真贵人也')), None) is None
    c54 = [x for x in cross if x[0] == 'ch054']
    print('   ★★跨章canary:ch054 勾陈得位(无楠断)⇒ 是否检出在 ch055 被辟 = %s(应 True)' % bool(c54))
    ok = ok and bool(c54)
    print('   ★★翻面canary:ch051 魁罡(已知明文「大谬」)⇒ 是否落在「辟」= %s(应 True)'
          % any(c == 'ch051' for c, _, _ in pi_hit))
    ok = ok and any(c == 'ch051' for c, _, _ in pi_hit)

    print('\n' + '=' * 84)
    print('  限:①辟语表是**封闭清单**(全部取自本轮实读)⇒ **系统性低估**,')
    print('       故「未见辟语」**不等于「他主张该格」**;')
    print('     ②判语只取**最后一处「楠断」之后**的文字,若辟语在更前面的判语里会漏;')
    print('     ③跨章检测只按**格名 + 60 字窗口**,窗口外的辟语抓不到;')
    print('     ④**不判他辟得对不对**;⑤只覆盖 ch013-063,ch004-012 的辟谬篇未计入。')
    print('=' * 84)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
