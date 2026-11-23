#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P259: 闰月初十单案不可区分整月本月法与前后半月法。
作者：ChatGPT-Web；仅E1条件数学实验，不是已证古人用法。
命/身公式用子=0,...,亥=11，M=(m+1-h)%12, B=(m+1+h)%12。
此处m=12为闰十二月本月，m=1为本年度月序循环中的次月。
不允许自动改变年干支。二十日是合成负控制，不是第二张古盘。
"""
from itertools import product

BRANCH = "子丑寅卯辰巳午未申酉戌亥"

def placements(month, hour):
    return BRANCH[(month + 1 - hour) % 12], BRANCH[(month + 1 + hour) % 12]

def effective_month(model, day):
    assert 1 <= day <= 29
    if model == "whole_current":
        return 12
    if model == "whole_next":
        return 1
    if model == "split_15":
        return 12 if day <= 15 else 1
    raise ValueError(model)

MODELS = ("whole_current", "whole_next", "split_15")

def signature(model, day, hour):
    return placements(effective_month(model, day), hour)

def main():
    for day in (10, 20):
        print(f"lunar-leap-12 day={day} hour=亥")
        for model in MODELS:
            print(f"{model}: {signature(model, day, 11)}")
    for hour in range(12):
        assert signature("whole_current", 10, hour) == signature("split_15", 10, hour)
        assert signature("whole_next", 10, hour) != signature("whole_current", 10, hour)
        assert signature("whole_current", 20, hour) != signature("split_15", 20, hour)
        assert signature("whole_next", 20, hour) == signature("split_15", 20, hour)
        signatures = [
            (signature(model, 10, hour), signature(model, 20, hour))
            for model in MODELS
        ]
        assert len(set(signatures)) == 3
    print("E1_PASS: 12/12 hour states, one-case ambiguity and two-date discrimination")

if __name__ == "__main__":
    main()
