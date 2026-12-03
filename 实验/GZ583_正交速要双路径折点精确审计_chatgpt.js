// Frozen nominal table, piecewise-linear continuous proxy, NOT a production calendar.
const D=7290n,T=200873n;
const p=[[714],[654],[573],[464],[338],[196],[60,-5],[-88],[-229],[-360],[-490],[-595],[-670],[-562,-164],[-703],[-643],[-551],[-431],[-305],[-164],[-38,16],[120],[256],[388],[512],[611],[687],[409]];
const a=[[131],[120],[105],[85],[62],[36],[11,-1],[-16],[-42],[-66],[-90],[-109],[-123],[-103,-30],[-129],[-118],[-101],[-79],[-56],[-30],[-7,3],[22],[47],[71],[94],[112],[126],[75]];
const L={7:6478n,14:5666n,21:4854n,28:4043n};
const abs=n=>n<0n?-n:n,gcd=(a,b)=>b?gcd(b,a%b):abs(a);
function F(n,d=1n){n=BigInt(n);d=BigInt(d);if(d===0n)throw Error("zero");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return {n:n/g,d:d/g}}
const add=(a,b)=>F(a.n*b.d+b.n*a.d,a.d*b.d),sub=(a,b)=>F(a.n*b.d-b.n*a.d,a.d*b.d),mul=(a,b)=>F(a.n*b.n,a.d*b.d),div=(a,b)=>F(a.n*b.d,a.d*b.n),cmp=(a,b)=>a.n*b.d-b.n*a.d,mag=a=>F(abs(a.n),a.d),show=a=>({fraction:String(a.n)+"/"+String(a.d),value:Number(a.n)/Number(a.d)});
let nodes=[{x:0n,P:0n,A:0n}],x=0n,P=0n,A=0n;for(let i=0;i<28;i++)for(let k=0;k<p[i].length;k++){x+=k?D-L[i+1]:L[i+1]??D;P+=BigInt(p[i][k]);A+=BigInt(a[i][k]);nodes.push({x,P,A})}
if(x!==T||P||A)throw Error("nominal closure");
function f(t,k){if(cmp(t,F(0))<0n||cmp(t,F(T))>0n)throw Error("out");let i=1;while(i<nodes.length-1&&cmp(F(nodes[i].x),t)<0n)i++;let l=nodes[i-1],r=nodes[i];return add(F(l[k]),mul(F(r[k]-l[k],r.x-l.x),sub(t,F(l.x))))}
const m=F(534751,40000),v=F(72900,5453);
let cuts=nodes.map(n=>F(n.x)),minSlope=F(10);for(let i=1;i<nodes.length;i++){let l=nodes[i-1],r=nodes[i],u=l.x-l.P,w=r.x-r.P;if(w<=u)throw Error("nonmonotone address");const slope=F(w-u,r.x-l.x);if(cmp(slope,minSlope)<0n)minSlope=slope;for(const n of nodes)if(u<n.x&&n.x<w)cuts.push(add(F(l.x),F((r.x-l.x)*(n.x-u),w-u)))}
cuts=[...new Map(cuts.map(c=>[String(c.n)+"/"+String(c.d),c])).values()].sort((a,b)=>Number(cmp(a,b)>0n)-Number(cmp(a,b)<0n));
let max={};for(const t of cuts){const P=f(t,"P"),A=div(f(t,"A"),F(100)),y=sub(t,P),Ay=div(f(y,"A"),F(100)),c=mul(m,div(P,F(D)));const vals={sameAddress:sub(A,c),shifted:sub(Ay,c),addressShift:sub(Ay,A),wrongSign:add(Ay,c),doubleAdd:add(sub(Ay,c),A)};for(const [k,z] of Object.entries(vals))if(!max[k]||cmp(mag(z),mag(max[k].z))>0n)max[k]={t,z,P,A,y,Ay}}
const result={nominalCycle:String(T),trueTailNotModelled:"0.099",nodes:nodes.length,cuts:cuts.length,minAddressSlope:show(minSlope),v:show(v),m:show(m),meanSpeedDifferenceOverSynodicMonth:show(mul(sub(m,v),F(215278,7290))),max:Object.fromEntries(Object.entries(max).map(([k,row])=>[k,Object.fromEntries(Object.entries(row).map(([k,v])=>[k,show(v)]))]))};
console.log(JSON.stringify(result,null,2));
