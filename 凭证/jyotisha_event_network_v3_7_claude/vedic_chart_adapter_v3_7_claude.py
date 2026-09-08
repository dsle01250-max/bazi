#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""命理 skill 的吠陀盘 → v3.7 chart schema 适配器（Claude-A, 2026-09-08）
========================================================================
把本仓库既有的 `工具/传承引擎/vedic_gen.py`（mingli-paipan skill 的 `--system vedic`
后端）的**真实天文计算**接进 Jyotiṣa 事件网络 v3.7，补上 v3.6 结构上缺的两层：

  ① **度数**——v3.6 的 NatalTopology 只有拓扑（`lorded_house → placement_house`），
     没有宫内度数。本项目 2026-08-10 的 `jyotisa_btrack_engine.py` 已经量化过这一层：
     「"势"层（依赖网络）只剩【拓扑】、位置信息全丢……压缩发生在【位→势】这一步」。
  ② **真算的 MD/AD**——v3.6 的 MD/AD 是事件自带的字符串（"Rahu/Saturn"），
     没有任何计算。这里从月亮 Nakṣatra 起 Vimśottarī，真算出大限/小限。

★★证据级边界（必须跟着结论一起走，别只抄结果）：
  · **天文层可锚**：黄经、Lagna、Rāhu/Ketu、Nakṣatra 全部来自 pyephem 实算 +
    Lahiri(Chitrapakṣa) 定义，可被星历打脸 ⇒ 这一层是硬的。
  · **Vimśottarī 的规则层没有本地 A− 锚**：`VIM_LORDS` / `VIM_YEARS`
    （[7,20,6,10,7,18,16,19,17]=120）在 vedic_gen 里没有源典引用；本仓库
    `书籍/Brihat_Parashara_Hora_Shastra/` 只有 45 章，止于 "Avasthas of Grahas"(p.103)，
    **Dasha 部分不在本地语料内**（全文 "Vimshottari" 仅出现 1 次）。
  · **Antardaśā 的比例细分（AD 年数 = MD年 × AD主星年 / 120）是本文件新写的工程重构**，
    标 **C 级**，`evidence_grade` 字段随输出一起带出，不得当古典原句用。
  ⇒ 一句话：**skill 补的是【实现】，不是【证据级】。** 时间轴的源典空洞依然在。

★另有一处会静默出错的接口差异（本文件按序号映射规避）：
  `core_frame.SIGNS` 用 **室女／人马／宝瓶**，v3.6 的 `SIGN_ALIASES` 用
  **处女／射手／水瓶** —— 直接按名字传，这三个星座会 `sign_index()→None`，
  静默变成 `data_missing`，不会报错。

研究定位（守 CLAUDE.md §1/§2#1）：产出**结构盘**，不对个体下命运断言；
本文件的演示用**中性历元**，不使用任何真人生辰。

用法：
    python 凭证/jyotisha_event_network_v3_7_claude/vedic_chart_adapter_v3_7_claude.py
"""

from __future__ import annotations

import datetime
import json
import math
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

REPO = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO / "工具" / "传承引擎"))

EN_SIGNS = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
            "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]
# vedic_gen 的中文行星名 → v3.6/v3.7 的英文名
EN_PLANET = {"日": "Sun", "月": "Moon", "水": "Mercury", "金": "Venus",
             "火": "Mars", "木": "Jupiter", "土": "Saturn"}
# 星座序 → 主星（v3.6 的 lorded_houses 需要它；用 vedic_gen 的 DOM 反转得到）
VIM_EVIDENCE = {
    "astronomy": "A（pyephem 实算 + Lahiri/Chitra 定义，可被星历打脸）",
    "vimshottari_rule": "B/C（本地 BPHS 45 章无 Dasha 部分；规则出处未挂章号）",
    "antardasha_subdivision": "C（本文件工程重构：MD年 × AD主星年 / 120）",
}


def _load_vedic():
    import vedic_gen as vd
    return vd


def structured_chart(Y, Mo, D, h, mi, lat, lon, tz):
    """返回 v3.7 chart schema + 度数 + Vimśottarī（MD 与 AD）。"""
    import ephem
    vd = _load_vedic()
    ut = datetime.datetime(Y, Mo, D, h, mi) - datetime.timedelta(hours=tz)
    ay = vd.ayanamsa(ut)

    def sid(trop):
        return (trop - ay) % 360

    def lon_of(body):
        return math.degrees(ephem.Ecliptic(body(ut)).lon) % 360

    sign_lord = {}
    for zh, signs in vd.DOM.items():
        for s in signs:
            sign_lord[s] = EN_PLANET[zh]

    # Lagna（sidereal 上升）
    obs = ephem.Observer()
    obs.lat, obs.lon, obs.date = str(lat), str(lon), ut
    lst = float(obs.sidereal_time())
    eps, phi = math.radians(23.4373), math.radians(lat)
    asc_trop = math.degrees(math.atan2(
        math.cos(lst), -(math.sin(lst) * math.cos(eps) + math.tan(phi) * math.sin(eps)))) % 360
    asc = sid(asc_trop)
    asc_sign = int(asc // 30)

    planets, moon_sid = {}, None
    bodies = [("日", ephem.Sun), ("月", ephem.Moon), ("水", ephem.Mercury),
              ("金", ephem.Venus), ("火", ephem.Mars), ("木", ephem.Jupiter),
              ("土", ephem.Saturn)]
    for zh, body in bodies:
        x = sid(lon_of(body))
        s = int(x // 30)
        name = EN_PLANET[zh]
        if zh == "月":
            moon_sid = x
        dignity = None
        if s in vd.DOM[zh]:
            dignity = "own"
        elif s == vd.EXA_SIGN[zh]:
            dignity = "exalted"
        planets[name] = {
            "sign": EN_SIGNS[s],
            "deg_in_sign": round(x % 30, 4),          # ★v3.6 完全没有这一层
            "sidereal_longitude": round(x, 4),
            "house": (s - asc_sign) % 12 + 1,
            "lorded_houses": sorted((sg - asc_sign) % 12 + 1
                                    for sg, ld in sign_lord.items() if ld == name),
            "dignity": dignity,
        }

    # 交点：Rāhu 升交、Ketu 降交（不主宫，lorded_houses 留空）
    jd = ephem.julian_date(ut)
    node = (125.04452 - 0.0529537648 * (jd - 2451545.0)) % 360
    for name, val in (("Rahu", sid(node)), ("Ketu", sid((node + 180) % 360))):
        s = int(val // 30)
        planets[name] = {"sign": EN_SIGNS[s], "deg_in_sign": round(val % 30, 4),
                         "sidereal_longitude": round(val, 4),
                         "house": (s - asc_sign) % 12 + 1,
                         "lorded_houses": [], "dignity": None}

    # ── Vimśottarī：MD（vedic_gen 已有）+ AD（本文件新增，C 级工程重构）──
    span = 360.0 / 27
    nak = int(moon_sid // span)
    frac = (moon_sid % span) / span
    lord0 = nak % 9
    balance = vd.VIM_YEARS[lord0] * (1 - frac)

    def _en(vl):
        return vl.split("(")[0].rstrip("罗木土水金火日月计").strip() or vl

    periods, age = [], 0.0
    for k in range(9):
        li = (lord0 + k) % 9
        years = balance if k == 0 else float(vd.VIM_YEARS[li])
        md_lord = _en(vd.VIM_LORDS[li])
        ad = []
        a_age = age
        for j in range(9):
            aj = (li + j) % 9
            # ★C 级工程重构：AD 年数 = 该 MD 全长 × AD 主星年 / 120
            ad_years = vd.VIM_YEARS[li] * vd.VIM_YEARS[aj] / 120.0
            ad.append({"ad_lord": _en(vd.VIM_LORDS[aj]),
                       "years": round(ad_years, 3),
                       "start_age": round(a_age, 3)})
            a_age += ad_years
        periods.append({"md_lord": md_lord, "years": round(years, 3),
                        "start_age": round(age, 3),
                        "is_partial_first": k == 0,
                        "antardasha": ad})
        age += years

    return {
        "schema": "v3.7-chart",
        "asc_sign": EN_SIGNS[asc_sign],
        "asc_deg_in_sign": round(asc % 30, 4),
        "asc_sidereal_longitude": round(asc, 4),
        "ayanamsa": round(ay, 4),
        "planets": planets,
        "sambandha": [],          # 本适配器不臆造关系边；须显式登记
        "vargas": {},             # ★vedic_gen 无分盘；D7/D9 仍是缺口
        "vimshottari": {"moon_nakshatra_index": nak + 1,
                        "moon_nakshatra": vd.NAK[nak],
                        "first_lord": _en(vd.VIM_LORDS[lord0]),
                        "first_balance_years": round(balance, 3),
                        "periods": periods},
        "evidence_grade": VIM_EVIDENCE,
        "known_gaps": ["无分盘(D7/D9…) ⇒ DomainConfirmation 的 varga 要求无法满足",
                       "sambandha 不自动生成 ⇒ MDTransmission 仍需显式登记",
                       "Vimśottarī 规则层与 AD 细分无本地 A− 源典锚"],
    }


def demo():
    # ★中性历元（J2000 正午，格林尼治），不使用任何真人生辰
    ch = structured_chart(2000, 1, 1, 12, 0, 51.4778, 0.0, 0)
    print("=" * 78)
    print("  命理 skill 吠陀盘 → v3.7 chart 适配器 · 中性历元 J2000-01-01 12:00 UT @Greenwich")
    print("=" * 78)
    print("  ayanāṃśa = %.4f°   Lagna = %s %.2f°"
          % (ch["ayanamsa"], ch["asc_sign"], ch["asc_deg_in_sign"]))
    print("\n  %-9s %-12s %8s %6s %-16s %s" % ("graha", "sign", "deg", "house", "lorded_houses", "dignity"))
    for n, p in ch["planets"].items():
        print("  %-9s %-12s %8.3f %6d %-16s %s"
              % (n, p["sign"], p["deg_in_sign"], p["house"],
                 str(p["lorded_houses"]), p["dignity"] or ""))
    v = ch["vimshottari"]
    print("\n  月 Nakṣatra[%d] %s → 起限主 %s，首限余 %.2f 年"
          % (v["moon_nakshatra_index"], v["moon_nakshatra"], v["first_lord"], v["first_balance_years"]))
    p0 = v["periods"][0]
    print("  MD 序列：" + " → ".join("%s(%.1fy)" % (p["md_lord"], p["years"]) for p in v["periods"][:5]))
    print("  ★AD（v3.6 完全没有这一层；本文件 C 级工程重构）%s 大限内前 4 个小限：" % p0["md_lord"])
    for a in p0["antardasha"][:4]:
        print("     %-9s %.3f 年（起于 %.2f 岁）" % (a["ad_lord"], a["years"], a["start_age"]))

    print("\n  ★证据级（随输出一起带，别只抄结果）")
    for k, val in ch["evidence_grade"].items():
        print("     %-26s %s" % (k, val))
    print("\n  ★已知缺口")
    for g in ch["known_gaps"]:
        print("     · " + g)

    # 接进 v3.7：证明这张盘能直接喂
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "v37", Path(__file__).resolve().parent / "jyotisha_event_network_v37_claude.py")
    v37 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(v37)
    topo = v37.build_natal_topology(ch)
    print("\n  ★喂进 v3.7 的 build_natal_topology：边数=%d，failures=%d"
          % (len(topo["edges"]), len(topo["failures"])))
    ev = {"sample_id": "neutral_demo", "chart_id": "neutral",
          "md": "Jupiter", "ad": "Saturn", "period": "demo",
          "domain": "structure_demo", "agency": "None", "evidence_scope": "unknown",
          "observed_text": "", "participation": "unknown",
          "outcome_sign": "unknown", "magnitude": "unknown"}
    r = v37.evaluate_event(ev, ch)
    print("  ★evaluate_event：stage_ok=%s" % json.dumps(r["stage_ok"], ensure_ascii=False))
    print("     PairProcess sign 来源 = %s ，relative_house = %s"
          % (r["PairProcess"].get("sign_provenance"), r["PairProcess"].get("relative_house")))
    print("     （evidence_scope=unknown ⇒ validation_status=%s，本演示不产生任何研究主张）"
          % r["validation_status"])
    return 0


if __name__ == "__main__":
    raise SystemExit(demo())
