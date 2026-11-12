#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""J68 audit: opposite-width and half-circle cusp tests are dependent (E1).
Source: inherited J62-J67 Yuan electronic 28-mansion & 12-cusp data (E2).
NO original 1370 printing image or cloud CI claimed.
"""
from fractions import Fraction as F
from math import sqrt
import json
N="角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸".split()
H="危 奎 胃 毕 井 柳 张 轸 氐 尾 斗 女".split()
L=list(map(F,"12.87 9.56 16.4 5.48 6.27 17.95 9.59 23.47 6.9 11.12 9.0075 15.95 18.32 9.34 17.87 12.36 15.81 11.08 16.5 .05 10.28 31.03 2.11 13 6.31 17.79 20.09 18.75".split()))
C=list(map(F,"12.6491 1.7363 3.7456 6.8805 8.3494 3.8680 15.2606 10.0797 1.1452 3.0115 3.7685 2.0638".split()))
S={};T=F(0)
for n,ln in zip(N,L):S[n]=T;T+=ln
assert T==F("365.2575")
def rank(M):
    m=[[F(x) for x in row] for row in M];h=len(m);w=len(m[0]);r=0
    for col in range(w):
        k=next((i for i in range(r,h) if m[i][col]),None)
        if k is None:continue
        m[r],m[k]=m[k],m[r];p=m[r][col]
        m[r]=[x/p for x in m[r]]
        for i in range(h):
            if i!=r:
                f=m[i][col];m[i]=[x-f*y for x,y in zip(m[i],m[r])]
        r+=1
        if r==h:break
    return r
def determinant(M):
    m=[[F(x) for x in row] for row in M];n=len(m);d=F(1)
    for j in range(n):
        k=next((i for i in range(j,n) if m[i][j]),None)
        if k is None:return F(0)
        if j!=k:m[j],m[k]=m[k],m[j];d=-d
        p=m[j][j];d*=p
        for i in range(j+1,n):
            f=m[i][j]/p
            for z in range(j,n):m[i][z]-=f*m[j][z]
    return d
def evaluate(c):
    b=[S[h]+v for h,v in zip(H,c)]
    w=[(b[(i+1)%12]-b[i])%T for i in range(12)]
    assert sum(w,F(0))==T
    r=[((b[i+6]-b[i])%T)-T/2 for i in range(6)]
    d=[w[i]-w[i+6] for i in range(6)]
    assert d==[r[i]-r[i+1] for i in range(5)]+[r[5]+r[0]]
    return r,d
def main():
    A=[[0]*6 for _ in range(6)]
    for i in range(5):A[i][i]=1;A[i][i+1]=-1
    A[5][0]=1;A[5][5]=1
    B=[[0]*12 for _ in range(6)]
    for i in range(6):B[i][i]=-1;B[i][i+6]=1
    assert determinant(A)==2 and rank(A)==6
    assert rank(B)==6 and len(B[0])-rank(B)==6
    r,d=evaluate(C)
    rms=lambda v:sqrt(sum(float(x*x) for x in v)/len(v))
    assert abs(rms(r)-0.00637436271323734)<1e-10
    assert abs(rms(d)-0.00669016691372281)<1e-10
    for i in range(6):
        changed=C.copy()
        changed[i]+=F("0.1");changed[i+6]+=F("0.1")
        assert evaluate(changed)==(r,d)
    print(json.dumps({
        "proven":"width differences d are invertible linear recombination of halfturn residuals r, NOT independent tests",
        "equations":"d[0:5]=r[i]-r[i+1], d[5]=r[5]+r[0]",
        "d_from_r_matrix_determinant":str(determinant(A)),
        "d_from_r_matrix_rank":rank(A),
        "cusp_constraint_rank":rank(B),"cusp_constraint_nullity":12-rank(B),
        "Yuan_Dou3_Nu2_Zhang26_halfturn_RMSE":rms(r),
        "Yuan_Dou3_Nu2_Zhang26_opposed_width_RMSE":rms(d),
        "undetectable_pairwise_modification":"both 危 and 张 cusp +0.1 old degree; all six paired perturbations tested",
        "evidence_level":"E1 exact arithmetic based on E2 transmitted tables; E3 unverified",
        "limits":["J65/J67 evidence-independence language must be corrected",
          "ranking of 8 textual candidates unchanged; cannot infer 1370 glyphs or historical posterior",
          "Wikimedia ZJLib index advertises vol24, the alleged file and adjacent 23,25,26 were inaccessible in this session",
          "No cloud GitHub Actions run"]},ensure_ascii=False,indent=2))
if __name__=="__main__":main()
