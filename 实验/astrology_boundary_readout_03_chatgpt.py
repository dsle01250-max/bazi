"""专题03。把位置、段号与标签分开检验。只读两张原表，不把日数和角度互换。
在仓库根目录运行 python -B 实验/astrology_boundary_readout_03_chatgpt.py
"""
from itertools import pairwise
from astrology_role_comparison_chatgpt import (
    CANG, ELEM, GAN, ORDER, SIGNS, duty, edges, read_pair,
)

MONTHS = tuple("寅卯辰巳午未申酉戌亥子丑")


def month_at(z, day):
    """第1日至第30日，依《三命通会》卷二首套司事表。"""
    if not 1 <= day <= 30:
        raise ValueError(day)
    last = 0
    for j, (name, n) in enumerate(ORDER[z], 1):
        last += n
        if day <= last:
            return z, j, name
    raise AssertionError(z)


def bound_at(sign, arcmin):
    """埃及界表，宫内整数角分。计算采用左闭右开。"""
    if not 0 <= arcmin < 1800:
        raise ValueError(arcmin)
    for j, (lo, hi, planet) in enumerate(edges(SIGNS.index(sign)), 1):
        if 60*lo <= arcmin < 60*hi:
            return sign, j, planet
    raise AssertionError(sign)


def element(name):
    if name in GAN:
        return ELEM[name]
    if name in ("土", "艮土", "坤土"):
        return "土"
    raise ValueError(name)


def changes(rows):
    # 末项接回首项。保留父位置和段号，即使标签相同也不消去边界。
    return [(a, b) for a, b in pairwise(rows + rows[:1]) if a[:2] != b[:2]]


def check():
    days = [month_at(z, d) for z in MONTHS for d in range(1, 31)]
    sky = [bound_at(s, m) for s in SIGNS for m in range(1800)]
    assert all(x[2] == duty(x[0], i % 30 + 1) for i, x in enumerate(days))
    assert all(x[2] == read_pair(x[0], (i % 1800)//60, i % 60)[1]
               for i, x in enumerate(sky))
    assert CANG["卯"] == "乙" and month_at("卯", 1)[2] == "甲"
    assert CANG["酉"] == "辛" and month_at("酉", 7)[2] == "庚"
    assert month_at("卯", 7)[2] == "甲" and month_at("卯", 8)[2] == "乙"
    assert bound_at("白羊", 359)[2] == "木" and bound_at("白羊", 361)[2] == "金"

    cn, gr = changes(days), changes(sky)
    mc = [(a, b) for a, b in cn if a[0] != b[0]]
    gc = [(a, b) for a, b in gr if a[0] != b[0]]
    assert (len(cn), len(gr), len(mc), len(gc)) == (32, 60, 12, 12)
    assert {a[0] for a, b in mc if a[2] == b[2] and a[2] in GAN} == set("寅卯辰巳午申酉戌亥子")
    assert {(a[0], b[0]) for a, b in mc if a[2] != b[2]} == {("未","申"), ("丑","寅")}
    assert all(element(a[2]) == element(b[2]) for a, b in mc)
    same = [(a[0], b[0], a[2]) for a, b in gc if a[2] == b[2]]
    assert same == [("室女", "天秤", "土"), ("天秤", "天蝎", "火")]
    assert all(a[2] != b[2] for seq in (cn, gr) for a,b in seq if a[0] == b[0])
    # 月份改变而干名不变也会过段。合并阴阳后，四正内部的换干在五行上不可见。
    assert {a[0] for a,b in cn if a[0] == b[0] and element(a[2]) == element(b[2])} == set("子卯午酉")
    for title, seq in (("换月", mc), ("换宫", gc)):
        for a, b in seq:
            print(title, *a, "→", *b)
    print("换月12处，10处干名相同，2处只核到土。换宫12处，2处界主相同。")
    # 醉醒子的主气另按春季累计日序读取，拒绝把季内主气与首表的司事拼成一表。
    spring = ["阳木"]*36 + ["阴木"]*36 + ["戊土"]*18
    assert (days[5], spring[5]) == (("寅", 2, "丙"), "阳木")
    assert (days[68], spring[68]) == (("辰", 2, "壬"), "阴木")
    for i in (6, 30, 31, 38, 69, 73):
        print("春季模式日序", i, "首表", days[i-1], "醉醒子主气", spring[i-1])
    print("未计算实际节月长度、推运弧或年数。")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("请打开断言")
    check()
