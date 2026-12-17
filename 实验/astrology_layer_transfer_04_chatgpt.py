"""全球占星与八字算法结构语义 04。Python 3.10+，无外部库。
python -B 实验/astrology_layer_transfer_04_chatgpt.py
仅做位置与标签复算。--export 新路径.csv 另存明细，默认逐行核对随附 CSV。
"""
import argparse
import csv
import io
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

from astrology_role_comparison_chatgpt import GAN, ZHI, CYCLE, SIGNS, DOM, read_pair
from astrology_role_selection_02_chatgpt import month, hour, valid_columns

YBR = "寅卯辰巳午未申酉戌亥子丑"
DEG, SIGN, ROUND = 60, 1800, 21600  # 都以角分计
# P.Berl. 9825，Greenbaum & Jones 表3及正文。只取原位置与目标宫均无方括号者。
# 两交点的宫内分数相同，不作为两个独立精度样本。
BERLIN = (
    ("金星", "天秤", 29, 18, "天秤"),
    ("水星", "人马", 13, 53, "金牛"),
    ("升交点", "天蝎", 9, 40, "宝瓶"),
    ("降交点", "金牛", 9, 40, "狮子"),
    ("生前望", "金牛", 20, 30, "摩羯"),
)
METHODS = ("12全分", "13全分", "12去分", "13去分", "12整度加原位")
# 表面同名时，判断下一层是否需保留位置。
def advance(origin, offset):
    return (origin + offset) % 12


def column(i, k, beta):
    """i 从甲子零起。k 为从首月或首时起的偏移，beta 分别为 2 或 0。"""
    return CYCLE[(12*i + k + beta) % 60]


def recover_parent(b, q, beta):
    """保留母支编号 b、子柱 q，唯一反解母柱。只用在两个已给定的起法上。"""
    j = CYCLE.index(q)
    k = (j-beta) % 12
    p = ((j-k-beta) % 60) // 12
    # i = b+12t，t = 3(p-b) mod 5。
    return CYCLE[b + 12*((3*(p-b)) % 5)]


def bazi(writer):
    # 按卷597读起干并沿序推，与专题02函数及整柱形式三方核对。
    for beta, ring, starts, native, name in (
        (2, YBR, "丙戊庚壬甲", month, "年起月"),
        (0, ZHI, "甲丙戊庚壬", hour, "日起时"),
    ):
        pairs, reverse, without_phase, with_branch = {}, defaultdict(set), defaultdict(set), defaultdict(set)
        for i, parent in enumerate(CYCLE):
            for k, z in enumerate(ring):
                j = GAN.index(starts[GAN.index(parent[0]) % 5])
                q = GAN[(j + k) % 10] + z
                assert q == native(parent[0], z) + z == column(i, k, beta)
                assert q == CYCLE[(CYCLE.index(column(i, 0, beta)) + k) % 60]
                assert column(i+1, 0, beta) == CYCLE[(CYCLE.index(column(i, 11, beta))+1) % 60]
                assert recover_parent(ZHI.index(parent[1]),q,beta) == parent
                assert pairs.setdefault((i%5, z), q) == q
                reverse[q].add(i)
                without_phase[parent[1], z].add(q)
                with_branch[q, parent[1]].add(i)
        assert len(pairs) == len(reverse) == 60
        assert len(without_phase) == 144 and all(len(v) == 5 for v in without_phase.values())
        assert len(with_branch) == 720 and all(len(v) == 1 for v in with_branch.values())
        assert all(len(rows) == 12 and len({j % 5 for j in rows}) == 1 for rows in reverse.values())
        assert column(0,0,beta) != column(12,0,beta)  # 甲子、丙子同支，起干不同
        assert column(0,0,beta) == column(10,0,beta)  # 甲子、甲戌同组，起干相同
        print(name, "720组全部相符，5组母干×12子支足够；只留母支和子支有5解，子柱加母支有1解，已逐项反解")
        for phase in range(5):
            vals = [column(phase, k, beta) for k in range(12)]
            writer.writerow((name, GAN[phase]+GAN[phase+5], ring, "月或时依次递增", " ".join(vals), "同组起干相同"))
    # 一对有效反例，支序作宫号，0表示母宫内第1段。相对取段不等于保留绝对宫号。
    assert advance(0,0) == advance(12%12,0) and advance(0,0) != advance(10,0)
    for minute in range(24*60):
        from_zi = (minute+60) % (24*60)
        assert (from_zi*12)//1440 == from_zi//120
    # 《三命通会》醉醒子顺行例，甲子时的第一步先行一位。固定起法单列。
    assert [CYCLE[(0+1+y)%60] for y in (0,1)] == ["乙丑","丙寅"]


def fixture(writer):
    """1949年四个正午。按节月、北京时间。仅此时间窗，跳过寒露日，不作通用万年历。"""
    expected = {1: "己丑癸酉甲子庚午", 2: "己丑癸酉乙丑壬午",
                6: "己丑癸酉己巳庚午", 9: "己丑甲戌壬申丙午"}
    zero = date(1949,10,1)  # 紫金山天文台所列干支纪日锚点
    for d, ref in expected.items():
        day = date(1949,10,d)
        assert d != 8
        i = (day - zero).days % 60
        z = "酉" if d < 8 else "戌"
        m = column(CYCLE.index("己丑"), YBR.index(z), 2)
        h = column(i, ZHI.index("午"), 0)
        q = "己丑"+m+CYCLE[i]+h
        assert valid_columns(q) and q == ref
        yi = recover_parent(ZHI.index(q[1]), m, 2)
        di = recover_parent(ZHI.index(q[5]), h, 0)
        assert yi+m+di+h == ref
        # 保留四支，每对干中只见一干。四种遮法都须复原原盘。
        yz = q[:2] + month(q[0],q[3]) + q[3]
        dz = q[4:6] + hour(q[4],q[7]) + q[7]
        for ym in (yz,yi+m):
            for dh in (dz,di+h):
                assert ym+dh == ref
        writer.writerow(("连续纪日", day.isoformat(), "12:00 北京时间", "按节定月", " ".join((q[:2],m,CYCLE[i],h)), "避开交节当日"))
    assert expected[1][:4] == expected[2][:4] and expected[1][4:] != expected[2][4:]
    assert expected[1][4:6] != expected[6][4:6] and expected[1][-2:] == expected[6][-2:]
    print("四个历日通过。同月可异日，同一时柱可出自不同日柱。")
    # 只用两次立春与寒露的民用日期，刻意不输入交节时刻。以2月4日零时为原点。
    year = (date(1950,2,4)-date(1949,2,4)).days
    test_h = (date(1949,10,7)-date(1949,2,4)).days*24+12
    hanlu_h = (date(1949,10,8)-date(1949,2,4)).days*24
    # 等时间法的第8个边界是 (1-8/12)*首立春 + (8/12)*次立春，故上下界同宽。
    edge = year*24*8//12
    assert year == 365 and year*24*8%12 == 0
    assert edge+24 < test_h < hanlu_h and test_h < year*24*9//12
    ix = CYCLE.index("己丑")
    assert (column(ix,8,2),column(ix,7,2)) == ("甲戌","癸酉")
    writer.writerow(("等时反例","1949-10-07","两次立春均2月4日，寒露10月8日",
                     "立春间等分12段与按节比较","等时甲戌，按节癸酉","不要求交节分秒"))
    print("1949-10-07 正午，立春间等时取戌，按节仍取酉。")


def target(s, u, method):
    """传入母宫编号和宫内角分。四个算术候选，最后另有一个信息损失对照。"""
    if not (0 <= s < 12 and 0 <= u < SIGN):
        raise ValueError((s,u))
    full = u // DEG * DEG
    step = {"12全分": 12*u, "13全分": 13*u, "12去分": 12*full,
            "13去分": 13*full, "12整度加原位": 12*full+u}[method]
    return (SIGN*s + step) % ROUND


def coord(x):
    k,u = divmod(x, SIGN)
    return f"{SIGNS[k]}{u//60}°{u%60:02d}′"


def term(x):
    s,u = divmod(x,SIGN)
    return read_pair(SIGNS[s], u//60, u%60)[1]


def angles(writer):
    # 抄本只给目标宫。下列宫内度数是计算中间值。
    assert coord(target(0, 305, METHODS[0])) == "双子1°00′"
    assert coord(target(0, 660, METHODS[1])) == "狮子23°00′"
    assert coord(target(7, 1200, METHODS[1])) == "巨蟹20°00′"
    scores = Counter()
    for name, src, d, m, recorded in BERLIN:
        s, u = SIGNS.index(src), d*60+m
        for mode in METHODS:
            x = target(s,u,mode)
            ok = SIGNS[x//SIGN] == recorded
            scores[mode] += int(ok)
            writer.writerow(("纸草复算",name,coord(s*SIGN+u),mode,coord(x),
                             "原录"+recorded+("，同宫" if ok else "，异宫")))
    print("纸草无括号五条，只核目标宫", [(m,scores[m]) for m in METHODS])
    assert [scores[m] for m in METHODS] == [4,2,4,5,5]
    assert len({(d,m) for _,_,d,m,_ in BERLIN}) == 4
    for mode in METHODS[:2]:
        assert target(1,20*60+30,mode)//SIGN == 9  # 生前望不能区分12与13
    same, second = 0, 0
    for x in range(ROUND):
        s,u = divmod(x,SIGN)
        a,b,c,d,e = [target(s,u,mode) for mode in METHODS]
        k, r = divmod(u,150)
        assert divmod(a,SIGN) == (advance(s,k),12*r)
        assert b == 13*x % ROUND
        assert a == (b-u) % ROUND
        assert (a//SIGN - s) % 12 == k
        # 从立春起走 x 角分，整年压入30度。只测坐标转换，不拟合太阳速度。
        # 等价于将 x/12 角分按150角分分段。
        assert (x//12)//150 == x//SIGN
        same += int((a//SIGN) == (b//SIGN))
        assert d//DEG == e//DEG and term(d)==term(e)
        assert e-d == u%60
        second += int(target(*divmod(d,SIGN), METHODS[0])//SIGN !=
                      target(*divmod(e,SIGN), METHODS[0])//SIGN)
    print("21600角分格，12与13同宫", same, "异宫", ROUND-same)
    print("13去分和12整度加原位：一次投影同整度同界，假设再乘12时异宫", second)
    # 升交点用作区分精度的试验。未主张纸草实际执行第二次投影。
    diff = []
    for mode in METHODS[3:]:
        t = target(7, 580, mode)
        z = target(*divmod(t,SIGN), METHODS[0])
        diff.append((coord(t),coord(z)))
        writer.writerow(("假设再投", "升交点", coord(t), mode+"后再按12全分",coord(z),"无纸草二次输出"))
    assert diff == [("宝瓶27°00′","人马24°00′"), ("宝瓶27°40′","摩羯2°00′")]
    print("假设再投", diff)
    for s in range(12):
        # 取月内进度为某角分格对应的比例。28日每段56小时。
        for u in range(SIGN):
            k = (u*28*24)//(SIGN*56)
            assert target(s,u,METHODS[0])//SIGN == advance(s,k)
        nxt = advance(s,1)
        for mode, gap in ((METHODS[0],2),(METHODS[1],1)):
            first = target(nxt,0,mode)//SIGN
            last = target(s,1799,mode)//SIGN
            assert (first-last)%12 == gap
    return same,second


def chronos(writer):
    # Ptolemy IV.10 按已经走完的步数输入。年、月、日均保留所到位置。
    # 不把一年强作十二个28日，也不从该段硬推年末处理规则。
    locs=defaultdict(set)
    for s in range(12):
        locs[DOM[s]].add(s)
        for y in range(12):
            annual = advance(s,y)
            for m in range(12):
                monthly = advance(annual,m)
                for d in range(12):
                    assert advance(monthly,d) == (s+y+m+d)%12
    assert Counter(map(len,locs.values())) == {2:5,1:2}
    # 对“下一宫的主星”与“年内首段定额”问不同问题。57日来自《Mathesis》II.28。
    assert all(len({DOM[advance(a,1)] for a in places}) == len(places)
               for places in locs.values())
    first_days = {"水":57}  # 仅录本例所用水星
    assert first_days[DOM[2]] == first_days[DOM[5]] == 57
    assert DOM[2] == DOM[5] == "水"
    assert DOM[advance(2,1)] == "月" and DOM[advance(5,1)] == "金"
    for s in range(12):
        p=advance(s,1)
        writer.writerow(("年位",SIGNS[s],DOM[s],"下一宫偏移1",SIGNS[p]+"/"+DOM[p],
                         "仅按星名可还原"+str(len(locs[DOM[s]]))+"种原宫"))
    print("年、月、日位置传递",12**4,"个离散组合；星名反推宫位，五曜各两解，日月各一解")
    # 每小时等于60分钟。28天整除12段，每段56小时。两种长度仅作异读对照。
    assert 28*24 == 12*56 and 30*24 == 12*60
    assert (57//56,57//60) == (1,0)
    # 仅按位置顺序比较，分开记录连续性和原文证据。
    for n in (12,13):
        for s in range(12):
            slots=[advance(s,i) for i in range(n)]
            assert (advance(s,1)-slots[-1]) % 12 == (2 if n==12 else 1)
    # 比鲁尼 §522 英译所印到分钟的两个数。只做边界审计，不假定补法。
    month_min, segment_min = 28*1440+60+51, 2*1440+3*60+50
    assert month_min == 40431 and month_min-13*segment_min == 1
    writer.writerow(("边界复算","比鲁尼 §522","月段40431分","13段各3110分",
                     "40430分","相差1分，补法待核"))
    print("比鲁尼月段与13小段按印数相差1分钟，未把年内时长当作角度。")


def run():
    buf = io.StringIO()
    w = csv.writer(buf,lineterminator="\n")
    w.writerow(("检验","对象","输入或主管","操作","输出","核对范围"))
    bazi(w)
    fixture(w)
    same,second=angles(w)
    chronos(w)
    # 共同落在第 k 段，整数角分在 [150k,1800(k+1)/13)。右端开区间。
    count = sum((SIGN*(k+1)+12)//13 - 150*k for k in range(12))
    # 13倍整度模30遍历30个整度。每宫6个半度分界，每处30个角分跨界。
    assert (same,second) == (count*12, 12*6*30) == (10872,2160)
    print("通过。CSV 数据行",len(buf.getvalue().splitlines())-1)
    return buf.getvalue()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("请不要关闭断言")
    ap = argparse.ArgumentParser()
    ap.add_argument("--export",type=Path)
    dest=ap.parse_args().export
    csv_text=run()
    if dest:
        with dest.open("x",encoding="utf-8",newline="") as f:
            f.write(csv_text)
    else:
        assert Path(__file__).with_suffix(".csv").read_text(encoding="utf-8")==csv_text
        print("随附CSV逐行相同")
