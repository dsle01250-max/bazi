"""古代历法离散算子反向工程：仅检查数学编码，不是历史星历。

两个独立模块：
(1) 七曜行星时生成七日星期：24 mod 7 = 3。
(2) 现代回归黄道下的节气月建/六合/太阳宫：差异为0或1支。
绝不可将(2)中的等分回归宫当作汉宋历史十二次实际宿界。
运行: python 七曜24行星时_月建月将双模周期_20261031_chatgpt.py
"""
from math import floor

STEMS12 = ["子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥"]
CHALDEAN = ("土","木","火","日","金","水","月")


def ruler_sequence(hours_per_day: int = 24):
    """起点设为星期日；首个行星时为日。按行星时循环产生7天首时主星。"""
    return tuple(CHALDEAN[(3 + d * hours_per_day) % 7] for d in range(7))


def monthly_branch(lambda_sun: float) -> int:
    """现代定气节气月：立春315°从寅(2)起，逆时针黄经增30°后支序+1。"""
    return (2 + floor(((lambda_sun - 315) % 360) / 30)) % 12


def solar_tropical_branch(lambda_sun: float) -> int:
    """十二等分回归黄道：白羊0°是戌(10)，每增30°支序-1。"""
    r = floor((lambda_sun % 360) / 30)
    return (10 - r) % 12


def liuhe_partner(month_branch: int) -> int:
    """六合镜像: 子=0...亥=11 -> 伙伴=1-B mod12."""
    return (1 - month_branch) % 12


def earth_heliocentric_branch_in_same_labels(lambda_sun: float) -> int:
    """太阳地心黄经与地球日心黄经反向180°，用同一套回归宫支名编码。"""
    return solar_tropical_branch((lambda_sun + 180) % 360)


def check():
    expected_week = ("日","月","火","水","木","金","土")
    assert ruler_sequence(24) == expected_week
    assert ruler_sequence(12) != expected_week

    n_match = n_one = 0
    samples = []
    # 一年黄经360°，每0.05°取区间中点，共7200，避免正好取边界。
    for i in range(7200):
        lam = (i + 0.5) / 20
        b = monthly_branch(lam)
        j_fixed = liuhe_partner(b)
        j_sun = solar_tropical_branch(lam)
        diff = (j_sun - j_fixed) % 12
        assert diff in (0, 1), (lam, diff)
        if diff == 0:
            n_match += 1
        else:
            n_one += 1
        assert earth_heliocentric_branch_in_same_labels(lam) == (j_sun + 6) % 12
        if any(abs(lam - x) < .03 for x in (315.025,330.025,345.025,0.025,15.025)):
            samples.append((lam, STEMS12[b], STEMS12[j_fixed], STEMS12[j_sun], diff))
    assert (n_match, n_one) == (3600, 3600)

    # 同一月份前后半区：前半差一支，后半完全一致。
    for start in range(315, 675, 30):
        b = monthly_branch(start % 360)
        assert (solar_tropical_branch((start + 7.5) % 360) -
                liuhe_partner(b)) % 12 == 1
        assert (solar_tropical_branch((start + 22.5) % 360) -
                liuhe_partner(b)) % 12 == 0

    return n_match, n_one, samples


if __name__ == "__main__":
    match, off_one, examples = check()
    print("24行星时 -> 七曜星期:", ruler_sequence(24))
    print("12时段每段只推进一曜的错误对照:", ruler_sequence(12))
    print(f"7200段黄经采样：六合吻合{match}，相差一宫{off_one}")
    print("样例(黄经/建支/固定六合将/真实回归太阳宫支/差支):", examples)
    print("PASS：此程序未测试历史恒星宫界、朔望月、真实上升点、岁差或传播史。")
