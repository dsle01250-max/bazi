// GZ06 core executed in V8 blocks; this combined CLI not independently run.
const mod=(x,m)=>(x%m+m)%m,st=[..."甲乙丙丁戊己庚辛壬癸"],br=[..."子丑寅卯辰巳午未申酉戌亥"],A=[..."火孛木金土月水炁计罗"],D=[..."土土木火金水日月水金火木"],E=[..."水土木木土火火土金金土水"],Tr=[..."水金火木水金火木水金火木"],N=q=>[..."金火木水土"][Math.floor(mod(4*Math.floor(mod(q,30)/2),15)/3)],F=q=>[..."木火土金水"][Math.floor(q%10/2)];
const Q=Array.from({length:60},(_,q)=>({q,name:st[q%10]+br[q%12],g:F(q),b:E[q%12],t:Tr[q%12],n:N(q),a:A[q%10],d:D[q%12]}));
const hist=arr=>Object.fromEntries([...new Set(arr)].sort().map(x=>[x,arr.filter(v=>v===x).length]));
const stats=keys=>{const g={};for(const r of Q){let k=keys.map(x=>r[x]).join("");(g[k]??=[]).push(r.name)}return {distinct:Object.keys(g).length,multiplicity:hist(Object.values(g).map(a=>a.length)),groups:g}};
const eq=(a,b)=>Q.filter(r=>r[a]===r[b]).length;
const L={木:11,火:2,土:8,金:5,水:8},lg=[11,6,2,9,2,9,5,0,8,3];
let cross={same:0,total:0,even:0,odd:0,soil:0,source:[0,0,0,0,0]},diff=0,fish=0;
for(const r of Q)for(let b=0;b<12;b++){let s=r.q%10,one=mod((s%2?-1:1)*(b-lg[s]),12),two=mod(b-L[r.n],12);cross.total++;cross.same+=+(one===two);cross[s%2?"odd":"even"]+=+(one===two);cross.soil+=+(r.n==="土"&&one===two);cross.source[["木","火","土","金","水"].indexOf(r.n)]+=+(one===two);let ei=["木","火","土","金","水"].indexOf(r.n),k=["木","火","土","金","水"][mod(ei-2,5)],v=["木","火","土","金","水"][mod(ei+1,5)];diff+=+(mod(b-L[k],12)!==mod(b-L[v],12));fish+=+(L[k]===L[v])}
const M=[2,11,8,5],horse=br.map((b,i)=>({b,tri:Tr[i],birth:br[L[Tr[i]]],ill:br[mod(L[Tr[i]]+6,12)],horse:br[M[i%4]],ruler:D[M[i%4]]}));
const dipper=Q.map(r=>1+Math.min(r.q%12,12-r.q%12));
console.log(JSON.stringify({Q,stats:Object.fromEntries([["g","b","n"],["g","t","n"],["a","d","n"],["a","d"],["a","n"],["d","n"],["g","n"]].map(k=>[k.join("+"),stats(k)])),equal:{gb:eq("g","b"),gn:eq("g","n"),bn:eq("b","n"),all:Q.filter(r=>r.g===r.b&&r.b===r.n).map(r=>r.name),ad:eq("a","d"),an:eq("a","n"),dn:eq("d","n"),allStar:Q.filter(r=>r.a===r.d&&r.d===r.n).map(r=>r.name)},cross,diff,fish,byN:hist(Q.map(r=>r.n)),horse,horseMatch:horse.filter(x=>x.ill===x.horse).length,dipper,dipperCount:[1,2,3,4,5,6,7].map(n=>dipper.filter(x=>x===n).length)},null,2));
