# -*- coding: utf-8 -*-
"""历法推理11第二阶段：噪声条件下日影反求时支，以及均时差接口误差。

仅是物理/统计模拟，并非古代仪器达到此精度的历史证据。
现代回归黄经均匀抽样、赤道倾角固定23.7°，时间按当地真太阳时。
在水平竖表上同时观测影长、影向，已知所在地纬度和正北。
天时采样每5分钟中心，太阳黄经每2°中心；太阳高度限制15°..75°。
影向误差采用高斯角度，影长相对误差采用高斯比例；可单独设定+3°系统定向误差。
随机数种子固定20261101。不同Python实现可复制以下输出（Python标准库，无依赖）。
脚本运行: python 日晷误差鲁棒性_五分钟网格_均时差_20261101_chatgpt.py
"""
import math
import random

RAD = math.pi / 180.0
DEG = 180.0 / math.pi
OBLIQUITY = math.radians(23.7)
SEED = 20261101
LATITUDES = (20, 35, 50)
SCENARIOS = (
    ("azimuth_1deg", 1.0, 0., 0.),
    ("length_1pct", 0., .01, 0.),
    ("combined_small", 1.0, .01, 0.),
    ("azimuth_3deg", 3.0, 0., 0.),
    ("length_5pct", 0., .05, 0.),
    ("combined_large", 3.0, .05, 0.),
    ("north_bias_3deg", 0., 0., 3.),
)


def true_solar_position(latitude, longitude_sun, true_solar_hour):
    """返回太阳高度a、时角H、赤纬δ、竖杆单位表高影长L及影子方位beta。"""
    phi = latitude * RAD
    lam = longitude_sun * RAD
    delta = math.asin(math.sin(OBLIQUITY) * math.sin(lam))
    H = (true_solar_hour - 12.) * 15. * RAD
    east = -math.cos(delta) * math.sin(H)
    north = (math.cos(phi) * math.sin(delta)
             - math.sin(phi) * math.cos(delta) * math.cos(H))
    up = (math.sin(phi) * math.sin(delta)
          + math.cos(phi) * math.cos(delta) * math.cos(H))
    altitude = math.asin(up) * DEG
    shadow_length = math.hypot(east, north) / up
    shadow_bearing = (math.atan2(-east, -north) * DEG + 360.) % 360.
    return altitude, H * DEG, delta * DEG, shadow_length, shadow_bearing


def invert_shadow(latitude, length_over_height, bearing_deg):
    """已知纬度/方向/单位表高，把测得的影长与方位还原为太阳时角、赤纬。"""
    shadow_e = length_over_height * math.sin(bearing_deg * RAD)
    shadow_n = length_over_height * math.cos(bearing_deg * RAD)
    up = 1. / math.sqrt(1. + shadow_e**2 + shadow_n**2)
    east, north = -shadow_e * up, -shadow_n * up
    phi = latitude * RAD
    angle_h = math.atan2(
        -east, math.cos(phi) * up - math.sin(phi) * north) * DEG
    sin_delta = math.sin(phi) * up + math.cos(phi) * north
    declination = math.asin(max(-1., min(1., sin_delta))) * DEG
    true_solar_hour = (12. + angle_h / 15.) % 24.
    return angle_h, declination, true_solar_hour


def hour_branch(hour):
    """子0, 丑1,...亥11: 子时23-01，午时11-13。"""
    return int(((hour + 1.) % 24.) // 2)


def angle_distance(a, b):
    return abs((a - b + 180.) % 360. - 180.)


def generate_daylight_samples(phi):
    records = []
    for i in range(180):
        longitude_sun = (i + .5) * 2.0
        for j in range(288):
            hour = (j + .5) / 12.  # 5分钟中心
            altitude, H, delta, L, bearing = true_solar_position(
                phi, longitude_sun, hour)
            if 15 <= altitude <= 75:
                records.append((hour, H, delta, L, bearing))
    return records


def monte_carlo():
    rng = random.Random(SEED)
    rows = []
    for phi in LATITUDES:
        samples = generate_daylight_samples(phi)
        n = len(samples)
        weak_equatorial = sum(abs(s[2]) < 2 for s in samples)
        print("latitude", phi, "samples", n,
              "equatorial_declin_abs_below_2deg_pct",
              round(100 * weak_equatorial / n, 2))
        for name, azimuth_sd, length_sd, north_bias in SCENARIOS:
            hits = 0
            time_abs_error = 0.
            decl_abs_error = 0.
            near_n = near_wrong = far_n = far_wrong = 0
            for hour, H, delta, L, bearing in samples:
                measured_bearing = (bearing + north_bias
                                    + rng.gauss(0., azimuth_sd))
                measured_L = max(.001, L * (1 + rng.gauss(0., length_sd)))
                est_H, est_delta, est_hour = invert_shadow(
                    phi, measured_L, measured_bearing)
                hits += hour_branch(est_hour) == hour_branch(hour)
                time_abs_error += angle_distance(est_H, H) * 4
                decl_abs_error += abs(est_delta - delta)
                nearest_edge_minutes = min(
                    (hour + 1.) % 2, 2 - ((hour + 1.) % 2)) * 60
                wrong = hour_branch(est_hour) != hour_branch(hour)
                if nearest_edge_minutes <= 10:
                    near_n += 1
                    near_wrong += wrong
                else:
                    far_n += 1
                    far_wrong += wrong
            row = (
                phi, name, n, round(100 * hits / n, 2),
                round(time_abs_error / n, 2),
                round(decl_abs_error / n, 3),
                round(100 * near_wrong / near_n, 2),
                round(100 * far_wrong / far_n, 2))
            rows.append(row)
            print(row)
        # 赤道式日晷：有可读影线的条件下，晷面时角测量误差直接映射成时间误差。
        # 该模型未单独惩罚春秋分附近“日光平行晷面”的不可读状态；
        # weak_equatorial比例需与命中率分开报告。
        for sigma_angle in (1, 3):
            hits = 0
            total_err = 0.
            for hour, H, delta, L, bearing in samples:
                noise_deg = rng.gauss(0., sigma_angle)
                measured_hour = (hour + noise_deg / 15.) % 24.
                hits += hour_branch(measured_hour) == hour_branch(hour)
                total_err += abs(noise_deg) * 4
            row = (phi, f"equatorial_{sigma_angle}deg", n,
                   round(100 * hits / n, 2),
                   round(total_err / n, 2), None, None, None)
            rows.append(row)
            print(row)
    return rows


def equation_of_time(day):
    """NOAA General Solar Position Calculations的365日近似均时差（分钟）。"""
    gamma = 2. * math.pi * (day - 1) / 365.
    return 229.18 * (
        .000075 + .001868 * math.cos(gamma)
        - .032077 * math.sin(gamma)
        - .014615 * math.cos(2 * gamma)
        - .040849 * math.sin(2 * gamma))


def check_equation_of_time():
    times = [equation_of_time(day) for day in range(1, 366)]
    mean_abs = sum(map(abs, times)) / len(times)
    print("EOT_min", round(min(times), 3),
          "EOT_max", round(max(times), 3),
          "EOT_mean_absolute_minutes", round(mean_abs, 3),
          "uniform_24h_2hour_bin_disagreement_pct",
          round(100 * mean_abs / 120, 3))
    assert 6 < mean_abs < 9
    return mean_abs


if __name__ == "__main__":
    rows = monte_carlo()
    assert len(rows) == len(LATITUDES) * (len(SCENARIOS) + 2)
    check_equation_of_time()
    print("说明：准确率仅限白昼高度15..75°，非全天十二时支；时间间隔离边界越近越易跨箱。")
    print("PASS: 真实黄经/地方太阳时的条件几何模拟；非历史仪器精度或占星效力。")
