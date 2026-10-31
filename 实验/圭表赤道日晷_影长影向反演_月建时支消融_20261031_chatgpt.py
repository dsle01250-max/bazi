# -*- coding: utf-8 -*-
"""历法推理11：日晷两种几何，月建/时支信息量消融与日影反演。

层级：真太阳黄经λ→赤纬δ；地方真太阳时t→时角H；
水平竖直圭表影长与方位；赤道式日晷晷面角度。
月建B将λ量化成起点315°、间隔30°区间的中心；
时支h将日内真太阳时量化为每两小时中心。
注意：使用现代回归黄道、固定黄赤交角23.7°、理想地平。
这不是汉宋文献的宫界仿真，更不是占星准确率。
无需第三方依赖：python 圭表赤道日晷_影长影向反演_月建时支消融_20261031_chatgpt.py
"""
import math

EPS = math.radians(23.7)
RAD = math.pi / 180
DEG = 180 / math.pi


def wrap360(x):
    return x % 360


def circdist(a, b):
    return abs(((a - b + 180) % 360) - 180)


def solar_vector(latitude, longitude_sun, t_true_solar):
    """当地水平坐标方向余弦E=东、N=北、U=上；太阳时角午正=0。
    地球自转产生H，公转位置产生δ。没有光照时不返回有效影子。
    """
    phi = latitude * RAD
    lam = longitude_sun * RAD
    delta = math.asin(math.sin(EPS) * math.sin(lam))
    H = (t_true_solar - 12) * 15 * RAD
    east = -math.cos(delta) * math.sin(H)
    north = (math.cos(phi) * math.sin(delta)
             - math.sin(phi) * math.cos(delta) * math.cos(H))
    up = (math.sin(phi) * math.sin(delta)
          + math.cos(phi) * math.cos(delta) * math.cos(H))
    altitude = math.asin(max(-1, min(1, up))) * DEG
    # 正规化到竖直表高=1，水平影向量
    sh_east = (-east / up) if up > 0 else None
    sh_north = (-north / up) if up > 0 else None
    sh_length = math.hypot(sh_east, sh_north) if up > 0 else None
    sh_azimuth = (math.atan2(-east, -north) * DEG) % 360
    return dict(e=east, n=north, u=up, alt=alt,
                dec=delta * DEG, h_angle=H * DEG,
                sh_e=sh_east, sh_n=sh_north,
                sh_len=sh_length, sh_az=sh_azimuth)


def reconstruct_from_shadow(latitude, sh_east, sh_north):
    """单次竖直表杆完整影向量 + 已知纬度和北向，精确反解太阳时角和赤纬。
    只有在太阳高于地平时存在可用的有限影子。
    """
    U = 1 / math.sqrt(1 + sh_east**2 + sh_north**2)
    E, N = -sh_east * U, -sh_north * U
    phi = latitude * RAD
    sin_delta = math.sin(phi) * U + math.cos(phi) * N
    dec = math.asin(max(-1, min(1, sin_delta))) * DEG
    cos_delta_cosH = math.cos(phi) * U - math.sin(phi) * N
    H = math.atan2(-E, cos_delta_cosH) * DEG
    return H, dec


def month_center(lam):
    idx = math.floor(((lam - 315) % 360) / 30)
    return (315 + 30 * idx + 15) % 360


def month_id(lam):
    return math.floor(((lam - 315) % 360) / 30)


def hour_center(t):
    h = math.floor(((t + 1) % 24) / 2)
    return (2 * h) % 24


def equatorial_shadow_angle(t_true_solar):
    """北/南表面上的赤道晷影时线，取南北面自身坐标后角度模180/360。
    每2真太阳小时相差30°；是否有影线另由太阳高度、赤纬决定。
    """
    return (15 * (t_true_solar - 12) + 180) % 360


def model_ablation(phi):
    """可比样本：真模型+3种粗化的太阳高度均在15..75°。
    仅该共同样本比较影长/影向，避免靠近地平影长无界爆炸。
    全天判暗比较另在全部真实白昼样本统计。
    """
    n_common = n_day = 0
    sum_az = [0., 0., 0.]
    sum_len = [0., 0., 0.]
    sum_vec = [0., 0., 0.]
    false_dark = [0, 0, 0]
    for i in range(720):
        lam = (i + .5) * .5
        mlam = month_center(lam)
        for j in range(96):
            t = j * .25 + .125  # 非恰好分界点，防数值舍入产生伪错
            ht = hour_center(t)
            true = solar_vector(phi, lam, t)
            variants = (solar_vector(phi, mlam, t),
                        solar_vector(phi, lam, ht),
                        solar_vector(phi, mlam, ht))
            if true["alt"] > 0:
                n_day += 1
                for k, v in enumerate(variants):
                    false_dark[k] += int(v["alt"] <= 0)
            if not (15 <= true["alt"] <= 75):
                continue
            if not all(15 <= v["alt"] <= 75 for v in variants):
                continue
            n_common += 1
            for k, v in enumerate(variants):
                sum_az[k] += circdist(true["sh_az"], v["sh_az"])
                sum_len[k] += abs(true["sh_len"] - v["sh_len"])
                sum_vec[k] += math.hypot(
                    true["sh_e"] - v["sh_e"], true["sh_n"] - v["sh_n"])
    return {
        "lat": phi, "daylight": n_day, "common": n_common,
        "false_dark_pct": [round(100 * z / n_day, 3) for z in false_dark],
        "azimuth_mae_deg": [round(z / n_common, 3) for z in sum_az],
        "shadow_length_mae_per_gnomon":
            [round(z / n_common, 4) for z in sum_len],
        "shadow_vector_mae_per_gnomon":
            [round(z / n_common, 4) for z in sum_vec],
    }


def inversion_test():
    """只取真实太阳高度>5°。单次测量恢复太阳时角H及赤纬δ，
    但同一δ对应两个λ，月建不能在至日前后统一解除这个二义性。
    """
    n_inv, max_H, max_dec = 0, 0., 0.
    for lat in (0,20,35,50):
        for i in range(720):
            lam = (i + .5) * .5
            for j in range(96):
                t = j * .25 + .125
                true = solar_vector(lat, lam, t)
                if true["alt"] <= 5:
                    continue
                H, dec = reconstruct_from_shadow(
                    lat, true["sh_e"], true["sh_n"])
                max_H = max(max_H, circdist(H, true["h_angle"]))
                max_dec = max(max_dec, abs(dec - true["dec"]))
                n_inv += 1
    assert max_H < 1.e-9 and max_dec < 1.e-9, (max_H, max_dec)

    ambiguous = 0
    for i in range(7200):
        lam = (i + .5) / 20
        dec = math.asin(math.sin(EPS) * math.sin(lam * RAD))
        a = math.asin(math.sin(dec)/math.sin(EPS)) * DEG
        lam1 = a % 360
        lam2 = (180 - a) % 360
        ambiguous += int(month_id(lam1) == month_id(lam2))
    assert ambiguous == 1200
    return n_inv, max_H, max_dec, ambiguous


def control_examples():
    rows=[]
    for lam, name in ((0, "春分"), (90,"夏至"), (270,"冬至")):
        v9 = solar_vector(35, lam, 9)
        v12 = solar_vector(35, lam, 12)
        rows.append((name, round(v9["sh_az"],2),
                    round(v12["sh_az"],2),
                    round(circdist(v9["sh_az"], v12["sh_az"]),2),
                    round(v9["sh_len"],3),
                    round(v12["sh_len"],3)))
    assert circdist(equatorial_shadow_angle(9), equatorial_shadow_angle(12)) == 45
    assert circdist(equatorial_shadow_angle(9), equatorial_shadow_angle(11)) == 30
    return rows


if __name__ == "__main__":
    print("同纬度35°、09→12真太阳时，水平圭表影向与影长：")
    for row in control_examples():
        print(row)
    print("赤道式日晷：09→11时角变化30°，09→12变化45°（有可读影子的条件下）")
    print("影向影长消融结果：数组按[只月建中心、只时支中心、两者中心]排序")
    for phi in (0,20,35,50):
        print(model_ablation(phi))
    print("单次完整影向量的物理反演：",inversion_test())
    print("注意：同一赤纬给两个太阳黄经解；全部黄经的1/6在月建标签相同")
    print("PASS：这是理想几何和编码信息量测试，非古代作者认知/传承/占星效力证明。")
