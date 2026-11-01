#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Song Shi juan 79: four-cardinal-point ecliptic mansion-width state machine.

Pure Python standard library (Fraction). Historical du, not modern degrees.
The source gives the sequence and carry rules; the /1000 scale is reconstructed
from its base-100 fen/miao units. This is a reproducible interpretation, not
proof that every lost intermediate integer operation has been recovered.
Source: 宋史卷79《崇寧紀元曆》赤道宿度／求二十八宿黃道度.
"""
from fractions import Fraction as F
from math import floor

DAY_LAW, PERIOD_REAL, CIRCLE_REAL, PRECESSION = 7290, 2662626, 213018017, 7937
YEAR_COUNT = 28613466
Q = F("91.3109")
RED = list(map(F, [
    "25","7.25","11.25","9.2572","15.5","17","8.75",
    "16.5","12","15","11.25","17.25",".5","10.5",
    "33.25","2.5","13.75","6.75","17.25","18.75","17",
    "12","9.25","16","5.75","6.25","19.25","10.5"
]))
YELLOW = list(map(F, [
    "23","7","11","9.2572","16","18","9.5",
    "18","12.75","15.5","11","16.5",".5","9.75",
    "30.5","2.5","13.25","6.75","17.75","20","18.5",
    "12.75","9.75","16.25","5.75","6","18.25","9.5"
]))
NAMES = list("斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕")
P_TABLE = sum(RED)
P_EXACT = F(CIRCLE_REAL, 80*DAY_LAW)
Q_EXACT = F(PERIOD_REAL, 4*DAY_LAW)
DELTA = F(PRECESSION, 80*DAY_LAW)
assert len(RED) == len(YELLOW) == len(NAMES) == 28
assert P_TABLE == F("365.2572")
assert CIRCLE_REAL - 80*PERIOD_REAL == PRECESSION
assert P_EXACT - 4*Q_EXACT == DELTA

# 求冬至赤道日度: convert the integer remainder, start 7 du into 虚,
# then walk the printed red mansion widths as the source instructs.
remainder = CIRCLE_REAL - (YEAR_COUNT*PRECESSION) % CIRCLE_REAL
raw = F("50.5") + F(remainder, 80*DAY_LAW)
WINTER = raw - P_TABLE
assert F(0) < WINTER < RED[0]

def locate_red(position):
    x = position % P_TABLE
    for i, width in enumerate(RED):
        if x < width:
            return i, x
        x -= width
    raise AssertionError("red position outside printed mansion ring")

def correction_exact(d):
    return d*(F(101)-d)/1000

def correction_base100(d, seconds="fraction"):
    # The source specifies degree+fen inputs and base-100 carry.
    m = floor(d*100)                     # integer hundredths of a degree
    sec = F(m*(10100-m), 1000)            # 100 miao = 1 fen
    if seconds == "floor":
        sec = F(floor(sec))
    elif seconds == "nearest":
        sec = F(floor(sec+F(1,2)))
    return sec/10000                     # 100 fen = 1 du

def y_after_quarter(x, k, correction):
    assert F(0) <= x <= Q
    d = x if x <= Q/2 else Q-x
    sign = -1 if k % 2 == 0 else 1       # 至后减；分后加
    return x + sign*correction(d)

def build(correction=correction_exact):
    widths, trace = {}, []
    for k in range(4):
        qpos = (WINTER+k*Q) % P_TABLE
        host, u = locate_red(qpos)
        remaining = RED[host]-u
        yc = y_after_quarter(remaining, k, correction)
        yp = y_after_quarter(Q-u, k-1, correction)

        # 四正宿：先加象限，再减前宿黄道积度。
        host_width = Q+yc-yp
        widths[host] = host_width

        sign = -1 if k % 2 == 0 else 1
        expected = RED[host] + sign*(
            correction(min(u,Q-u)) + correction(min(remaining,Q-remaining))
        )
        assert host_width == expected
        trace.append((k,qpos,host,u,remaining,host_width))

        x, last_y, j = remaining, yc, (host+1)%28
        while True:
            x += RED[j]
            if x > Q:
                break
            y = y_after_quarter(x,k,correction)
            widths[j] = y-last_y
            last_y, j = y, (j+1)%28

    assert len(widths)==28 and all(v>0 for v in widths.values())
    return widths, trace

def nearest_quarter(x):
    return F(floor(4*x+F(1,2)),4)

def display(widths, preserve_xu_seconds=True):
    result={}
    for i,v in widths.items():
        # Separate .0072 is a comparison convention; its origin is unresolved.
        if i==3 and preserve_xu_seconds:
            result[i]=nearest_quarter(v-F(".0072"))+F(".0072")
        else:
            result[i]=nearest_quarter(v)
    return result

def main():
    exact, trace = build()
    base100, _ = build(correction_base100)
    base100_floor, _ = build(lambda d:correction_base100(d,"floor"))
    base100_near, _ = build(lambda d:correction_base100(d,"nearest"))

    assert [NAMES[t[2]] for t in trace] == ["斗","奎","井","轸"]
    # Direct winter formula (宋79 求天正冬至加时黄道日度) agrees with
    # the previous-quarter side of the special host carry.
    u=WINTER
    direct=u-correction_exact(u)
    prior=Q-u+correction_exact(u)
    assert direct == Q-prior

    room_start = RED[0]-WINTER+sum(RED[1:5])
    room_end = room_start+RED[5]
    d1,d2=min(room_start,Q-room_start),min(room_end,Q-room_end)
    room = RED[5]+correction_exact(d1)-correction_exact(d2)
    assert room == exact[5] and room > F("18.125")
    assert base100[5] > F("18.125")

    shown=display(exact,True)
    no_xu=display(exact,False)
    shown100=display(base100,True)
    assert sum(shown[i]==YELLOW[i] for i in range(28))==27
    assert sum(no_xu[i]==YELLOW[i] for i in range(28))==26
    assert sum(shown100[i]==YELLOW[i] for i in range(28))==27
    assert [NAMES[i] for i in range(28) if shown[i]!=YELLOW[i]]==["室"]

    # The four cardinal host signs are the source's directional test.
    assert exact[0] < RED[0] and exact[7] > RED[7]
    assert exact[14] < RED[14] and exact[20] > RED[20]

    print("winter/table",float(WINTER),"Ptable",float(P_TABLE),
          "Pexact",float(P_EXACT),"Q",float(Q),"Qexact",float(Q_EXACT))
    for k,pos,h,u,rem,w in trace:
        print(k,NAMES[h],"position",float(pos),"offset",float(u),
              "raw_width",float(w),"nearest",float(nearest_quarter(w)))
    print("direct winter yellow",float(direct))
    print("room limits",float(d1),float(d2),"corrections",
          float(correction_exact(d1)),float(correction_exact(d2)))
    print("room exact/base100",float(exact[5]),float(base100[5]),
          "margin",float(exact[5]-F("18.125")))
    print("matches exact/no-Xu/base100",27,26,27)
    print("raw sum exact/base100",float(sum(exact.values())),float(sum(base100.values())))
    print("rounded sum",float(sum(shown.values())),"table circle",float(P_TABLE))
    print("conditional global closure: lower 室 by .25 ->",
          float(sum(shown.values())-F(".25")))
    print("PASS")

if __name__=="__main__":
    main()
