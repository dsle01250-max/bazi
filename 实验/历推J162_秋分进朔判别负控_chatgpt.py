#!/usr/bin/env python3
"""J162: Autumn/Spring branch discriminant, not a full ancient new moon."""
from fractions import Fraction as F

# Source clause: Xin Tang Shu 30A, autumn equinox onward threshold 3/4.
# Gaolishi 50 confirms 6300/8400 for autumn; spring uses different rule.
reconstructed = F(743,1000)  # Ogawa (1942) modern recalculation, NOT ancient original
autumn_threshold = F(6300,8400)
assert autumn_threshold == F(3,4)
assert reconstructed < autumn_threshold
gap = autumn_threshold - reconstructed
assert gap == F(7,1000)
assert gap*8400 == F(294,5)        # 58.8 units of 8400 per day
assert gap*1440 == F(252,25)      # 10.08min
# If .743 is rounded to 3 decimal places:
assert (gap-F(1,2000))*1440 == F(234,25)  # 9.36 min
assert (gap+F(1,2000))*1440 == F(54,5)    # 10.80 min
# J161 hypothetical spring seasonal excursion may cross f, but
# is INAPPLICABLE to the historical autumn rule without novel text.
assert F(6300-84,8400) < reconstructed
# Sexagenary cross-book sequence:
stems="甲乙丙丁戊己庚辛壬癸"
branches="子丑寅卯辰巳午未申酉戌亥"
sexagenary=[stems[i%10]+branches[i%12] for i in range(60)]
assert sexagenary[25:27] == ["己丑","庚寅"]
assert sexagenary[(sexagenary.index("庚寅")+4)%60] == "甲午"
print("autumn/Tang text + Ogawa reconstructed f=.743:", "NOT advance")
print("gap min",float(gap*1440),"time bound if rounded",[9.36,10.80])
print("1018 historical chronicle first and fifth days: 庚寅, 甲午")
print("Mechanism (Futian vs calendar edit vs other local rule) NOT IDENTIFIED")
