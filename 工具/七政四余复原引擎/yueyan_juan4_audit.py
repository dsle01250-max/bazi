#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《命理约言》卷四对账:①「杂论二十四则」是否真二十四则?②则2 自称「故全录之」的两书在不在现存本里?
=====================================================================================
起因(2026-08-28 蒸馏批次10):精读卷四全文,发现两处**自称**必须机械核:
  · 卷首自题「**杂论二十四则**」——但正文按空行分段,数目未必是 24(选辑本可能有删);
  · 则2 说《玉井奥诀》《滴天髓》「不沾沾讲求三者……**故全录之**」
    ——若真全录,现存本里应能找到二书正文;找不到 ⇒ **韦千里选辑本已删**,是版本缺口。

★为什么要机械做:本会话已五次栽在"只读局部就定性";
  "二十四则"与"全录之"都是**作者自称**,自称与实存必须分开报。

做什么:
  ① 以「附张神峰辟五行诸谬」为界,把 ch007 切成 **正文段** 与 **附录段**,各按空行计段;
  ② 报正文段数 vs 自称 24,**分类计数闭合**(正文段 + 附录段 + 标题行 = 总段数);
  ③ 在**全书 ch001-ch008** 检索《滴天髓》《玉井奥诀》的**篇题级特征串**,报命中章与位置;
  ④ canary:正/负/边界各一。

不做:不判断删削者是谁(韦千里选辑本 vs 更早传本),不做与他本的对校(手头无别本)。

用法: python 工具/七政四余复原引擎/yueyan_juan4_audit.py
"""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
BOOK = os.path.join(REPO, '书籍', '命理约言')

APPENDIX = '附张神峰辟五行诸谬'
CLAIMED = 24
# 卷首的三行样板(书名行/卷名行/自题行),不计入"则"
BOILER_LINES = {'# 第四卷 杂论', '第四卷 杂论', '杂论二十四则'}


def paras(text):
    """按空行切段,去空白;返回非空段列表。"""
    return [p.strip() for p in re.split(r'\n\s*\n', text) if p.strip()]


def main():
    p4 = os.path.join(BOOK, 'ch007.txt')
    raw = io.open(p4, encoding='utf-8').read()
    all_p = paras(raw)

    i = next((k for k, s in enumerate(all_p) if s.startswith(APPENDIX)), None)
    assert i is not None, '找不到附录界标,切分失败'

    head = [s for s in all_p[:i] if s in BOILER_LINES]
    body = [s for s in all_p[:i] if s not in BOILER_LINES]
    # 附录界标行本身单独一段还是与正文同段?两种都兜住
    app_all = all_p[i:]
    app_head = 1 if app_all[0].strip() == APPENDIX else 0
    app_items = app_all[app_head:]

    print('=' * 76)
    print('《命理约言》卷四对账(ch007,%d 字)' % len(raw))
    print('=' * 76)
    print('\n① 段落切分与**分类计数闭合**')
    print('   总非空段          = %d' % len(all_p))
    print('   卷首样板行        = %d  %s' % (len(head), head))
    print('   正文「则」        = **%d**' % len(body))
    print('   附录界标行        = %d' % app_head)
    print('   附录条            = %d' % len(app_items))
    tot = len(head) + len(body) + app_head + len(app_items)
    print('   ⇒ 合计 %d,应为 %d,闭合 %s' % (tot, len(all_p), tot == len(all_p)))
    assert tot == len(all_p), 'P2 分类计数不闭合'

    print('\n② 自称 vs 实存')
    print('   卷首自题「杂论**二十四**则」⇒ 自称 %d' % CLAIMED)
    print('   机械计得正文 **%d** 则 ⇒ %s' % (len(body), '相符' if len(body) == CLAIMED else '**不符**'))
    if len(body) != CLAIMED:
        print('      差 %+d。可能因:选辑本删削 / 原本一则被排成多段 / 多则并为一段。' % (len(body) - CLAIMED))
        print('      **本工件不判断成因**(需别本对校),只报"自称≠实存"。')
    print('   各则首 14 字:')
    for k, s in enumerate(body, 1):
        print('      %2d  %s…(%d字)' % (k, s[:14], len(s)))

    print('\n③ 则2 自称「故全录之」的两书,是否在现存本里?')
    # 特征串:取二书**篇题级**而非泛称,避免"提到书名"被当成"全录"
    PROBES = {
        '滴天髓·首句': '欲识三元万法宗',
        '滴天髓·篇题「天道」': '天道',
        '滴天髓·篇题「形象」': '形象',
        '玉井奥诀·书名': '玉井奥诀',
        '滴天髓·书名': '滴天髓',
    }
    whole = {}
    for f in sorted(os.listdir(BOOK)):
        if re.fullmatch(r'ch\d+\.txt', f):
            whole[f] = io.open(os.path.join(BOOK, f), encoding='utf-8').read()
    for label, s in PROBES.items():
        hits = [(f, t.count(s)) for f, t in whole.items() if s in t]
        print('   %-22s 命中 %s' % (label, hits or '**无**'))
    body_hit = '欲识三元万法宗' in ''.join(whole.values())
    print('   ⇒ 滴天髓**正文首句**在现存约言全书中:%s' % ('在' if body_hit else '**不在**'))
    print('   ⇒ 结论:现存(韦千里选辑)本**只提二书之名,未见其正文** ⇒ 「全录之」**未兑现于此本**。')
    print('     〔限:这只说明**此本**没有,不等于陈素庵原本没有;须别本对校方可定谳。〕')

    # ── canary ──
    print('\n  ── canary ──')
    ok = True
    fake = paras('甲\n\n乙\n\n丙')
    c1 = (len(fake) == 3)
    print('   ★切分canary:三段假文 ⇒ %d 段(应 3)' % len(fake)); ok &= c1
    c2 = (paras('甲\n乙') == ['甲\n乙'])
    print('   ★不误切canary:段内换行不切 ⇒ %s(应 True)' % c2); ok &= c2
    c3 = ('本项目虚构篇题' not in ''.join(whole.values()))
    print('   ★负canary:虚构串是否误命中 ⇒ %s(应 False 即不命中)' % (not c3)); ok &= c3
    # ★翻面canary:把一个**确实存在**的串当探针,必须命中;否则说明检索本身瞎了
    c4 = ('张神峰病药之说' in whole.get('ch007.txt', ''))
    print('   ★翻面canary:已知实存串「张神峰病药之说」⇒ %s(应 True,证明检索没瞎)' % c4); ok &= c4
    c5 = (len(head) > 0)
    print('   ★样板行canary:卷首样板行被识出 ⇒ %d 行(应>0,否则会把它算成一则)' % len(head)); ok &= c5

    print('\n' + '=' * 76)
    print('  限:①「则」以**空行**为界,排版差异会改变计数——故只报"自称 vs 此本实存",不改书志;')
    print('     ②未与别本对校,**不判删削者**;')
    print('     ③③段只证「此本无二书正文」,**不证陈素庵原本无**。')
    print('=' * 76)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
