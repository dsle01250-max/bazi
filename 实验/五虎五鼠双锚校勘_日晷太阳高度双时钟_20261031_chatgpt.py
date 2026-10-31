# -*- coding: utf-8 -*-
"""五虎遁/五鼠遁：两个时间尺度的十干派生，与月建×时支日照模型。
这是天文技术逆向实验；不研究个人吉凶，也不把十干误作直接物理角度。
运行: python 五虎五鼠双锚校勘_日晷太阳高度双时钟_20261031_chatgpt.py
依赖: Python3标准库。
"""
import math

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
EPS = math.radians(23.7)


def tiger_month_stem(year_stem, month_from_yin):
    """寅月编号0..丑月11，严格连续的五虎遁。"""
    assert 0 <= year_stem < 10 and 0 <= month_from_yin < 12
    return (2 * year_stem + 2 + month_from_yin) % 10


def mouse_hour_stem(day_stem, hour_branch):
    """子时编号0..亥时11，严格连续的五鼠遁。"""
    assert 0 <= day_stem < 10 and 0 <= hour_branch < 12
    return (2 * day_stem + hour_branch) % 10


def tiger_from_absolute_branch(year_stem, month_branch):
    """传入真正地支编码子0至亥11时，必须恢复寅起的月序。"""
    m = (month_branch - 2) % 12
    return tiger_month_stem(year_stem, m)


def old_wrong_universal(year_stem, month_branch):
    """旧备忘的错误绝对支位统一公式，仅作负控制。"""
    return (2 * year_stem + month_branch) % 10


def sun_altitude(latitude_deg, lambda_sun_deg, true_solar_time_hour):
    """太阳中心理想几何高度：赤纬由公转相位决定，时角由地球自转决定。"""
    phi = math.radians(latitude_deg)
    lam = math.radians(lambda_sun_deg)
    delta = math.asin(math.sin(EPS) * math.sin(lam))
    H = math.radians(15 * (true_solar_time_hour - 12))
    sinalt = math.sin(phi) * math.sin(delta) + (
        math.cos(phi) * math.cos(delta) * math.cos(H))
    return math.degrees(math.asin(max(-1, min(1, sinalt))))


def month_center(lambda_deg):
    m = int(((lambda_deg - 315) % 360) // 30)
    return (315 + 30 * m + 15) % 360


def time_center(hour):
    h = int(((hour + 1) % 24) // 2)
    return 2 * h  # 子时0点，寅时4点，卯时6点，午时12点


def check_stems():
    mismatch = []
    month_stems = []
    hour_stems = []
    for y in range(10):
        for m in range(12):
            b = (2 + m) % 12
            correct = tiger_month_stem(y, m)
            assert correct == tiger_from_absolute_branch(y, b)
            assert correct == (12 * y + m + 2) % 10
            if old_wrong_universal(y, b) != correct:
                mismatch.append((STEMS[y], BRANCHES[b],
                                 STEMS[correct],
                                 STEMS[old_wrong_universal(y, b)]))
            month_stems.append(correct)
    for d in range(10):
        for h in range(12):
            correct = mouse_hour_stem(d, h)
            assert correct == (12 * d + h) % 10
            hour_stems.append(correct)
    # 无论跨年寅月还是跨日子时，连续干都加一；当前周期内每5个大周期归零
    for seq in [month_stems, hour_stems]:
        assert all((seq[i] - seq[i-1]) % 10 == 1
                   for i in range(1, len(seq)))
        assert all(seq[i] == seq[i+60] for i in range(60))
    assert len(mismatch) == 20
    assert {x[1] for x in mismatch} == {"子", "丑"}
    assert tiger_month_stem(0, 0) == 2  # 甲年寅月丙
    assert tiger_month_stem(0, 10) == 2  # 甲年子月丙
    assert tiger_month_stem(0, 11) == 3  # 甲年丑月丁
    assert mouse_hour_stem(0, 0) == 0   # 甲日子时甲
    assert mouse_hour_stem(1, 0) == 2   # 乙日子时丙
    return mismatch


def ablation(latitude_deg):
    """周年与日内时钟独立压缩：比较日照高度误差，而非占星准确率。
    太阳黄经0.5°网格×真太阳时间0.25h网格；
    参照太阳中心、几何地平，不计折射/太阳视半径/轨道非匀速。
    """
    total, count_flip = [0.,0.,0.],[0,0,0]
    n = 0
    for i in range(720):
        lam = (i + 0.5) * 0.5
        ml = month_center(lam)
        for j in range(96):
            t = j * 0.25
            ht = time_center(t)
            exact = sun_altitude(latitude_deg, lam, t)
            estimates = [
                sun_altitude(latitude_deg, ml, t),
                sun_altitude(latitude_deg, lam, ht),
                sun_altitude(latitude_deg, ml, ht),
            ]
            for k in range(3):
                total[k] += abs(exact - estimates[k])
                if (exact > 0) != (estimates[k] > 0):
                    count_flip[k] += 1
            n += 1
    assert n == 69120
    return [round(x/n, 4) for x in total], [
        round(100*x/n, 3) for x in count_flip]


if __name__ == "__main__":
    errors = check_stems()
    print("旧五虎公式不符：",len(errors),"/120；仅发生于子丑月")
    print("例(年干, 月支, 正确, 旧错):",errors[:4])
    print("两个周期均满足：年/月或日/时连续天干递增，60小周期回归")
    for phi in (0,20,35,50):
        mae, flip = ablation(phi)
        print(f"纬度{phi}°, 69120样本 日照高度MAE[月/时/月时]={mae}；"
              f"日夜错判比例%={flip}")
    print("北纬35° 06:00夏至/冬至太阳高度:",
          round(sun_altitude(35,90,6),3),
          round(sun_altitude(35,270,6),3))
    print("PASS：本实验验证数值规则，不证明古代十干具有可直接测量的光照角度。")
