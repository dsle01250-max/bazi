#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
柱A 逐条定年对验(★待办真正闭合尝试) tangshu_eclipse_dated (2026-08-12, Claude-A)
================================================================================
九二续把柱A待办的瓶颈定位为"**缺年号→公历换算表**"。用户提供了朔闰表,瓶颈解除。

【史料】新增7《新唐书》本纪+天文志:「<月>月〈干支〉朔,日有食之」95 条。
【历表】用户下载:ytliu0.github.io ChineseCalendar《唐朝和五代朔闰表(618–959)》
        简体版(period=tang5)。给出每年每个中历月**初一的公历日期 + 干支**。
        ★源分级(§4):**现代推算表**(据现代星历+历法规则复原,并与陈垣《二十史朔闰表》
        一系对勘),**非一手原典**。用途=历日换算,不作史学论断的一手依据。

★★必须先声明的循环论证风险(本文件的设计核心):
   朔闰表的**朔日干支**与史书用的是**同一套历法**(表即由历法复原),
   故"史料干支 = 表中干支"**只证内部一致,不是独立天文验证**——不得当作证据。
   **真正独立的检验**=用**现代星历**查那一天**到底有没有日食**:
   星历对中国记录一无所知,故这是真正的外部对照。
   ⇒ 本文件把两件事分开报:
       (甲) 干支自洽率  —— 标注为"**非独立**",仅作数据健康度;
       (乙) ★**日食命中率** —— 独立检验,配随机对照与理论基线。
"""
import io, math, os, random, re, sys
import ephem

TABLE = r'C:\Users\lida\Downloads\中国历代朔闰表 (2026_8_12 17：30：09).html'
XTS = (r'C:\Users\lida\AppData\Local\Temp\claude\C--claude'
       r'\d3fc2dcb-e07c-4484-b48a-af9857ede059\scratchpad\nz7\txt_xts_full.txt')
GAN, ZHI = '甲乙丙丁戊己庚辛壬癸', '子丑寅卯辰巳午未申酉戌亥'
GZ60 = [GAN[i % 10] + ZHI[i % 12] for i in range(60)]
MONTHS = ['正', '二', '三', '四', '五', '六', '七', '八', '九', '十', '十一', '十二']
CN2M = {m: i + 1 for i, m in enumerate(MONTHS)}


def parse_table(path):
    """→ {(公历年, 月序1..12): (公历MM, DD, 干支)} ;另返回 {公历年: 中历年名}"""
    t = io.open(path, encoding='utf-8', errors='ignore').read()
    body = t[t.find('<tbody>'):]
    rows = body.split('<tr>')
    shuo, eras = {}, {}
    for r in rows:
        cells = r.split('<td>')[1:]
        if len(cells) < 14:
            continue
        y = cells[0].split('<')[0].strip()
        if not re.fullmatch(r'\d{3,4}', y):
            continue
        y = int(y)
        eras[y] = re.sub(r'<[^>]+>', '', cells[1]).strip()
        for mi in range(12):                       # 正..十二 = cells[2..13]
            c = cells[2 + mi]
            m = re.match(r'\s*(\d{2})-(\d{2})\s*<br>\s*([%s][%s])' % (GAN, ZHI), c)
            if m:
                shuo[(y, mi + 1)] = (int(m.group(1)), int(m.group(2)), m.group(3))
    return shuo, eras


def extract_records(path):
    """→ [(月序, 干支)] ,只取能确定中历月的条目。"""
    t = io.open(path, encoding='utf-8').read()
    pat = re.compile(r'(正|二|三|四|五|六|七|八|九|十一|十二|十)月([%s][%s])朔，日有食之'
                     % (GAN, ZHI))
    return [(CN2M[m.group(1)], m.group(2)) for m in pat.finditer(t)]


def is_eclipse(y, mo, d, tol_beta=1.4):
    """该日(UT正午)前后是否为日食:朔时刻的 |月黄纬| < tol。返回 (是否, |β|)。"""
    jd0 = ephem.julian_date(ephem.Date('%d/%02d/%02d' % (y, mo, d)))
    best = None
    for off in (-1.0, -0.5, 0.0, 0.5, 1.0):
        jd = jd0 + off
        dd = ephem.Date(jd - 2415020.0)
        diff = (math.degrees(ephem.Ecliptic(ephem.Moon(dd), epoch=dd).lon)
                - math.degrees(ephem.Ecliptic(ephem.Sun(dd), epoch=dd).lon)) % 360.0
        el = min(diff, 360 - diff)                 # 日月角距
        beta = abs(math.degrees(ephem.Ecliptic(ephem.Moon(dd), epoch=dd).lat))
        if best is None or el < best[0]:
            best = (el, beta)
    el, beta = best
    return (el < 12.0 and beta < tol_beta), beta


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    print('=' * 84)
    print('柱A 逐条定年对验:《新唐书》日食记录 × 朔闰表 × 现代星历')
    print('=' * 84)
    if not os.path.exists(TABLE):
        print('  ✗ 朔闰表文件不在 ⇒ 未测到'); return
    shuo, eras = parse_table(TABLE)
    yrs = sorted({y for y, _ in shuo})
    print('  朔闰表解析:%d 年 × 月 = %d 个朔条目(%d–%d)'
          % (len(yrs), len(shuo), yrs[0], yrs[-1]))
    print('  抽验 618 年:%s' % eras.get(618))
    for mi in (1, 10):
        print('    %s月朔 = %02d-%02d %s' % (MONTHS[mi - 1], *shuo[(618, mi)]))

    rec = extract_records(XTS)
    print('\n  史料记录(可定月者):%d 条;前5 = %s'
          % (len(rec), ['%s月%s' % (MONTHS[m - 1], g) for m, g in rec[:5]]))

    # ── 逐条定年:在唐代范围内找 (月,干支) 匹配的年 ──
    TANG = [y for y in yrs if 618 <= y <= 907]
    dated, ambiguous, nomatch = [], 0, 0
    for m, g in rec:
        cands = [y for y in TANG if shuo.get((y, m), (0, 0, ''))[2] == g]
        if not cands:
            nomatch += 1
        elif len(cands) == 1:
            dated.append((cands[0], m, g))
        else:
            ambiguous += 1
            dated.append((cands, m, g))            # 多候选,后面单独处理
    uniq = [d for d in dated if isinstance(d[0], int)]
    multi = [d for d in dated if not isinstance(d[0], int)]
    print('\n  逐条定年(仅用 月+干支 在 618–907 内匹配):')
    print('    唯一定年 %d 条 | 多候选 %d 条 | 表中无匹配 %d 条'
          % (len(uniq), len(multi), nomatch))
    print('    〔"多候选"是预期的:干支 60 年一循环,同月同干支约每 ~60 年重现一次〕')

    # ── (甲) 干支自洽率:**非独立**,仅数据健康度 ──
    print('\n  (甲) 干支自洽:%d/%d = %.1f%% 的记录在表中找得到同月同干支的年'
          % (len(rec) - nomatch, len(rec), 100 * (len(rec) - nomatch) / len(rec)))
    print('       ★标注:**非独立检验**——表与史书同出一套历法,对得上是预期,')
    print('       不构成天文验证。仅说明记录与历表无系统性抵触。')

    # ── (乙) ★独立检验:唯一定年的条目,那天到底有没有日食? ──
    print('\n  (乙) ★独立检验(现代星历):唯一定年的 %d 条,逐条查该朔日有无日食' % len(uniq))
    hit, miss, details = 0, 0, []
    for y, m, g in uniq:
        mo, d, _ = shuo[(y, m)]
        ok, beta = is_eclipse(y, mo, d)
        hit += ok; miss += (not ok)
        details.append((y, m, g, mo, d, ok, beta))
    rate = hit / len(uniq) if uniq else 0.0
    print('      **命中 %d / %d = %.1f%%**(该日确有日食)' % (hit, len(uniq), 100 * rate))
    print('      前8条:')
    for y, m, g, mo, d, ok, beta in details[:8]:
        print('        %d年%s月%s朔 → %d-%02d-%02d  |β|=%.2f°  %s'
              % (y, MONTHS[m - 1], g, y, mo, d, beta, '★有日食' if ok else '无'))

    # ── 随机对照:同样数量的随机朔日(唐代内),日食率应远低 ──
    rng = random.Random(0)
    keys = [k for k in shuo if 618 <= k[0] <= 907]
    trials, N = [], 400
    for _ in range(N):
        k = keys[rng.randrange(len(keys))]
        mo, d, _ = shuo[k]
        ok, _b = is_eclipse(k[0], mo, d)
        trials.append(ok)
    base = sum(trials) / len(trials)
    print('\n      ★随机对照:唐代任取 %d 个朔日,其中有日食的比例 = **%.1f%%**'
          % (N, 100 * base))
    # 二项检验(单尾)
    from math import comb
    n, k = len(uniq), hit
    p_val = sum(comb(n, i) * base ** i * (1 - base) ** (n - i) for i in range(k, n + 1))
    print('      二项检验 P(随机 ≥ %d/%d | p0=%.3f) = %.3g' % (k, n, base, p_val))

    print('\n' + '=' * 84)
    if p_val < 0.05 and rate > base:
        print('  ⇒ ★**史书所记日食日,其真有日食的比例显著高于随机朔日** ⇒ 记录为真实天象观测(A−)。')
    else:
        print('  ⇒ **未达显著** ⇒ 判 未测出。')
    print('  〔限定〕(甲)非独立不计入证据;(乙)只用唯一定年条目,多候选条目未纳入,')
    print('   且"有日食"按 |β|<1.4° 判(地球某处可见),非"长安可见"。')
    print('=' * 84)


if __name__ == '__main__':
    main()


# ═══════════════════════════════════════════════════════════════════════
# ★用编年单调性消歧(月+干支 单独定不了年)
#   本纪/天文志各自内部按时间排列 ⇒ 年份指派必须**单调不减**。
#   贪心取"最早可行年",**完全不使用日食信息**(否则=拿答案凑)。
#   指派定死后,再独立查该日有无日食。
# ═══════════════════════════════════════════════════════════════════════
def dated_by_monotone():
    sys.stdout.reconfigure(encoding='utf-8')
    shuo, eras = parse_table(TABLE)
    t = io.open(XTS, encoding='utf-8').read()
    vols = [(m.start(), m.group(0)) for m in re.finditer(r'卷[一二三四五六七八九十百]+', t)]
    def vol_of(p):
        last = '?'
        for vp, vn in vols:
            if vp <= p: last = vn
            else: break
        return last
    pat = re.compile(r'(正|二|三|四|五|六|七|八|九|十一|十二|十)月([%s][%s])朔，日有食之' % (GAN, ZHI))
    segs = {}
    for m in pat.finditer(t):
        key = '天文志' if vol_of(m.start()) == '卷三十二' else '本纪'
        segs.setdefault(key, []).append((CN2M[m.group(1)], m.group(2)))
    TANG = sorted({y for y, _ in shuo if 618 <= y <= 907})

    print('\n' + '=' * 84)
    print('  ★编年单调消歧 + 独立日食检验')
    print('=' * 84)
    allrows = []
    for seg, recs in segs.items():
        prev, rows, fail = 617, [], 0
        for m, g in recs:
            cands = [y for y in TANG if shuo.get((y, m), (0, 0, ''))[2] == g and y >= prev]
            if not cands:
                fail += 1; continue
            y = cands[0]; prev = y
            mo, d, _ = shuo[(y, m)]
            ok, beta = is_eclipse(y, mo, d)
            rows.append((y, m, g, mo, d, ok, beta))
        allrows.append((seg, rows, fail, len(recs)))
        hit = sum(1 for r in rows if r[5])
        print('  %-6s 指派成功 %d/%d(单调失败 %d)  ⇒ ★该日确有日食 **%d/%d = %.1f%%**'
              % (seg, len(rows), len(recs), fail, hit, len(rows),
                 100 * hit / len(rows) if rows else 0))
        print('        前6条:%s' % '; '.join(
            '%d年%s月%s→%d-%02d-%02d %s' % (y, MONTHS[m-1], g, y, mo, d, '★食' if ok else '无')
            for y, m, g, mo, d, ok, b in rows[:6]))
    # 合并统计 + 随机对照 + 二项检验
    rows = [r for _, rs, _, _ in allrows for r in rs]
    hit = sum(1 for r in rows if r[5]); n = len(rows)
    rng = random.Random(0); keys = [k for k in shuo if 618 <= k[0] <= 907]
    tr = []
    for _ in range(400):
        k = keys[rng.randrange(len(keys))]
        mo, d, _ = shuo[k]
        ok, _b = is_eclipse(k[0], mo, d)
        tr.append(ok)
    base = sum(tr) / len(tr)
    from math import comb
    p = sum(comb(n, i) * base**i * (1-base)**(n-i) for i in range(hit, n+1))
    print('\n  ── 合计 ──')
    print('  指派条目 %d;该日确有日食 **%d = %.1f%%**' % (n, hit, 100*hit/n if n else 0))
    print('  ★随机对照(唐代任取400个朔日):有日食比例 = **%.1f%%**' % (100*base))
    print('  二项检验 P(随机 ≥ %d/%d | p0=%.3f) = %.3g' % (hit, n, base, p))
    print()
    if n and p < 0.05 and hit/n > base:
        print('  ⇒ ★**史书所记之日真有日食的比例显著高于随机朔日**')
        print('     ⇒ 《新唐书》日食记录=**真实天象观测**(A−);柱A 逐条对验**首次做成**。')
    else:
        print('  ⇒ **未达显著** ⇒ 判 未测出。')
    print('  〔限定〕年份指派用**编年单调贪心**(不含日食信息),非年号逐条核对;')
    print('   "有日食"按朔时 |β|<1.4° 判=地球某处可见,**非**"长安可见"。')


# ═══════════════════════════════════════════════════════════════════════
# ★改进定年:DP 求**最大可指派数**的单调方案(仍不使用日食信息)
#   贪心取最早年会把记录挤到前段而耗尽候选(实测 92 条只指派 35 条)。
#   DP 目标 = 最多条目获得单调年份指派;目标函数**与日食无关**,故不是拿答案凑。
# ═══════════════════════════════════════════════════════════════════════
def dated_by_dp():
    sys.stdout.reconfigure(encoding='utf-8')
    shuo, eras = parse_table(TABLE)
    t = io.open(XTS, encoding='utf-8').read()
    vols = [(m.start(), m.group(0)) for m in re.finditer(r'卷[一二三四五六七八九十百]+', t)]
    def vol_of(p):
        last = '?'
        for vp, vn in vols:
            if vp <= p: last = vn
            else: break
        return last
    pat = re.compile(r'(正|二|三|四|五|六|七|八|九|十一|十二|十)月([%s][%s])朔，日有食之' % (GAN, ZHI))
    segs = {}
    for m in pat.finditer(t):
        key = '天文志' if vol_of(m.start()) == '卷三十二' else '本纪'
        segs.setdefault(key, []).append((CN2M[m.group(1)], m.group(2)))
    TANG = sorted({y for y, _ in shuo if 618 <= y <= 907})

    print('\n' + '=' * 84)
    print('  ★DP 最大单调指派 + 独立日食检验')
    print('=' * 84)
    allrows = []
    for seg, recs in segs.items():
        cand = [[y for y in TANG if shuo.get((y, m), (0, 0, ''))[2] == g] for m, g in recs]
        n = len(recs)
        # dp[i][y] = 用前 i 条、末年为 y 时的最大指派数;回溯取方案
        import bisect
        best = {}                                   # y -> (count, backptr)
        prev_best = {617: (0, None)}
        trace = []
        for i in range(n):
            cur = dict(prev_best)                   # 跳过第 i 条
            for y in cand[i]:
                # 找 <= y 的最优前驱
                ok = [(c, py) for py, (c, _) in prev_best.items() if py <= y]
                if not ok: continue
                c, py = max(ok)
                if y not in cur or cur[y][0] < c + 1:
                    cur[y] = (c + 1, (i, py))
            trace.append(cur)
            prev_best = cur
        # 回溯
        endy, (cnt, bp) = max(prev_best.items(), key=lambda kv: kv[1][0])
        assign = {}
        i = n - 1; y = endy
        while i >= 0:
            cur = trace[i]
            if y in cur and cur[y][1] is not None and cur[y][1][0] == i:
                assign[i] = y
                y = cur[y][1][1]
            i -= 1
        rows = []
        for i in sorted(assign):
            m, g = recs[i]; y = assign[i]
            mo, d, _ = shuo[(y, m)]
            ok, beta = is_eclipse(y, mo, d)
            rows.append((y, m, g, mo, d, ok, beta))
        hit = sum(1 for r in rows if r[5])
        allrows.append(rows)
        print('  %-6s 指派 **%d/%d**  ⇒ 该日确有日食 **%d/%d = %.1f%%**'
              % (seg, len(rows), len(recs), hit, len(rows), 100*hit/len(rows) if rows else 0))
    rows = [r for rs in allrows for r in rs]
    hit = sum(1 for r in rows if r[5]); n = len(rows)
    rng = random.Random(0); keys = [k for k in shuo if 618 <= k[0] <= 907]
    tr = []
    for _ in range(400):
        k = keys[rng.randrange(len(keys))]
        mo, d, _ = shuo[k]
        tr.append(is_eclipse(k[0], mo, d)[0])
    base = sum(tr)/len(tr)
    from math import comb
    p = sum(comb(n, i)*base**i*(1-base)**(n-i) for i in range(hit, n+1))
    print('\n  ── 合计 ── 指派 %d 条;真有日食 **%d = %.1f%%** | 随机基线 %.1f%% | 二项 p = %.3g'
          % (n, hit, 100*hit/n, 100*base, p))
    if p < 0.05 and hit/n > base:
        print('  ⇒ ★显著:史书所记之日真有日食的比例远高于随机朔日。')


# ═══════════════════════════════════════════════════════════════════════
# ★独立性自查(引自 modular-mind 增益台账 2026-08-09 全表降级警告的教训:
#   "把题×遍当独立样本 ⇒ p 虚高;正确单位是题")
#   本文件 main/dated_by_dp 用的是**解析二项检验**,它假设 84 条记录独立;
#   但 DP 单调指派把它们**链式耦合**(前一条的年份限制后一条)。
#   ⇒ 换**重采样零分布**:保持月份不动、只打乱干支(破坏与真实天象的对应),
#     跑**同一条 DP+日食流水线**,得到零分布,再看实测落在哪。
# ═══════════════════════════════════════════════════════════════════════
def resampling_null(n_trials=120):
    sys.stdout.reconfigure(encoding='utf-8')
    shuo, _ = parse_table(TABLE)
    t = io.open(XTS, encoding='utf-8').read()
    vols = [(m.start(), m.group(0)) for m in re.finditer(r'卷[一二三四五六七八九十百]+', t)]
    def vol_of(p):
        last='?'
        for vp,vn in vols:
            if vp<=p: last=vn
            else: break
        return last
    pat = re.compile(r'(正|二|三|四|五|六|七|八|九|十一|十二|十)月([%s][%s])朔，日有食之'%(GAN,ZHI))
    segs={}
    for m in pat.finditer(t):
        k='天文志' if vol_of(m.start())=='卷三十二' else '本纪'
        segs.setdefault(k,[]).append((CN2M[m.group(1)], m.group(2)))
    TANG=sorted({y for y,_ in shuo if 618<=y<=907})
    ecl_cache={}
    def ecl(y,m):
        key=(y,m)
        if key not in ecl_cache:
            mo,d,_=shuo[(y,m)]; ecl_cache[key]=is_eclipse(y,mo,d)[0]
        return ecl_cache[key]

    def run_pipeline(recs):
        """同一条 DP 最大单调指派 + 日食命中(与主结果完全同一流水线)"""
        cand=[[y for y in TANG if shuo.get((y,m),(0,0,''))[2]==g] for m,g in recs]
        n=len(recs); prev={617:(0,None)}; trace=[]
        for i in range(n):
            cur=dict(prev)
            for y in cand[i]:
                ok=[(c,py) for py,(c,_) in prev.items() if py<=y]
                if not ok: continue
                c,py=max(ok)
                if y not in cur or cur[y][0]<c+1: cur[y]=(c+1,(i,py))
            trace.append(cur); prev=cur
        endy,_=max(prev.items(), key=lambda kv: kv[1][0])
        assign={}; i=n-1; y=endy
        while i>=0:
            cur=trace[i]
            if y in cur and cur[y][1] is not None and cur[y][1][0]==i:
                assign[i]=y; y=cur[y][1][1]
            i-=1
        hits=sum(1 for i,yy in assign.items() if ecl(yy, recs[i][0]))
        return hits, len(assign)

    print('\n'+'='*84)
    print('  ★独立性自查:把解析二项检验换成**同流水线重采样零分布**')
    print('='*84)
    real_h=real_n=0
    for seg,recs in segs.items():
        h,nn=run_pipeline(recs); real_h+=h; real_n+=nn
    print('  实测(真实记录):指派 %d 条,命中 %d = **%.1f%%**'%(real_n,real_h,100*real_h/real_n))
    import statistics as st
    obs=real_h/real_n
    # Primary null: apply one global sexagenary offset. This preserves every
    # within-sequence ganzhi interval and the DP ordering difficulty while
    # breaking only the absolute calendar phase. Enumerate all 59 non-identity
    # offsets, so this is an exact finite randomization test, not Monte Carlo.
    gz_index={g:i for i,g in enumerate(GZ60)}
    shifted_null=[]
    for shift in range(1,60):
        h=nn=0
        for seg,recs in segs.items():
            shifted=[(m,GZ60[(gz_index[g]+shift)%60]) for m,g in recs]
            a,b=run_pipeline(shifted); h+=a; nn+=b
        shifted_null.append(h/nn if nn else 0.0)
    shifted_exceed=sum(1 for x in shifted_null if x>=obs)
    shifted_p=(shifted_exceed+1)/60.0  # identity permutation is the observation
    print('  主零模型(统一干支偏移1..59,保留序列间隔):均值 %.1f%%  最大 %.1f%%'
          %(100*st.mean(shifted_null),100*max(shifted_null)))
    print('  超越实测=%d/59;★精确随机化 p=(b+1)/60=%.4f'
          %(shifted_exceed,shifted_p))

    # Sensitivity analysis only: arbitrary label shuffling destroys chronology,
    # so it must not be the primary null for a monotone-DP statistic.
    rng=random.Random(0); null=[]
    for _ in range(n_trials):
        h=nn=0
        for seg,recs in segs.items():
            months=[m for m,_ in recs]
            gz=[g for _,g in recs]; rng.shuffle(gz)      # ★只打乱干支,月份不动
            a,b=run_pipeline(list(zip(months,gz))); h+=a; nn+=b
        null.append(h/nn if nn else 0.0)
    exceed=sum(1 for x in null if x>=obs)
    # Monte Carlo randomization p-value with the standard plus-one correction.
    # Zero exceedances is not p=0 and does not justify p<1/B.
    p=(exceed+1)/(len(null)+1)
    print('  敏感性零分布(逐条shuffle·破坏时间结构·%d 次):均值 %.1f%%  最大 %.1f%%'
          %(n_trials,100*st.mean(null),100*max(null)))
    print('  超越实测 = %d/%d;敏感性 Monte Carlo p_hat=(b+1)/(B+1)=%.4f'
          %(exceed,len(null),p))
    print('  (原解析二项 p=4.01e-45 已撤回:独立性假设未验)')
    if shifted_p < 0.05:
        print('  ⇒ ★**结论在保留序列结构的精确偏移检验下依然成立**;')
        print('     原二项 p 的绝对数值不可信;逐条shuffle仅作敏感性分析。')
    else:
        print('  ⇒ ★**保留序列结构的主零模型下不显著** ⇒ 原结论须降级。')
