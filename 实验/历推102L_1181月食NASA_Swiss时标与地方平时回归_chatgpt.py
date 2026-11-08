"""历推102L：1181年12月22日月偏食现代参照时标和地点换算回归。
只使用NASA和Swiss公开食表的常量，不推测古历食甚。
Python 3标准库可运行；引文与条件见对应102L备忘。
"""
from fractions import Fraction


def clock(h: int, m: int, s: int) -> Fraction:
    return Fraction(3600*h + 60*m + s)


def hm(seconds: Fraction) -> tuple[int, str]:
    days, s = divmod(int(seconds), 86400)
    h, s = divmod(s, 3600)
    m, s = divmod(s, 60)
    return days, f"{h:02}:{m:02}:{s:02}"


def lmt_offset(deg: int, minute: int) -> Fraction:
    """Each degree of longitude adds 240 seconds of local mean solar time."""
    return Fraction(deg*60 + minute, 60) * 240


nasa_tt = clock(21, 43, 1)
nasa_delta_t = Fraction(783)
swiss_ut = clock(21, 28, 56)
swiss_delta_t = Fraction(8413, 10)
swiss_tt = swiss_ut + swiss_delta_t
assert nasa_tt - nasa_delta_t == clock(21, 29, 58)
assert nasa_tt - swiss_tt == Fraction(37, 10)

zhongdu = lmt_offset(116, 20)
bianjing = lmt_offset(114, 21)
assert zhongdu == clock(7, 45, 20)
assert bianjing == clock(7, 37, 24)
assert zhongdu - bianjing == clock(0, 7, 56)
assert hm(clock(20, 13, 49) + zhongdu) == (1, "03:59:09")
assert hm(swiss_ut + zhongdu) == (1, "05:14:16")
assert hm(clock(22, 44, 3) + zhongdu) == (1, "06:29:23")
assert hm(swiss_ut + bianjing) == (1, "05:06:20")
print("PASS: TT difference 3.7 s; Zhongdu/Bianjing LMT delta 7m56s; U1/peak/U4 mapped.")
