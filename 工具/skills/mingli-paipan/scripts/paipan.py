#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
命理排盘与传统推演复原器 · CLI  (skill: mingli-paipan, v0.1 2026-08-27, Claude-A)
================================================================================
一条命令 → 五系统结构盘 + 每步技法的源典章号 / 判级 / 天文锚定。

  python 工具/skills/mingli-paipan/scripts/paipan.py --dt "1990-06-15 12:00" \
         --lat 39.9 --lon 116.4 --tz 8 --gender 男

  --system all|bazi|ziwei|qizheng|western|vedic   只出某一系统(默认 all)
  --semantics                                     八字加出藏干/十神/通根/合冲结构
  --tech <关键词>                                 只查技法表,不排盘
  --check                                         跑源典校验器(18 靶)

定位(守项目 CLAUDE.md §1/§2):输出**结构与传统推法**,不对具体活人下命运断言。
判级/锚定列的取值体系见 ../references/技法表说明.md;D 级守门见 ../references/证据分级与守门.md。
依赖:ephem, lunardate(七政四余侧另需 de422.bsp)。
"""
import argparse
import csv
import os
import subprocess
import sys
import unicodedata

sys.stdout.reconfigure(encoding='utf-8')

# realpath 而非 abspath:用户级 ~/.claude/skills/mingli-paipan 是指向仓库的 junction,
# 必须先解开联接才能算出仓库根,否则 REPO 会落到 .claude/skills 下。
HERE = os.path.dirname(os.path.realpath(__file__))       # …/工具/skills/mingli-paipan/scripts
SKILL = os.path.dirname(HERE)                            # …/mingli-paipan
TOOLS = os.path.dirname(os.path.dirname(SKILL))          # …/工具
REPO = os.environ.get('MINGLI_REPO') or os.path.dirname(TOOLS)
ENGINE = os.path.join(REPO, '工具', '传承引擎')
QZDIR = os.path.join(REPO, '工具', '七政四余复原引擎')
TSV = os.path.join(SKILL, 'references', '技法蒸馏表.tsv')

if not os.path.isdir(ENGINE):
    sys.exit('找不到传承引擎:{}\n'
             '本脚本须留在仓库的 工具/skills/mingli-paipan/scripts/ 下;'
             '若仓库搬家,设环境变量 MINGLI_REPO 指向 研究/ 目录。'.format(ENGINE))

sys.path.insert(0, ENGINE)
sys.path.insert(0, QZDIR)


# ── CJK 对齐 ────────────────────────────────────────────────────────────────
def wl(s):
    return sum(2 if unicodedata.east_asian_width(c) in 'WF' else 1 for c in str(s))


def wpad(s, w):
    return str(s) + ' ' * max(0, w - wl(s))


def table(rows, indent='  '):
    if not rows:
        return ''
    nc = len(rows[0])
    colw = [max(wl(r[i]) for r in rows) + 2 for i in range(nc)]
    return '\n'.join(indent + ''.join(wpad(c, colw[i]) for i, c in enumerate(r)) for r in rows)


# ── 技法表 ──────────────────────────────────────────────────────────────────
def load_tech():
    if not os.path.exists(TSV):
        return []
    with open(TSV, encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def pick(tech, wanted):
    """wanted = [(书, 技法), …]  按给定顺序取行"""
    idx = {(r['书'], r['技法']): r for r in tech}
    return [idx[k] for k in wanted if k in idx]


def footnote(rows, title):
    if not rows:
        return
    print('\n' + title)
    head = ('技法', '书·章', '功能', '锚定', 'R/D', '判级')
    body = [head] + [(r['技法'], r['书'] + ' ' + r['章'], r['功能'],
                      r['锚定'], r['R/D'], r['判级']) for r in rows]
    print(table(body, indent='    '))


BAZI_TECH = [('渊海子平', '四柱排盘'), ('渊海子平', '论月令'), ('渊海子平', '藏干司令分野'),
             ('渊海子平', '十神通变'), ('渊海子平', '论日为主'), ('渊海子平', '起大运法'),
             ('渊海子平', '通/安命'), ('渊海子平', '五虎遁/五鼠遁'),
             ('子平真诠', '用神专求月令'), ('子平真诠', '通根论'), ('滴天髓', '月令提纲')]

ZIWEI_TECH = [('紫微斗数全书', '安身命'), ('紫微斗数全书', '安十二宫'), ('紫微斗数全书', '五行局'),
              ('紫微斗数全书', '安南北斗诸星'), ('紫微斗数全书', '擎羊陀罗'),
              ('紫微斗数全书', '四化'), ('紫微斗数(早期)', '起例十步')]

REDLINE = """
────────────────────────────────────────────────────────────────────────
读法(三条,不可省)
  1. 以上是【结构盘 + 传统推法】,不是对某人的命运判断。讲解时主语是书,不是人。
  2. 「锚定」列决定这一步有多硬:锚定真天文=可被星历打脸 / 半锚=部分吃真太阳 /
     schematic=纯符号循环,与天象无耦合 / 虚点=无对应天体。别把它们说得一样硬。
  3. D 级三条严禁复活:10/10 化曜闭合 · 12/12 年支六合木星 · 天干星曜投射虚实宫
     (蒙特卡洛 2.80/4 vs 随机 2.64/4)。附:紫微星≠真月亮(吻合 8.9%≈随机 8.3%)。
  本项目对「预测准确率」零条记录 —— 任何输出不得暗示「准了」。
  详见 references/证据分级与守门.md
────────────────────────────────────────────────────────────────────────"""


# ── 主流程 ──────────────────────────────────────────────────────────────────
def run_charts(a, tech):
    Y, Mo, D, h, mi = a.Y, a.Mo, a.D, a.h, a.mi
    want = a.system
    bar = '═' * 72
    print(bar)
    print('命理排盘 · {}-{:02d}-{:02d} {:02d}:{:02d}  lat{} lon{} tz{:+d}  {}'.format(
        Y, Mo, D, h, mi, a.lat, a.lon, a.tz, a.gender))
    print('(结构与传统推法,非命运断言)')
    print(bar)

    if want in ('all', 'western'):
        import western_gen as ws
        print('\n〖源A · 西占(希腊化)〗tropical + 12宫 + 庙度波希支 + lots + profection + sect')
        print(ws.chart(Y, Mo, D, h, mi, a.lat, a.lon, a.tz))

    if want in ('all', 'vedic'):
        import vedic_gen as vd
        print('\n〖源B · 吠陀(Jyotisa)〗sidereal/Naksatra + 庙度印度支 + Vimsottari dasa')
        print(vd.chart(Y, Mo, D, h, mi, a.lat, a.lon, a.tz))

    if want in ('all', 'qizheng'):
        try:
            import qizheng_engine as qz
            print('\n〖化1 · 七政四余〗留真行星 + dignity + 宿度(中国化最浅)')
            print(qz.chart(Y, Mo, D, h, mi, a.lat, a.lon, a.tz))
            print('  ※ 本系不在 101 行技法表内(该表只蒸馏 10 部子平/紫微/六壬/择吉书)。'
                  '引证走 凭证/09_文献总梳理 + 书籍/星学大成 + 书籍/张果星宗。')
            print('  ※ 紫炁:源典给平均行度(张果星宗 ch003,1°/29日·29年周天·顺·木之余气),'
                  '但本语料查无立成历元锚 ⇒ 绝对黄经不可复原,引擎标「缺」而非编造。')
        except Exception as e:
            print('\n〖化1 · 七政四余〗跳过:{}'.format(e))
            print('  (通常是缺 de422.bsp;该文件不入库,可重生成)')

    if want in ('all', 'bazi'):
        import bazi_gen as bz
        print('\n〖化2 · 八字(子平)〗弃真行星与 dasa,节气真太阳 + 干支四柱')
        print(bz.bazi(Y, Mo, D, h, mi, a.lat, a.lon, a.tz, a.gender))
        footnote(pick(tech, BAZI_TECH), '  ── 本盘用到的技法:源典章号 · 判级 · 锚定 ──')
        if a.semantics:
            print('\n  ── 干支结构信号(藏干/十神/通根/合冲;规则锚:命理约言 ch004-006)──')
            run_semantics(bz, Y, Mo, D, h, mi, a.tz, a.gender)

    if want in ('all', 'ziwei'):
        import ziwei_gen as zw
        print('\n〖化3 · 紫微斗数〗弃真行星,农历朔望 + 北斗虚星')
        print(zw.chart(Y, Mo, D, h, mi, a.lat, a.lon, a.tz, a.gender))
        footnote(pick(tech, ZIWEI_TECH), '  ── 本盘用到的技法:源典章号 · 判级 · 锚定 ──')
        print('  ※ 紫微诸星=虚点(rule 安位)。DE422 实测「太阳/太阴」符真日月 0/4;'
              '紫微星≠真月亮(N=4000 吻合 8.9%≈随机 8.3%,A 级证伪)。')

    print(REDLINE)


def run_semantics(bz, Y, Mo, D, h, mi, tz, gender):
    """算出四柱后调用 bazi_semantics_codex 做结构分析"""
    ut = bz._ut(Y, Mo, D, h, mi, tz)
    sl = bz.sun_lon(ut)
    yp, yi, _ = bz.year_pillar(Y, Mo, sl)
    mp, _, _ = bz.month_pillar(sl, yi % 10)
    dp, di = bz.day_pillar(Y, Mo, D)
    hp, _, _ = bz.hour_pillar(h, di % 10)
    script = os.path.join(ENGINE, 'bazi_semantics_codex.py')
    env = dict(os.environ, PYTHONIOENCODING='utf-8')
    r = subprocess.run([sys.executable, script, '--pillars', yp, mp, dp, hp],
                       capture_output=True, env=env)
    out = r.stdout.decode('utf-8', 'replace').strip()
    if not out:
        out = r.stderr.decode('utf-8', 'replace').strip() or '(无输出)'
    print('\n'.join('    ' + ln for ln in out.splitlines()))


def run_tech_query(tech, kw):
    hits = [r for r in tech
            if kw in r['书'] or kw in r['技法'] or kw in r['备注']
            or kw in r['功能'] or kw in r['同源锚']]
    if not hits:
        print('技法表中无「{}」。表内只有 10 部书(子平/紫微/六壬/择吉/禄命侧);'
              '七政四余与西占/吠陀侧走 凭证/09_文献总梳理。'.format(kw))
        return
    print('技法表命中 {} 条(共 {} 行):\n'.format(len(hits), len(tech)))
    head = ('书', '技法', '章', '功能', '键型', '锚定', 'R/D', '判级', '备注')
    body = [head] + [tuple(r[c] for c in head) for r in hits]
    print(table(body))
    print('\n  取值体系见 references/技法表说明.md;D 级守门见 references/证据分级与守门.md。')


def main():
    p = argparse.ArgumentParser(description='命理排盘与传统推演复原器')
    p.add_argument('--dt', default='1990-06-15 12:00',
                   help='出生时间 "YYYY-MM-DD HH:MM"(当地钟表时)')
    p.add_argument('--lat', type=float, default=39.9)
    p.add_argument('--lon', type=float, default=116.4)
    p.add_argument('--tz', type=int, default=8)
    p.add_argument('--gender', default='男', choices=['男', '女'])
    p.add_argument('--system', default='all',
                   choices=['all', 'bazi', 'ziwei', 'qizheng', 'western', 'vedic'])
    p.add_argument('--semantics', action='store_true', help='八字加出藏干/十神/通根/合冲')
    p.add_argument('--tech', help='只查技法表(关键词),不排盘')
    p.add_argument('--check', action='store_true', help='跑源典校验器(18 靶)')
    a = p.parse_args()

    tech = load_tech()

    if a.check:
        script = os.path.join(ENGINE, 'validator.py')
        env = dict(os.environ, PYTHONIOENCODING='utf-8')
        r = subprocess.run([sys.executable, script], capture_output=True, env=env)
        print(r.stdout.decode('utf-8', 'replace'))
        if r.returncode:
            print(r.stderr.decode('utf-8', 'replace'))
        return

    if a.tech:
        run_tech_query(tech, a.tech)
        return

    try:
        date, clock = a.dt.split()
        a.Y, a.Mo, a.D = map(int, date.split('-'))
        a.h, a.mi = map(int, clock.split(':'))
    except Exception:
        p.error('--dt 格式应为 "YYYY-MM-DD HH:MM"')
    run_charts(a, tech)


if __name__ == '__main__':
    main()
