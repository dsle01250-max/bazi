#!/usr/bin/env python3
"""XVAL-011-A14: common antipodal Z2 quotient and half-cycle equivariance audit."""
from itertools import product
import json

NAYIN_PAIR_CODES=(4,2,3,5,4,2,1,5,4,3,1,5,2,3,1,4,2,3,5,4,2,1,5,4,3,1,5,2,3,1)

def nayin(t):
    return NAYIN_PAIR_CODES[(t % 60)//2]

def five_tiger_rat(a,b):
    return (2*a+b)%10

def endpoints(Y,sigma,q,N):
    B=(Y+sigma*q)%12
    return ((B+sigma*(N-1))%12,(B-sigma*(N-1))%12)

def run_regression():
    month_hour_invariance=0
    image={}
    for M,H in product(range(1,13),range(12)):
        phi=((M+H+2)%12,(M+1-H)%12)
        Mp=((M-1+6)%12)+1
        Hp=(H+6)%12
        phi2=((Mp+Hp+2)%12,(Mp+1-Hp)%12)
        assert phi2==phi
        image.setdefault(phi,[]).append((M,H))
        month_hour_invariance+=1
    assert len(image)==72 and all(len(v)==2 for v in image.values())

    calendar_kernel_tests=pair_sum_kernel_tests=0
    for x in range(12):
        assert (2*((x+6)%12)+8)%12==(2*x+8)%12
        calendar_kernel_tests+=1
    for B in range(12):
        assert (2*((B+6)%12))%12==(2*B)%12
        pair_sum_kernel_tests+=1

    half_cycle_tests=0
    for t in range(60):
        assert (t+30)%10==t%10
        assert (t+30)%12==(t%12+6)%12
        assert nayin(t+30)==nayin(t)
        half_cycle_tests+=1

    year_code_tests=quotient_bijection_tests=0
    for q in range(12):
        pairs=[]
        for t in range(60):
            stem,Y=t%10,t%12
            sigma=1 if stem%2==0 else -1
            p=endpoints(Y,sigma,q,nayin(t))
            p2=endpoints((Y+6)%12,sigma,q,nayin((t+30)%60))
            assert p2==((p[0]+6)%12,(p[1]+6)%12)
            pairs.append(p)
            year_code_tests+=1
        assert len(set(pairs))==60
        canonical=[min(p,((p[0]+6)%12,(p[1]+6)%12)) for p in pairs]
        assert len(set(canonical))==30
        for t in range(30):
            assert canonical[t]==canonical[t+30]
        quotient_bijection_tests+=30

    full_state_tests=candidate_equivariance_tests=0
    pillar_index={(t%10,t%12):t for t in range(60)}
    for ty,mb,td,hb in product(range(60),range(12),range(60),range(12)):
        ay,Y=ty%10,ty%12
        ad,db=td%10,td%12
        am=five_tiger_rat(ay,mb)
        ah=five_tiger_rat(ad,hb)
        tm=pillar_index[(am,mb)]
        th=pillar_index[(ah,hb)]
        Ns={
            "N_Y":nayin(ty),
            "N_M":nayin(tm),
            "N_D":nayin(td),
            "N_H":nayin(th)
        }
        ty2=(ty+30)%60
        ay2,Y2=ty2%10,ty2%12
        assert ay2==ay and Y2==(Y+6)%12
        assert five_tiger_rat(ay2,mb)==am
        tm2=pillar_index[(five_tiger_rat(ay2,mb),mb)]
        Ns2={"N_Y":nayin(ty2),"N_M":nayin(tm2),"N_D":nayin(td),"N_H":nayin(th)}
        assert Ns2==Ns
        sigma=1 if ay%2==0 else -1
        M=((mb-1)%12) or 12
        D=1
        H=hb
        q=(M-D+H)%12
        for key,N in Ns.items():
            p=endpoints(Y,sigma,q,N)
            p2=endpoints(Y2,sigma,q,Ns2[key])
            assert p2==((p[0]+6)%12,(p[1]+6)%12)
            candidate_equivariance_tests+=1
        full_state_tests+=1

    return {
        "node":"XVAL-011-A14",
        "shared_involution":"tau(x)=x+6 on Z12; tau2(P,K)=(P+6,K+6)",
        "month_hour_map":{
            "map":"Phi(M,H)=(M+H+2,M+1-H) mod12",
            "input_states":144,"image_states":72,"kernel":[[0,0],[6,6]],
            "diagonal_shift_invariance_tests":month_hour_invariance
        },
        "calendar_start_map":{"map":"S(x)=2x+8 mod12","kernel_shift_6_tests":calendar_kernel_tests},
        "yellow_black_pair_sum":{"map":"P+K=2B mod12","kernel_shift_6_tests":pair_sum_kernel_tests},
        "sexagenary_half_cycle":{
            "map":"t->t+30 mod60","same_stem":True,"branch_shift":6,"same_nayin":True,"tests":half_cycle_tests
        },
        "year_nayin_pair_lift":{
            "fixed_q_values":12,"injective_60_year_code_tests":year_code_tests,
            "quotient_classes_per_q":30,"quotient_bijection_tests":quotient_bijection_tests,
            "lift":"(P,K)(t+30)=(P+6,K+6)(t)"
        },
        "full_four_pillar_antipodal_equivariance":{
            "formal_states":full_state_tests,
            "candidate_equivariance_tests":candidate_equivariance_tests,
            "candidate_N_sources":["N_Y","N_M","N_D","N_H"],
            "equivariance":"tY+30 preserves sigma and all four NaYin candidates; B shifts +6; ordered pair shifts diagonally +6"
        },
        "status":"PASS",
        "caveats":[
            "Common Z2 quotient is a mathematical motif, not proof of shared historical source.",
            "Year-pillar codebook injectivity uses N=N_Y; full-state equivariance also holds for N_M/N_D/N_H.",
            "The 518400 four-pillar grid enforces Five Tiger/Five Rat but not actual calendar-date compatibility.",
            "No semantic/source-term search was performed."
        ]
    }

if __name__=="__main__":
    print(json.dumps(run_regression(),ensure_ascii=False,indent=2))
