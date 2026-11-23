#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""P275: independent P274 92-node rounding audit + typed Yuan ingress gate.
Requires only Python stdlib and existing P274 script in the same research branch.
No S1 facsimile, historical daily ephemeris, or E5 transmission is assumed.
"""
from pathlib import Path
import argparse,csv,importlib.util,math

def load(path):
    sp=importlib.util.spec_from_file_location("p274",path)
    obj=importlib.util.module_from_spec(sp);sp.loader.exec_module(obj)
    ref=getattr(obj,"REF",None)
    if ref is None:ref=obj.REF_R
    red=getattr(obj,"red",None)
    if red is None:red=obj.red_from_yellow
    root=getattr(obj,"sag",None)
    if root is None:root=obj.sagitta
    return ref,red,root
def rms(a):return math.sqrt(sum(x*x for x in a)/len(a))
D,R,G,C=121.75,60.875,56.0268,365.2575
def staged(y,root,mode,n):
    if y==0:return 0.
    def q(x):
        d=10**n
        if mode=="round":return round(x,n)
        if mode=="truncate":return math.trunc(x*d)/d
        if mode=="ceil":return math.ceil(x*d)/d
        raise ValueError(mode)
    x=q(root(y))
    small=q(q(R-x)*G/R);half=q(y-q(x*x/D))
    chord=q(math.hypot(half,small))
    hred=q(q(half*R)/chord);cross=q(q(small*R)/chord)
    return q(hred+q(q((R-cross)**2)/D))
def ingress(midnight,boundary,speed):
    if speed<=0:raise ValueError("nonpositive daily motion")
    delta=(boundary-midnight)%C
    if delta>=speed:raise ValueError("no ingress on this local day")
    f=delta/speed
    return f,round(f*10000,9)
def csvwrite(path,rows):
    with open(path,"w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader();w.writerows(rows)
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--source",type=Path,default=Path(__file__).resolve().parents[1]/"实验/P274_明史割圆弧矢_92黄赤率与元史全链实算_chatgpt.py")
    p.add_argument("--out",type=Path,default=Path(__file__).parent)
    a=p.parse_args();ref,red,root=load(a.source)
    vals=[red(y) for y in range(92)]
    e=[v-r for v,r in zip(vals,ref)]
    other=e[:73]+e[74:]
    best=max(abs(x) for x in other)
    assert len(e)==92 and abs(e[73])>2.7*best
    tab=[dict(yellow_degree=i,source_red=ref[i],computed_red=f"{vals[i]:.9f}",
              residual=f"{e[i]:.9f}",status="E2_not_S1",
              y73_protected=int(i==73)) for i in range(92)]
    rtab=[]
    for method in ("round","truncate","ceil"):
        for n in range(2,9):
            err=[staged(i,root,method,n)-ref[i] for i in range(92)]
            rtab.append(dict(method=method,digits=n,rmse_all=f"{rms(err):.9f}",
                 rmse_ex73=f"{rms(err[:73]+err[74:]):.9f}",
                 residual_y73=f"{err[73]:.9f}",
                 max_other=f"{max(abs(z) for j,z in enumerate(err) if j!=73):.9f}"))
    assert len(rtab)==21
    assert abs(ingress(12.18,12.6491,.975)[0]-0.4691/.975)<1e-9
    assert 0<ingress(C-.2,.2,.98)[0]<1
    try:ingress(12.18,14,.975)
    except ValueError:pass
    else:raise AssertionError("day gate failed")
    epoch=(550600%600000)/10000
    assert epoch==55.06
    candidate=list(ref);candidate[73]=74.3539 # E1 COUNTERFACTUAL, NEVER edit original
    cand_rms=rms([v-t for v,t in zip(vals,candidate)])
    a.out.mkdir(parents=True,exist_ok=True)
    csvwrite(a.out/"P275_92节点_异常隔离复核_chatgpt.csv",tab)
    csvwrite(a.out/"P275_21种逐步取整条件矩阵_chatgpt.csv",rtab)
    print("P275 numerical PASS", "n92",92,"RMSE",rms(e),"excluded73",rms(other),
          "y73_source",ref[73],"calculated",vals[73],"residual",e[73],
          "other_max",best,"y73_ratio",abs(e[73])/best)
    print("counterfactual_74.3539_rmse",cand_rms,"NOT a verified historical variant")
    print("21 coarse stage quantization tests complete; exact historical rounding unresolved")
    print("Yuan epoch 1281, qi_ying550600, day_cycle55.06; daily 1281 Sun E1 NOT available")
    print("Ingress toy fractions",ingress(12.18,12.6491,.975),ingress(C-.2,.2,.98))
    print("S1 original ink not checked; E3/E4 absent; E5 OPEN; remote CI NOT_RUN")
if __name__=="__main__":main()
