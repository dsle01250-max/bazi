#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
《命理约言》对虚格的逐格裁决:设论了吗?驳了吗?削了吗?
========================================================
起因(2026-08-27 一四五续 → 本轮复核):
上一轮我只读了约言**卷一**,见「日贵/魁罡/拱禄」零命中,便把约言归为
「收而篇内裁剪」。读**卷三(论四十八篇)**后发现:约言对虚格是**逐格设论**的
(壬骑龙背论/六乙鼠贵论/趋乾趋艮论/干支一气论/金神论/合禄论…),
且多条明写「**故削之**」。**上一轮的归类基于不完整阅读,须复核。**

本件做什么:
  把三书批过的虚格名逐个拿到约言全书(卷一 ch004 + 卷二 ch005 + 卷三 ch006 + 卷四 ch007)里查,
  三分类:**设论并驳(带驳斥词)** / **提及但无驳斥词** / **全书未提及**,计数必须闭合。

驳斥词表是**词面判据**,不是语义理解 —— 故同时打印命中的词与上下文片段,供人工复核。
★这正是本项目「覆盖闸方向盲」的同类风险:词面命中 ≠ 真的在驳。**不得只看计数**。

不做:不判断约言驳得对不对;不推断其动机。

用法:
  python 工具/七政四余复原引擎/yueyan_xuge_verdicts.py
  python 工具/七政四余复原引擎/yueyan_xuge_verdicts.py --show 壬骑龙背
"""
import argparse
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
YY = os.path.join(REPO, '书籍', '命理约言')
VOLS = {'ch004': '卷一 法四十八篇', 'ch005': '卷二 赋二十篇',
        'ch006': '卷三 论四十八篇', 'ch007': '卷四 杂论'}

# 待查虚格名(合并三书所批 + 约言卷三自设论的格),给出来源
TARGETS = [
    ('壬骑龙背', '真诠废(骑龙)/渊海 ch113/神峰 ch032'),
    ('六乙鼠贵', '真诠废(鼠贵)/渊海 ch109/神峰 ch034'),
    ('六阴朝阳', '真诠**保留**(朝阳)/渊海 ch116/神峰 ch035'),
    ('趋乾', '真诠废/渊海 ch123/神峰 ch053'),
    ('趋艮', '神峰 ch052 批并收'),
    ('合禄', '真诠**保留**/渊海 ch110/神峰 ch037'),
    ('刑合', '真诠**保留**/渊海 ch117/神峰 ch036'),
    ('金神', '渊海 ch098/神峰 ch028'),
    ('干支一气', '真诠废/渊海 ch143 天元一气'),
    ('拱禄', '真诠废/渊海 ch118/神峰 ch057'),
    ('拱贵', '真诠废/渊海 ch119/神峰 ch057'),
    ('归禄', '真诠废/渊海 ch115/神峰 ch058'),
    ('日贵', '真诠废/渊海 ch094/神峰 ch050(批并收)'),
    ('日德', '真诠废/渊海 ch095/神峰 ch049(批并收)'),
    ('魁罡', '真诠废/渊海 ch097/神峰 ch051(批并收)'),
    ('两干不杂', '真诠废/渊海 ch140'),
    ('五行俱足', '真诠废(五行具足)/渊海 ch141'),
    ('福德秀气', '渊海 ch092/神峰 ch062 福德格'),
    ('飞天禄马', '渊海 ch066 批并收 ch105'),
    ('倒冲', '渊海 ch066 批并收 ch107'),
    ('井栏叉', '渊海 ch066 批并收 ch114'),
    ('勾陈得位', '神峰 ch006 批并收 ch054'),
    ('三奇', '渊海 ch028/约言卷三设论'),
    ('学堂学馆', '约言卷三设论'),
]

# 驳斥词(词面判据 —— 命中不等于真在驳,须看片段)
REFUTE = ['削之', '并削之', '不通', '无据', '附会', '牵合', '生造', '穿凿',
          '谬', '岂得', '何足取', '杳无一验', '不足取', '妄', '纡曲']


def load():
    txt = {}
    for ch in VOLS:
        p = os.path.join(YY, ch + '.txt')
        if os.path.exists(p):
            txt[ch] = open(p, encoding='utf-8').read()
    return txt


def scan(name, txt, span=420):
    """返回 [(卷, 命中的驳斥词, 片段)]。片段取该名首次出现处的窗口。"""
    out = []
    for ch, t in txt.items():
        if name not in t:
            continue
        i = t.index(name)
        seg = t[i:i + span]
        hits = sorted({w for w in REFUTE if w in seg})
        out.append((ch, hits, seg))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--show', help='打印某格的原文片段')
    a = ap.parse_args()
    txt = load()

    if a.show:
        for ch, hits, seg in scan(a.show, txt, span=900):
            print('〖%s〗命中驳斥词:%s' % (VOLS[ch], ' '.join(hits) or '(无)'))
            print(seg)
            print('-' * 70)
        return 0

    print('=' * 78)
    print('《命理约言》对虚格的逐格裁决(词面判据,须看片段复核)')
    print('=' * 78)
    refuted, mentioned, absent = [], [], []
    for name, src in TARGETS:
        res = scan(name, txt)
        if not res:
            absent.append((name, src))
            continue
        allhits = sorted({w for _, hs, _ in res for w in hs})
        where = [VOLS[ch].split()[0] for ch, _, _ in res]
        if allhits:
            refuted.append((name, src, where, allhits))
        else:
            mentioned.append((name, src, where))

    tot = len(refuted) + len(mentioned) + len(absent)
    print('  待查虚格 %d ⇒ 设论并驳 %d / 提及无驳斥词 %d / 全书未提 %d ⇒ 闭合 %s'
          % (len(TARGETS), len(refuted), len(mentioned), len(absent), tot == len(TARGETS)))
    assert tot == len(TARGETS), 'P2 分类计数不闭合'

    print('\n  ── 设论并驳(带驳斥词)──')
    for name, src, where, hits in refuted:
        print('   ✗驳 %-8s [%s]  驳斥词:%s   〔%s〕'
              % (name, '/'.join(sorted(set(where))), ' '.join(hits), src))
    print('\n  ── 提及但无驳斥词(须人工看是认是驳)──')
    for name, src, where in mentioned:
        print('   ? %-8s [%s]   〔%s〕' % (name, '/'.join(sorted(set(where))), src))
    print('\n  ── 约言全书未提及 ──')
    for name, src in absent:
        print('   · %-8s 〔%s〕' % (name, src))

    # ── canary ──
    print('\n  ── canary ──')
    fake = {'chX': '此处并无任何格名,只是普通文字。'}
    c1 = scan('壬骑龙背', fake)
    print('   ★负canary:在无该词的文本里查 ⇒ 命中 %d(应=0)' % len(c1))
    c2 = scan('壬骑龙背', {'chX': '旧取壬骑龙背格,其说无据,故削之。'})
    ok2 = bool(c2) and '削之' in c2[0][1] and '无据' in c2[0][1]
    print('   ★正canary:注入「无据…故削之」⇒ 抓到驳斥词 %s(应 True)' % ok2)
    c3 = scan('壬骑龙背', {'chX': '壬骑龙背格者,壬辰日辰多是也。'})
    ok3 = bool(c3) and not c3[0][1]
    print('   ★方向canary:注入**中性陈述**(无驳斥词)⇒ 判为"提及无驳斥词" %s(应 True)' % ok3)
    ok = (len(c1) == 0) and ok2 and ok3

    print('\n' + '=' * 78)
    print('  限:①**词面判据**,命中驳斥词≠真的在驳,**必须看片段**(--show <格名>);'
          '②只取该名**首次出现**的窗口,同名多处只看一处;'
          '③"未提及"只对本仓库本约言成立;④不判断约言驳得对不对。')
    print('=' * 78)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
