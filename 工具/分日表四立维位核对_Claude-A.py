# -*- coding: utf-8 -*-
"""分日表的四立「维位」核对  作者 Claude-A 2026-09-15(二〇九续)
问题:四孟月(寅巳申亥)月首是否有一个与《淮南子》四维(報德/常羊/背陽/蹄通=立春/立夏/立秋/立冬)同位的成分;
各表用什么名目记它;这条读法与「土长生两路线」(《考原》ch004:139 土长生申、寄生寅)能否区分。
一、各表孟月成员与所记名目(O 渊海卷四眉批旧本、J 渊海 ch061 节气歌、Q 渊海 ch077 注寅月例、藏干通行表)
二、O 寅月同句「艮土生三日」有日数、「戊土寄生于寅」无日数:维位成分与土寄生是否被分开记
三、Q 寅月「艮土余气七日半、丙火寄生七日半、甲木正令十五日」与 J 寅月「戊七、丙七、甲十六」逐段对应(半日取整)
四、两种解释的预言对照:土长生路线(火土:寅巳/水土:申亥)生不出非土成员;维卦读法要求四孟各一
"""
import sys

GUA = {'寅': ('艮', '土'), '巳': ('巽', '木'), '申': ('坤', '土'), '亥': ('乾', '金')}   # 后天:丑艮寅、辰巽巳、未坤申、戌乾亥
HUAINAN = {'寅': '報德之維→立春', '巳': '常羊之維→立夏', '申': '背陽之維→立秋', '亥': '蹄通之維→立冬'}  # ch005:641

# O:《評註淵海子平》卷四眉批(NLC416-13jh002326-46442 PDF37–42);成员照录,次序为眉批行文次序,不表时间
O = {'寅': [('甲', 22), ('艮土', 3), ('丁丙火', 5)], '巳': [('丙', 22), ('庚', 5), ('巽木', 3)],
     '申': [('庚', 22), ('壬', 5), ('坤土', 2)], '亥': [('乾金', 3), ('甲', 5), ('壬', 22)]}
O_YIN_SENTENCE = '正月甲木旺二十二日艮土生三日丁丙火生主五日戊土寄生于寅'
# J:ch061 节气歌,歌句自带先后(「寅宫戊丙各七朝，十六甲木」「初夏九日生庚金，十六丙火五戊时」「孟秋己七戊三朝，三壬十七庚金」「亥宫七戊五日甲，余皆壬旺」)
J = {'寅': [('戊', 7), ('丙', 7), ('甲', 16)], '巳': [('庚', 9), ('丙', 16), ('戊', 5)],
     '申': [('己', 7), ('戊', 3), ('壬', 3), ('庚', 17)], '亥': [('戊', 7), ('甲', 5), ('壬', 18)]}
# Q:ch077:7「如寅中有艮土余气七日半，丙火寄生又七日半，甲木正令共十五日」
Q_YIN = [('艮土余气', 7.5), ('丙火寄生', 7.5), ('甲木正令', 15)]
CANG = {'寅': '甲丙戊', '巳': '丙戊庚', '申': '庚壬戊', '亥': '壬甲'}
TU = set('戊己')

def section1():
    o_gua = {b: [m for m, _ in O[b] if m[0] == GUA[b][0] and m[1:] == GUA[b][1]] for b in O}
    j_tu = {b: [(m, d) for m, d in J[b] if m in TU] for b in J}
    j_first_tu = [b for b in J if J[b][0][0] in TU]
    cang_tu = [b for b in CANG if set(CANG[b]) & TU]
    print('一、O 各孟月卦名成员:', o_gua)
    print('   J 各孟月土成员:', j_tu, '| 歌句居首为土:', j_first_tu, '| 藏干含土之孟:', cang_tu)
    print('   四维同位(淮南 ch005:641):', HUAINAN)
    return (all(len(v) == 1 for v in o_gua.values()) and all(j_tu[b] for b in J)
            and j_first_tu == ['寅', '申', '亥'] and cang_tu == ['寅', '巳', '申'])

def section2():
    s = O_YIN_SENTENCE
    gen_days = '艮土生三日' in s
    jisheng_no_days = '戊土寄生于寅' in s and '戊土寄生三日' not in s and s.endswith('戊土寄生于寅')
    print('二、O 寅月同句:艮土带日数=%s;戊土寄生不带日数=%s' % (gen_days, jisheng_no_days))
    return gen_days and jisheng_no_days

def section3():
    pairs = list(zip(Q_YIN, J['寅']))
    diffs = [abs(q[1] - j[1]) for q, j in pairs]
    total_q, total_j = sum(x[1] for x in Q_YIN), sum(x[1] for x in J['寅'])
    names = [(q[0], j[0]) for q, j in pairs]
    print('三、Q 与 J 寅月逐段:', names, '| 日数差:', diffs, '| 合计', total_q, total_j)
    return diffs == [0.5, 0.5, 1] and total_q == total_j == 30 and names[0] == ('艮土余气', '戊')

def section4():
    # 土长生两路线:火土同宫→寅(长生)巳(临官);水土同宫→申(长生)亥(临官)。此路线只产土干。
    tu_route = {'火土': ['寅', '巳'], '水土': ['申', '亥']}
    non_tu_in_O = sorted(b for b in O for m, _ in O[b] if m in ('巽木', '乾金'))
    route_can = {b: False for b in non_tu_in_O}          # 土路线不产木、金
    gua_can = {b: GUA[b][1] in ('木', '金') for b in non_tu_in_O}
    both_routes_needed = sorted(tu_route['火土'] + tu_route['水土']) == sorted(J)
    print('四、O 中非土维位成员:', non_tu_in_O, '| 土长生路线能否生成:', route_can, '| 维卦读法能否生成:', gua_can,
          '| J 四孟皆土需两路线并用:', both_routes_needed)
    return non_tu_in_O == ['亥', '巳'] and not any(route_can.values()) and all(gua_can.values()) and both_routes_needed

if __name__ == '__main__':
    ok = [section1(), section2(), section3(), section4()]
    if not all(ok):
        print('✗ 与备忘记录不符', ok); sys.exit(1)
    print('✓ 与备忘记录一致')
