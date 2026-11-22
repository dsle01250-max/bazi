#!/usr/bin/env python3
"""P207: Different digital-text witness profiles; NOT authenticated physical manuscripts."""
from itertools import combinations
ST="甲乙丙丁戊己庚辛壬癸"
BR="子丑寅卯辰巳午未申酉戌亥"
NA="金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水"
JU={"金":4,"火":6,"木":3,"土":5,"水":2}
TIGER=(2,4,6,8,0,2,4,6,8,0)
PROFILES={
 "WK3":{"QY":"亥戌","GENG_JI":"天同","SHEN_CHENXU":"文昌","REN_KE":"天府"},
 "S7":{"QY":"亥酉","GENG_JI":"天相","SHEN_CHENXU":"UNKNOWN","REN_KE":"天府"},
 "JIELAN":{"QY":"亥酉","GENG_JI":"天同","SHEN_CHENXU":"文昌","REN_KE":"左辅"},
 "KR_SECONDARY":{"QY":"亥酉","GENG_JI":"天同","SHEN_CHENXU":"文曲","REN_KE":"左辅"},
}
def year_idx(gz):
 hits=[i for i in range(60) if ST[i%10]+BR[i%12]==gz]
 assert len(hits)==1,gz
 return hits[0]
def base(year,m=1,d=1,h=0):
 i=year_idx(year);g=ST[i%10]
 M=(m+1-h)%12
 tiger=TIGER[ST.index(g)]
 ps=ST[(tiger+(M-2)%12)%10]
 p=ps+BR[M]
 j=JU[NA[year_idx(p)//2]]
 q=(d+j-1)//j;borrow=q*j-d
 z=(1+q+(borrow if borrow%2==0 else -borrow))%12
 return {"year":year,"month":m,"day":d,"hour":BR[h],"ming":BR[M],
  "ming_ganzhi":p,"bureau":j,"ziwei":BR[z],"tong":BR[(z-5)%12],
  "xiang":BR[(8-z)%12],"moon":BR[(5-z)%12],
  "chang":BR[(10-h)%12],"qu":BR[(4+h)%12],
  "zuofu":BR[(m+3)%12],"tianfu":BR[(4-z)%12]}
def witness_case(name,case):
 w=PROFILES[name]
 if case=="DING_SI":
  return ("QY_UNORDERED:"+w["QY"],)
 if case=="GENG_XU":
  b=base("庚戌")
  ji=b["tong"] if w["GENG_JI"]=="天同" else b["xiang"]
  shen={"文昌":b["chang"],"文曲":b["qu"],"UNKNOWN":"UNKNOWN"}[w["SHEN_CHENXU"]]
  return ("HUAJI:"+ji,"SHENZHU:"+w["SHEN_CHENXU"]+"@"+shen)
 if case=="REN_SHEN":
  b=base("壬申")
  ke=b["tianfu"] if w["REN_KE"]=="天府" else b["zuofu"]
  return ("HUAKE:"+ke,)
 raise ValueError(case)
def main():
 assert year_idx("丁巳")==53 and year_idx("庚戌")==46 and year_idx("壬申")==8
 g=base("庚戌")
 for k,v in {"ming":"寅","ming_ganzhi":"戊寅","bureau":5,"ziwei":"午","tong":"丑","xiang":"寅","chang":"戌","qu":"辰"}.items(): assert g[k]==v,(k,g[k],v)
 r=base("壬申")
 assert (r["ming_ganzhi"],r["bureau"],r["ziwei"],r["tianfu"],r["zuofu"])==("壬寅",4,"亥","巳","辰")
 names=list(PROFILES)
 cases=("DING_SI","GENG_XU","REN_SHEN")
 matches=[]
 for n in range(1,4):
  for subset in combinations(cases,n):
   signatures={name:tuple(x for c in subset for x in witness_case(name,c)) for name in names}
   if len(set(signatures.values()))==4:matches.append((subset,signatures))
 assert not any(len(subset)==1 for subset,sig in matches)
 minimum=min(len(subset) for subset,_ in matches)
 assert minimum==2
 assert ("DING_SI","GENG_XU") in [subset for subset,_ in matches]
 a=dict(matches)[("DING_SI","GENG_XU")]
 assert len(set(a.values()))==4
 return {"status":"PASS_CONDITIONAL_DIGITAL_PROFILES","witnesses":names,
   "input_cases":{"DING_SI":base("丁巳"),"GENG_XU":g,"REN_SHEN":r},
   "minimum_cases":minimum,"two_case_options":[list(subset) for subset,_ in matches if len(subset)==2],
   "two_case_signatures":{name:list(v) for name,v in a.items()},
   "source_gates":{"W3_and_S7":"E2_DIGITAL_TEXT","JIELAN":"E2_DIGITAL_TEXT","KR":"SECONDARY_CANDIDATE","Ming_original_ink":"UNREAD","Korean_p9_p10_ink":"UNREAD","external_historical_validation_E3":0}}
if __name__=="__main__":
 import json
 print(json.dumps(main(),ensure_ascii=False,indent=2))
