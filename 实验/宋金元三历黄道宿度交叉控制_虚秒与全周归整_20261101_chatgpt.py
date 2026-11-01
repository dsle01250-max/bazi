#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""宋《纪元历》、金《大明历》、元《庚午元历》黄道宿度跨历元数值控制。
标准库 Fraction；原典参数计算冬至；公布黄道28宿仅作最终留出检验。
"""
from fractions import Fraction as F
from math import floor

NAMES = list("斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕")
RED_SONG = list(map(F, ["25","7.25","11.25","9.2572","15.5","17","8.75",
    "16.5","12","15","11.25","17.25",".5","10.5","33.25","2.5",
    "13.75","6.75","17.25","18.75","17","12","9.25","16","5.75",
    "6.25","19.25","10.5"]))
YELLOW_SONG = list(map(F, ["23","7","11","9.2572","16","18","9.5",
    "18","12.75","15.5","11","16.5",".5","9.75","30.5","2.5",
    "13.25","6.75","17.75","20","18.5","12.75","9.75","16.25",
    "5.75","6","18.25","9.5"]))
RED_JIN = list(map(F, ["25","7.25","11.25","9.2568","15.5","17","8.75",
    "16.5","12","15","11.25","17.25",".5","10.5","33.25","2.5",
    "13.75","6.75","17.25","18.75","17","12","9.25","16","5.75",
    "6.25","19.25","10.5"]))
YELLOW_JIN = list(map(F, ["23","7","11","9.2568","16","18.25","9.5",
    "17.75","12.75","15.5","11","16.5",".5","9.75","30.5","2.5",
    "13.25","6.75","17.75","20","18.5","12.75","9.75","16.25",
    "5.75","6","18.25","9.5"]))
RED_YUAN = list(map(F, ["25","7.25","11.25","9.2567","15.5","17","8.75",
    "16.5","12","15","11.25","17.25",".5","10.5","33.25","2.5",
    "13.75","6.75","17.25","18.75","17","12","9.25","16","5.75",
    "6.25","19.25","10.5"]))
YELLOW_YUAN = list(map(F, ["23","7","11","9.2567","16","18.25","9.5",
    "17.75","12.75","15.5","11","16.5",".5","9.75","30.5","2.5",
    "13.25","6.75","17.75","20","18.5","12.75","9.75","16.25",
    "5.75","6","18.25","9.5"]))

def locate(position, red):
    x = position % sum(red)
    for i, width in enumerate(red):
        if x < width:
            return i, x
        x -= width
    raise AssertionError("red position outside mansion ring")

def winter_from_epoch(n, tropical_num, circle_num, denominator, red):
    remainder = (n * tropical_num) % circle_num
    raw = F("50.5") + F(remainder, denominator)
    return raw - sum(red), remainder

def correction(d):
    return d * (F(101) - d) / 1000

def correction_base100(d, seconds_mode="fraction"):
    m = floor(d * 100)
    seconds = F(m * (10100 - m), 1000)
    if seconds_mode == "floor":
        seconds = F(floor(seconds))
    elif seconds_mode == "nearest":
        seconds = F(floor(seconds + F(1, 2)))
    return seconds / 10000

def build_widths(red, q, winter, correction_fn):
    period = sum(red)
    widths, trace = {}, []
    for k in range(4):
        qpos = (winter + k*q) % period
        host, u = locate(qpos, red)
        remaining = red[host] - u
        def y(x, quarter):
            d = min(x, q-x)
            sign = -1 if quarter % 2 == 0 else 1
            return x + sign*correction_fn(d)
        y_current = y(remaining, k)
        y_previous = y(q-u, k-1)
        host_width = q + y_current - y_previous
        widths[host] = host_width
        trace.append((k, qpos, host, host_width))
        x, last_y, j = remaining, y_current, (host+1) % 28
        while True:
            x += red[j]
            if x > q:
                break
            next_y = y(x, k)
            widths[j] = next_y - last_y
            last_y, j = next_y, (j+1) % 28
    assert len(widths) == 28 and all(v > 0 for v in widths.values())
    return widths, trace

def nearest_quarter(x):
    return F(floor(4*x + F(1,2)), 4)

def display(widths, xu_seconds, preserve_xu=True):
    out = {}
    for i, value in widths.items():
        if i == 3 and preserve_xu:
            out[i] = nearest_quarter(value-xu_seconds) + xu_seconds
        else:
            out[i] = nearest_quarter(value)
    return out

def mismatches(values, targets):
    return [NAMES[i] for i in range(28) if values[i] != targets[i]]

def run_case(label, n, tropical_num, circle_num, denominator,
             red, yellow, xu_seconds):
    assert len(red) == len(yellow) == 28
    assert circle_num > tropical_num and sum(red) == sum(yellow)
    winter, remainder = winter_from_epoch(
        n, tropical_num, circle_num, denominator, red)
    q_print = F("91.3109")
    q_exact = F(tropical_num, denominator) / 4
    exact, trace = build_widths(red, q_print, winter, correction)
    b100 = build_widths(red, q_print, winter, correction_base100)[0]
    b100_floor = build_widths(
        red, q_print, winter, lambda d: correction_base100(d, "floor"))[0]
    b100_near = build_widths(
        red, q_print, winter, lambda d: correction_base100(d, "nearest"))[0]
    shown = display(exact, xu_seconds, True)
    no_xu = display(exact, xu_seconds, False)
    exact_q = build_widths(red, q_exact, winter, correction)[0]
    assert display(exact_q, xu_seconds, True) == shown
    for candidate in (b100, b100_floor, b100_near):
        assert len(mismatches(display(candidate, xu_seconds), yellow)) == len(mismatches(shown,yellow))
    print(label, "winter", float(winter), "remainder", float(remainder))
    print("matches", 28-len(mismatches(shown,yellow)),
          "mismatches", mismatches(shown,yellow),
          "without-Xu", 28-len(mismatches(no_xu,yellow)),
          mismatches(no_xu,yellow))
    print("table/rounded sum", float(sum(yellow)), float(sum(shown.values())))
    print("室 exact/base100; 奎 exact/base100",
          float(exact[5]), float(b100[5]), float(exact[7]), float(b100[7]))
    print("Xu raw/published", float(exact[3]), float(red[3]), float(yellow[3]))
    print("cardinal hosts",
          [(NAMES[h], round(float(w),8), float(nearest_quarter(w)))
           for _,_,h,w in trace])
    return exact, shown, yellow

def main():
    assert 213018017 - 80*2662626 == 7937
    assert 1910293053 - 1000*1910224 == 69053
    assert 191029298 - 100*1910224 == 6898
    song = run_case("宋-纪元历", 28613466, 80*2662626,
        213018017, 80*7290, RED_SONG, YELLOW_SONG, F(".0072"))
    jin = run_case("金-大明历", 88639656, 1000*1910224,
        1910293053, 1000*5230, RED_JIN, YELLOW_JIN, F(".0068"))
    yuan = run_case("元-庚午元历", 20275270, 100*1910224,
        191029298, 100*5230, RED_YUAN, YELLOW_YUAN, F(".0067"))
    assert mismatches(song[1],song[2]) == ["室"]
    assert sum(song[1].values())-sum(song[2]) == F(".25")
    assert mismatches(jin[1],jin[2]) == [] and sum(jin[1].values()) == sum(jin[2])
    assert mismatches(yuan[1],yuan[2]) == [] and sum(yuan[1].values()) == sum(yuan[2])
    assert RED_SONG[3] == YELLOW_SONG[3] == F("9.2572")
    assert RED_JIN[3] == YELLOW_JIN[3] == F("9.2568")
    assert RED_YUAN[3] == YELLOW_YUAN[3] == F("9.2567")
    repaired = dict(song[1])
    repaired[5] -= F(".25")
    assert mismatches(repaired,song[2]) == []
    print("PASS: Jin/Yuan 28/28; Song 27/28 (only 室); no fitted epoch.")

if __name__ == "__main__":
    main()
