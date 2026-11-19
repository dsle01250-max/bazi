from decimal import Decimal, getcontext

getcontext().prec = 30

P = Decimal("398.8861")
F = Decimal("17")
R = Decimal("46.94105")
S_PLUS_L = Decimal("135.50200")
END_EVENING_RETRO = Decimal("246.38410")
START_EVENING_RETRO = Decimal("199.44305")
TOTAL_TURTLE_CIRCLE = Decimal("365.2550")
SOLAR_RATE = Decimal("1.00")
OBS_SUN = Decimal("194.11")
OBS_JUPITER = Decimal("320.03")
OBS_ELONG_360 = (OBS_JUPITER - OBS_SUN) % Decimal("360")

def phase_r(n: int) -> Decimal:
    return (Decimal(n) - Decimal("74")) % P

def classify(r: Decimal) -> str:
    if r < Decimal("17"):
        return "晨伏"
    if r < Decimal("152.502"):
        return "晨顺/晨留"
    if r < Decimal("199.44305"):
        return "晨逆"
    if r < Decimal("246.38410"):
        return "夕退"
    if r < Decimal("381.88610"):
        return "夕留/夕顺"
    return "夕伏"

v_j_retro = Decimal("4.91855") / R
half = TOTAL_TURTLE_CIRCLE / Decimal("2")

r930 = phase_r(98848)
assert r930 == Decimal("249.1333")
assert classify(r930) == "夕留/夕顺"

# P66/P67 frozen interpretation: at the end of evening retrograde,
# the elongation has shrunk from opposition under Sun advance + Jupiter retrograde.
e_end_tt = half - (SOLAR_RATE + v_j_retro) * R
assert e_end_tt == Decimal("130.767900000000000000000000000")

t_leave = r930 - END_EVENING_RETRO
assert t_leave == Decimal("2.74920")

# Jupiter is stationary during 留; only the Sun closes the elongation.
e930_tt = e_end_tt - SOLAR_RATE * t_leave
pred_360 = e930_tt * Decimal("360") / TOTAL_TURTLE_CIRCLE
resid_360 = pred_360 - OBS_ELONG_360

assert OBS_ELONG_360 == Decimal("125.92")
assert abs(pred_360 - Decimal("126.176868215356394847435353383")) < Decimal("1e-24")
assert abs(resid_360 - Decimal("0.256868215356394847435353383")) < Decimal("1e-24")

# ±1 day cannot restore 夕退; integer N must fall to 98845.
assert classify(phase_r(98847)) == "夕留/夕顺"
assert classify(phase_r(98846)) == "夕留/夕顺"
r845 = phase_r(98845)
assert r845 == Decimal("246.1333")
assert classify(r845) == "夕退"

t845 = r845 - START_EVENING_RETRO
pred845_tt = half - (SOLAR_RATE + v_j_retro) * t845
pred845_360 = pred845_tt * Decimal("360") / TOTAL_TURTLE_CIRCLE
resid845 = pred845_360 - OBS_ELONG_360
assert abs(pred845_360 - Decimal("129.159607685285155576184389720")) < Decimal("1e-24")
assert abs(resid845 - Decimal("3.239607685285155576184389720")) < Decimal("1e-24")

# Force the retrograde formula to exactly fit the historical position.
target_tt = OBS_ELONG_360 * TOTAL_TURTLE_CIRCLE / Decimal("360")
t_fit = (half - target_tt) / (SOLAR_RATE + v_j_retro)
r_fit = START_EVENING_RETRO + t_fit
late_by = r_fit - END_EVENING_RETRO
assert late_by > 0
assert abs(r_fit - Decimal("249.108455891629622202168076028")) < Decimal("1e-24")

print("r930", r930, classify(r930))
print("observed elongation", OBS_ELONG_360)
print("predicted elongation", pred_360)
print("residual", resid_360)
print("N=98845", r845, classify(r845), "residual", resid845)
print("retro-fit r", r_fit, "days after retro end", late_by)
