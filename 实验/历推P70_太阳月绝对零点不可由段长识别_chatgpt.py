#!/usr/bin/env python3
"""P70: prove solar-month event intervals cannot identify absolute epoch."""
from fractions import Fraction
def u(month,day): return 30*(month-1)+(day-1)
events=[u(1,6),u(4,29),u(8,17)]
assert events==[5,118,226]
assert events[1]-events[0]+1==114
assert events[2]-events[1]+1==109
# In both candidate origins, every relative interval is identical.
for origin in (0,15):
    shifted=[x+origin for x in events]
    assert [shifted[i+1]-shifted[i] for i in range(2)]==[113,108]
# 15 solar days, not necessarily 15 mean civil days.
mean_civil=Fraction(15)*Fraction(36525,100)/360
assert mean_civil == Fraction(487,32) # 15.21875 mean civil days
print("PASS: translation invariance of relative intervals")
print("solar-day offset 15; approximate mean civil days",float(mean_civil))
