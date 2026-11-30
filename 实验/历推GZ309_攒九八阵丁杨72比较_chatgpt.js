// Actual V8 experiment; independent Node CLI not run.
function experiment(){
const sum=x=>x.reduce((a,b)=>a+b,0),range=n=>Array.from({length:n},(_,i)=>i),mod=(x,m)=>(x%m+m)%m;
const radii=[[20,16,23,10],[33,1,13,22],[12,31,19,7],[4,21,14,30],[6,32,29,2],[8,17,26,18],[28,5,11,25],[27,15,3,24]];
const ring8=[[40,24,9,56,41,25,8,57],[14,51,46,30,3,62,35,19],[45,29,4,61,36,20,13,52],[37,21,12,53,44,28,5,60],[47,31,2,63,34,18,15,50],[7,58,39,23,10,55,42,26],[38,22,11,54,43,27,6,59],[48,32,1,64,33,17,16,49]];
const yr=[[5,68,3,70,1,72],[32,41,34,39,36,37],[42,31,40,33,38,35],[67,6,69,4,71,2],[18,55,16,57,14,59],[19,54,21,52,23,50],[53,20,51,22,49,24],[56,17,58,15,60,13],[11,62,9,64,7,66],[26,47,28,45,30,43],[48,25,46,27,44,29],[61,12,63,10,65,8]];
const labels=[4,9,2,3,5,7,8,1,6],qorder=[0,4,5,6,7,3,2,1];
const dr=[[4,40,51,58,69,33,22,15],[9,45,46,63,64,28,27,10],[2,38,53,56,71,35,20,17],[3,39,52,57,70,34,21,16],[5,41,50,59,68,32,23,14],[7,43,48,61,66,30,25,12],[8,44,47,62,65,29,26,11],[1,37,54,55,72,36,19,18],[6,42,49,60,67,31,24,13]];
const yring=range(9).map(i=>{let r=Math.floor(i/3)*4,c=i%3*2;return [[0,0],[0,1],[1,1],[2,1],[3,1],[3,0],[2,0],[1,0]].map(([a,b])=>yr[r+a][c+b])});
function group(rings){let extras=[],half=[];for(let r=0;r<2;r++)for(let c=0;c<2;c++){let a=r*3+c,b=a+1,d=a+3,e=a+4;extras.push([rings[a][3],rings[a][4],rings[b][5],rings[b][6],rings[e][7],rings[e][0],rings[d][1],rings[d][2]])}
for(let r=0;r<3;r++)for(let c=0;c<2;c++){let a=r*3+c,b=a+1;half.push([rings[a][2],rings[a][3],rings[b][6],rings[b][7]])}
for(let r=0;r<2;r++)for(let c=0;c<3;c++){let a=r*3+c,b=a+3;half.push([rings[a][4],rings[a][5],rings[b][0],rings[b][1]])}return{extras,half,extraSums:extras.map(sum),halfSums:half.map(sum)}}
function rank(edges,n){let A=edges.map(e=>range(n).map(k=>e.includes(k+1)?1n:0n)),r=0;function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a}for(let c=0;c<n&&r<A.length;c++){let i=A.findIndex((row,i)=>i>=r&&row[c]);if(i<0)continue;[A[i],A[r]]=[A[r],A[i]];for(let j=r+1;j<A.length;j++){let p=A[r][c],q=A[j][c];if(q){A[j]=A[j].map((x,k)=>p*x-q*A[r][k]);let d=A[j].reduce(gcd,0n);if(d>1n)A[j]=A[j].map(x=>x/d)}}r++}return r}
const y=group(yring),d=group(dr);
let rings=range(4).map(i=>[9,...radii.map(r=>r[i])]),diam=range(4).map(i=>[9,...radii[i],...radii[i+4]]),halves=radii.map(r=>r),semis=range(4).flatMap(i=>[radii.slice(0,4).map(r=>r[i]),radii.slice(4).map(r=>r[i])]);
let perms=[];function perm(a,b=[]){if(!a.length){perms.push(b);return}for(let i=0;i<a.length;i++)perm(a.filter((_,k)=>k!==i),[...b,a[i]])}perm(range(8));
let ok=0;for(let p of perms){if(range(4).every(i=>sum(p.slice(0,4).map(k=>radii[k][i]))===69&&sum(p.slice(4).map(k=>radii[k][i]))===69))ok++}
const bits=ring8.map(g=>({highUnique:new Set(g.map(x=>(x-1)>>3)).size,lowXor:new Set(g.map(x=>((x-1)&7)^((((x-1)>>3)&1)?7:0))).size,key:((g[0]-1)&7)^((((g[0]-1)>>3)&1)?7:0)}));
const fp=n=>{let q=Math.floor((n-1)/9),r=(n-1)%9+1;return q%2===0?r:10-r};
const pairs=range(36).map(i=>[i+1,72-i]);
function stats(ring,extra,half){return {ringSums:ring.map(sum),unique:new Set(ring.flat()).size,opposite:ring.map(g=>range(4).filter(i=>g[i]+g[i+4]===73).length),fold:ring.map(g=>new Set(g.map(fp)).size),q:ring.map(g=>new Set(g.map(n=>Math.floor((n-1)/9))).size),ranks:[rank(ring,72),rank([...ring,...extra],72),rank([...ring,...extra,...half],72),rank([...pairs,...ring],72),rank([...pairs,...ring,...extra],72),rank([...pairs,...ring,...extra,...half],72)]}}
const intersections=yring.map(g=>dr.map(h=>g.filter(x=>h.includes(x)).length));
let best=0;function assign(i,used,s){if(i===9){best=Math.max(best,s);return}for(let j=0;j<9;j++)if(!(used&(1<<j)))assign(i+1,used|(1<<j),s+intersections[i][j])}assign(0,0,0);
const shifts=range(8).flatMap(k=>[1,-1].map(e=>{let v=dr.map(g=>range(8).map(j=>g[mod(k+e*j,8)])),r=group(v);return {k,e,extraHits:r.extraSums.filter(x=>x===292).length,halfHits:r.halfSums.filter(x=>x===146).length}}));
function distinct(keys,n){let s=new Set();for(let i=0;i<n;i++)s.add(keys(i).join("|"));return s.size}
const phase={dingFoldVsContinuousNine:range(72).filter(i=>fp(i+1)===i%9+1).length,cycle2520:[distinct(i=>[i%60,i%7],2520),distinct(i=>[i%60,i%7,fp(i%72+1)],2520),distinct(i=>[i%60,i%7,i%72],2520)],note:"Independent common-epoch residues assumed, not historical evidence."};
return {zan9:{radii,ringSums:rings.map(sum),diamSums:diam.map(sum),halfSums:halves.map(sum),semiSums:semis.map(sum),distinct:new Set([9,...radii.flat()]).size,rankRingsDiam:rank([...rings,...diam],33),rankAddRadius:rank([...rings,...diam,...halves],33),rankAddSemi:rank([...rings,...diam,...halves,...semis],33),perms:perms.length,halfPreservingPerms:ok,ringOrderVariants:24,forcedCenter:(4*147-561)/3},eight:{rings:ring8,sums:ring8.map(sum),unique:new Set(ring8.flat()).size,bits,keys:bits.map(x=>x.key),distinctKeys:new Set(bits.map(x=>x.key)).size},yang:{rows:yr,rings:yring,...y,...stats(yring,y.extras,y.half)},ding:{labels,rings:dr,formulaMatches:dr.flatMap((g,i)=>g.map((n,j)=>n===9*qorder[j]+(qorder[j]%2?10-labels[i]:labels[i]))).filter(Boolean).length,...d,...stats(dr,d.extras,d.half),orientationTests:shifts},compare:{samePosition:yring.flatMap((g,i)=>g.map((n,j)=>n===dr[i][j])).filter(Boolean).length,partitionIntersections:intersections,bestBijectionAgreement:best,jointGroupCount:intersections.flat().filter(x=>x>0).length},phase}
}
console.log(JSON.stringify(experiment(),null,2));
