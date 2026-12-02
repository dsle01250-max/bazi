// GZ517: actual V8 blocks, merged for reproducibility. Candidate arithmetic, not historical validation.
{
const U=10100n,M=10000n,Z=U*M,S=3688970n*M,Cs=[36890889900n,36898089900n],mod=(x,n)=>(x%n+n)%n,cv=x=>Number(x)/Number(Z);
const stars=[["木",40285877560n,989500n],["火",78771911100n,983800n],["土",38186083500n,1001100n],["金",58974895400n,1208309n],["水",11703872800n,980030n]];
let count=0;
for(let [name,P,r] of stars){let rows=[];for(let y=1001;y<=1023;y++){let A=BigInt(716497+y-1001),n=A*S/P+1n;while(n*P<(A+1n)*S){rows.push({y,A,n,D:n*P-A*S});n++}}
count+=rows.length;let result=[];for(let C of Cs){let eps=C-S-r,exact=0,rebased=0,err=0,transitions={};let base=rows[0],x0=mod(base.D-base.A*r,C);for(let a of rows){let x=mod(a.D-a.A*r,C);exact+=x===mod(a.n*P+a.A*eps,C);rebased+=x===mod(x0+(a.n-base.n)*P+(a.A-base.A)*eps,C);let y=mod(x0+(a.n-base.n)*P,C);err=Math.max(err,Math.abs(cv(mod(x-y+C/2n,C)-C/2n)))}for(let j=1;j<rows.length;j++){let k=rows[j].A-rows[j-1].A;transitions[k]=(transitions[k]||0)+1}let a=rows.find(a=>a.y===1007);result.push({C:cv(C),epsilon:cv(eps),exact,rebased,maxDropDrift:err,transitions,anchor1007:a?{D:cv(a.D),x:cv(mod(a.D-a.A*r,C)),n:String(a.n)}:null});if(exact!==rows.length||rebased!==rows.length)throw Error("identity")}
console.log({name,count:rows.length,yearsWithEvents:new Set(rows.map(a=>a.y)).size,year1007:rows.filter(x=>x.y===1007).map(x=>({D:cv(x.D),n:String(x.n)})),result})}if(count!==141)throw Error("event count");
}
{
const S=266262600n,U=729000n,mod=(a,b)=>(a%b+b)%b,cv=x=>Number(x)/Number(U);
for(let [name,P,Q,H] of [["木",290787964n,24525364n,266263622n],["火",568568764n,36041444n,266264720n],["土",275628878n,9366278n,266992590n]]){
let samples=[],exact=0;for(let y=1100;y<=1122;y++){let A=28613460n+BigInt(y-1100),n=A*S/P+1n;if(n*P>=(A+1n)*S)continue;let x=mod(n*Q,H);exact+=x===mod(n*(P-S),H);samples.push({y,n:String(n),phase:cv(x),wrongModulus:cv(mod(n*Q,S))})}console.log({name,modIdentity:String(mod(P-S-Q,H)),cases:samples.length,exact,first:samples[0],last:samples.at(-1),HminusS:cv(H-S)});if(exact!==samples.length)throw Error("Jiyuan identity")}
}
{
const sum=a=>a.reduce((x,y)=>x+y,0), U=10100,Y=3688970/U;
const tables=[{star:"木",days:[17.5,81,33.5,27,41,40.5,27,23.5,80.5,17.3701],deg:[3.5,15,4,0,-5.75,-5.75,0,3.5,15.63,2.4956],p:[2.5,15,3,0,1.5,1.46,0,2.63,11,2.5258],P:4028587.756/U,r:98.95/U},{star:"土",days:[19,65.5,19,37,49.045,49.04,37,19,64.5,19],deg:[2.055,6.56,.88,0,-3.07,-3.07,0,.88,6.56,1.0405],p:[1.10,3.65,.58,0,1.14,1.14,0,.48,3.65,1.1059],P:3818608.35/U,r:100.11/U}];
for(let t of tables){let target=t.P-Y-t.r;let combos=[0,1,2,3].map(mask=>({mask,res:sum(t.p.map((x,i)=>((i===4&&(mask&1))||(i===5&&(mask&2)))?-x:x))-target}));console.log({star:t.star,expected:target,raw:sum(t.p),signCandidates:combos,days:sum(t.days)-t.P,deg:sum(t.deg)-(t.P-Y)})}
const ji=[{star:"木",P:2907879.64,Q:245253.64,H:2662636.22,days:[16.86,28,28,28,28,24,46.583,46.583,24,28,28,28,28,16.86],deg:[3.86,6.11,5.51,4.31,1.91,0,-4.8788,-4.8788,0,1.91,4.38,5.51,6.11,3.86],phase:[2.93,4.64,4.19,3.38,1.45,0,.3312,.3312,0,1.45,3.28,4.19,4.64,2.93]},{star:"土",P:2756288.78,Q:93662.78,H:2669925.90,days:[19.48,27.5,27.5,27.5,36,51.0658,51.0658,36,27.5,27.5,27.5,19.48],deg:[2.48,3.22,2.64,1.48,0,-3.396,-3.396,0,1.48,2.64,3.22,2.48],phase:[1.56,2.02,1.65,.91,0,.284,.284,0,.91,1.65,2.02,1.56]}];for(let t of ji){let exp=t.Q/7290;console.log({star:t.star,expected:exp,days:sum(t.days)-t.P/7290,deg:sum(t.deg)-(t.P-2662626)/7290,phase:sum(t.phase),phaseResidual:sum(t.phase)-exp,retroNegative:sum(t.phase.map((x,i)=>t.deg[i]<0?-x:x))-exp,woodSymmetry:t.star==="木"?{replace338by328:sum(t.phase)-.1,residual:sum(t.phase)-.1-exp}:undefined})}
}
{
const a=[{key:"木上",L:205,r:[111,106,88,82,41,26,-26,-84,-50,-128,-81,-81],b:[0,1.895,3.175,5.205,6.605,7.305,7.75,7.305,5.87,5.005,1.38,1.38],idx:[2,10]},{key:"木下",L:160.2563,r:[68,127,138,120,60,30,11,7,-7,-199,-195,-179],b:[0,.91,2.60,4.12,6.31,7.11,7.51,7.655,7.145,7.65,4.995,2.59],idx:[8,11]},{key:"土上",L:182.6381,r:[67,85,111,144,79,23,-23,-79,-144,-111,-85,-67],b:[0,1.02,2.31,4,6.19,7.39,7.74,7.39,6.19,4,2.31,1.02],idx:[]},{key:"土下",L:182.6381,r:[198,148,130,33,-23,-13,-10,-4,-105,-111,-118,-125],b:[0,3.01,5.26,7.24,7.74,7.39,7.19,7.04,6.98,5.38,3.69,1],idx:[11]}];
for(let {key,L,r,b,idx} of a){let w=L/12,e=r.map((v,i)=>b[i]+w*v/1000-(b[i+1]??0));console.log({key,within002:e.filter(x=>Math.abs(x)<=.02).length,mae:e.reduce((s,x)=>s+Math.abs(x),0)/12,max:Math.max(...e.map(Math.abs)),outliers:e.map((v,i)=>[i+1,v,Math.round(((b[i+1]??0)-b[i])/w*1000),r[i]]).filter(x=>Math.abs(x[1])>.02)});
for(let i of idx){let left=b[i-1]+w*r[i-1]/1000,right=(b[i+1]??0)-w*r[i]/1000;let proposed=Math.round((left+right)*100/2)/100;console.log({key,row:i+1,raw:b[i],left,right,disagreement:Math.abs(left-right),proposed,oldResidual:[left-b[i],b[i]-right],newResidual:[left-proposed,proposed-right]})}}
}
// Note: endpoint B12=0 is an assumed closure for each half-table, not an independent manuscript row.
// No candidate value is used to silently replace an original reading.