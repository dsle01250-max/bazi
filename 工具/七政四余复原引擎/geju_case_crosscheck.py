#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
格局层命例对账:《子平真诠》的命例有多少来自《渊海子平》?异文几处?
================================================================
起因(2026-08-27 蒸馏格局层):渊海 ch100(内十八格·正官)与真诠 ch034(论正官)
出现**同名命例**(薛相公/金状元/范太傅),且**薛相公年柱两书不同**(渊海 甲子 / 真诠 甲申)。
手数不算数,故建机械件。

做什么(只做这一件事):
  从两书的格局层章节抽出「人名 + 四柱」记录,按**人名**匹配,把真诠的每条命例
  三分为:同名同柱 / 同名异柱(异文) / 渊海无此名。三类计数必须闭合到真诠总数(P2)。

不做什么:
  · 不判断哪一本是对的(版本学问题,须影印本,本语料答不了);
  · 不做柱面相似度模糊匹配(只做人名精确匹配 + 四柱精确比对);
  · 不推断命例真伪或人物身份。

范围:
  渊海子平(全本) ch079-145(十神格论 + 内外十八格 + 六亲总论)
  子平真诠      ch034-051(八格 × 论/取运 + 杂格)

用法:
  python 工具/七政四余复原引擎/geju_case_crosscheck.py            # 报表
  python 工具/七政四余复原引擎/geju_case_crosscheck.py --dump      # 附逐条清单
"""
import argparse
import os
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding='utf-8')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
BOOKS = os.path.join(REPO, '书籍')

GAN = '甲乙丙丁戊己庚辛壬癸'
ZHI = '子丑寅卯辰巳午未申酉戌亥'
PILLAR = '[%s][%s]' % (GAN, ZHI)
# 四柱:柱 + 3×(分隔 + 柱);分隔容 空格/、/,/，
QUAD = re.compile('(%s)(?:[ 、，,]{1,2}(%s)){3}' % (PILLAR, PILLAR))
QUAD_ALL = re.compile('(?:%s)(?:[ 、，,]{1,2}(?:%s)){3}' % (PILLAR, PILLAR))

# 人名:姓(1-2字) + 身份词;涵盖两书出现的称谓
TITLE = ('丞相|相公|参政|参国|尚书|侍郎|知府|知县|状元|榜眼|会元|太傅|御史|寺丞|'
         '都统|统制|提台|节度使|平章|总兵|监薄|监簿|内阁|阁老|少师|同知|待郎|'
         '都督|国公|贵妃|太仆|龙图|学士|指挥|经历|布政|按察|巡抚|通判|县丞|主事')
NAME = '[一-鿿]{1,2}(?:%s)' % TITLE
# ★两书写法不同,必须分别锚定,不能用"就近取名"启发式:
#   渊海式(名在前):  「王知府，乙未 乙酉 甲子 丙寅」
#   真诠式(名在前):  「如薛相公命，甲申、壬申、乙巳，戊寅」
#   真诠式(名在后):  「丁未、癸卯、癸亥、癸丑，梁丞相之命是也」  ← 就近取前会张冠李戴
PRE_RE = re.compile('(%s)(?:之命|命)?[，,：:]\\s*$' % NAME)
POST_RE = re.compile('^[，,、。；;]?\\s*(%s)(?:之命|命)' % NAME)


# ★姓前虚词:真诠写「**如**薛相公命」,渊海写「薛相公，」。不剥掉「如」,
#   同一个人在两书就成了两个名字,「渊海无此名」会被虚高。首版即栽在这里
#   (抽取器 canary 连报两轮红灯才逼出来)。
PARTICLES = set('如若又是有而则至更其以为与此观看及命乃故盖即或亦皆之也者')
TITLE_RE = re.compile('(?:%s)$' % TITLE)


def norm(name):
    """归一人名:剥姓前虚词 + 去形近异体,便于跨书匹配。"""
    n = unicodedata.normalize('NFKC', name)
    for a, b in (('待郎', '侍郎'), ('监薄', '监簿')):
        n = n.replace(a, b)
    m = TITLE_RE.search(n)
    if m:                                   # 切出职衔,只在姓那一段剥虚词
        surname, title = n[:m.start()], m.group()
        while surname and surname[0] in PARTICLES:
            surname = surname[1:]
        n = surname + title
    return n


def extract(path, window=14):
    """抽 (人名, 四柱tuple, 出处章)。名须**紧贴**四柱(前或后),否则不认。

    紧贴锚定的理由:格局章里命例连排,松散的"就近取名"会把上一条的名字
    安到下一条头上(首版即因此把谢阁老的柱记成梁丞相的)。宁可漏,不可错配。
    """
    out = []
    text = open(path, encoding='utf-8').read()
    ch = os.path.basename(path).replace('.txt', '')
    for m in QUAD_ALL.finditer(text):
        quad = tuple(re.findall(PILLAR, m.group()))
        if len(quad) != 4:
            continue
        before = text[max(0, m.start() - window):m.start()]
        after = text[m.end():m.end() + window]
        mb = PRE_RE.search(before)
        ma = POST_RE.search(after)
        name = ma.group(1) if ma else (mb.group(1) if mb else None)
        if name:
            out.append((norm(name), quad, ch))
    return out


def collect(book_dir, lo, hi):
    recs = []
    for i in range(lo, hi + 1):
        p = os.path.join(BOOKS, book_dir, 'ch%03d.txt' % i)
        if os.path.exists(p):
            recs.extend(extract(p))
    return recs


def compare(zhen, yuan):
    """真诠每条 → 同名同柱 / 同名异柱 / 渊海无此名。返回三个列表(必闭合)。"""
    ybyname = {}
    for name, quad, ch in yuan:
        ybyname.setdefault(name, []).append((quad, ch))
    same, variant, absent = [], [], []
    for name, quad, ch in zhen:
        if name not in ybyname:
            absent.append((name, quad, ch))
        elif any(q == quad for q, _ in ybyname[name]):
            same.append((name, quad, ch))
        else:
            variant.append((name, quad, ch, ybyname[name]))
    return same, variant, absent


def canary():
    """翻面 canary:检测器必须抓到人造异文,且不误报人造同文。"""
    y = [('张丞相', ('甲子', '乙丑', '丙寅', '丁卯'), 'chX'),
         ('李尚书', ('戊辰', '己巳', '庚午', '辛未'), 'chX')]
    z_var = [('张丞相', ('甲申', '乙丑', '丙寅', '丁卯'), 'chY')]   # 年柱不同 ⇒ 应判异文
    z_same = [('李尚书', ('戊辰', '己巳', '庚午', '辛未'), 'chY')]  # 全同 ⇒ 应判同文
    z_abs = [('王御史', ('壬申', '癸酉', '甲戌', '乙亥'), 'chY')]   # 渊海无 ⇒ 应判缺
    a = compare(z_var, y)
    b = compare(z_same, y)
    c = compare(z_abs, y)
    ok = (len(a[1]) == 1 and len(a[0]) == 0 and
          len(b[0]) == 1 and len(b[1]) == 0 and
          len(c[2]) == 1)
    print('  ★翻面canary:人造异文⇒判异文 %s / 人造同文⇒判同文 %s / 渊海无⇒判缺 %s'
          % (len(a[1]) == 1, len(b[0]) == 1, len(c[2]) == 1))
    # 抽取器 canary:一条真实已知记录必须被抽到
    probe = extract(os.path.join(BOOKS, '子平真诠', 'ch034.txt'))
    hit = [r for r in probe if r[0] == '薛相公']
    print('  ★抽取器canary:真诠 ch034「薛相公」被抽到 %s(应 True),柱=%s'
          % (bool(hit), hit[0][1] if hit else None))
    return ok and bool(hit)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dump', action='store_true', help='附逐条清单')
    a = ap.parse_args()

    yuan = collect('渊海子平（全本）', 79, 145)
    yuan_all = collect('渊海子平（全本）', 1, 277)     # ★全书,防"不在格局层"被读成"不在渊海"
    zhen = collect('子平真诠', 34, 51)

    print('=' * 74)
    print('格局层命例对账  渊海子平 ch079-145  ×  子平真诠 ch034-051')
    print('=' * 74)
    print('  抽取:渊海格局层 %d 条 / 渊海全书 %d 条 / 真诠 %d 条(均指带人名的)'
          % (len(yuan), len(yuan_all), len(zhen)))

    same, variant, absent = compare(zhen, yuan)
    tot = len(same) + len(variant) + len(absent)
    print('\n  ── 真诠每条命例 vs 渊海 ──')
    print('   同名同柱(直接沿用)      = %d' % len(same))
    print('   同名异柱(★异文)        = %d' % len(variant))
    print('   渊海无此名              = %d' % len(absent))
    print('   ── 合计 %d,真诠总数 %d ⇒ 闭合 %s' % (tot, len(zhen), tot == len(zhen)))
    assert tot == len(zhen), 'P2 分类计数不闭合'

    # ★同名异柱要再分两类:差 1-2 柱=疑异文(同一命例的传抄差);
    #   四柱全不同=疑**异人同衔**(两书各写各的"某侍郎")。混着报=把巧合算成发现。
    def mindiff(quad, ylist):
        return min(sum(1 for i in range(4) if q[i] != quad[i]) for q, _ in ylist)

    var_text = [v for v in variant if mindiff(v[1], v[3]) <= 2]
    var_person = [v for v in variant if mindiff(v[1], v[3]) >= 3]
    print('     其中 差≤2柱(疑异文) = %d / 差≥3柱(疑异人同衔) = %d ⇒ 闭合 %s'
          % (len(var_text), len(var_person),
             len(var_text) + len(var_person) == len(variant)))
    assert len(var_text) + len(var_person) == len(variant), 'P2 异文子分类不闭合'

    for title, group in (('★★疑异文(差≤2柱,同一命例的传抄差)★★', var_text),
                         ('疑异人同衔(四柱全不同,不作异文计)', var_person)):
        if not group:
            continue
        print('\n  ' + title)
        for name, quad, ch, ylist in group:
            print('   %s' % name)
            print('     真诠 %s: %s' % (ch, ' '.join(quad)))
            for q, ych in ylist:
                diff = [i for i in range(4) if q[i] != quad[i]]
                pos = ''.join('年月日时'[i] for i in diff)
                print('     渊海 %s: %s   ← 差【%s】柱' % (ych, ' '.join(q), pos))

    if a.dump:
        print('\n  ── 同名同柱清单 ──')
        for name, quad, ch in same:
            print('   %-8s %s  (真诠 %s)' % (name, ' '.join(quad), ch))
        print('\n  ── 渊海无此名清单 ──')
        for name, quad, ch in absent:
            print('   %-8s %s  (真诠 %s)' % (name, ' '.join(quad), ch))

    # ★把对照面扩到渊海全书:上面的"渊海无此名"只等于"不在格局层"。
    s2, v2, a2 = compare(zhen, yuan_all)
    print('\n  ── 同一批真诠命例 vs 渊海【全书 277 章】 ──')
    print('   同名同柱 = %d / 同名异柱 = %d / 全书亦无此名 = %d ⇒ 闭合 %s'
          % (len(s2), len(v2), len(a2), len(s2) + len(v2) + len(a2) == len(zhen)))
    assert len(s2) + len(v2) + len(a2) == len(zhen), 'P2 全书口径不闭合'
    print('   ⇒ 共享人名 %d/%d;**真诠格局层命例的多数(%d/%d)在渊海全书中查无此名**'
          % (len(s2) + len(v2), len(zhen), len(a2), len(zhen)))

    print('\n  ── canary ──')
    ok = canary()
    print('\n' + '=' * 74)
    print('  限:①只做人名精确匹配,同名异人/异名同人抓不到;'
          '②只覆盖两书格局层章节;③**不判哪本对**(版本学须影印本,本语料答不了)。')
    print('=' * 74)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
