// Static independent phase torus with cycle-normalized bridge, not historical calendar.
const D=7290n,T=200873n;
const p=[[714],[654],[573],[464],[338],[196],[60,-5],[-88],[-229],[-360],[-490],[-595],[-670],[-562,-164],[-703],[-643],[-551],[-431],[-305],[-164],[-38,16],[120],[256],[388],[512],[611],[687],[409]];
const a=[[131],[120],[105],[85],[62],[36],[11,-1],[-16],[-42],[-66],[-90],[-109],[-123],[-103,-30],[-129],[-118],[-101],[-79],[-56],[-30],[-7,3],[22],[47],[71],[94],[112],[126],[75]];
const L={7:6478n,14:5666n,21:4854n,28:4043n};
const abs=n=>n<0n?-n:n,gcd=(a,b)=>b?gcd(b,a%b):abs(a);
function F(n,d=1n){n=BigInt(n);d=BigInt(d);if(d===0n)throw Error("zero");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return {n:n/g,d:d/g}}
const add=(a,b)=>F(a.n*b.d+b.n*a.d,a.d*b.d),sub=(a,b)=>F(a.n*b.d-b.n*a.d,a.d*b.d),mul=(a,b)=>F(a.n*b.n,a.d*b.d),div=(a,b)=>F(a.n*b.d,a.d*b.n),cmp=(a,b)=>a.n*b.d-b.n*a.d,mag=a=>F(abs(a.n),a.d),show=a=>({fraction:String(a.n)+"/"+String(a.d),value:Number(a.n)/Number(a.d)});
let nodes=[{x:0n,P:0n,A:0n}],x=0n,P=0n,A=0n;for(let i=0;i<28;i++)for(let k=0;k<p[i].length;k++){x+=k?D-L[i+1]:L[i+1]??D;P+=BigInt(p[i][k]);A+=BigInt(a[i][k]);nodes.push({x,P,A})}if(x!==T||P||A)throw Error("nominal closure");
function f(t,k){if(cmp(t,F(0))<0n||cmp(t,F(T))>0n)throw Error("out");let i=1;while(i<nodes.length-1&&cmp(F(nodes[i].x),t)<0n)i++;let l=nodes[i-1],r=nodes[i];return add(F(l[k]),mul(F(r[k]-l[k],r.x-l.x),sub(t,F(l.x))))}
const J=F(3637944,10000),Tc=F(198377088,1000),c=div(J,Tc),v=F(10,5453),k=F(324,4127);
let cuts=nodes.map(n=>F(n.x));for(let i=1;i<nodes.length;i++){let l=nodes[i-1],r=nodes[i],u=l.x-l.P,w=r.x-r.P;if(w<=u)throw Error("nonmonotone address");for(const n of nodes)if(u<n.x&&n.x<w)cuts.push(add(F(l.x),F((r.x-l.x)*(n.x-u),w-u)))}
cuts=[...new Map(cuts.map(c=>[String(c.n)+"/"+String(c.d),c])).values()].sort((a,b)=>Number(cmp(a,b)>0n)-Number(cmp(a,b)<0n));
const results={};
for(const mode of ["sameAddress","correctedAddress","omitAngle"]){function d(t){let P=f(t,"P"),y=sub(t,P),A=mode==="omitAngle"?F(0):div(f(mode==="sameAddress"?t:y,"A"),F(100));return sub(A,mul(mul(c,sub(F(1),k)),P))}
let area=F(0),max=F(0),at=F(0),roots=0;for(let i=1;i<cuts.length;i++){let l=cuts[i-1],r=cuts[i],a=d(l),b=d(r),aa=mag(a),bb=mag(b),w=sub(r,l);for(const [z,t] of [[aa,l],[bb,r]])if(cmp(z,max)>0n){max=z;at=t}if(a.n*b.n<0n){roots++;area=add(area,mul(div(w,F(2)),div(add(mul(aa,aa),mul(bb,bb)),add(aa,bb))))}else area=add(area,mul(div(w,F(2)),add(aa,bb)))}
if(cmp(max,div(J,F(2)))>=0n)throw Error("half cycle");
const maxMismatch=div(mul(F(2),max),J),meanMismatch=div(mul(F(2),area),mul(J,F(T)));
results[mode]={maxAngle:show(max),at:show(at),maxDirectionMismatch:show(maxMismatch),meanDirectionMismatch:show(meanMismatch),roots};}
const result={nominalTurn:show(F(T)),cuts:cuts.length,bridge:show(c),bridgeDifferenceOverCycle:show(mul(sub(v,c),Tc)),weight:show(k),weightDifferenceGoldYuan:show(sub(k,F(10,127))),results};console.log(JSON.stringify(result,null,2));