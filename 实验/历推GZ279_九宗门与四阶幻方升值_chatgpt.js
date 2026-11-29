function experiment(){
const mod=(x,n)=>((x%n)+n)%n,B=[0,2,1,1,2,3,3,2,4,4,2,0],S=[1,1,3,3,2,2,4,4,0,0],L=[2,4,5,7,5,7,8,10,11,1],ke=(a,b)=>[3,2,0,4,1][a]===b,rank=x=>x%3===2?2:x%3===0?1:0,pen=[3,10,5,0,4,8,6,1,2,9,7,11];
function calc(d,b,k,alt=false){
let T=x=>mod(x+k,12),a=T(L[d]),c=T(b),us=[a,T(a),c,T(c)],rows=[[a,S[d]],[T(a),B[a]],[c,B[b]],[T(c),B[c]]],lo=rows.filter(([u,l])=>ke(l,B[u])),hi=rows.filter(([u,l])=>ke(B[u],l)),rs=lo.length?lo:hi,p=[...new Set(rs.map(x=>x[0]))],count=new Set(us).size;
let reg=(p,kind)=>({kind,t:[p,T(p),T(T(p))]}),par=p=>{let q=p.filter(x=>x%2===d%2);return q.length?q:p};
if(k===0){let x=p[0]??(d%2?b:a),y=pen[x];if(y===x)y=x===a?b:a;let z=pen[y];if(z===y||z===x)z=mod(y+6,12);return {kind:"伏吟",t:[x,y,z]}}
if(p.length){if(p.length===1)return reg(p[0],k===6?"反吟有克":"贼克");p=par(p);if(p.length===1)return reg(p[0],k===6?"反吟有克":"比用");let depths=p.map(u=>{let g=mod(u-k,12),n=0;for(let j=1;j<k;j++){let x=mod(g+j,12);for(let e of [B[x],...L.flatMap((v,i)=>v===x?[S[i]]:[])])n+=+(lo.length?ke(e,B[u]):ke(B[u],e))}return {u,n,r:rank(g)}}).sort((a,b)=>b.n-a.n||b.r-a.r);let ties=depths.filter(x=>x.n===depths[0].n&&x.r===depths[0].r).map(x=>x.u);let x=ties.length===1?ties[0]:(d%2?[c,T(c),a,T(a)]:us).find(x=>ties.includes(x));return reg(x,k===6?"反吟有克":"涉害")}
if(k===6)return {kind:"反吟无克",t:[[2,11,8,5][b%4],c,a]};
if(L[d]===b&&!alt)return {kind:"八专",t:[mod(d%2?T(c)-2:a+2,12),a,a]};
let q=[...new Set(us.filter(u=>ke(B[u],S[d])))];if(!q.length)q=[...new Set(us.filter(u=>ke(S[d],B[u])))];if(q.length){let v=par(q);if(v.length!==1)return {kind:"遥克未裁",t:null,candidates:v};return reg(v[0],"遥克")}
if(L[d]===b)return {kind:"八专",t:[mod(d%2?T(c)-2:a+2,12),a,a]};
if(count===3)return {kind:"别责",t:[d%2?mod(b+4,12):T(L[(d+5)%10]),a,a]};
if(count===4)return {kind:"昴星",t:d%2?[mod(9-k,12),a,c]:[T(9),c,a]};
return {kind:"未分类",t:null,count,us}}
let counts={},altCounts={},diff=0,nonreg={},rows=[],orderDiff=[];for(let d=0;d<10;d++)for(let b=d%2;b<12;b+=2)for(let k=0;k<12;k++){let a=calc(d,b,k),z=calc(d,b,k,true);counts[a.kind]=(counts[a.kind]||0)+1;altCounts[z.kind]=(altCounts[z.kind]||0)+1;if(JSON.stringify(a.t)!==JSON.stringify(z.t)){diff++;orderDiff.push({d,b,k,a,z})}if(a.t&&(a.t[1]!==mod(a.t[0]+k,12)||a.t[2]!==mod(a.t[1]+k,12)))nonreg[a.kind]=(nonreg[a.kind]||0)+1;rows.push({d,b,k,...a})}
const base=[2,3,5,8,5,8,2,3,4,1,7,6,7,6,4,1],islam=[8,11,14,1,13,2,7,12,3,16,9,6,10,5,4,15];
const lines=(n,pan=false)=>{let l=[];for(let r=0;r<n;r++)l.push(Array.from({length:n},(_,c)=>n*r+c));for(let c=0;c<n;c++)l.push(Array.from({length:n},(_,r)=>n*r+c));for(let k=0;k<(pan?n:1);k++){l.push(Array.from({length:n},(_,r)=>n*r+mod(r+k,n)));l.push(Array.from({length:n},(_,r)=>n*r+mod(n-1-r+k,n)))}return l};
const check=(a,s,pan=false)=>lines(4,pan).every(l=>l.reduce((n,i)=>n+a[i],0)===s),rot=a=>a.map((_,i)=>a[(i%4)*4+3-Math.floor(i/4)]),refl=a=>a.map((_,i)=>a[Math.floor(i/4)*4+3-i%4]),orbit=(a,toroid=false)=>{let s=new Set,q=a;for(let j=0;j<4;j++){for(let z of [q,refl(q)])for(let u=0;u<(toroid?4:1);u++)for(let v=0;v<(toroid?4:1);v++)s.add(z.map((_,i)=>z[4*mod(Math.floor(i/4)+u,4)+mod(i%4+v,4)]).join(","));q=rot(q)}return s},lifts=[];
for(let mask=0;mask<256;mask++){let a=base.slice();for(let v=1;v<=8;v++){let p=a.map((x,i)=>x===v?i:-1).filter(x=>x>=0);a[p[(mask>>(v-1))&1]]+=8}if(check(a,34))lifts.push({mask,a,pan:check(a,34,true),islam:orbit(a).has(islam.join(","))})}
let pan=lifts.filter(x=>x.pan),x=orbit(pan[0].a,true),y=orbit(pan[1].a,true),order=Array.from({length:7},(_,i)=>{let n=i+3;return {n,magic:n*(n*n+1)/2,total:n*n*(n*n+1)/2}});
let out={counts,altCounts,diff,orderDiff,nonreg,nonregTotal:Object.values(nonreg).reduce((a,b)=>a+b,0),rows,magic:{basePan:check(base,18,true),islamPan:check(islam,34,true),lifts,torusOrbit:x.size,torusOverlap:[...x].filter(v=>y.has(v)).length,order}};
if(rows.length!==720||rows.some(x=>!x.t)||out.nonregTotal!==107||diff!==7||lifts.length!==4||pan.length!==2||out.magic.torusOverlap!==128)throw Error("regression");return out}
console.log(JSON.stringify(experiment(),null,2));
