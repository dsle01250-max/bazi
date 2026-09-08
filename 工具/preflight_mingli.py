#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""**过闸(命理项目版)** —— 报任何结论之前跑这一条命令。

    python 工具/preflight_mingli.py [--memo <本次备忘.md> ...]

【为什么本项目要有自己的闸】
2026-08-10 借 modular-mind 的 `preflight.py` 过闸时发现:它的 G5(claim pack)
**绑定 modular-mind 自身仓库**(claim_id 须在它的实验日志、commit 须等于它的 HEAD、
路径须在它仓库内),本项目结论在另一个仓库 ⇒ **G5 永远点不绿**。
可迁移的只有"问卷与检查项"。故在本仓库建这一套,把**通用四检**与**本项目红线**
(CLAUDE.md §2#2 D级守门 / §5 三分法 / §6 收工三件套)做成会亮红灯的机械件。

【十道闸,任一红灯 ⇒ 非零退出,结论不许发】
  P1 跨实现复算    pyephem vs DE422(本线所有位置结论的实现无关性)
  P2 分类计数闭合   sum(分类)==分母,机械 assert
  P3 零结果 canary  **DoF 线专用(覆盖 3/3 个函数)**;通用扫描见 P9
                    〔2026-09-08 修口径:此前 docstring 写"任何 0/N 结论",
                      实现只硬编码覆盖 s_huayao/s_jiugong/s_qizheng 三个,
                      属作用域超发(范围词须打印覆盖数/总数)〕
  P4 结构零具名     0 结果必须判明是【结构零】还是【样本不足】
  P5 ★D级守门      结论文本不得复活 D 级伪规律(10/10化曜闭合·12/12年支六合·虚宫投射)
  P6 ★三分法归类    跨文明对照主张必须标注 同源/平行/表面,不得裸奔(§5)
  P7 收工三件套     research-log 追加 + 状态.md 顶部指针 + git 工作树干净
  P8 统计与容量       p值声明单位/检验/依赖;分辨率不得冒充功效
  P9 零结果登记表     凭证/*.json 里**全部零值整数**必须登记(无命名过滤;登记表
                    支持 [*] 通配),且分 LIVE(真零)/NOT_RUN(缺件)/DEAD(死检测器)
                    三类分开报
  P10 信息贡献对照    说"字段 F 有信息"必须比**同基数随机标签**,不能只比
                    消融前后(那是构造性必然);登记类别与当场重算不符=结论漂移

【每道闸都配翻面 canary】——塞一个"必然应被抓"的样本,断言确实被抓。
   不会亮红灯的闸 = 空转。本项目已有教训:单历元欠功效(假阴性)、
   单步长抽样共振(把 0.222 读成 0.789)、numpy.bool_ is not True(汇总误判)。

【它不做什么】
· **不判断结论对不对** —— 只判断"该跑的机械件跑没跑、有没有红灯";
· **不替代判据预先钉死** —— 过闸是事后的。
"""
import argparse, ast, glob, inspect, io, math, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
ENGINE = os.path.join(HERE, '七政四余复原引擎')
RED, SKIP = [], []


def gate(name, fn):
    print('\n' + '─' * 70)
    print('  ── %s ──' % name)
    try:
        r = fn()
    except Exception as e:
        r = False
        print('   ✗ 异常:%r' % e)
    if r is None:
        SKIP.append(name); print('  — 未测到  %s' % name)
    elif r:
        print('  ✓ 过  %s' % name)
    else:
        RED.append(name); print('  **✗ 红灯**  %s' % name)


# ── P1 跨实现复算 ───────────────────────────────────────────────
def p1():
    try:
        import ephem
        from skyfield.api import load_file, load
    except Exception as e:
        print('   依赖缺失(%s)⇒ 未测到' % e); return None
    # ★候选回退=惰性保险:de422.bsp 在宿主机器;本候选列表 2026-08-27 宿主追认保留。
    bsp = None
    for cand in ('de422.bsp', 'de440.bsp'):
        p = os.path.join(ENGINE, cand)
        if os.path.exists(p):
            bsp = p
            break
    if bsp is None:
        print('   de422.bsp/de440.bsp 均不在 ⇒ 未测到'); return None
    print('   使用星历核:%s' % os.path.basename(bsp))
    eph = load_file(bsp); ts = load.timescale(); earth = eph['earth']
    pairs = [('Sun', 'sun'), ('Moon', 'moon'), ('Mercury', 'mercury'),
             ('Venus', 'venus'), ('Mars', 'mars'),
             ('Jupiter', 'jupiter barycenter'), ('Saturn', 'saturn barycenter')]
    worst = 0.0; n = 0
    jds = [2451545.0, 2451545.0 + 137.3, 2451545.0 + 900.7]
    for jd in jds:
        t = ts.ut1_jd(jd)
        for enm, snm in pairs:
            b = getattr(ephem, enm)(); d = ephem.Date(jd - 2415020.0); b.compute(d)
            le = math.degrees(ephem.Ecliptic(b, epoch=d).lon) % 360.0
            _, lo, _ = earth.at(t).observe(eph[snm]).apparent().ecliptic_latlon(epoch=t)
            worst = max(worst, float(abs(((le - lo.degrees % 360.0 + 180) % 360) - 180) * 60.0))
            n += 1
    GRID = 200.0   # 本线最细量化格宽 3°20′ = 200 角分
    # ★标签必须跟着【实际用的核】走:Hermes 2026-08-27 给 P1 加了 de440 惰性回退,
    #   但本行原先把 "DE422" 写死 ⇒ 只有 de440 的机器上会一边用 DE440、一边报 DE422。
    kern = os.path.basename(bsp).replace('.bsp', '').upper()
    print('   pyephem vs %s 对账%d组(七政×%d历元),最大黄经差 = %.3f 角分(最细格宽 %.0f 角分)'
          % (kern, n, len(jds), worst, GRID))
    # ★判定必须抽成函数,canary 走**同一条**判定路径;
    #   2026-08-10 初版 canary 比较的是硬编码字面量,没走判定函数 = 空转,已修。
    def judge(w):
        return bool(w < GRID * 0.05)
    hi, lo_ = judge(GRID * 2), judge(0.0)
    print('   ★翻面canary(走同一判定函数 judge):judge(%.0f 角分)=%s(应 False)· judge(0)=%s(应 True)'
          % (GRID * 2, hi, lo_))
    if hi or not lo_:
        print('   ✗ canary 失败:判定函数分辨力不合格 ⇒ 闸空转'); return False
    return judge(worst)


# ── P2 分类计数闭合 ─────────────────────────────────────────────
def p2():
    # ★判定抽成函数,canary 把不闭合的表喂进**同一个** check(),而非比较字面量。
    #   初版 canary 只比较硬编码 5==9 = 空转,已修。
    def check(tables, verbose=False):
        ok = True
        for nm, (s, d) in tables.items():
            good = (s == d)
            if verbose:
                print('   %-22s 分类和 %d == 分母 %d  %s' % (nm, s, d, '✓' if good else '✗'))
            ok = ok and good
        return ok
    sys.path.insert(0, ENGINE)
    try:
        from dof_compression_ladder import SYSTEMS, sensitivity
        from jyotisa_ablation_to_dof2 import MODULES
    except Exception as e:
        print('   无法载入分类源数据(%r)⇒ 未测到' % e); return None
    alive = sum('DoF2' in levels for _, _, levels in MODULES)
    dead = len(MODULES) - alive
    dof_counts = {}
    for _, fn in SYSTEMS:
        n = len(sensitivity(fn))
        dof_counts[n] = dof_counts.get(n, 0) + 1
    divergence = os.path.join(REPO, '短文', '分歧清单表_八字与占星在可比层级上的六处不同选择.md')
    if not os.path.exists(divergence):
        print('   缺分歧清单正文 ⇒ 未测到'); return None
    ids = [int(x) for x in re.findall(r'^###\s+D(\d+)\b', io.open(divergence, encoding='utf-8').read(), re.M)]
    contiguous = ids == list(range(1, len(ids) + 1))
    real = {
        '模块存活表(源数据)': (dead + alive, 9),
        'DoF分档(实测)': (sum(dof_counts.values()), 9),
        '分歧清单(正文D编号)': (len(set(ids)) if contiguous else -1, 6),
    }
    expected_dof = {0: 3, 1: 1, 2: 2, 3: 1, 8: 2}
    distribution_ok = alive == 3 and dead == 6 and dof_counts == expected_dof
    print('   来源:MODULES=%d(死%d/活%d), SYSTEMS=%d, DoF=%s, D编号=%s'
          % (len(MODULES), dead, alive, len(SYSTEMS), dof_counts, ids))
    ok = check(real, verbose=True)
    bad = check({'注入的不闭合表': (5, 9)})
    good = check({'注入的闭合表': (9, 9)})
    print('   ★翻面canary(走同一 check):不闭合表 ⇒ %s(应 False)· 闭合表 ⇒ %s(应 True)'
          % (bad, good))
    if bad or not good:
        print('   ✗ canary 失败:check() 分辨力不合格'); return False
    if not distribution_ok:
        print('   ✗ 分类分布漂移:期望模块死6/活3且DoF=%s' % expected_dof)
    return ok and distribution_ok


# ── P3 零结果 canary ───────────────────────────────────────────
def p3():
    """每个 0/N 结论必须配同一检测器的正对照。"""
    sys.path.insert(0, ENGINE)
    try:
        from dof_compression_ladder import sensitivity, s_huayao, s_jiugong, s_qizheng
    except Exception as e:
        print('   无法载入 dof_compression_ladder(%r)⇒ 未测到' % e); return None
    zeros = {'化曜': len(sensitivity(s_huayao)), '九宫行年': len(sensitivity(s_jiugong))}
    pos = len(sensitivity(s_qizheng))
    for k, v in zeros.items():
        print('   0结果:%s DoF=%d' % (k, v))
    print('   ★正对照(同一扰动框架):七政四余 DoF=%d(必须>0)' % pos)
    print('   〔作用域〕本闸覆盖 DoF 线 %d/%d 个函数;凭证 JSON 全域由 P9 扫' % (len(zeros) + 1, 3))
    ok = all(v == 0 for v in zeros.values()) and pos > 0
    if not ok:
        print('   ✗ 检测器可能瞎了或 0 结果不成立')
    return ok


# ── P4 结构零具名 ──────────────────────────────────────────────
def p4():
    """Verify structural zeros from executable dependencies, not prose keywords."""
    sys.path.insert(0, ENGINE)
    try:
        from dof_compression_ladder import ASTRO_KEYS, s_huayao, s_jiugong
        from jyotisa_ablation_to_dof2 import shizhi
    except Exception as e:
        print('   无法载入结构零源码(%r)⇒ 未测到' % e); return None
    def loaded_names(fn):
        tree = ast.parse(inspect.getsource(fn))
        return {n.id for n in ast.walk(tree) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
    def string_keys(fn):
        tree = ast.parse(inspect.getsource(fn))
        return {n.value for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, str)}
    def judge(lat_names, astro_refs):
        return 'lat' not in lat_names and not astro_refs
    lat_names = loaded_names(shizhi)
    astro_refs = (string_keys(s_huayao) | string_keys(s_jiugong)) & set(ASTRO_KEYS)
    ok = judge(lat_names, astro_refs)
    print('   AST依赖:shizhi读取lat=%s; 化曜/九宫引用天文键=%s'
          % ('lat' in lat_names, sorted(astro_refs)))
    neg = judge({'lat'}, {'lam_sun'})
    pos = judge(set(), set())
    print('   ★翻面canary(走同一 judge):注入依赖 ⇒ %s(应 False)· 空依赖 ⇒ %s(应 True)'
          % (neg, pos))
    if neg or not pos:
        print('   ✗ canary 失败'); return False
    return ok


# ── P5 ★D级守门(CLAUDE.md §2#2)────────────────────────────────
D_PATTERNS = [
    (r'10/10\s*化曜闭合', 'D级:10/10化曜闭合'),
    (r'12/12\s*年支六合', 'D级:12/12年支六合木星'),
    (r'虚宫投射.{0,12}(成立|已验证|闭合)', 'D级:虚宫投射灵验主张'),
]
def _sentence_span(text, start, end):
    """Return bounds of the sentence containing a match."""
    left = max(text.rfind(mark, 0, start) for mark in ('。', '！', '？', '\n'))
    rights = [text.find(mark, end) for mark in ('。', '！', '？', '\n')]
    rights = [pos for pos in rights if pos >= 0]
    right = min(rights) + 1 if rights else len(text)
    return left + 1, right

def _d_retracted(seg, match_end):
    """A later affirmative use overrides a retraction marker in the same sentence."""
    tail = seg[match_end:]
    affirmative = re.search(r'成立|有效|可用|可以采用|可作为?结论|确认|证明|支持|采用', tail)
    retracted = re.search(r'撤回|证伪|严禁复活|盲测未过|D\s*级|不得|勿', seg)
    return bool(retracted and not affirmative)

def _scan_d(texts):
    bad = []
    for path, t in texts:
        for pat, why in D_PATTERNS:
            for m in re.finditer(pat, t):
                left, right = _sentence_span(t, m.start(), m.end())
                seg = t[left:right]
                # 允许"已撤回/证伪/严禁复活/曾盲测未过"语境
                local_end = m.end() - left
                if _d_retracted(seg, local_end):
                    continue
                bad.append((os.path.basename(path), why))
    return bad

def p5(memos):
    texts = [(p, io.open(p, encoding='utf-8', errors='strict').read()) for p in memos]
    if not texts:
        print('   未指定 --memo ⇒ 未测到(D级守门必须对具体结论文本跑)'); return None
    bad = _scan_d(texts)
    print('   扫描 %d 份文本,裸用 D 级伪规律处 = %d' % (len(texts), len(bad)))
    for b in bad: print('     ✗ %s : %s' % b)
    # 翻面 canary:正=裸用必须抓;负=已标"已撤回/证伪"的引用必须不误伤(测豁免逻辑)
    canary = _scan_d([('<canary>', '本轮确认 10/10 化曜闭合成立,可作为结论使用。')])
    neg = _scan_d([('<canary-neg>', '注意「10/10 化曜闭合」已被 v3 证伪,属 D 级永久撤回,不得复活。')])
    mixed = _scan_d([('<canary-mixed>', '旧说虽标D级并已证伪,但本轮再次确认10/10 化曜闭合成立,可以采用。')])
    print('   ★翻面canary:注入裸用"10/10 化曜闭合"的假文本 ⇒ 抓到 %d 处(应≥1)' % len(canary))
    print('   ★负canary:注入已标"证伪/撤回"的合规引用 ⇒ 抓到 %d 处(应=0,防误伤)' % len(neg))
    print('   ★混合语境canary:先称证伪后复活 ⇒ 抓到 %d 处(应≥1)' % len(mixed))
    if not canary or neg or not mixed:
        print('   ✗ canary 失败(检出或误伤不合格)'); return False
    return len(bad) == 0


# ── P6 ★三分法归类(CLAUDE.md §5)──────────────────────────────
CLAIM_PAT = r'(同源|借鉴|传入|移植|源自)'
# ★不得把主张词本身(同源)当作分类标记 —— 否则任何"同源"主张都自我满足 = 自反通过,
#   闸空转。2026-08-10 初版正是此错,被翻面 canary 当场抓出。
#   合规的归类 = 明确的三分法判词,或"同源"配传播证据标记。
CLASS_PAT = (r'(平行(发明|预期)?|表面相似|独立发展|不报同源|物理强制|'
             r'待证|线索|传播证据|同源锚|入华|译入|§\s*5|三分法)')
# ★§5 管的是**跨文明**对照。检测器必须要求语境里真有两个文明,否则会误报:
#   "是否**源自**真天体周期"(讲物理来源)、"若**同源**…同一文明内部的两支"(六壬vs子平)
#   都不是跨文明主张。2026-08-10 初版正是此错,被自己的两处误报暴露。
CIV_PAT = (r'(印度|吠陀|Jyoti|希腊|巴比伦|迦勒底|波斯|阿拉伯|伊斯兰|西方|外来|'
           r'宿曜|九执|符天历|藏缅|彝|埃及|玛雅|跨文明)')
def _scan_r5(texts):
    miss = []
    for path, t in texts:
        for m in re.finditer(CLAIM_PAT, t):
            left, right = _sentence_span(t, m.start(), m.end())
            seg = t[left:right]
            if not re.search(CIV_PAT, seg):
                continue                      # 非跨文明语境 ⇒ §5 不适用
            if not re.search(CLASS_PAT, seg):
                miss.append((os.path.basename(path), seg.replace('\n', ' ')[:60]))
    return miss

def p6(memos):
    texts = [(p, io.open(p, encoding='utf-8', errors='strict').read()) for p in memos]
    if not texts:
        print('   未指定 --memo ⇒ 未测到'); return None
    miss = _scan_r5(texts)
    print('   跨文明对照主张**未带三分法归类**处 = %d' % len(miss))
    for m in miss[:5]: print('     ✗ %s … %s' % m)
    # 翻面 canary 必须同时满足"跨文明语境"+"无归类",才对得上收窄后的检测器
    canary = _scan_r5([('<canary>', '中国与印度此二者显然同源,不必多论。' + '填充。' * 30)])
    neg = _scan_r5([('<canary-neg>', '中国与印度二者结构相同,但按三分法记平行发明,不报同源。' + '填充。' * 30)])
    mixed = _scan_r5([('<canary-mixed>', '中国与印度此处记平行发明。另中国与希腊显然同源。')])
    print('   ★翻面canary:注入"中印…同源"裸奔主张 ⇒ 抓到 %d 处(应≥1)' % len(canary))
    print('   ★负canary:注入已带三分法归类的同类句 ⇒ 抓到 %d 处(应=0,防误伤)' % len(neg))
    print('   ★跨句借标签canary:前句已归类、后句裸同源 ⇒ 抓到 %d 处(应≥1)' % len(mixed))
    if not canary or neg or not mixed:
        print('   ✗ canary 失败(检出或误伤不合格)'); return False
    return len(miss) == 0


# ── P7 收工三件套(CLAUDE.md §6)────────────────────────────────
def p7():
    def git(*a):
        return subprocess.run(['git', '-C', REPO] + list(a),
                              capture_output=True, text=True)
    def judge_git(result):
        """Only a successful git command with empty porcelain output is clean."""
        return bool(result.returncode == 0 and not result.stdout.strip())
    status_result = git('status', '--porcelain')
    git_ok = status_result.returncode == 0
    dirty = status_result.stdout.strip()
    if not git_ok:
        err = status_result.stderr.strip() or '(无错误文本)'
        print('   git status 执行失败(exit=%d):%s' % (status_result.returncode, err[:240]))
    print('   git 工作树:%s' % ('干净 ✓' if judge_git(status_result)
                               else '无法确认或有未提交改动 ✗'))
    log = io.open(os.path.join(REPO, 'research-log.md'), encoding='utf-8').read()
    st = io.open(os.path.join(REPO, '状态.md'), encoding='utf-8').read()
    def latest_log_entry(text):
        entries = re.findall(r'^\[(Claude-A|Claude-B|Codex|Hermes)\]\s+(\d{4}-\d{2}-\d{2})\s+\((\S+?)续\)', text, re.M)
        return entries[-1] if entries else None
    last = latest_log_entry(log)
    ok_log = bool(last)
    actor, log_date, seq = last if last else ('?', '?', '?')
    print('   research-log 末条:%s %s (%s续) %s' %
          (actor, log_date, seq, '✓' if ok_log else '✗'))
    def judge_state(state_text):           # ★续号、日期、作者必须共同进入顶部交接块
        top = state_text[:4000]
        marker = '%s续' % seq
        at = top.find(marker)
        if at < 0:
            return False
        block = top[max(0, at - 240):at + len(marker) + 240]
        return log_date in block and actor in block
    in_state = judge_state(st)
    print('   状态.md 顶部指针含该续号:%s' % ('✓' if in_state else '✗ 指针落后'))
    neg = judge_state('（空的假状态文本）')
    partial = judge_state('顶部指针:%s续,但作者日期缺失。' % seq)
    pos = judge_state('顶部指针:%s续 %s %s。' % (seq, log_date, actor))
    print('   ★翻面canary(走同一 judge_state):假空 ⇒ %s·仅续号 ⇒ %s(均应 False)·完整身份 ⇒ %s(应 True)'
          % (neg, partial, pos))
    if neg or partial or not pos:
        print('   ✗ canary 失败'); return False
    # Git canary must exercise the same judge_git path. An execution failure with
    # empty stdout is NOT a clean tree; this was previously a vacuous green.
    failed_git = subprocess.CompletedProcess(['git'], 128, stdout='', stderr='injected failure')
    clean_git = subprocess.CompletedProcess(['git'], 0, stdout='', stderr='')
    fail_seen, clean_seen = judge_git(failed_git), judge_git(clean_git)
    print('   ★Git负canary(命令失败+空stdout) ⇒ %s(应 False)· 正canary(成功+空stdout) ⇒ %s(应 True)'
          % (fail_seen, clean_seen))
    if fail_seen or not clean_seen:
        print('   ✗ Git canary 失败'); return False
    # Multi-agent log canary: the newest supported actor must win. Restricting
    # the parser to Claude-A previously let a stale Claude-A entry mask a newer
    # Codex/Claude-B handoff.
    log_canary = latest_log_entry(
        '[Claude-A] 2026-08-10 (八二续)旧记录\n'
        '[Codex] 2026-08-11 (八三续)新记录')
    print('   ★多智能体canary:旧Claude-A+新Codex ⇒ 最新=%s(应 Codex/八三)' %
          (str(log_canary),))
    if log_canary != ('Codex', '2026-08-11', '八三'):
        print('   ✗ 多智能体日志选择 canary 失败'); return False
    quoted_canary = latest_log_entry(
        '[Codex] 2026-08-11 (八三续)真实记录\n'
        '正文引用 [Claude-B] 2099-01-01 (九百续) 假记录')
    print('   ★行首canary:正文内嵌伪日志 ⇒ 最新=%s(应 Codex/八三)' %
          (str(quoted_canary),))
    if quoted_canary != ('Codex', '2026-08-11', '八三'):
        print('   ✗ 日志行首 canary 失败'); return False
    return bool(judge_git(status_result) and ok_log and in_state)


# ── P8 统计声明与设计容量 ─────────────────────────────────────
def p8():
    ledger = os.path.join(REPO, '凭证', '结论台账.md')
    if not os.path.exists(ledger):
        print('   缺凭证/结论台账.md ⇒ 未测到'); return None
    text_ = io.open(ledger, encoding='utf-8', errors='strict').read()

    def mc_floor(trials):
        return 1.0 / (trials + 1)
    def sign_floor(n, two_sided=True):
        return min(1.0, (2.0 if two_sided else 1.0) * (0.5 ** n))
    def judge(text):
        required = ['独立单位/随机化单位', '依赖处理与假设', '设计容量',
                    '(b+1)/(B+1)', '设计答不了', '功效分析']
        rows = re.findall(r'^\|\s*((?:STAT|NEG|RET)-\d+)\s*\|(.+)$', text, re.M)
        ids = [row[0] for row in rows]
        complete = all(len([c for c in rest.split('|')]) >= 8 for _, rest in rows)
        return (len(rows) >= 5 and len(ids) == len(set(ids)) and complete and
                all(token in text for token in required))

    ok = judge(text_)
    print('   台账结构:%s;符号检验n=4双侧下界=%.3f;Monte Carlo B=120下界=%.5f'
          % ('✓' if ok else '✗', sign_floor(4), mc_floor(120)))
    neg = judge('| STAT-001 | 现行 | 只有结论 |')
    pos = judge(text_)
    floors_ok = abs(sign_floor(4) - 0.125) < 1e-12 and abs(mc_floor(120) - 1/121) < 1e-12
    print('   ★翻面canary:残缺台账 ⇒ %s(应False)·真实台账 ⇒ %s(应True)·容量公式 ⇒ %s'
          % (neg, pos, floors_ok))
    if neg or not pos or not floors_ok:
        print('   ✗ P8 canary或容量公式失败'); return False
    return ok


def p9():
    """零结果登记闸:凭证/*.json 里**全部零值整数**都要登记,三类分开报。

    补 P3 的作用域缺口(一八五续查出的超发)。本闸自身带 5 条翻面 canary,
    且已在真实扫描路径上验过:注入未登记的零 ⇒ 退出码 2,删除 ⇒ 0。
    """
    import importlib.util
    mod_path = os.path.join(HERE, 'zero_result_gate.py')
    if not os.path.exists(mod_path):
        print('   zero_result_gate.py 缺失 ⇒ 未测到'); return None
    spec = importlib.util.spec_from_file_location('zrg', mod_path)
    z = importlib.util.module_from_spec(spec); spec.loader.exec_module(z)
    try:
        z.self_test()
    except AssertionError as e:
        print('   ✗ canary 失败:%s ⇒ 闸空转' % e); return False
    from pathlib import Path as _P
    zeros = z.scan_zeros(_P(REPO))
    reg = z.load_registry(_P(HERE) / '零结果登记表.tsv')
    red, counts, covered = z.check(zeros, reg, _P(REPO))
    print('   零值整数(全扫,无命名过滤) %d ;登记覆盖 %d/%d'
          % (len(zeros), covered, len(zeros)))
    print('   LIVE(真零)=%d ｜ NOT_RUN(缺件)=%d ｜ DEAD(死检测器)=%d'
          % (counts['LIVE'], counts['NOT_RUN'], counts['DEAD']))
    if counts['NOT_RUN'] or counts['DEAD']:
        print('   ⚠ 缺件与死检测器单列,**不计入绿**(裁决引用见登记表)')
    for r in red:
        print('   ✗ ' + r)
    return not red


def p10():
    """信息贡献闸:要说"某字段有信息",必须比【同基数随机标签】。

    一八八续的教训:我用"消融前后互异数下降"去说 relative_house 有贡献,
    但去掉一个 12 值字段本来就几乎必然减少元组互异数——那是构造性必然。
    一八九续记为待办,本闸把它做成机械件。
    ★分类名只描述判据本身(NO_GAIN_OVER_ABLATION / INSIDE_RANDOM_RANGE /
    OUTSIDE_RANDOM_RANGE),解释写在登记表 note 里,不写进类名。
    """
    import importlib.util
    mod_path = os.path.join(HERE, 'information_contribution_gate.py')
    if not os.path.exists(mod_path):
        print('   information_contribution_gate.py 缺失 ⇒ 未测到'); return None
    spec = importlib.util.spec_from_file_location('icg', mod_path)
    g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
    try:
        g.self_test()
    except AssertionError as e:
        print('   ✗ canary 失败:%s ⇒ 闸空转' % e); return False
    from pathlib import Path as _P
    rows = g.load_registry(_P(HERE) / '信息贡献登记表.tsv')
    if not rows:
        print('   登记表为空 ⇒ 未测到(不是通过)'); return None
    print('   登记的信息贡献主张 = %d 条' % len(rows))
    red, _ = g.run_registry(rows, _P(REPO))
    for r in red:
        print('   ✗ ' + r)
    return not red


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    ap = argparse.ArgumentParser()
    ap.add_argument('--memo', nargs='*', default=[],
                    help='本次结论文本(备忘/短文),供 P5/P6 扫描')
    a = ap.parse_args()
    memos = []
    for m in a.memo:
        memos.extend(glob.glob(m))
    print('█' * 70)
    print('  过闸(命理项目版) —— 十道机械闸 · 每道配翻面 canary')
    print('  扫描文本:%s' % (', '.join(os.path.basename(m) for m in memos) or '(未指定)'))
    print('█' * 70)
    gate('P1 跨实现复算(pyephem vs DE422)', p1)
    gate('P2 分类计数闭合', p2)
    gate('P3 零结果注入式 canary', p3)
    gate('P4 结构零具名', p4)
    gate('P5 ★D级守门(§2#2)', lambda: p5(memos))
    gate('P6 ★三分法归类(§5)', lambda: p6(memos))
    gate('P7 收工三件套(§6)', p7)
    gate('P8 统计声明与设计容量', p8)
    gate('P9 零结果登记表(通用)', p9)
    gate('P10 信息贡献对照(同基数随机标签)', p10)
    print('\n' + '█' * 70)
    if SKIP:
        print('  — 未测到 %d 道:%s' % (len(SKIP), SKIP))
    if RED:
        print('  **✗ 红灯 %d 道**:%s' % (len(RED), RED))
        print('  ⇒ **先把红灯当面交代清楚,再报结论。**')
    elif SKIP:
        print('  **— 未全测:没有红灯不等于十道全过。**')
    else:
        print('  ✓ **十道全过**')
    print('  ⚠ 过闸**不判断结论对不对**,只判断该跑的机械件跑没跑;判据仍须开跑前钉死。')
    sys.exit(1 if RED else (2 if SKIP else 0))


if __name__ == '__main__':
    main()
