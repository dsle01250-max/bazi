// Actual V8 computations GZ500. Run node. Formal indices, no ephemeris or birth probabilities.
const mod=x=>(x%12+12)%12,z=[..."子丑寅卯辰巳午未申酉戌亥"];
let c={n:0,reflect:0,direct:0,pre:0,post:0,preDelta:0,postDelta:0},zs={};
for(let n=1;n<=12;n++)for(let h=0;h<12;h++){
 let m=mod(n+1),ba=mod(4-n-h),zm=mod(m-h),zb=mod(m+h),s0=mod(2-m),s1=mod(1-m);
 c.n++;c.reflect+=ba==mod(5-zb);c.direct+=ba==zb;c.pre+=ba==mod(s0+3-h);c.post+=ba==mod(s1+3-h);c.preDelta+=mod(s0+3-h-ba)==0;c.postDelta+=mod(s1+3-h-ba)==11;
 let k=zm+","+zb;zs[k]=(zs[k]||0)+1
}
let leap={};for(let d=-2;d<=2;d++){let a=0;for(let n=1;n<=12;n++)for(let h=0;h<12;h++)a+=mod(4-n-h)==mod(5-mod(n+d+1+h));leap[d]=a}
let q={},t={},tri=[0,0,0,0,0],inv=0,eqD=0,eqOpp=0;
for(let s=0;s<12;s++)for(let l=0;l<12;l++)for(let h=0;h<12;h++){
 let M=mod(s+3-h),B=mod(l+9-h),O=mod(M+6),k=M+","+B;q[k]=(q[k]||0)+1;tri[0]+=B==l;tri[1]+=B==O;tri[2]+=l==O;tri[3]+=B==l&&l==O;tri[4]+=new Set([B,l,O]).size===3;eqD+=mod(B-M)==mod(2*h);eqOpp+=M==B;
}
for(let y=0;y<12;y++)for(let m=0;m<12;m++)for(let d=0;d<12;d++)for(let h=0;h<12;h++)for(let e of [-1,1]){
 let M=mod(y+e*(h-m)),B=mod(y+e*(d-m)),k=M+","+B;t[k]=(t[k]||0)+1;inv+=mod(B-M)==mod(e*(d-h))
}
const describe=a=>({pairs:Object.keys(a).length,preimages:[...new Set(Object.values(a))]});
console.log({c,leap,z:describe(zs),q:describe(q),t:describe(t),tri,inv,eqD,eqOpp,C002:{ba:z[mod(4-11-10)],zM:z[mod(12-10)],zB:z[mod(12+10)],qm:z[mod(1+3-10)],qb:z[mod(7+9-10)],direct:z[7],opposite:z[mod(1+3-10+6)]}});
/* actual: n144 reflect144 direct0 pre144 post0 preDelta144 postDelta144;
 offsets -2,-1,0,1,2 ->0,0,144,0,0; Zi72 pairs each2, Q144 each12, Taiyi144 each288;
 tri [144,144,144,12,1320], inv41472, eqD144, eqOpp144;
 C002 Ba未/Z命寅/Z身戌/Q命午/Q身午/直月未/对宫子.
 No assertion of historical adoption or whole-system equivalence. */