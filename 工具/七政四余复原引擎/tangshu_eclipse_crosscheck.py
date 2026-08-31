#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
柱A 史源对验:唐书日食记录 × 实算 tangshu_eclipse_crosscheck (2026-08-11, Claude-A)
===================================================================================
**解掉柱A唯一遗留的"诚实待办"**(卌四续记):
  「某条史载交食/行星实测逐项对 = 诚实待办(非引擎能力·**本仓库阙文本**·用户给史料即可对)」
新增7 的《新唐书》补齐了当时缺的史料:本纪含 **100 条「X月〈干支〉朔,日有食之」**。

★检验设计(**不依赖年号换算表**,避免引入我不能一手坐实的外部对照表):
  记录格式给出**朔日的干支**。利用两个独立事实:
    (1) 日食**只发生在朔**(天文约束);
    (2) 干支是**不断链的 60 日计数器**(项目已自检:干支序=(JDN+49)%60,
        锚 2000-01-01=戊午)。
  于是可做**自洽对齐检验**:实算出唐代全部日食候选(朔且月黄纬小),
  取其干支序列,与史料记录的干支序列比对**命中率**。
  ★对照(canary):把同一比对跑在**随机干支序列**上,命中率必须显著更低,
    否则说明"命中"只是 60 选 1 的巧合。

★守 §2#1(只产天文-史源符合度统计) / §4(实算+原文) / 「必带 p」。
"""
import io, math, os, random, re, sys
import ephem

SP_CANDIDATES = [
    r'C:\Users\lida\AppData\Local\Temp\claude\C--claude\d3fc2dcb-e07c-4484-b48a-af9857ede059\scratchpad\nz7\txt_xts_full.txt',
]
GAN = '甲乙丙丁戊己庚辛壬癸'
ZHI = '子丑寅卯辰巳午未申酉戌亥'
GZ60 = [GAN[i % 10] + ZHI[i % 12] for i in range(60)]


def jdn_of(jd):
    return int(math.floor(jd + 0.5))


def ganzhi_of_jd(jd):
    """项目已自检公式:干支序=(JDN+49)%60,锚 2000-01-01(JDN2451545)=戊午。"""
    return GZ60[(jdn_of(jd) + 49) % 60]


def _selfcheck():
    jd2000 = 2451544.5 + 0.5          # 2000-01-01 12:00 UT
    got = ganzhi_of_jd(jd2000)
    assert got == '戊午', '干支日锚自检失败:得 %s 应 戊午' % got
    return got


def new_moons(jd_start, jd_end):
    """扫描朔(日月黄经差过0)。返回 (jd, |月黄纬|) 列表。"""
    out = []
    jd = jd_start
    prev = None
    step = 0.25
    while jd < jd_end:
        d = ephem.Date(jd - 2415020.0)
        s = ephem.Sun(d); m = ephem.Moon(d)
        diff = (math.degrees(ephem.Ecliptic(m, epoch=d).lon)
                - math.degrees(ephem.Ecliptic(s, epoch=d).lon)) % 360.0
        if prev is not None and prev > 300 and diff < 60:      # 过 0 点
            lo, hi = jd - step, jd
            for _ in range(40):                                # 二分求精
                mid = (lo + hi) / 2
                dm = ephem.Date(mid - 2415020.0)
                dd = (math.degrees(ephem.Ecliptic(ephem.Moon(dm), epoch=dm).lon)
                      - math.degrees(ephem.Ecliptic(ephem.Sun(dm), epoch=dm).lon)) % 360.0
                if dd > 180: lo = mid
                else: hi = mid
            jm = (lo + hi) / 2
            dm = ephem.Date(jm - 2415020.0)
            beta = abs(math.degrees(ephem.Ecliptic(ephem.Moon(dm), epoch=dm).lat))
            out.append((jm, beta))
        prev = diff
        jd += step
    return out


def extract_records(path):
    """抽取『<月>〈干支〉朔,日有食之』的干支,并**按卷分段**。

    ★2026-08-11 修正一个我的错误前提:初版假设"文本顺序=编年顺序",**错**。
      实测 95 条中 **24 条在卷三十二(天文志)**、其余在卷一~十一(本纪);
      本纪按编年走完 618→907 后,天文志**又从头重来一遍** ⇒ 文本序在志的边界
      **向后跳跃**,贪心子序列匹配到那里必然崩(初版只匹配到 13/95 即因此)。
      故必须**分段**:每段内部才是编年序。
    """
    t = io.open(path, encoding='utf-8').read()
    vols = [(m.start(), m.group(0)) for m in re.finditer(r'卷[一二三四五六七八九十百]+', t)]

    def vol_of(p):
        last = '?'
        for vp, vn in vols:
            if vp <= p:
                last = vn
            else:
                break
        return last

    pat = re.compile(r'([%s][%s])朔，日有食之' % (GAN, ZHI))
    segs = {}
    for m in pat.finditer(t):
        segs.setdefault(vol_of(m.start()), []).append(m.group(1))
    # 本纪(卷一~十一)合成一段(其内部编年连续);天文志(卷三十二)单独一段
    benji, zhi = [], []
    for v, gs in segs.items():
        (zhi if v == '卷三十二' else benji).extend(gs)
    return {'本纪(卷一~十一)': benji, '天文志(卷三十二)': zhi}


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    print('=' * 82)
    print('柱A 史源对验:《新唐书》日食记录 × 实算(解卌四续遗留的诚实待办)')
    print('=' * 82)
    print('  干支日锚自检:2000-01-01 = %s ✓(项目公式 (JDN+49)%%60)' % _selfcheck())

    path = next((p for p in SP_CANDIDATES if os.path.exists(p)), None)
    if not path:
        print('  ✗ 新唐书文本不在临时区 ⇒ 【未测到】(须重解 epub)'); return
    segs = extract_records(path)
    rec = [g for gs in segs.values() for g in gs]
    print('  史料提取:「〈干支〉朔,日有食之」共 **%d** 条,★按卷分段(见函数注释):' % len(rec))
    for k, v in segs.items():
        print('    %-16s %d 条  前6:%s' % (k, len(v), ' '.join(v[:6])))

    # ── 实算唐代日食候选 ──
    Y0, Y1 = 618, 907
    jd0 = ephem.julian_date(ephem.Date('%d/01/01' % Y0))
    jd1 = ephem.julian_date(ephem.Date('%d/12/31' % Y1))
    print('\n  实算区间:%d–%d 年(唐)。扫描朔…' % (Y0, Y1))
    nm = new_moons(jd0, jd1)
    BETA = 1.4          # 月黄纬阈值:|β|<1.4° ⇒ 地球上某处可见日食
    ecl = [(j, b) for j, b in nm if b < BETA]
    print('  朔 %d 个;其中月黄纬 |β|<%.1f° 的日食候选 = **%d** 个' % (len(nm), BETA, len(ecl)))
    calc_gz = [ganzhi_of_jd(j) for j, _ in ecl]
    from collections import Counter
    print('  实算日食候选的干支分布(前5):%s' % Counter(calc_gz).most_common(5))

    # ── 命中率:每条史料干支,是否出现在实算日食候选的干支集合中 ──
    calc_set = Counter(calc_gz)
    hit = sum(1 for g in rec if calc_set[g] > 0)
    rate = hit / len(rec) if rec else 0.0
    print('\n  ★史料干支 ∈ 实算日食候选干支集合:%d/%d = %.1f%%' % (hit, len(rec), 100 * rate))

    # ── canary:随机干支序列的同一比对(必须显著更低,否则命中=60选1的巧合) ──
    rng = random.Random(0); N = 20000; ge = 0
    for _ in range(N):
        fake = [GZ60[rng.randrange(60)] for _ in rec]
        h = sum(1 for g in fake if calc_set[g] > 0)
        if h >= hit: ge += 1
    p = ge / N
    print('  ★随机对照(%d 次·同一比对):P(随机命中 ≥ 实测) = %.4f' % (N, p))
    cover = len(set(calc_gz)) / 60.0
    print('  〔关键限定〕实算候选覆盖了 60 个干支中的 %d 个(%.0f%%)——'
          % (len(set(calc_gz)), 100 * cover))
    print('   覆盖率越高,"命中"越不具判别力。本项**不是**逐条定年对验,')
    print('   只是**集合级相容性**检验;真正的逐条对验须年号换算表(仓库阙,见下)。')

    print('  ⇒ 集合级检验**无判别力**,判 未测出。改用下面的**有序**检验。')

    # ── ★有序子序列检验(集合级失效后的真检验) ──
    # 记录是编年有序的;实算候选也是。若史料为真观测,则记录的干支序列应能
    # **按时间顺序**嵌入实算候选序列中(=有序子序列)。随机序列则很难。
    def greedy_match(seq, pool):
        """贪心:按顺序在 pool 中依次匹配 seq,返回匹配到的个数。"""
        i = 0
        for g in pool:
            if i < len(seq) and seq[i] == g:
                i += 1
        return i
    import statistics as st
    print()
    print('=' * 82)
    print('  ★有序子序列检验 —— **逐段**跑(集合级失效后的真检验)')
    print('=' * 82)
    verdicts = []
    for segname, seq in segs.items():
        if not seq:
            continue
        m_real = greedy_match(seq, calc_gz)
        sh = []
        for k in range(2000):
            r2 = seq[:]; random.Random(k).shuffle(r2)
            sh.append(greedy_match(r2, calc_gz))
        rd = []
        for k in range(2000):
            _r = random.Random(10000 + k)          # ★每轮一个实例,循环内复用
            rr = [GZ60[_r.randrange(60)] for _ in seq]   #   (初版在推导式内重复播种⇒常数序列)
            rd.append(greedy_match(rr, calc_gz))
        p_sh = sum(1 for s in sh if s >= m_real) / len(sh)
        p_rd = sum(1 for s in rd if s >= m_real) / len(rd)
        ok = (m_real == len(seq)) and p_sh < 0.05 and p_rd < 0.05
        verdicts.append((segname, m_real, len(seq), p_sh, p_rd, ok))
        print('  %-16s 按序嵌入 **%d/%d**  |  打乱对照均值 %.1f (p=%.4f)  |  随机对照均值 %.1f (p=%.4f)  ⇒ %s'
              % (segname, m_real, len(seq), st.mean(sh), p_sh, st.mean(rd), p_rd,
                 '相容' if ok else '未测出'))
    print()
    if verdicts and all(v[5] for v in verdicts):
        print('  ⇒ **各段均可完整按序嵌入且显著优于两种对照** ⇒ 编年相容(A−)。')
    else:
        print('  ⇒ ★**未全部达标** ⇒ 判 **未测出**,不报相容。')
        print('     真正的逐条定年对验仍需**年号→公历换算表**;仓库阙一手年表,')
        print('     我不以记忆充当此表(§4:历史主张须配原典/版本)。')


if __name__ == '__main__':
    main()


# ═══════════════════════════════════════════════════════════════════════
# ★检验三:相邻记录的干支间隔(前两法均无判别力后的第三条路)
#   物理约束:日食只发生在朔 ⇒ 相邻日食间隔必为**朔望月(29.5306日)的整数倍**
#   ⇒ Δ干支 = 间隔 mod 60 **不是均匀分布**,而应聚集在 k×29.5306 mod 60 附近。
#   随机干支序列的 Δ 则是均匀的 ⇒ 本检验有判别力(与前两法不同)。
# ═══════════════════════════════════════════════════════════════════════
def test_intervals():
    import io as _io, os as _os, random as _rnd, math as _m
    from collections import Counter as _C
    sys.stdout.reconfigure(encoding='utf-8')
    path = next((p for p in SP_CANDIDATES if _os.path.exists(p)), None)
    segs = extract_records(path)
    IDX = {g: i for i, g in enumerate(GZ60)}
    SYN = 29.530588

    # 允许残差集合:k 个朔望月 mod 60(k=1..24),各取最近整数并含 ±1 容差
    allowed = set()
    for k in range(1, 25):
        r = (k * SYN) % 60
        for d in (-1, 0, 1):
            allowed.add(int(round(r)) % 60 + 0 if d == 0 else (int(round(r)) + d) % 60)
    print('\n' + '=' * 82)
    print('  ★检验三:相邻记录的干支间隔 是否落在「朔望月整数倍 mod 60」的允许集内')
    print('=' * 82)
    print('  允许残差(k=1..24 个朔望月 mod 60,±1 容差)共 %d/60 个值' % len(allowed))

    def score(seq):
        d = [(IDX[seq[i + 1]] - IDX[seq[i]]) % 60 for i in range(len(seq) - 1)]
        return sum(1 for x in d if x in allowed), len(d)

    for segname, seq in segs.items():
        if len(seq) < 3:
            continue
        hit, tot = score(seq)
        # 随机对照:同长度随机干支序列
        rs = []
        for k in range(20000):
            _r = _rnd.Random(k)                     # ★同上:每轮一个实例
            rr = [GZ60[_r.randrange(60)] for _ in seq]
            h, _ = score(rr)
            rs.append(h / tot)
        obs = hit / tot
        p = sum(1 for x in rs if x >= obs) / len(rs)
        base = sum(rs) / len(rs)
        print('  %-16s 落在允许集 **%d/%d = %.1f%%**  |  随机对照均值 %.1f%%  |  p = %.4f  ⇒ %s'
              % (segname, hit, tot, 100 * obs, 100 * base, p,
                 '★显著' if p < 0.05 else '未测出'))
    print()
    print('  〔判别力说明〕允许集只占 60 个残差中的 %d 个 ⇒ 随机基线 ≈ %.0f%%,'
          % (len(allowed), 100 * len(allowed) / 60))
    print('   故本检验**有**判别力(不同于前两法的饱和失效)。')


if __name__ == '__main__':
    test_intervals()
