#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
传承引擎 · 九执历源模块 jiuzhi (v0.1, 2026-06-03)
==================================================
《开元占经》卷104《天竺九执历经》(瞿昙悉达译, 718) = 印度天文/历法入华一手。
喂 vedic_gen 的**史源锚**:把"唐代实际收到的印度天文参数"编码，与 vedic_gen(今印度算法)
及中国大衍历对照，坐实传承判别器——**九执历718传入 vs 大衍历未采纳(架构借·核心本土)**。

研究定位(守§1/§2):历法/传承史一手参数对照，非命运解读。
一手参数(《开元占经》卷104，经易學網/Wikisource/新浪转录；★数字待对四库本终校§4)：
  - 天竺度法 = 周天360度、60进(分秒)；vs 中国大衍历 365.25度/100进。
  - 太阳迟疾 6段差(每15°)：35 32 27 22 13 5 (分)，累计134分=2°14′=日行差极值。
  - 月亮迟疾 6段差：77 71 61 47 30 10 (分)，累计296分=4°56′=月行差极值(印度月manda≈5°)。
  - 罗睺(阿修)：「置积日以六千七百九十四除之」→ 周期6794日、逆行(=月交点)。
  - 阿修历元值：「五相二十四度四十分」→ 5*30°+24°40′=174.6667°；按术文从该位逆推。
依赖：可选 vedic_gen(交叉引用 Rāhu)
"""
import datetime
import math

DUFA = dict(zhou=360, jin=60, note='印度360度·60进 vs 中国大衍历365.25度·100进')
SUN_CHADIFF  = [35, 32, 27, 22, 13, 5]    # 太阳迟疾6段差(分)，每段15°
MOON_CHADIFF = [77, 71, 61, 47, 30, 10]   # 月亮迟疾6段差(分)
RAHU_PERIOD_DAYS = 6794                    # 罗睺(阿修)周期日数，逆行(开元占经卷104)
MODERN_NODE_PERIOD_DAYS = 6798.38           # 今月交点回归周期近似(日)
J2000_JD = 2451545.0

# 源内阿修历元值：五相二十四度四十分。相=30°，分=1/60°。
RAHU_EPOCH_LON_DEG = 5 * 30 + 24 + 40 / 60

# 《九执历》术文说「二月春分朔」且「今起显/明庆二年丁巳岁二月一日，以为历首」。
# 这里给一个可复现实算锚：用 ephem 对657年春分附近朔作JD换算；四库影印逐字/历日校订前标近似。
RAHU_SOURCE_EPOCH = {
    'jd': 1961106.3669369216,
    'longitude_deg': RAHU_EPOCH_LON_DEG,
    'label': '显庆二年丁巳二月一日≈657春分后近朔；原文: 二月春分朔 / 历首',
    'source': '开元占经ch1974 lines 5,13,49',
}

# 九执历正弦表「推月间量命段法」= 中国首份三角函数表(Āryabhaṭa系)。
# R(全数/半径)=3438分;每段225分=3°45′,共24段;表给"段差",累计=jyā(R·sinθ)。
# 原文锚(开元占经卷104逐字证):第一225/第二并449/第三并671/第四并890…末「并三千四百三十八」。
JYA_R = 3438
JYA_SEG = 3.75                             # 每段3°45′
JYA_DIFF = [225,224,222,219,215,210,205,199,191,183,174,164,154,143,131,119,106,93,79,65,51,37,22,7]

def jya_cum():                             # 各段累计正弦值(jyā), 末=3438
    out, s = [], 0
    for d in JYA_DIFF:
        s += d; out.append(s)
    return out

def jya(deg):                              # 九执历正弦 jyā(θ)=R·sinθ, 表内线性插值
    deg = deg % 360
    if deg > 180: return -jya(deg-180)
    if deg > 90: deg = 180-deg
    cum = jya_cum(); x = deg/JYA_SEG; i = int(x); f = x-i
    if i >= 24: return JYA_R
    base = cum[i-1] if i > 0 else 0
    return base + f*JYA_DIFF[i]

def cumulative(diffs):
    out, s = [], 0
    for d in diffs:
        s += d; out.append(s)
    return out   # 各15°节点累计行差(分)

def rahu_daily_deg():
    return 360.0 / RAHU_PERIOD_DAYS        # 罗睺每日行度(逆)

def _julian_day_from_datetime(dt):
    """Gregorian/proleptic Gregorian datetime -> Julian Day, UTC-like naive."""
    y, m = dt.year, dt.month
    day = dt.day + (dt.hour + (dt.minute + (dt.second + dt.microsecond / 1_000_000) / 60) / 60) / 24
    if m <= 2:
        y -= 1
        m += 12
    a = y // 100
    b = 2 - a + a // 4
    return int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + day + b - 1524.5

def julian_day(value):
    """Accept JD float, datetime/date, ISO date string, or ephem.Date-like value."""
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, datetime.datetime):
        return _julian_day_from_datetime(value)
    if isinstance(value, datetime.date):
        return _julian_day_from_datetime(datetime.datetime(value.year, value.month, value.day))
    if isinstance(value, str):
        return julian_day(datetime.datetime.fromisoformat(value))
    try:
        import ephem
        return float(ephem.julian_date(value))
    except Exception as exc:
        raise TypeError(f'unsupported date/JD value: {value!r}') from exc

def _epoch_parts(epoch):
    """Normalize epoch={jd/date, longitude_deg} or (date_or_jd, lon_deg)."""
    if epoch is None:
        epoch = RAHU_SOURCE_EPOCH
    if isinstance(epoch, dict):
        jd0 = epoch.get('jd', epoch.get('date'))
        lon0 = epoch.get('longitude_deg', epoch.get('lon', epoch.get('longitude')))
    else:
        jd0, lon0 = epoch
    if jd0 is None or lon0 is None:
        raise ValueError('epoch must provide jd/date and longitude_deg/lon')
    return julian_day(jd0), float(lon0) % 360

def rahu_longitude(epoch, date):
    """九执历阿修/罗睺黄经(度): 从历元初值按6794日周期逆行传播。

    epoch: dict 或 (date_or_jd, lon_deg)。传 None 时使用本文件的源内近似历元锚。
    date: 目标 date/datetime/ISO字符串/JD。
    """
    jd0, lon0 = _epoch_parts(epoch)
    elapsed = julian_day(date) - jd0
    return (lon0 - rahu_daily_deg() * elapsed) % 360

def modern_mean_ascending_node(date):
    """现代月升交点平均黄经近似；与 qizheng_engine/vedic_gen 同一低阶公式。"""
    d = julian_day(date) - J2000_JD
    return (125.04452 - 0.0529537648 * d) % 360

def signed_delta(a, b):
    return (a - b + 180) % 360 - 180

def compare():
    out = ["=== 九执历(718, 开元占经卷104) 源参数 × 今/中国 对照 ===",
           f"度法：九执 周天{DUFA['zhou']}度/{DUFA['jin']}进(印度)  ‖  中国大衍历 365.25度/100进"]
    # 罗睺
    out.append(f"罗睺(月交点·逆)：九执 {RAHU_PERIOD_DAYS}日 ({rahu_daily_deg():.5f}°/日)  ‖  今 {MODERN_NODE_PERIOD_DAYS}日 → 差{MODERN_NODE_PERIOD_DAYS-RAHU_PERIOD_DAYS:.1f}日({(MODERN_NODE_PERIOD_DAYS-RAHU_PERIOD_DAYS)/MODERN_NODE_PERIOD_DAYS*100:.2f}%，唐印度值已极准)")
    j2k_rahu = rahu_longitude(RAHU_SOURCE_EPOCH, J2000_JD)
    j2k_node = modern_mean_ascending_node(J2000_JD)
    out.append(f"罗睺历元值：5相24°40′={RAHU_EPOCH_LON_DEG:.4f}°；从源内历首传播到J2000={j2k_rahu:.2f}°，今平均升交点≈{j2k_node:.2f}°，差{signed_delta(j2k_rahu, j2k_node):+.2f}°")
    try:
        import vedic_gen as v
        if 'Rahu罗(升交)' in v.VIM_LORDS or any('Rahu' in x for x in v.VIM_LORDS):
            out.append("  ↔ vedic_gen 用 Rāhu/Ketu(月交点) = 九执历718把'罗睺=交点'引入中国的现代对应。")
    except Exception:
        pass
    # 迟疾极值
    out.append(f"太阳行差极值：九执 {sum(SUN_CHADIFF)}分=2°14′ (累计{cumulative(SUN_CHADIFF)})  ‖  今equation of center≈1°55′(印度manda偏大)")
    out.append(f"月亮行差极值：九执 {sum(MOON_CHADIFF)}分=4°56′ (累计{cumulative(MOON_CHADIFF)})  ‖  印度月manda≈5°(今椭圆项6°17′)")
    # 正弦表(中国首份三角函数表)验证：jyā vs R·sinθ
    errs = [abs(jya(t) - JYA_R*math.sin(math.radians(t))) for t in range(0, 91)]
    out.append(f"正弦表「推月间量命段法」(R={JYA_R},24段×3°45′,中国首份三角函数表)：")
    out.append(f"  累计前4段={jya_cum()[:4]}(原文225/449/671/890✓) 末={jya_cum()[-1]}(原文「并三千四百三十八」✓)")
    out.append(f"  jyā(30°)={jya(30):.0f}(真R·sin30={JYA_R*0.5:.0f}) jyā(45°)={jya(45):.0f}(真{JYA_R*math.sin(math.radians(45)):.0f}) jyā(90°)={jya(90):.0f}")
    out.append(f"  全表vs真R·sinθ 最大误差={max(errs):.1f}分={max(errs)/60:.3f}°(唐印度三角表精度)")
    # ★判别器
    out.append("\n★传承判别器(架构借·核心本土)：")
    out.append("  九执历(718)带来：360度法 + 正弦/迟疾表(三角法) + 罗睺交点 + 60进 = 完整印度数理天文。")
    out.append("  但大衍历(一行,729)未采纳：仍用中国365.25度/100进 + 二次内插(非正弦表) + 自算交点。")
    out.append("  → 印度数理'器'被接触/译出/比较，未被核心历采纳;正与 vedic_gen 所示")
    out.append("    'daśā/印度算法被知而未纳'同构。九执历=该判别器最硬的一手物证。")
    return "\n".join(out)

if __name__ == '__main__':
    import sys; sys.stdout.reconfigure(encoding='utf-8')
    print(compare())
