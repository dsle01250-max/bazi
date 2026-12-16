#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""XVAL-011-A24: typed C60/C15 lifts of A15, A16 reflections and A17 quotient."""
from collections import Counter, deque
from itertools import product
from pathlib import Path
import csv, json, os

A=(1,1,1,-1)
P1=(1,-1,0,0)
P0=(0,0,-1,1)
I=(1,0,0,1)

def ident(n): return (1,0,0,1)
def mm(a,b,n):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%n for i in range(2) for j in range(2))
def mv(a,x,n):
    return tuple(sum(a[2*i+k]*x[k] for k in range(2))%n for i in range(2))
def img(a,n): return len({mv(a,x,n) for x in product(range(n),repeat=2)})
def ker(a,n): return [x for x in product(range(n),repeat=2) if mv(a,x,n)==(0,0)]
def order(a,n,limit=128):
    z=ident(n)
    for k in range(1,limit+1):
        z=mm(a,z,n)
        if z==ident(n): return k
    return None

def affine15(n, section):
    a=tuple(x%n for x in A)
    d1=(11%n,0,0,1%n); d2=(1%n,0,0,11%n)
    gs=[(a,(0,0),"A"),(d1,(0,0),"R1"),(d2,(0,0),"R2"),
        (ident(n),(5%n,0),"T1"),(ident(n),(0,5%n),"T2")]
    if section is not None: gs.append((tuple(x%n for x in section),(0,0),"Q"))
    start=(ident(n),(0,0)); seen={start:""}; q=deque([start])
    while q:
        m,v=q.popleft()
        for gm,gv,name in gs:
            nm=mm(gm,m,n); z=mv(gm,v,n)
            nv=((z[0]+gv[0])%n,(z[1]+gv[1])%n)
            t=(nm,nv)
            if t not in seen: seen[t]=seen[(m,v)]+name; q.append(t)
    return seen

def affine60(section):
    a12=tuple(x%12 for x in A); a5=tuple(x%5 for x in A)
    d1=(11,0,0,1); d2=(1,0,0,11); i12=ident(12); i5=ident(5)
    gs=[(a12,(0,0),a5,"A"),(d1,(0,0),i5,"R1"),(d2,(0,0),i5,"R2"),
        (i12,(5,0),i5,"T1"),(i12,(0,5),i5,"T2")]
    if section is not None:
        gs.append((tuple(x%12 for x in section),(0,0),tuple(x%5 for x in section),"Q"))
    start=(i12,(0,0),i5); seen={start:""}; q=deque([start])
    while q:
        m,v,s=q.popleft()
        for gm,gv,gs5,name in gs:
            nm=mm(gm,m,12); z=mv(gm,v,12)
            nv=((z[0]+gv[0])%12,(z[1]+gv[1])%12)
            ns=mm(gs5,s,5); t=(nm,nv,ns)
            if t not in seen: seen[t]=seen[(m,v,s)]+name; q.append(t)
    return seen

def stats60(seen):
    ranks=Counter(); idems=Counter(); units=0
    for (m,v,s) in seen:
        rank=img(m,12)*img(s,5); ranks[rank]+=1
        if rank==3600: units+=1
        m2=mm(m,m,12); z=mv(m,v,12); v2=((z[0]+v[0])%12,(z[1]+v[1])%12)
        if (m2,v2,mm(s,s,5))==(m,v,s): idems[rank]+=1
    return dict(sorted(ranks.items())),units,dict(sorted(idems.items()))

def stats15(seen):
    ranks=Counter(); idems=Counter(); units=0
    for (m,v) in seen:
        rank=img(m,15); ranks[rank]+=1
        if rank==225: units+=1
        m2=mm(m,m,15); z=mv(m,v,15); v2=((z[0]+v[0])%15,(z[1]+v[1])%15)
        if (m2,v2)==(m,v): idems[rank]+=1
    return dict(sorted(ranks.items())),units,dict(sorted(idems.items()))

def scc_hist(nodes, adj):
    seen=set(); finish=[]
    for root in nodes:
        if root in seen: continue
        seen.add(root); stack=[(root,0)]
        while stack:
            x,k=stack[-1]; nbr=adj[x]
            if k<len(nbr):
                y=nbr[k]; stack[-1]=(x,k+1)
                if y not in seen: seen.add(y); stack.append((y,0))
            else: finish.append(x); stack.pop()
    rev={x:[] for x in nodes}
    for x,ys in adj.items():
        for y in ys: rev[y].append(x)
    seen=set(); sizes=Counter(); comps=[]
    for root in reversed(finish):
        if root in seen: continue
        comp=set([root]); seen.add(root); stack=[root]
        while stack:
            x=stack.pop()
            for y in rev[x]:
                if y not in seen: seen.add(y); comp.add(y); stack.append(y)
        sizes[len(comp)]+=1; comps.append(comp)
    return dict(sorted(sizes.items())),comps

def slot(i): return (i//2)%15
def eps(i): return i%2
def eta(i): return i//30
def tC(c): return next(t for t in range(60) if t%12==c and t%5==0)
def refl(i,c): return (11*i+tC(c))%60
def refl_alt(i,c): return (-i+tC(c))%60

def run():
    A12=tuple(x%12 for x in A); A5=tuple(x%5 for x in A)
    A15=tuple(x%15 for x in A); A60=tuple(x%60 for x in A)
    Q60=tuple(x%60 for x in P1); Q15=tuple(x%15 for x in P1)
    assert img(A12,12)==72 and set(ker(A12,12))=={(0,0),(6,6)}
    assert img(A5,5)==25 and order(A5,5)==8
    assert img(A15,15)==225 and order(A15,15)==8
    t_table=[tC(c) for c in range(12)]
    assert t_table==[0,25,50,15,40,5,30,55,20,45,10,35]
    reflect_checks=0; alt_slot_hist=Counter()
    for c in range(12):
        t=t_table[c]
        for i in range(60):
            z=refl(i,c)
            assert z%12==(c-i)%12 and z%5==i%5 and refl(z,c)==i
            assert slot(z)==(11*slot(i)+(t+11*eps(i))//2)%15
            reflect_checks+=1
        for r in range(15):
            assert len({slot(refl(i,c)) for i in range(60) if slot(i)==r})==2
    for c in range(12):
        for r in range(15):
            alt_slot_hist[len({slot(refl_alt(i,c)) for i in range(60) if slot(i)==r})]+=1
    assert alt_slot_hist=={1:90,2:90}

    qvals=set(); qfib=Counter(); qslot_checks=0
    for y,d in product(range(60),repeat=2):
        q=(y-d)%60; qvals.add(q); qfib[q]+=1
        chi=int(eps(y)==0 and eps(d)==1)
        assert slot(q)==(slot(y)-slot(d)-chi)%15
        qslot_checks+=1
    assert len(qvals)==60 and set(qfib.values())=={60}
    slot_pairs=0
    for r,s in product(range(15),repeat=2):
        outs={slot((y-d)%60) for y in range(60) if slot(y)==r
              for d in range(60) if slot(d)==s}
        assert outs=={(r-s)%15,(r-s-1)%15}; slot_pairs+=1
    assert slot_pairs==225

    assert set(Counter(slot(i) for i in range(60)).values())=={4}
    assert len({(slot(i),eps(i)) for i in range(60)})==30
    assert len({(slot(i),eta(i)) for i in range(60)})==30
    assert len({(slot(i),eps(i),eta(i)) for i in range(60)})==60
    for i in range(60): assert i%15==(2*slot(i)+eps(i))%15

    KA60=set(ker(A60,60)); KQ60=set(ker(Q60,60))
    KA15=set(ker(A15,15)); KQ15=set(ker(Q15,15))
    assert KA60=={(0,0),(30,30)} and len(KQ60)==60
    assert KA60<=KQ60 and KA15=={(0,0)} and len(KQ15)==15
    Aout=set(); AQ=set(); Aeta=set(); Qeta=set()
    for y,d in product(range(60),repeat=2):
        a=mv(A60,(y,d),60); q=(y-d)%60
        Aout.add(a); AQ.add((a,q)); Aeta.add((a,eta(y))); Qeta.add((q,eta(y)))
    assert (len(Aout),len(AQ),len(Aeta),len(Qeta))==(1800,1800,3600,120)

    A8=ident(60)
    for _ in range(8): A8=mm(A60,A8,60)
    assert A8==(16,0,0,16) and mm(A8,A8,60)==A8
    stable={mv(A8,x,60) for x in product(range(60),repeat=2)}
    assert len(stable)==225 and len({(x[0]%15,x[1]%15) for x in stable})==225
    assert mm(A8,Q60,60)==mm(Q60,A8,60)
    orbA=Counter(); unseen=set(product(range(15),repeat=2))
    while unseen:
        x=min(unseen); cur=x; cyc=[]
        while cur not in cyc:
            cyc.append(cur); unseen.discard(cur); cur=mv(A15,cur,15)
        assert cur==x; orbA[len(cyc)]+=1
    assert dict(sorted(orbA.items()))=={1:1,4:2,8:27}

    s60=affine60(P1); s15=affine15(15,P1)
    b60=affine60(None); b15=affine15(15,None)
    z60=affine60(P0); z15=affine15(15,P0)
    h60,u60,e60=stats60(s60); h15,u15,e15=stats15(s15)
    hb60,ub60,eb60=stats60(b60); hb15,ub15,eb15=stats15(b15)
    hz60,uz60,ez60=stats60(z60); hz15,uz15,ez15=stats15(z15)
    assert (len(s60),len(s15))==(43920,2025)
    assert (len(b60),len(b15))==(13248,576)
    assert (len(z60),len(z15))==(41472,1872)
    assert u60==u15==ub60==ub15==uz60==uz15==576
    assert h60=={1:144,3:4608,6:1728,15:18432,30:4032,60:1728,225:9216,450:1152,900:1152,1800:1152,3600:576}
    assert h15=={1:9,3:288,15:1152,225:576}
    assert hb60=={225:9216,450:1152,900:1152,1800:1152,3600:576}
    assert hb15=={225:576}
    assert hz60=={5:2304,15:18432,30:5760,60:1728,225:9216,450:1152,900:1152,1800:1152,3600:576}
    assert hz15=={5:144,15:1152,225:576}

    names=("A","R1","R2","T1","T2","Q")
    nodes60=list(product(range(60),repeat=2))
    def step60(x,n):
        y,d=x
        if n=="A": return ((y+d)%60,(y-d)%60)
        if n=="R1": return ((11*y)%60,d)
        if n=="R2": return (y,(11*d)%60)
        if n=="T1": return ((y+5)%60,d)
        if n=="T2": return (y,(d+5)%60)
        return ((y-d)%60,0)
    sh60,_=scc_hist(nodes60,{x:[step60(x,n) for n in names] for x in nodes60})
    assert sh60=={144:1,1152:3}
    nodes15=list(product(range(15),repeat=2))
    def step15(x,n):
        y,d=x
        if n=="A": return ((y+d)%15,(y-d)%15)
        if n=="R1": return ((11*y)%15,d)
        if n=="R2": return (y,(11*d)%15)
        if n=="T1": return ((y+5)%15,d)
        if n=="T2": return (y,(d+5)%15)
        return ((y-d)%15,0)
    sh15,_=scc_hist(nodes15,{x:[step15(x,n) for n in names] for x in nodes15})
    assert sh15=={9:1,72:3}

    metrics={
      "node":"XVAL-011-A24","status":"PASS","protocol":"MFP-v1.0",
      "scope":"finite typed affine algebra; no ephemeris, semantic search, or historical-transmission claim",
      "lift_contract":{"C60_CRT":"C60 ~= C12_branch x C5_stem",
        "A16_phase_preserving_lift":"R_C(i)=11*i+t_C mod60; t_C mod12=C, t_C mod5=0",
        "A16_lift_is_not_unique":"The C12 reflection alone does not determine the C5 action.",
        "t_C":t_table,"C15_CRT":"C15 ~= C3_branch x C5_stem; this is i mod15, not the 49 pair slot",
        "A17_quotient":"q_n(R,H)=R-H mod n; kernel diagonal Delta_n",
        "A17_sections":{"P1":"(R-H,0)","P0":"(0,H-R)"},"A15":"A=[[1,1],[1,-1]]"},
      "A16_reflection":{"single_C12_group":"D12","single_C12_group_order":24,
        "pair_C60_reflection_group_order":576,"pair_C15_reflection_group_order":36,
        "C60_reflection_orbits":"25 orbits of 144; each labelled by (Y mod5,D mod5)",
        "phase_preserved_checks":reflect_checks,"slot_outputs_per_r_per_C":2,
        "slot_formula":"slot(R_C(i))=11*r+floor((t_C+11*epsilon)/2) mod15; i=2*r+epsilon+30*eta",
        "minimum_extra_bit_for_49_slot_reflection":"epsilon=i mod2; eta is irrelevant",
        "alternate_full_negation_lift_slot_fibers":dict(alt_slot_hist),
        "lift_sensitivity":"phase-preserving lift is 2-valued for every C; full-negation C5 lift is 1-valued for odd C and 2-valued for even C"},
      "A17_relative_quotient":{"C60":{"domain":3600,"image":60,"fiber":60,"kernel_size":60},
        "C15_CRT":{"domain":225,"image":15,"fiber":15,"kernel_size":15},
        "49_slot_formula":"slot(Y-D)=rY-rD-chi mod15; chi=1[epsilonY=0 and epsilonD=1]",
        "49_slot_output_set":"{rY-rD, rY-rD-1} mod15","slot_pair_count":slot_pairs,"checks":qslot_checks,
        "minimum_extra_bit":"chi; etaY and etaD are irrelevant"},
      "49_slot_coordinates":{"set_decomposition":"i=2*r+epsilon+30*eta; r in C15, epsilon,eta in C2",
        "fiber":4,"slot_plus_epsilon_states":30,"slot_plus_eta_states":30,"slot_plus_epsilon_plus_eta_states":60,
        "C15_CRT_coordinate":"i mod15=2*r+epsilon mod15",
        "warning":"C15_49_pair_slot is not C15_CRT and is not a group homomorphism"},
      "joint_observability":{"ker_A_C60":[[0,0],[30,30]],"ker_q_C60":"Delta_60",
        "ker_A_intersect_ker_q_C60":[[0,0],[30,30]],"A_image":1800,"(A,q)_image":1800,
        "(A,etaY)_image":3600,"(q,etaY)_image":120,"minimum_extra_bits_for_A":1,
        "ker_A_C15":[[0,0]],"A_C15_bijective":True,"ker_A_intersect_ker_q_C15":[[0,0]]},
      "A8_stable_projector":{"A8":"16*I mod60","idempotent":True,"mod4":0,"mod15":1,
        "image_C60_pair":225,"kernel_size":16,"stable_image_isomorphic_to_C15_pair":True,
        "A_C15_order":8,"A_C15_orbit_histogram":{"1":1,"4":2,"8":27},"commutes_with_P1":True},
      "affine_semigroups":{
        "A15_A16_without_quotient_section":{
          "C60_pair":{"size":len(b60),"unit_group_order":ub60,"image_histogram":hb60,"idempotents_by_image":eb60},
          "C15_CRT_pair":{"size":len(b15),"unit_group_order":ub15,"image_histogram":hb15,"idempotents_by_image":eb15}},
        "P1_section":{
          "C60_pair":{"size":len(s60),"unit_group_order":u60,"image_histogram":h60,"idempotents_by_image":e60,"SCC_histogram":sh60},
          "C15_CRT_pair":{"size":len(s15),"unit_group_order":u15,"image_histogram":h15,"idempotents_by_image":e15,"SCC_histogram":sh15}},
        "P0_section":{
          "C60_pair":{"size":len(z60),"unit_group_order":uz60,"image_histogram":hz60},
          "C15_CRT_pair":{"size":len(z15),"unit_group_order":uz15,"image_histogram":hz15}}},
      "quotient_section_caveat":"The intrinsic A17 object is q:C_n^2->C_n, not an endomorphism. Semigroup cardinality depends on the chosen idempotent section: P1 gives C60/C15 sizes 43920/2025; P0 gives 41472/1872.",
      "phase_SCC_interpretation":"The four SCCs are exactly the A mod5 phase orbits: one zero orbit and three nonzero 8-cycles. C60 multiplies by |C12^2|=144; C15 multiplies by |C3^2|=9.",
      "evidence":{"finite_algebra":"PASS","enumeration":"PASS","real_ephemeris":"NOT_RUN","semantic_search":"NOT_RUN","historical_transmission":"NOT_TESTED_BY_DESIGN","XVAL_015":"UNTOUCHED","remote_CI":"NOT_RUN"}
    }
    return metrics

def main():
    m=run()
    out=Path(os.environ.get("XVAL_OUTPUT_DIR",Path(__file__).resolve().parents[1]/"研究整理"))
    out.mkdir(parents=True,exist_ok=True)
    (out/"xval011_a24_metrics.json").write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    with (out/"xval011_a24_semigroup_rank_histogram.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f);w.writerow(["section","coordinate_system","image_size","map_count"])
        for sec,key in (("A15+A16","A15_A16_without_quotient_section"),("P1","P1_section"),("P0","P0_section")):
            for sysname in ("C60_pair","C15_CRT_pair"):
                for rank,count in m["affine_semigroups"][key][sysname]["image_histogram"].items():
                    w.writerow([sec,sysname,rank,count])
    with (out/"xval011_a24_49_slot_lifts.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f);w.writerow(["pillar_i","slot_r","epsilon","eta","branch_C12","stem_C5","C15_CRT"])
        for i in range(60): w.writerow([i,slot(i),eps(i),eta(i),i%12,i%5,i%15])
    with (out/"xval011_a24_operator_graph.csv").open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f);w.writerow(["edge","typed_input","typed_output","normal_form","domain","image","fiber","note"])
        w.writerows([
          ["A24-01","(Y,D):C60^2","(Y+D,Y-D):C60^2","A15 matrix A",3600,1800,2,"kernel diagonal half-cycle (30,30)"],
          ["A24-02","i:C60","R_C(i):C60","11*i+t_C mod60; t_C=(C mod12,0 mod5)",60,60,1,"phase-preserving CRT lift of A16 reflection"],
          ["A24-03","(R,H):C60^2","q60:C60","R-H mod60",3600,60,60,"intrinsic A17 diagonal quotient"],
          ["A24-04","C60^2","P1:C60^2","(R-H,0)",3600,60,60,"chosen idempotent section; semigroup counts section-dependent"],
          ["A24-05","C60^2","P0:C60^2","(0,H-R)",3600,60,60,"opposite idempotent section"],
          ["A24-06","i:C60","r:C15_49","floor(i/2) mod15",60,15,4,"set quotient, not group quotient"],
          ["A24-07","(r,epsilon,eta)","i:C60","2*r+epsilon+30*eta",60,60,1,"set-theoretic reconstruction"],
          ["A24-08","i:C60","i mod15:C15_CRT","2*r+epsilon mod15",60,15,4,"canonical group quotient; differs from 49 slot"],
          ["A24-09","(r,epsilon)","slot(R_C(i)):C15_49","11*r+floor((t_C+11*epsilon)/2) mod15",30,30,1,"phase-preserving lift; eta drops out"],
          ["A24-10","(rY,rD,epsilonY,epsilonD)","slot(Y-D):C15_49","rY-rD-1[epsilonY=0,epsilonD=1] mod15",900,225,4,"etaY and etaD do not affect slot quotient"],
          ["A24-11","(Y,D):C15_CRT^2","A15(Y,D):C15_CRT^2","A matrix mod15",225,225,1,"automorphism order8"],
          ["A24-12","(Y,D):C60^2","A^8(Y,D):C60^2","16*(Y,D) mod60",3600,225,16,"idempotent CRT projector onto C15^2"]
        ])
    print("XVAL-011-A24 PASS",len(affine60(P1)),len(affine15(15,P1)))

if __name__=="__main__": main()
