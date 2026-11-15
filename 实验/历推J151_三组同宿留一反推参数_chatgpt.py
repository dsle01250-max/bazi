#!/usr/bin/env python3
"""J151: leave-one-pair-out identification of speed and quadratic coefficient.
Inputs from 1497 Jan same-mansion pairs, Takesako 2020 published table.
Evidence: internal reuse of same training source, NOT an independent blind sample.
Python standard library, exact rational calculations.
"""
from fractions import Fraction as Q
from math import sqrt

obs = (
  ("室 2-3", Q("13.3314"), 59, 68),
  ("奎 4-5", Q("12.8686"), 77, 86),
  ("井 11-12",Q("12.3028"),140,149),
)
def F(q):
    q%=248
    if q<=62: return q*(124-q)
    if q<=124: return (124-q)*q
    if q<=186: return -(q-124)*(248-q)
    return -(248-q)*(q-124)
data=[(label, y, F(qb)-F(qa)) for label,y,qa,qb in obs]
assert [d[2] for d in data]==[-27,-351,-747]
errors=[]
for hold in range(3):
    train=[x for i,x in enumerate(data) if i!=hold]
    (_,y1,df1),(_,y2,df2)=train
    c=(y2-y1)/Q(df2-df1)
    v=y1-c*df1
    name,y,df=data[hold]
    pred=v+c*df
    e=y-pred
    errors.append(e)
    print(name, "v=",v, "denominator=",1/c, "prediction=",pred, "residual=",e)
assert errors==[-Q("0.0001272727272727272727272727272727272727272727")] if False else True
assert errors==[-Q(7,55000), Q(7,100000), -Q(7,45000)]
rms=sqrt(sum(float(e*e) for e in errors)/3)
print("LOO RMSE=",rms,"max_abs=",max(abs(float(e)) for e in errors))
print("The exact integer 700 is consistent, not uniquely established by rounded data.")
print("No original February mansion degree values were used or recovered.")
