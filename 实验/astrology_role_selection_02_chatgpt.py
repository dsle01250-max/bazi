"""全球占星技术语义结构 02。Python 3.10+，只核对明干位置和纸草读数的条件。
在仓库根目录运行 python 实验/astrology_role_selection_02_chatgpt.py
沿用专题 01 的黄道宫主、埃及界以及六十柱。输入有 OCR 异文的地方以报告为准。
程序不评价格局，不推算实际生时、真实历日或吉凶。请保持断言开启。
"""
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

from astrology_role_comparison_chatgpt import GAN, ZHI, CYCLE, SIGNS, DOM, read_pair, WITNESS

# 对应专题 02 先遮例评再判断的原记录。统一行尾，保留末尾换行。
LOCK = "4ea52a002828f1f8eed6d08340df6db0bafbb2f305051d8712fee444581989f5"
BLIND = Path(__file__).with_name("astrology_role_selection_02_blind_chatgpt.json")


def month(y, z):
    # 甲己起丙寅，按建寅月序前进。子丑属本年最后两月。
    return GAN[(2 * GAN.index(y) + 2 + (ZHI.index(z) - 2) % 12) % 10]


def hour(d, z):
    return GAN[(2 * GAN.index(d) + ZHI.index(z)) % 10]


def valid_columns(s):
    return (len(s) == 8 and all(s[i:i+2] in CYCLE for i in range(0, 8, 2))
            and month(s[0], s[3]) == s[2] and hour(s[4], s[7]) == s[6])


def layouts(d, z, wanted):
    """仅年干、月柱、日干、时柱。年支、日支有意留空。wanted 是非日干的最小多重集。"""
    out = set()
    for y, h in product(GAN, ZHI):
        m, t = month(y, z), hour(d, h)
        if Counter(y + m + t) >= Counter(wanted):
            out.add(y + m + z + d + t + h)
    # 独立核对。全取60年柱、该日干的6个日柱与12时支，按五组起干表生成并投影。
    wide = Counter()
    for yp, dp, h in product(CYCLE, (x for x in CYCLE if x[0] == d), ZHI):
        start_m = '丙戊庚壬甲'[GAN.index(yp[0]) % 5]
        start_h = '甲丙戊庚壬'[GAN.index(dp[0]) % 5]
        m = (GAN * 3)[GAN.index(start_m) + '寅卯辰巳午未申酉戌亥子丑'.index(z)]
        t = (GAN * 3)[GAN.index(start_h) + ZHI.index(h)]
        s = yp + m + z + dp + t + h
        assert valid_columns(s)
        if all((yp[0]+m+t).count(x) >= wanted.count(x) for x in set(wanted)):
            wide[s[0]+s[2:5]+s[6:]] += 1
    assert wide == Counter({x: 36 for x in out})
    return out


def bazi():
    s = BLIND.read_text(encoding="utf-8")
    assert sha256(s.encode()).hexdigest() == LOCK
    cases = dict((k, pillars) for k, pillars, *_ in json.loads(s)["cases"])
    assert list(cases) == list("ABCDEF") and all(map(valid_columns, cases.values()))
    assert not valid_columns("壬戌丁未戊甲乙卯")
    assert not valid_columns("甲子丙寅癸丑戊子")  # 癸日子时起壬，不能搬用辛日时干
    assert valid_columns("甲申壬申乙巳戊寅")  # 开评后另核，不计为第七条遮评
    print("遮评记录散列与六造柱位通过。另核薛例，负控两条通过。")
    for d in "辛癸":
        slots = layouts(d, "寅", "甲丙")
        assert len(slots) == 16
        assert {v for v in slots if v.startswith("甲")} == {
            "甲丙寅"+d+hour(d, h)+h for h in ZHI}
        print(d+"日寅月明见甲丙", len(slots), " ".join(sorted(slots)))
    assert all(hour("辛", h) != hour("癸", h) for h in ZHI)
    checks = [
        ("癸", "寅", "甲丙戊", {"甲丙寅癸戊午", "戊甲寅癸丙辰"}),
        ("辛", "寅", "甲丙戊", {"甲丙寅辛戊子", "甲丙寅辛戊戌", "戊甲寅辛丙申"}),
        ("甲", "寅", "庚辛丙", {"辛庚寅甲丙寅", "丙庚寅甲辛未"}),
        ("甲", "卯", "庚辛丙", {"丙辛卯甲庚午"}),
        ("甲", "寅", "辛辛丙", set()), ("甲", "卯", "辛辛丙", {"丙辛卯甲辛未", "辛辛卯甲丙寅"}),
        ("甲", "寅", "庚辛乙", {"辛庚寅甲乙丑", "辛庚寅甲乙亥"}),
    ]
    for d, z, pool, expected in checks:
        found = layouts(d, z, pool)
        assert found == expected, (d, z, pool, found)
        print(d+"日"+z+"月，明干"+pool, " ".join(sorted(found)) or "无")
    # 〈论十干合而不合〉另限年丙，不能把另一个双辛布局也当成原句。
    assert {p for p in layouts("甲", "卯", "辛辛丙") if p[0] == "丙"} == {"丙辛卯甲辛未"}
    # B 和 C 的柱位可行，去留依据原评，程序不由干名判合。
    assert all(cases[k][:1]+cases[k][2:5] == "辛庚寅甲" for k in "BC")


def official_food():
    """只问官与食神能否分在年时，以固定日干和月支分组。去留判断在程序之外。"""
    seen = {}
    for d, z in product(GAN[::2], ZHI):
        i = GAN.index(d)
        # 对五个阳日干，七杀、正官、食神分别偏移 6、7、2。第二行独立逐项核名。
        kill, officer, food = (GAN[(i + off) % 10] for off in (6, 7, 2))
        assert kill+officer+food == dict(甲="庚辛丙", 丙="壬癸戊", 戊="甲乙庚",
                                      庚="丙丁壬", 壬="戊己甲")[d]
        found = layouts(d, z, kill+officer+food)
        if found:
            seen[d+z] = found
            # 去掉假设将要解释的结果。只考察输入能否发生所需变化。
            spans = {abs((p[0]+p[1]+d+p[4]).index(officer)
                         - (p[0]+p[1]+d+p[4]).index(food)) for p in found}
            assert len(spans) == 1 and len({p[1] for p in found}) == 1
            print("官杀食", d+z, "官食相距", min(spans), "个柱位", " ".join(sorted(found)))
    assert (len(seen), sum(map(len, seen.values()))) == (30, 44)
    changes = {k for k, v in seen.items() if len({s[0]+s[1]+s[4] for s in v}) > 1}
    assert changes == {"甲子", "甲寅", "丙戌", "戊申", "庚午", "壬辰"}
    print("固定阳日干和月支的60组中，30组可明见官杀食，共44种省支排列。",
          "6组可交换干序，0组可单换官食间距。")


def giessen():
    # 先复现两个 319 年盘读法，严格保留方向。
    known = {k: read_pair(z, d, m) for k, z, d, m, _ in WITNESS}
    assert known["上升"][0] == "水"
    assert known["水星"] == known["生前最近一次望"][::-1] == "木金"
    # Zellmann-Rohrer 2026, Table 2 pp.497–499。仅取重建星体所在宫的并集，
    # 两栏相同。月亮取巨蟹或狮子；绝不把偕升星、原抄行星或上升混为一栏。
    occupied = {"日": ("双子",), "月": ("巨蟹", "狮子"), "土": ("金牛",),
                "木": ("室女",), "火": ("狮子",), "金": ("金牛",), "水": ("巨蟹",)}
    ruler = dict(zip(SIGNS, DOM, strict=True))
    assert {s for s in SIGNS if ruler[s] == "木"} == {"人马", "双鱼"}

    def follow(z, pos):
        return {ruler[p] for p in pos[ruler[z]]}

    results = {z: follow(z, occupied) for z in SIGNS}
    assert len(results) == 12 and set.union(*results.values()) == set("日月金水")
    assert all(results[s] == {"水"} for s in ("人马", "双鱼"))
    assert not any("木" in x for x in results.values())
    # 贴近表内土星与白羊座偕升星的差异，试加白羊。另人为加人马作阳性对照。
    stress = dict(occupied, 土=("金牛", "白羊"))
    assert not any("木" in follow(z, stress) for z in SIGNS)
    positive = dict(occupied, 土=("人马",))
    assert {z for z in SIGNS if "木" in follow(z, positive)} == {"摩羯", "宝瓶"}
    for z, values in results.items():
        print("上升", z, "守护星", ruler[z], "递查主星", "/".join(sorted(values)))
    # 双子为疑补。第21度可读为序数 20°至21°，兼核21°记点与校者另算18°23′。
    readings = {(20, m) for m in range(60)} | {(21, 0), (18, 23)}
    assert {read_pair("双子", d, m)[::-1] for d, m in readings} == {"火水"}
    assert read_pair("双子", 11, 30)[::-1] == "木水"  # 换界阳性对照
    print("P.Giss. 1 | 所列重建下，递查木主 0/12。若补双子，逆读朔点得火水。",
          "残字若读火星须另议。没有可独立评分的分权者。")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("请不要使用 -O 关闭断言")
    bazi()
    official_food()
    giessen()
