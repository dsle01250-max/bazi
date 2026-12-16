#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""XVAL-011-A21 typed cross-module operator audit; Python stdlib only."""
from collections import Counter, deque
from itertools import product
from pathlib import Path
import csv, json, os

A=((1,1),(1,-1)); R=((1,-1),(-1,1))
TP=((-1,1),(-1,0)); TM=((1,-1),(1,0))
BLACK=(2,3,0,11,10,9,8,7,6,5)
NY=(4,2,3,5,4,2,1,5,4,3,1,5,2,3,1,4,2,3,5,4,2,1,5,4,3,1,5,2,3,1)
S2N={1:2,2:4,3:3,4:0,5:1}; N2S0=[3,4,0,2,1]; BETA={0:0,1:4,2:2,3:1,4:4,5:3}

def mv(M,x): return tuple(sum(M[i][j]*x[j] for j in range(2))%12 for i in range(2))
def mm(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))%12 for j in range(2)) for i in range(2))
def mp(M,n):
    z=((1,0),(0,1))
    for _ in range(n): z=mm(z,M)
    return z
def stats(domain,fn):
    c=Counter(fn(x) for x in domain)
    return {'input_states':len(domain),'image_size':len(c),'fiber_histogram':dict(sorted(Counter(c.values()).items()))}
def pidx(s,b):
    for i in range(60):
        if i%10==s%10 and i%12==b%12:return i
    raise ValueError((s,b))
def ny(i): return NY[(i%60)//2]
def compose(p,q): return tuple(p[q[i]] for i in range(len(p)))
def generated(gens):
    ident=tuple(range(len(gens[0]))); seen={ident}; todo=deque([ident])
    while todo:
        x=todo.popleft()
        for g in gens:
            y=compose(g,x)
            if y not in seen: seen.add(y); todo.append(y)
    return seen

def run():
    # A17/A19/A12 bridge: k in C24, H in C12.
    dom=list(product(range(24),range(12)))
    def regs(k,h):
        m=k//2+1; q=k%2; j=(-(k//2))%12; z=(-((k+1)//2))%12
        g=(m+h+2)%12; p=(4-m-h)%12; b=(z+3-h)%12
        return m,q,j,z,g,p,b
    for k,h in dom:
        m,q,j,z,g,p,b=regs(k,h)
        assert j==(1-m)%12 and z==(1-m-q)%12
        assert p==(6-g)%12 and b==(p-q)%12==(6-g-q)%12
    fns={
      'G':lambda x:regs(*x)[4],
      'GJ':lambda x:(regs(*x)[4],regs(*x)[2]),
      'GB':lambda x:(regs(*x)[4],regs(*x)[6]),
      'GQ':lambda x:(regs(*x)[4],regs(*x)[3]),
      'JB':lambda x:(regs(*x)[2],regs(*x)[6]),
      'QB':lambda x:(regs(*x)[3],regs(*x)[6]),
      'JQ':lambda x:(regs(*x)[2],regs(*x)[3]),
      'JQB':lambda x:(regs(*x)[2],regs(*x)[3],regs(*x)[6]),
      'GJB':lambda x:(regs(*x)[4],regs(*x)[2],regs(*x)[6]),
      'GQB':lambda x:(regs(*x)[4],regs(*x)[3],regs(*x)[6]),
      'GJQ':lambda x:(regs(*x)[4],regs(*x)[2],regs(*x)[3]),
      'GJQB':lambda x:(regs(*x)[4],regs(*x)[2],regs(*x)[3],regs(*x)[6])}
    phase={k:stats(dom,v) for k,v in fns.items()}
    assert phase['G']['image_size']==12 and phase['G']['fiber_histogram']=={24:12}
    assert phase['GJ']['image_size']==144 and phase['GJ']['fiber_histogram']=={2:144}
    assert phase['GB']['image_size']==24 and phase['GB']['fiber_histogram']=={12:24}
    for k in ('JB','QB','GQ'): assert phase[k]['image_size']==144 and phase[k]['fiber_histogram']=={2:144}
    assert phase['JQ']['image_size']==24 and phase['JQ']['fiber_histogram']=={12:24}
    for k in ('JQB','GJB','GQB','GJQ','GJQB'): assert phase[k]['image_size']==288 and phase[k]['fiber_histogram']=={1:288}
    # A17 difference quotient is A19 sum quotient after reflecting H; kernels are typed opposites.
    ksum={(m,h) for m,h in product(range(12),repeat=2) if (m+h)%12==0}
    kdiff={(r,h) for r,h in product(range(12),repeat=2) if (r-h)%12==0}
    assert ksum=={(t,(-t)%12) for t in range(12)} and kdiff=={(t,t) for t in range(12)}
    for m,h in product(range(12),repeat=2): assert (m-(-h))%12==(m+h)%12
    # A15/A16 G+ common matrix A; A16 G- rank-one R; T± remain invertible.
    A2,A4=mp(A,2),mp(A,4)
    assert A2==((2,0),(0,2)) and A4==((4,0),(0,4)) and mm(A4,A4)==A4
    xy=list(product(range(12),repeat=2))
    phi=lambda x:tuple((v+o)%12 for v,o in zip(mv(A,x),(2,1)))
    phi_images=[]; f=phi
    for n in range(1,7):
        c=Counter(f(x) for x in xy); phi_images.append({'n':n,'image':len(c),'fibers':dict(sorted(Counter(c.values()).items()))})
        old=f; f=lambda x,old=old:phi(old(x))
    assert [x['image'] for x in phi_images]==[72,36,18,9,9,9]
    assert phi_images[0]['fibers']=={2:72}
    gplus_checks=gminus_checks=0
    for m,h in xy:
        y,d=4,7
        gm,gs=m+h-y,d-h+m
        assert ((gm+y)%12,(gs-d)%12)==mv(A,(m,h));gplus_checks+=1
        u=(m-h)%12; gm,gs=u+y,d-u
        assert ((gm-y)%12,(gs-d)%12)==(u,(-u)%12)
        assert ((m+h)%12,(gm-y)%12)==mv(A,(m,h));gminus_checks+=1
    assert mp(TP,3)==((1,0),(0,1)) and mp(TM,6)==((1,0),(0,1)) and mp(TM,3)==((11,0),(0,11))
    rimgs=[]; r=R
    for n in range(1,7):
        rimgs.append(len({mv(r,x) for x in xy})); r=mm(r,R)
    assert rimgs==[12,6,3,3,3,3]
    # Stable image cycle types.
    def cycles(mapping,states):
        seen=set(); out=[]
        for x in states:
            if x in seen: continue
            y=x; c=0
            while y not in seen: seen.add(y); c+=1; y=mapping(y)
            out.append(c)
        return dict(sorted(Counter(out).items()))
    stableA={mv(A4,x) for x in xy}; cycA=cycles(lambda x:mv(A,x),stableA)
    stableR={mv(mp(R,3),x) for x in xy}; cycR=cycles(lambda x:mv(R,x),stableR)
    assert cycA=={1:1,4:2} and cycR=={1:1,2:1}
    # A12, A16 and A17 all use H_C(x)=C-x; 12 reflections generate D12.
    refl=[tuple((c-x)%12 for x in range(12)) for c in range(12)]
    assert all(compose(p,p)==tuple(range(12)) for p in refl)
    group=generated(refl); assert len(group)==24
    for g,x in product(range(12),repeat=2): assert (g-1-x)%12==((g-1)-x)%12
    # Two-primary fold and yellow-black pair sum.
    mu=Counter((2*x)%12 for x in range(12)); cal=Counter((2*x+8)%12 for x in range(12))
    assert len(mu)==len(cal)==6 and set(mu.values())==set(cal.values())=={2}
    assert [x for x in range(12) if (2*x+8)%12==x]==[4]
    for base,sig,n in product(range(12),(-1,1),range(1,6)):
        assert ((base+sig*(n-1))+(base-sig*(n-1)))%12==(2*base)%12
    # Residual C2 separator ablation over all fixed year/day pillar contexts.
    totals=Counter(); contexts=0; antipodal=0
    for yi,di in product(range(60),repeat=2):
        ys,ds=yi%10,di%10; nyv,ndv=ny(yi),ny(di)
        fs={k:Counter() for k in ('GA','GA_H','GA_BLACK','GA_NM','GA_NH','GA_NY','GA_ND')}
        for m,h in product(range(1,13),range(12)):
            mb=(m+1)%12; ms=(2*ys+mb)%10; nm=ny(pidx(ms,mb))
            hs=(2*ds+h)%10; nh=ny(pidx(hs,h)); g=(m+h+2)%12; a=(m+1-h)%12
            fs['GA'][(g,a)]+=1; fs['GA_H'][(g,a,hs)]+=1; fs['GA_BLACK'][(g,a,BLACK[hs])]+=1
            fs['GA_NM'][(g,a,nm)]+=1; fs['GA_NH'][(g,a,nh)]+=1; fs['GA_NY'][(g,a,nyv)]+=1; fs['GA_ND'][(g,a,ndv)]+=1
            m2=(m+5)%12+1; h2=(h+6)%12; mb2=(m2+1)%12; ms2=(2*ys+mb2)%10; nm2=ny(pidx(ms2,mb2))
            hs2=(2*ds+h2)%10; nh2=ny(pidx(hs2,h2))
            assert hs2!=hs and BLACK[hs2]!=BLACK[hs] and nm2!=nm and nh2!=nh
            assert ((m2+h2+2)%12,(m2+1-h2)%12)==(g,a); antipodal+=1
        assert len(fs['GA'])==72 and set(fs['GA'].values())=={2}
        for k in ('GA_H','GA_BLACK','GA_NM','GA_NH'): assert len(fs[k])==144 and set(fs[k].values())=={1}
        for k in ('GA_NY','GA_ND'): assert len(fs[k])==72 and set(fs[k].values())=={2}
        for k,v in fs.items(): totals[k]+=len(v)
        contexts+=1
    assert contexts==3600 and antipodal==518400
    # Label negative controls: natural NaYin maps are C5; source labels induce S5.
    nmaps=[]; smaps=[]
    for b in range(6):
        z=tuple((p+BETA[b])%5 for p in range(5)); nmaps.append(z); smaps.append(tuple(N2S0[z[p]] for p in range(5)))
    ng,sg=generated(nmaps),generated(smaps); assert len(ng)==5 and len(sg)==120
    p=[S2N[i] for i in range(1,6)]; affine=[]
    for a in range(1,5):
        for b in range(5):
            if [(a*x+b)%5 for x in range(5)]==p: affine.append((a,b))
    assert not affine
    # Non-affine C12 label recoding preserves fibers but destroys standard affine form.
    rho=list(range(12));rho[0],rho[1]=rho[1],rho[0]; inv=[0]*12
    for i,v in enumerate(rho):inv[v]=i
    def recode(x):return (rho[x[0]],rho[x[1]])
    def uncode(x):return (inv[x[0]],inv[x[1]])
    def fr(z):return recode(phi(uncode(z)))
    b0,e1,e2=fr((0,0)),fr((1,0)),fr((0,1))
    mat=(( (e1[0]-b0[0])%12,(e2[0]-b0[0])%12),((e1[1]-b0[1])%12,(e2[1]-b0[1])%12))
    affine_fit=all(fr(x)==tuple((v+b0[i])%12 for i,v in enumerate(mv(mat,x))) for x in xy)
    c0=Counter(phi(x) for x in xy);c1=Counter(fr(x) for x in xy)
    assert len(c0)==len(c1)==72 and Counter(c0.values())==Counter(c1.values()) and not affine_fit
    # Composite periods: C24 x C12 synchronized step and native dual C12 step.
    seen=set(); orbit_lengths=[]
    for x in dom:
        if x in seen:continue
        y=x;n=0
        while y not in seen:seen.add(y);n+=1;y=((y[0]+1)%24,(y[1]+1)%12)
        orbit_lengths.append(n)
    assert Counter(orbit_lengths)=={24:12}
    for r0,h0 in product(range(12),repeat=2):
        x=(r0,h0);seq=[]
        for _ in range(12):seq.append((x[0]-x[1])%12);x=((x[0]-1)%12,(x[1]+1)%12)
        assert len(set(seq[:6]))==6 and seq[6]==seq[0]
    metrics={
      'node':'XVAL-011-A21','status':'PASS','protocol':'MFP-v1.0','scope':'typed finite operator audit across A12/A15/A16/A17/A19/A20; no new ephemeris or historical-source search',
      'solar_phase_bridge':{'domain':'(k,H) in C24 x C12; k=2(M_solar-1)+q','identities':{'J':'1-M_solar','Q':'1-M_solar-q','G_A12':'M_solar+H+2','P_P38':'4-M_solar-H=6-G_A12','B_A17':'Q+3-H=P_P38-q=6-G_A12-q'},'checks':288,'fibers':phase,'inverse_GJB':'M=1-J; H=G-M-2; q=6-G-B; k=2(M-1)+q','inverse_JQB':'M=1-J; q=J-Q; H=Q+3-B; k=2(M-1)+q','inverse_GQB':'H=Q+3-B; M=G-H-2; q=1-M-Q; k=2(M-1)+q','inverse_GJQ':'M=1-J; q=J-Q; H=G-M-2','conclusion':'Every 3-field subset of {G,J,Q,B} is a bijective 288-state encoding; all four fields satisfy B=6-G-J+Q. Any 2-field subset tested remains lossy.'},
      'phase_ablation':{'GJ':'q omitted; 144 codes/fiber2','GB':'month M omitted; 24 codes/fiber12','GQ':'half-bin/month ambiguity; 144 codes/fiber2','JB':'half-bin/hour confounded; 144 codes/fiber2','QB':'half-bin lift still 2-to-1; 144 codes/fiber2','JQ':'solar phase recovered but H omitted; 24 codes/fiber12','B_redundant_given_GJQ':True,'relation':'q=J-Q; B=6-G-q=6-G-J+Q'},
      'clock_quotient_conjugacy':{'A17':'R-H; diagonal kernel size 12','A19':'M+H; anti-diagonal kernel size 12','input_reflection':'R=M; H_A17=-H_A19','checks':144,'status':'exact coordinate conjugacy, not independent evidence'},
      'matrix_core':{'A15_A16_Gplus':{'matrix':A,'determinant_integer':-2,'kernel':2,'image':72,'Gplus_normalization_checks':gplus_checks,'Gminus_add_C_checks':gminus_checks,'A2':A2,'A4':A4,'A4_idempotent':True,'iterate':phi_images,'stable_image':9,'stable_cycles':cycA,'stable_period':4},'A16_Gminus':{'matrix':R,'determinant':0,'kernel':12,'image':12,'power_images':rimgs,'stable_image':3,'stable_cycles':cycR,'stable_period':2,'add_C_m_plus_h':'recovers A core'},'A16_Tplus':{'matrix':TP,'determinant':1,'order':3},'A16_Tminus':{'matrix':TM,'determinant':1,'order':6}},
      'reflection_family':{'normal_form':'H_C(x)=C-x','involutions':12,'group_order':len(group),'composition':'H_C o H_D = translation by C-D','A12_A16_A17_same_family':True,'A12_checks':144},
      'two_primary_folds':{'mu2_kernel':[0,6],'mu2_image':[0,2,4,6,8,10],'mu2_image_size':len(mu),'mu2_fibers':dict(Counter(mu.values())),'calendar_start':'2x+8=4+2(x-4)','calendar_start_fixed_point':4,'calendar_start_image_size':len(cal),'yellow_black_pair_sum':'YEL+BLK=2*B0','pair_sum_checks':120,'A15_matrix':'A^2=2I; A^4=4I','A17_lift':'J and Q separately 2-to-1; (J,Q) injective','caution':'same 2-primary fold signature, not the same typed map'},
      'residual_C2_separators':{'fixed_year_day_contexts':contexts,'M_H_states_per_context':144,'antipodal_pairs':antipodal,'per_context':{'G_A':{'image':72,'fiber':2},'plus_hourstem':{'image':144,'fiber':1},'plus_black':{'image':144,'fiber':1},'plus_N_M':{'image':144,'fiber':1},'plus_N_H':{'image':144,'fiber':1},'plus_N_Y':{'image':72,'fiber':2},'plus_N_D':{'image':72,'fiber':2}},'total_image_codes_across_contexts':dict(totals)},
      'label_negative_controls':{'C12_swap_0_1_affine_fit':affine_fit,'C12_image_fibers_preserved':True,'natural_NaYin_group_order':len(ng),'source_numeric_group_order':len(sg),'source_to_natural':[S2N[i] for i in range(1,6)],'source_to_natural_affine_Z5':bool(affine),'interpretation':'group/linear classification depends on coordinate labels; keep source numeral and natural 49-number types separate'},
      'periods':{'A15_A_stable':{'image':9,'cycles':cycA,'period':4},'A16_Gminus_stable':{'image':3,'cycles':cycR,'period':2},'A16_Tplus':3,'A16_Tminus':6,'reflection_D12_order':24,'solar_hour_step':{'step':'(k,H)->(k+1,H+1)','state_space':288,'orbits':12,'orbit_length':24},'native_dual_C12_step':{'step':'(R,H)->(R-1,H+1)','product_period':12,'relative_output_period':6}},
      'type_contracts':{'M_solar':'C12 solar month derived from real apparent solar longitude via k','q':'C2 half-bin phase; not absorbed into M_solar','M_lunar_label':'1..12 plus leap flag; not M_solar','M_lunar_slot':'1..13; slot13 not silently reduced mod12','D_lunar':'lunar civil day 1..30; not D_pillar','D_pillar':'C60 sexagenary day index','H':'C12 from local apparent solar time; not civil clock hour','N_Y/N_M/N_D/N_H':'competing source-pillar candidates; unresolved'},
      'evidence':{'algebra':'ALGEBRA_EXACT','enumeration':'PASS','historical_transmission':'NOT_TESTED_BY_DESIGN','new_ephemeris':'NOT_RUN','source_N_pillar':'OPEN','XVAL_015':'UNTOUCHED','remote_CI':'NOT_RUN'}}
    return metrics

if __name__=='__main__':
    m=run();out=Path(os.environ.get('XVAL_OUTPUT_DIR',Path(__file__).resolve().parents[1]/'研究整理'));out.mkdir(parents=True,exist_ok=True)
    (out/'xval011_a21_metrics.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    with (out/'xval011_a21_joint_fibers.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['observable','input_states','image_size','fiber_histogram'])
        for k,v in m['solar_phase_bridge']['fibers'].items():w.writerow([k,v['input_states'],v['image_size'],json.dumps(v['fiber_histogram'])])
    with (out/'xval011_a21_matrix_invariants.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['operator','matrix','determinant','kernel','image','stable_image','stable_period'])
        w.writerows([['A15/A16 G+ A',A,-2,2,72,9,4],['A16 G- R',R,0,12,12,3,2],['A16 T+',TP,1,1,144,144,3],['A16 T-',TM,1,1,144,144,6]])
    with (out/'xval011_a21_typed_operator_graph.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['edge','typed_input','output','normal_form','domain','image','fiber','note'])
        w.writerows([
          ['A21-01','k:C24','J,Q:C12','J=-floor(k/2); Q=-floor((k+1)/2)','24','24','1','staggered quantizers recover half-bin phase'],
          ['A21-02','(k:C24,H:C12)','J,Q,B:C12','B=Q+3-H','288','288','1','A17 lossless triple'],
          ['A21-03','(M_solar:C12,H:C12)','G_A12:C12','G=M+H+2','144','12','12','anti-diagonal C12 kernel'],
          ['A21-04','(M_solar,H,q:C2)','G,J','G=M+H+2; J=1-M','288','144','2','q erased'],
          ['A21-05','(M_solar,H,q)','G,J,B','B=6-G-q','288','288','1','A12+A17 minimal lossless triple'],
          ['A21-06','(M,H)','A15 Phi','(M+H+2,M+1-H)','144','72','2','A core shared with A16 G+'],
          ['A21-07','(m,h),sigma+','A16 G+ normalized','(m+h,m-h)','144','72','2','same A core'],
          ['A21-08','(m,h),sigma-','A16 G- normalized','(m-h,h-m)','144','12','12','rank-one; add C=m+h to restore A'],
          ['A21-09','(R,H)','A17 quotient','R-H','144','12','12','diagonal kernel; H reflection gives A19 sum'],
          ['A21-10','(M,H)','A19 sum','M+H','144','12','12','anti-diagonal kernel'],
          ['A21-11','x:C12','A12/A16/A17 reflection','H_C(x)=C-x','12','12','1','D12 order24'],
          ['A21-12','x:C12','doubling family','2x; 2x+8','12','6','2','same 2-primary fold, distinct typed maps'],
          ['A21-13','(G,A) plus independent axis','hour stem/black/N_M/N_H','separates residual (6,6)','144','144','1','fixed year/day context']])
    print(json.dumps(m,ensure_ascii=False,indent=2))