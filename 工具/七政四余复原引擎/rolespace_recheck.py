#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
角色空间复核 rolespace_recheck (2026-08-12, Claude-A)
=====================================================
一〇〇续末尾我提了一条"值得追"的线索:**角色空间在 k=1..6 恒为 120,
高于两端(12 与 10)** ⇒ 疑似"并存态符号更繁"。**追之前先验,发现是假象。**

★假象来源:一〇〇续的角色空间枚举写成
      for p in PLANETS: v[p] = (combo * 30.0) % 360
  ——**把七曜全设成同一个黄经**,位置侧因此只贡献 12 种,而不是 12^7。
  于是 k=0 得 12、k=1..6 得 10×12=120、k=7 得 10,看上去"中间更繁"。
  **那个 120 = 10 × 12,是我枚举退化的产物,不是系统性质。**

本文件用**独立位置**重测,并给解析值对照。
"""
import random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from partial_keyswap_gradient import make_mixed, PLANETS
from dof_compression_ladder import BASE


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    print('=' * 78)
    print('角色空间复核:修掉「七曜全设同一黄经」的退化枚举')
    print('=' * 78)
    print('  %-6s %18s %18s %12s' % ('k', '退化枚举(旧·错)', '解析正确值', '抽样(6万)'))
    print('  ' + '-' * 62)
    rows = []
    for k in range(8):
        fn = make_mixed(k)
        old = set()
        for yi in range(10):
            for c in range(12):
                v = dict(BASE); v['yearidx'] = BASE['yearidx'] + yi
                for p in PLANETS:
                    v[p] = c * 30.0
                old.add(fn(v))
        ana = (10 if k > 0 else 1) * (12 ** (7 - k))
        rng = random.Random(0); s = set()
        for _ in range(60000):
            v = dict(BASE); v['yearidx'] = BASE['yearidx'] + rng.randrange(10)
            for p in PLANETS:
                v[p] = rng.randrange(12) * 30.0
            s.add(fn(v))
        rows.append((k, len(old), ana, len(s)))
        print('  k=%-4d %18d %18d %12d' % (k, len(old), ana, len(s)))
    print()
    print('  〔抽样列在 k 小时**远低于解析值**,因为 6 万次抽不满 3583 万个组合 ——')
    print('   这是抽样上限,不是系统性质;解析值才是正确读数。〕')
    print()
    print('=' * 78)
    print('  ★结论:解析角色空间随 k **单调递减**(12^7=%d → 10),' % (12 ** 7))
    print('    **并非**"并存态更繁"。旧表的 120 = 10×12 纯是退化枚举的产物。')
    print('  ⇒ **撤回**一〇〇续末尾提出的"角色空间 k=1..6 恒 120 > 两端"这条待追线索;')
    print('    它**不能**用作"丢天文补计数"的证据。')
    mono = all(rows[i][2] > rows[i + 1][2] for i in range(7))
    print('  ⇒ 单调递减自检:%s' % ('✓ 通过' if mono else '✗ 不单调'))


if __name__ == '__main__':
    main()
