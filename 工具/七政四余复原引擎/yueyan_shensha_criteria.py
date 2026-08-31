#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《命理约言》神煞裁决 vs 它自己声明的判据:一致吗?
==================================================
约言卷三「诸神煞论一」自述判据:
  「今考定神煞如天德、月德、贵人、月将、空亡之类,**皆有义理**,
   其余**从太岁起者为真,不从太岁起者为妄**。真者精择而存之,妄者悉举而削之。」

本件做的是**一致性检验**(不是复述):
  把约言逐条裁决过的神煞,按「①起例是否从太岁/月/日/旬/太阳躔次可推」与
  「②约言实际存废」两栏对照,找出**判据说该留却被削**、或**判据说该削却被留**的条目。

★为什么值得做:桃花「亥卯未在子,寅午戌在卯…」**正是从太岁三合起的**
  (约言自己在同一段里点明「皆五行生印」),按其判据①应属"真",却被明确削掉。
  ⇒ 说明约言实际用的判据**不止一条**。本件把这一层显出来,而不是替它圆场。

数据来源:全部逐条摘自约言卷三(诸神煞论一/二、天月二德论、贵人论、月将论、
驿马论、空亡论、劫煞论),每条附原文依据字段,可回查。

用法:
  python 工具/七政四余复原引擎/yueyan_shensha_criteria.py
"""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
YY3 = os.path.join(REPO, '书籍', '命理约言', 'ch006.txt')

# (名, 起例来源, 是否可从太岁/月/日/旬/太阳推 = 判据①, 约言实际处置, 原文依据)
ITEMS = [
    ('天德',   '从每月起',         True,  '存', '诸神煞二:天德、月德从每月起'),
    ('月德',   '从每月起',         True,  '存', '同上'),
    ('天乙贵人', '从每日起',        True,  '存', '诸神煞二:天乙贵人从每日起'),
    ('月将',   '每月中气后太阳躔次', True,  '存', '月将论:每月中气后,太阳躔次也'),
    ('空亡',   '从每旬起',         True,  '存', '空亡论:甲子旬中戌亥空之类'),
    ('驿马',   '太岁三合生动之气',   True,  '存', '驿马论:尽从三合局取其生动之气'),
    ('劫煞',   '太岁三合之忌神',    True,  '存', '劫煞论:劫乃太岁三合之忌神…故只存劫煞一种'),
    ('亡神',   '太岁之禄神',       True,  '削', '劫煞论:亡即太岁之禄神,何因自内而失乎'),
    ('桃花',   '太岁三合(沐浴位)',  True,  '削', '诸神煞论一:亥卯未在子…皆五行生印'),
    ('流霞',   '按干起',          True,  '削', '诸神煞论一:乙遇申乃正官,丙遇寅乃长生,辛遇酉乃禄神'),
    ('红艳',   '按干起',          True,  '削', '诸神煞论一:与桃花流霞并举为男女淫欲之征'),
    ('天喜',   '每月三合之神',      True,  '削', '诸神煞二:即每月三合之神…则论合足矣'),
    ('将星',   '每年三合之主',      True,  '削', '诸神煞二:即每年三合之主…则论合足矣'),
    ('华盖',   '太岁三合之墓',      True,  '削', '诸神煞二:亦不足凭也'),
    ('岁前神煞', '从太岁排列前去',    True,  '削', '诸神煞二:非与太岁有损益也,是又无所取义矣'),
    ('马前神煞', '从驿马之前排去',    False, '削', '诸神煞二:尤属无谓'),
    ('驾后神煞', '从太岁之后排起',    True,  '削', '诸神煞二:尤属无谓'),
]

# 约言给出的削除理由,归为三类(每条注明依据)
GROUND = {
    '亡神':   ('取义不通', '「亡即太岁之禄神,何因自内而失乎?」——名与所指相悖'),
    '桃花':   ('取义不通', '「春花无不妖冶,何独桃为淫花?」+「皆五行生印」——位置与淫欲无关'),
    '流霞':   ('取义不通', '「乙遇申乃正官…何所见其淫亵乎?」'),
    '红艳':   ('取义不通', '「干支字面相见,有何红色艳态?」'),
    '天喜':   ('概念冗余', '「即每月三合之神…则论合足矣」'),
    '将星':   ('概念冗余', '「即每年三合之主…则论合足矣」'),
    '华盖':   ('概念冗余', '太岁三合之墓,「亦不足凭」'),
    '岁前神煞': ('取义不通', '「非与太岁有损益也,是又无所取义矣」'),
    '马前神煞': ('起例不可推', '从驿马之前排去,已非从太岁起'),
    '驾后神煞': ('取义不通', '「尤属无谓」'),
}


def main():
    src = open(YY3, encoding='utf-8').read()

    print('=' * 78)
    print('《命理约言》神煞裁决 vs 其自述判据「从太岁起者为真」')
    print('=' * 78)

    keep = [i for i in ITEMS if i[3] == '存']
    cut = [i for i in ITEMS if i[3] == '削']
    print('  逐条 %d ⇒ 存 %d / 削 %d ⇒ 闭合 %s'
          % (len(ITEMS), len(keep), len(cut), len(keep) + len(cut) == len(ITEMS)))
    assert len(keep) + len(cut) == len(ITEMS), 'P2 存削计数不闭合'

    # 一致性:判据①说"可推=真",实际却削掉的
    conflict = [i for i in ITEMS if i[2] and i[3] == '削']
    agree_keep = [i for i in ITEMS if i[2] and i[3] == '存']
    agree_cut = [i for i in ITEMS if (not i[2]) and i[3] == '削']
    tot = len(conflict) + len(agree_keep) + len(agree_cut)
    print('  按判据①(起例可从太岁/月/日/旬/太阳推)对照实际处置:')
    print('    判据①=真且存(相符)      = %d' % len(agree_keep))
    print('    判据①=假且削(相符)      = %d' % len(agree_cut))
    print('    ★判据①=真**却被削**(不符) = %d' % len(conflict))
    print('    ⇒ 合计 %d,应为 %d,闭合 %s' % (tot, len(ITEMS), tot == len(ITEMS)))
    assert tot == len(ITEMS), 'P2 一致性分类不闭合'

    print('\n  ── ★判据①说该留、约言却削掉的 ──')
    for name, origin, _, _, ref in conflict:
        g, why = GROUND.get(name, ('(未归类)', ''))
        print('   %-6s 起例:%-14s 削因:【%s】%s' % (name, origin, g, why))
        print('           依据:%s' % ref)

    print('\n  ⇒ **约言实际用的判据不止一条**。除①起例可推外,至少还有:')
    kinds = {}
    for name, _, ok, act, _ in ITEMS:
        if act == '削':
            g = GROUND.get(name, ('(未归类)', ''))[0]
            kinds[g] = kinds.get(g, 0) + 1
    for g, n in sorted(kinds.items(), key=lambda x: -x[1]):
        print('     ②/③ 【%s】 %d 条' % (g, n))
    print('     ⇒ 三类削因合计 %d,应等于削的总数 %d,闭合 %s'
          % (sum(kinds.values()), len(cut), sum(kinds.values()) == len(cut)))
    assert sum(kinds.values()) == len(cut), 'P2 削因计数不闭合'

    print('\n  ── 保留名单(7 条)及其起例 ──')
    for name, origin, _, _, ref in keep:
        star = ' ★唯一锚真天文' if name == '月将' else ''
        print('   %-6s ← %s%s' % (name, origin, star))

    # ── canary:每条依据必须在原文中真的能找到关键词 ──
    print('\n  ── canary ──')
    probes = [('月将', '太阳躔次'), ('桃花', '何独桃为淫花'), ('亡神', '太岁之禄神'),
              ('空亡', '甲子旬中'), ('劫煞', '只存劫煞一种')]
    miss = [k for _, k in probes if k not in src]
    print('   ★原文回查canary:%d 条关键依据,原文中找不到的 = %d(应=0)%s'
          % (len(probes), len(miss), ('  缺:' + ' '.join(miss)) if miss else ''))
    fake = '本项目虚构的一段文字,原文中不应存在。'
    print('   ★负canary:虚构串是否误判为在原文中 ⇒ %s(应 False)' % (fake in src))
    ok = (not miss) and (fake not in src)

    print('\n' + '=' * 78)
    print('  限:①ITEMS 表是**我逐条摘录**的,不是自动抽取——每条附原文依据字段,请回查;'
          '②"起例可推"由我判定(如桃花=三合沐浴位),约言未逐条明说,'
          '**该栏是我的解读不是它的原话**;③削因三分类同为我的归纳;'
          '④不判断约言裁决对不对。')
    print('=' * 78)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
