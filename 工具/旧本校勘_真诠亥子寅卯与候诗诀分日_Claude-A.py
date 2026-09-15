# -*- coding: utf-8 -*-
"""两处异文校勘机械件  作者 Claude-A 2026-09-15(二〇五续)
一、《子平真诠》ch009:9「得三比肩，不如得一长生禄刃，如甲逢亥子寅卯之类」三见证:
    W1 仓库 epub 电子本;W2 徐乐吾评注会话抓取转录本(与 W1 同系);W3《命理探原》ch163:5 转引。
    检验:W3 是否无「子」;「长生禄刃」三名对甲是否恰为亥寅卯;删去「甲子」判例后二〇二续三种根判据的计数
二、各月候诗诀分日注两见证:K=《渊海子平（全本）》ch198–209 眉批(电子本);S=《星平会海》下册公开影印 印刷页459–465(物理页90–96,现代排印本)。
    检验:逐月异同、季月余气与库日数、墓库成员、卦名成员、R36「孟5+5+20」是否见于任一本
"""
import sys, importlib.util, os

HERE = os.path.dirname(os.path.abspath(__file__))

# ── 一 ──
W = {
    'W1': '得三比肩，不如得一长生禄刃，如甲逢亥子寅卯之类',
    'W2': '得三比肩，不如得一长生禄刃，如甲逢亥子寅卯之类',
    'W3': '得三比肩，不如得一长生禄刃，如甲逢亥寅卯之类',
}
Z = '子丑寅卯辰巳午未申酉戌亥'

def branches(s):
    seg = s[s.index('甲逢') + 2:s.index('之类')]
    return [c for c in seg if c in Z]

def section1():
    b = {k: branches(v) for k, v in W.items()}
    # 甲:长生亥、禄寅、刃卯(帝旺)
    names = {'长生': '亥', '禄': '寅', '刃': '卯'}
    li_xiao = sorted(names.values(), key=Z.index)
    spec = importlib.util.spec_from_file_location('xql', os.path.join(HERE, '显潜令簇核对_Claude-A.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    shen12 = [(k, v) for k, v in m.SHEN if k != '甲子']
    xu12 = {k: v for k, v in m.XU.items() if k != '甲子'}
    res = {}
    for name, f in m.P.items():
        res[name] = (sum(f(k[0], k[1]) == v for k, v in shen12), [k for k, v in shen12 if f(k[0], k[1]) != v],
                     sum(f(k[0], k[1]) == v for k, v in xu12.items()))
    print('一、各见证所列支:', b, '| 长生禄刃对甲:', li_xiao)
    for k, v in res.items():
        print('   去甲子后 %s:沈正文 %d/12 失配%s | 徐注读法 %d/12' % (k, v[0], v[1], v[2]))
    return (sorted(b['W3'], key=Z.index) == li_xiao and b['W1'] == ['亥', '子', '寅', '卯'] and b['W1'] == b['W2']
            and res['P1藏干'][:2] == (10, ['乙午', '丁酉']) and res['P2五行层'][2] == 12
            and res['P3十干层'][:2] == (10, ['乙戌', '丁丑']))

# ── 二 ──
K = {'寅': {'甲': 22, '艮土': 3, '丁丙火': 5}, '卯': None, '辰': {'戊': 18, '癸': 5, '乙': 7},
     '巳': {'丙': 22, '庚': 5, '戊': 3}, '午': {'丁': 22, '丙': 7}, '未': {'己': 18, '丁': 7, '乙': 5},
     '申': {'庚': 22, '壬': 5, '戊': 2}, '酉': {'辛': 23, '庚': 7}, '戌': {'戊': 18, '辛': 7, '丙': 5},
     '亥': {'乾金': 3, '甲': 6, '壬': 21}, '子': {'壬': 7, '癸': 23}, '丑': {'癸': 5, '辛': 7, '己': 18}}
# S 照录影印字(现代标点把日数误属下一成员,如「丙火旺，廿二日庚金，主五日癸水三日」,此处按日数属前成员读)
S = {'寅': {'甲': 22, '丙': 5},                      # 「正月甲木旺，廿二日丙火，主五日木火为用神……赖艮土以资生」
     '卯': None,                                     # 注无日数
     '辰': None,                                     # 「三月水土墓库之地。用金者喜有土」
     '巳': {'丙': 22, '庚': 5, '癸': 3},             # 「巳宫丙火旺，廿二日庚金，主五日癸水三日」
     '午': {'丁': 22, '丙': 7},                      # 「五月丁火旺廿二日，丙火旺七日」
     '未': {'己': 18, '丁': 10, '癸库': 5},          # 「己土旺十八日，丁火一十日，癸库五日」
     '申': {'庚': 22, '壬': 5, '坤土': 2},           # 「庚金旺廿二日，壬水五日，坤土二日」
     '酉': {'辛': 22, '庚': 7, '丁己生': 10},        # 「辛金旺廿二日，庚金七日，丁己生十日」
     '戌': {'戊': 18, '辛': 7, '丙': 5},             # 「戊土旺十八日，辛金七日，丙火库五日」
     '亥': {'壬': 22, '乾金': 3, '甲': 5},           # 「壬水旺廿二日，乾金三日，甲木生五日」
     '子': {'癸': 23, '壬': 7},                      # 「癸水旺廿三日，壬水七日」
     '丑': {'己': 18, '癸': 7, '辛': 5}}             # 「己土旺十八日，癸水七日，辛金库五日」
G = '甲乙丙丁戊己庚辛壬癸'; EL = ['木', '火', '土', '金', '水']
def elem(x):
    return EL[G.index(x[0]) // 2] if x[0] in G and len(x) <= 2 else None
YU = {'辰': '木', '未': '火', '戌': '金', '丑': '水'}; KU = {'辰': '水', '未': '木', '戌': '火', '丑': '金'}

def section2():
    same = [b for b in Z if K[b] == S[b]]
    both_none = [b for b in Z if K[b] is None and S[b] is None]
    diff = [b for b in Z if b not in same]
    sums = {w: {b: (sum(t[b].values()) if t[b] else None) for b in Z} for w, t in (('K', K), ('S', S))}
    def role(t, b):
        if not t[b]:
            return None
        yu = [n for g, n in t[b].items() if elem(g) == YU[b]]
        ku = [(g, n) for g, n in t[b].items() if elem(g) == KU[b]]
        return (yu[0] if yu else None, ku[0] if ku else None)
    roles = {w: {b: role(t, b) for b in '辰未戌丑'} for w, t in (('K', K), ('S', S))}
    gua = {w: sorted({b + g for b in Z if t[b] for g in t[b] if g[:1] in '乾坤艮巽'}, key=lambda s: Z.index(s[0]))
           for w, t in (('K', K), ('S', S))}
    meng = {w: [b for b in '寅巳申亥' if t[b] and sorted(t[b].values()) == [5, 5, 20]] for w, t in (('K', K), ('S', S))}
    print('二、两本全同:', same, '| 两本皆无日数:', both_none, '| 有异:', diff)
    print('   合计 K:', sums['K']); print('   合计 S:', sums['S'])
    print('   季月(余气日数,库成员与日数) K:', roles['K']); print('   季月 S:', roles['S'])
    print('   卦名成员:', gua, '| 孟月5+5+20:', meng)
    return (same == ['子', '卯', '午', '戌'] and sums['S']['未'] == 33 and sums['S']['酉'] == 39 and sums['S']['寅'] == 27
            and roles['K']['丑'] == (5, ('辛', 7)) and roles['S']['丑'] == (7, ('辛', 5))
            and roles['S']['未'] == (10, None) and roles['S']['戌'] == roles['K']['戌'] == (7, ('丙', 5))
            and gua == {'K': ['寅艮土', '亥乾金'], 'S': ['申坤土', '亥乾金']} and meng == {'K': [], 'S': []})

# ── 三(二〇七续补) ──  C=CADAL《增補星平會海命學全書》册五(卷六)第24–28页,北大藏古籍扫描(SHA256前缀296770FFCC4F)
# 与 S(据甘肃省图书馆藏本的现代排印)逐月比对;巳宫第三字「生/主」漫漶不计,只比成员与日数
C = dict(S)
C['未'] = {'己': 18, '丁': 11, '癸库': 5}                  # 「己土旺十八日丁火十一日癸庫五日」(S 作「一十日」)

def section3():
    diff = [b for b in Z if C[b] != S[b]]
    ku_c = (C['丑']['癸'], C['丑']['辛'])
    same_as_s = [b for b in ('巳', '申', '酉', '亥', '丑', '寅') if C[b] == S[b]]
    print('三、CADAL 与现代排印 S 相异之月:', diff, '| C 丑月(癸,辛库):', ku_c, '| 巳申酉亥丑寅与 S 同:', same_as_s,
          '| C 未合计:', sum(C['未'].values()))
    return diff == ['未'] and ku_c == (7, 5) and len(same_as_s) == 6 and sum(C['未'].values()) == 34

# ── 四(二〇七续补) ──  《評註淵海子平》卷一(上海文明书局,NLC416-15jh007754-99036,PDF第38–39页)对仓库电子本 ch019/ch020
OLD = {'起月': '其法假如甲己年生寅上起丙寅以正月爲丙寅二月爲丁卯一順數去',
       '起时': '其法以甲己日從子上起甲子至人本生時止'}
NEW = {'起月': '其法假如甲己生，于月上起丙寅，以正月为丙寅、二月丁卯，一顺数去',
       '起时': '其法以甲己日从时上起甲子，至本人生时'}

def section4():
    old_origin = {k: ('寅上' in v) if k == '起月' else ('子上' in v) for k, v in OLD.items()}
    new_origin = {k: ('寅上' in v) if k == '起月' else ('子上' in v) for k, v in NEW.items()}
    print('四、旧本明写原点:', old_origin, '| 电子本明写原点:', new_origin)
    return all(old_origin.values()) and not any(new_origin.values())

# ── 五(二〇八续补) ──  《子平真诠》ch009 两件民国印本对徐注系与探原
# W4=世界書局《秘本子平真詮》(NLC416-11jh010455-35296,PDF22–23,印刷页十三–十四;卷首乾隆四十一年胡焜倬序)
# W5=《淵海子平 子平真詮》合刊之真詮(NLC416-13jh002326-46443,PDF21–22,印刷页八–九)
LOCI = ('主语', '总论', '墓库', '长生禄刃例', '阴长生根', '比劫句')
WIT = {
    'W1徐注系': ('十干', '长生禄旺', '得支中一墓库', '亥子寅卯', '明根', '盖比劫如朋友'),
    'W3探原': ('日干', '长生禄刃', '支中一墓库', '亥寅卯', '有根', '盖得一余气如朋友'),
    'W4世界书局': ('十干', '长生禄刃', '得支中一墓库', '亥寅卯', '有根', '盖比如朋友'),
    'W5合刊本': ('日干', '长生禄刃', '支中一墓库', '亥寅卯', '有根', '盖得一余气如朋友'),
}

def section5():
    no_zi = sorted(k for k, v in WIT.items() if '子' not in v[3])
    w3_eq_w5 = WIT['W3探原'] == WIT['W5合刊本']
    agree_w1 = {k: [LOCI[i] for i in range(len(LOCI)) if v[i] == WIT['W1徐注系'][i]] for k, v in WIT.items() if k != 'W1徐注系'}
    print('五、无「子」见证:', no_zi, '| 探原与合刊本六处全同:', w3_eq_w5, '| 与徐注系相同之处:', agree_w1)
    return no_zi == ['W3探原', 'W4世界书局', 'W5合刊本'] and w3_eq_w5 and agree_w1['W4世界书局'] == ['主语', '墓库']

# ── 六(二〇八续补) ──  O=《評註淵海子平》卷四眉批(NLC416-13jh002326-46442,PDF37–42),与仓库电子本 K、星平会海 S 比对
O = {'寅': {'甲': 22, '艮土': 3, '丁丙火': 5},   # 「正月甲木旺二十二日艮土生三日丁丙火生主五日戊土寄生于寅」
     '卯': None,
     '辰': {'戊': 18, '癸': 5, '乙': 7},          # 「三月水土墓庫之宮戊土十八日癸水五日乙木七日」
     '巳': {'丙': 22, '庚': 5, '巽木': 3},        # 「巳宮丙火旺二十二日庚金生五日巽木三日」
     '午': {'丁': 22, '丙': 7},                   # 「五月丁火旺二十二日丙火旺七日」
     '未': {'己': 18, '丁': 7, '癸': 5},          # 「未宮己土十八日丁火七日癸水五日」
     '申': {'庚': 22, '壬': 5, '坤土': 2},        # 「申宮庚金旺二十二日壬水生五日坤土二日」
     '酉': {'辛': 22, '庚': 7, '丁己生': 1},      # 「八月辛金二十二日辛[庚]金七日丁己生一日」,第二「辛」疑庚之讹
     '戌': {'戊': 18, '辛': 7, '丙': 5},          # 「戊土十八日辛金七日丙火庫五日」
     '亥': {'乾金': 3, '甲': 5, '壬': 22},        # 「十月乾金三日甲木生五日壬水旺二十二日」
     '子': {'壬': 7, '癸': 23},                   # 「壬水七日癸水二十三日」
     '丑': {'癸': 7, '辛': 5, '己': 18}}          # 「丑宮癸水七日辛金庫五日己土十八日」
MENG_GUA = {'寅': '艮', '巳': '巽', '申': '坤', '亥': '乾'}   # 二十四山:丑艮寅、辰巽巳、未坤申、戌乾亥

def section6():
    diff_k = [b for b in Z if O[b] != K[b]]
    sums = {b: (sum(O[b].values()) if O[b] else None) for b in Z}
    ji = {b: (O[b][next(g for g in O[b] if elem(g) == YU[b])], O[b][next(g for g in O[b] if len(g) == 1 and g not in (next(x for x in O[b] if elem(x) == YU[b]),) and elem(g) != '土')]) for b in '辰未戌丑'}
    gua = {b: [g for g in O[b] if g[0] in '乾坤艮巽'] for b in '寅巳申亥'}
    gua_ok = all(len(gua[b]) == 1 and gua[b][0][0] == MENG_GUA[b] for b in gua)
    benqi22 = all(max(O[b].values()) == 22 for b in '寅巳申亥')
    same_s = [b for b in Z if O[b] == S[b]]
    print('六、O 与电子本 K 相异:', diff_k, '| O 合计:', sums)
    print('   O 季月(余气,库)日数:', ji, '| 四孟卦名:', gua, '合二十四山:', gua_ok, '| 四孟本气皆22:', benqi22, '| O 与 S 全同:', same_s)
    return (diff_k == ['丑', '巳', '未', '申', '酉', '亥'] and all(v == (7, 5) for v in ji.values()) and gua_ok and benqi22
            and [b for b, s in sums.items() if s is not None and s != 30] == ['午', '申'] and same_s == ['子', '丑', '卯', '午', '申', '戌', '亥'])

if __name__ == '__main__':
    ok = [section1(), section2(), section3(), section4(), section5(), section6()]
    if not all(ok):
        print('✗ 与备忘记录不符', ok); sys.exit(1)
    print('✓ 与备忘记录一致')
