#!/usr/bin/env python3
"""XVAL-011-A7: test the shared antipodal quotient in two Z/12Z algorithms."""
import argparse,json
from pathlib import Path
def S(x): return (2*x+8)%12
def natal(B,sigma,N):
 return (B+sigma*(N-1))%12,(B-sigma*(N-1))%12
def main():
 p=argparse.ArgumentParser();p.add_argument("--out",type=Path,default=Path("xval011_a7_double_cover_metrics.json"));a=p.parse_args()
 kernel=[x for x in range(12) if (2*x)%12==0]
 image=sorted({(2*x)%12 for x in range(12)})
 starts=[S(x) for x in range(12)]
 assert starts==[8,10,0,2,4,6,8,10,0,2,4,6]
 assert all(S(x)==(2*(x+4))%12 for x in range(12))
 assert all(S(x)==S((x+6)%12) for x in range(12))
 assert kernel==[0,6] and image==[0,2,4,6,8,10]
 natal_cases=0;offsets={}
 for sigma in (-1,1):
  ds=set()
  for B in range(12):
   for N in range(1,6):
    y,b=natal(B,sigma,N);sm=(y+b)%12;df=(y-b)%12
    assert sm==(2*B)%12 and df==(2*sigma*(N-1))%12 and y%2==b%2
    centers=[c for c in range(12) if (2*c)%12==sm]
    assert set(centers)=={B,(B+6)%12}
    ds.add(df);natal_cases+=1
  offsets[str(sigma)]=sorted(ds)
 align=0
 for sigma in (-1,1):
  for Y in range(12):
   for M in range(1,13):
    for D in range(12):
     for H in range(12):
      B=(Y+sigma*(M-D+H))%12;x=(M+1)%12
      cond=(B-(x+4))%6==0
      assert (S(x)==(2*B)%12)==cond
      if sigma==1: assert cond==((Y-D+H-5)%6==0)
      else: assert cond==((Y+D-H-2*M-5)%6==0)
      align+=1
 metrics={"status":"PASS","modulus":12,"calendar_start_map":"S(x)=2x+8=2(x+4) mod 12","doubling_map_kernel":kernel,"doubling_map_image":image,"calendar_antipodal_invariance":"S(x)=S(x+6)","natal_pair_sum":"(YEL+BLK)=2B mod 12","natal_pair_difference":"(YEL-BLK)=2*sigma*(N-1) mod 12","natal_center_ambiguity":"B and B+6 yield same pair sum","natal_yellow_black_same_parity":True,"natal_states_checked":natal_cases,"nayin_offsets_by_sigma":offsets,"provisional_month_branch_identification":"x=M+1; first lunar month branch 寅=2","alignment_condition":"S(x)=YEL+BLK iff B=x+4 mod 6","yang_alignment_condition":"Y-D+H=5 mod 6","yin_alignment_condition":"Y+D-H-2M=5 mod 6","alignment_states_checked":align,"historical_transmission":"OPEN; shared Z12 kernel is not transmission evidence"}
 a.out.write_text(json.dumps(metrics,ensure_ascii=False,indent=2)+"\\n",encoding="utf-8");print(json.dumps(metrics,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
