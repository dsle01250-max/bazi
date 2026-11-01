#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""历法推理25 积日法：大衍通法下的回归年、恒星年、经朔模算及上元异文。
No third-party packages; Python3 stdlib Fraction. Reuses frozen day23
黄赤差 piecewise operator through its exact existing repository script.
Sources: 旧唐书卷34/35; 新唐书卷28上; 梅文鼎 历算全书卷14.
Do not treat the computed winter mansion as independently observed truth.
"""
from fractions import Fraction
from pathlib import Path
import importlib.util

D = 3040
S = 1110343
K = Fraction(4441519, 4)  # 1,110,379.75
PRECESSION = Fraction(147, 4)  # 36.75
L = 89773
P = K / D
XU_FRAC = Fraction(3119, 12160)  # (779 + 3/4)/3040
OLD_N = 96661740
NEW_N = 96961740

ORDER = list("斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕")
RED = list(map(Fraction, [26,8,12,10,17,16,9,16,12,14,11,17,1,10,
                          33,3,15,7,18,18,17,12,9,15,5,5,18,11]))
RED[ORDER.index("虚")] += XU_FRAC
assert sum(RED) == P


def mansion_of(red_global):
    z = red_global % P
    for name, width in zip(ORDER, RED):
        if z < width:
            return name, z
        z -= width
    raise AssertionError("full circle not exhausted")


def derive(n, subtract_xu_fraction=False):
    c = n*S  # 中积分; exact integer small units
    days, part = divmod(c, D)  # 积日, 小余
    guiyu = c % L
    shuo_days, shuo_part = divmod(c - guiyu, D)
    red_from_xu9 = (c % K)/D
    global_red = (Fraction(55) + red_from_xu9) % P
    if subtract_xu_fraction:
        # Explicitly unconfirmed interpretation of '虚九，去分'.
        global_red = (global_red - XU_FRAC) % P
    mansion, inner = mansion_of(global_red)
    return {
        "N":n, "days":days, "small_remainder":part,
        "sexagenary_residue":days%60,
        "moon_elapsed_since_mean_conjunction":Fraction(guiyu,D),
        "mean_conjunction_day":shuo_days, "mean_conjunction_small":shuo_part,
        "global_red":global_red, "mansion":mansion,
        "mansion_inner":inner,
    }


def old_huangchi_28(dou_winter):
    # Reuse the source-frozen existing day24 engine, which keeps Xu fraction.
    previous = Path(__file__).resolve().parent / "大衍历_全28宿_虚分与斗十斗九半_20261101_chatgpt.py"
    spec = importlib.util.spec_from_file_location("dayan24_source_control", previous)
    if spec is None or spec.loader is None:
        raise RuntimeError("day24 source missing")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    predicted, quartered, mismatches, mae = module.run(float(dou_winter), True)
    return 28-len(mismatches), [x[0] for x in mismatches], mae


def main():
    assert K-S == PRECESSION
    assert Fraction(S,D*24) == 15+Fraction(664,D)+Fraction(7,24*D)
    assert Fraction(L,D) == 29+Fraction(1613,D)
    assert 19*S-235*L == -138
    print("tropical year",float(Fraction(S,D)), "sidereal",float(P),
          "precession small units",PRECESSION)
    print("one ancient-du displacement in years",float(Fraction(D,1)/PRECESSION))
    print("one lunar month",float(Fraction(L,D)),
          "19 year minus 235 lunations, hours",
          float(Fraction(19*S-235*L,D)*24))

    for n in (OLD_N,NEW_N):
        a=derive(n)
        print("SOURCE N",n,"day",a["days"],"small",a["small_remainder"],
              "cyclic",a["sexagenary_residue"],
              "mean moon phase day",round(float(a["moon_elapsed_since_mean_conjunction"]),6))
        print("  winter from Xu9",a["mansion"],round(float(a["mansion_inner"]),6),
              "global Dou=0",round(float(a["global_red"]),6))
        matched, wrong, err = old_huangchi_28(a["global_red"])
        print("  all28 exact quarter from raw accumulated phase",matched,
              "/28; wrong",wrong,"MAE",round(err,6))
    before=derive(OLD_N)
    after=derive(NEW_N)
    assert after["N"]-before["N"] == 300000
    assert before["mansion"]=="尾" and after["mansion"]=="斗"
    assert abs(float(after["mansion_inner"])-10.48445723684)<1e-8
    assert abs(float(before["mansion_inner"])-13.56422697368)<1e-8
    assert old_huangchi_28(before["global_red"])[0] == 2
    assert old_huangchi_28(after["global_red"])[0] == 25
    alt=derive(NEW_N, subtract_xu_fraction=True)
    alt_pass,alt_wrong,_=old_huangchi_28(alt["global_red"])
    print("SENSITIVITY 虚九去分 = subtract Xu virtual portion:",
          "winter",alt["mansion"],float(alt["mansion_inner"]),
          "matched",alt_pass,"wrong",alt_wrong)
    assert alt_pass == 27 and alt_wrong == ["娄"]
    assert old_huangchi_28(10)[0] == 27
    assert old_huangchi_28(9.5)[0] == 28
    print("PASS: same dual-period accumulation prefers New Tang epoch")
    print("but does not itself force 28/28 yellow mansion output.")


if __name__=="__main__":
    main()
