// GZ290: exact integer enumeration and ideal mean-qi civil-day model.
const L=[4,9,2,3,5,7,8,1,6],ref=[[4,40,51,58,69,33,22,15],[9,45,46,63,64,28,27,10],[2,38,53,56,71,35,20,17],[3,39,52,57,70,34,21,16],[5,41,50,59,68,32,23,14],[7,43,48,61,66,30,25,12],[8,44,47,62,65,29,26,11],[1,37,54,55,72,36,19,18],[6,42,49,60,67,31,24,13]];
const f=p=>[p,p+36,55-p,p+54,73-p,37-p,p+18,19-p],rings=L.map(f),sum=a=>a.reduce((s,x)=>s+x,0),lines=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]];
const laneSums=Array.from({length:8},(_,j)=>lines.map(l=>sum(l.map(i=>rings[i][j]))));
const sq=Array.from({length:9},(_,r)=>Array.from({length:9},(_,c)=>9*(L[3*Math.floor(r/3)+Math.floor(c/3)]-1)+L[3*(r%3)+c%3])),flat=sq.flat();
const A=[1,8,3,4,9,2,7,6],B=[1,2,3,8,9,1,3,4,5,4,5,6,9,8,7,2,1,9,7,6,5,6,5,4],wrap=n=>((n-1)%9+9)%9+1,q=(s,r,u)=>wrap(A[s]+(s<4?1:-1)*(r-3*u));
const rows=[];for(let s=0;s<8;s++)for(let r=0;r<3;r++)for(let u=0;u<3;u++){let p=q(s,r,u),j=(s+5)%8;rows.push({s,r,u,p,j,n:f(p)[j],norm:f(s<4?p:10-p)[j],expected:wrap(B[3*s+r]+(s<4?-3:3)*u)})}
const count=x=>{let a={};for(let v of x)a[v]=(a[v]||0)+1;return a};
const result={ding:{matches:rings.flat().filter((x,i)=>x===ref.flat()[i]).length,unique:new Set(rings.flat()).size,palaceSums:rings.map(sum),opposites:rings.flatMap(a=>a.slice(0,4).map((v,i)=>v+a[i+4])),laneSums},magic81:{unique:new Set(flat).size,rows:sq.map(sum),cols:sq.map((_,j)=>sum(sq.map(r=>r[j]))),diag:[sum(sq.map((r,i)=>r[i])),sum(sq.map((r,i)=>r[8-i]))],complement:flat.filter((v,i)=>v+flat[80-i]===82).length},bridge:{matches:rows.filter(x=>x.p===x.expected).length,sectorUnique:A.map((_,s)=>new Set(rows.filter(x=>x.s===s).map(x=>x.p)).size),rawUnique:new Set(rows.map(x=>x.n)).size,normUnique:new Set(rows.map(x=>x.norm)).size,rawOpp:rows.filter((x,i)=>x.n+rows[(i+36)%72].n===73).length,normOpp:rows.filter((x,i)=>x.norm+rows[(i+36)%72].norm===73).length,changed:rows.filter(x=>x.n!==x.norm).length,rows}};
const gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a*b/gcd(a,b);
const orderDist=(a,b)=>{let c={};for(let x=0;x<a;x++)for(let y=0;y<b;y++){let z=lcm(a/gcd(a,x),b/gcd(b,y));c[z]=(c[z]||0)+1}return c};result.independentProductOrders=[orderDist(8,9),orderDist(24,3),orderDist(12,6)];
const Y=365.2425,E=2188925.56,N=24*500,F=Array.from({length:N+1},(_,k)=>Math.floor(E+k*Y/24+.5));const stats=[];
for(let init of [0,15])for(let h of [9,10])for(let rule of ["current","next"]){let start=F[0]-(F[0]+49)%15+init,e=0,c={},n=0,leaps=0;const keys=new Map();for(let k=0;k<N;k++){const diff=rule==="current"?F[k]-start:F[k+1]-(start+15);let len=k%12===11&&diff>=h?30:15;if(len===30)leaps++;for(let d=start;d<start+len;d++){if(d<F[0]||d>=F[N])continue;while(e+1<N&&d>=F[e+1])e++;const delta=e-k;c[delta]=(c[delta]||0)+1;n++;let t=k%24,s=Math.floor(t/3),r=t%3,u=Math.floor((d-start)%15/5),p=q(s,r,u),m=x=>Math.floor((((x-3)%24)+24)%24/2);let key=[m(e),s<4?0:1,p,Number(m(e)!==m(k))].join(":");if(!keys.has(key))keys.set(key,new Set());keys.get(key).add(`${t}:${u}`)}start+=len;}stats.push({init,h,rule,leaps,n,delta:c,ambiguousKeys:[...keys.values()].filter(s=>s.size>1).length,keys:keys.size})}
result.flat500=stats;

console.log(JSON.stringify(result,null,2));
