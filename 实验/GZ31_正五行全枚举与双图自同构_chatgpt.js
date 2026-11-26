// GZ31: reproduce actual V8 enumeration. Electronic and printed readings kept separate.
const ids=[0,1,2,3,4,6,7,8,9], B=[[6,2],[6,7],[0,4],[0,8],[2,0],[2,9],[3,6],[3,1],[9,8],[9,4],[7,9],[7,0],[1,7],[1,2],[4,3],[8,3]], K=[[6,0],[6,9],[2,4],[2,8],[3,2],[3,7],[4,6],[4,9],[8,1],[8,6],[7,8],[7,4],[1,9],[1,0],[0,3],[9,3]], K2=K.map(([i,j])=>[i,i===4&&j===9?1:j]);
let v=Array(10).fill(-1), c=Array(5).fill(0), stats=Array.from({length:2},()=>Array.from({length:3},()=>({n:0,min:Infinity,second:Infinity,best:[]})));
function add(s,e){s.n++;if(e<s.min){s.second=s.min;s.min=e;s.best=[]}else if(e>s.min&&e<s.second)s.second=e;if(e===s.min)s.best.push([...v])}
function rec(i){if(i===9){let eb=0,ek=0,ek2=0,nb=0,nk=0;for(let t=0;t<5;t++){nb+=c[t]*c[(t+1)%5];nk+=c[t]*c[(t+2)%5]}for(let [x,y] of B)eb+=(v[y]-v[x]+5)%5===1;for(let [x,y] of K)ek+=(v[y]-v[x]+5)%5===2;ek2=ek-Number((v[9]-v[4]+5)%5===2)+Number((v[1]-v[4]+5)%5===2);for(let a=0;a<2;a++){let e=32+nb+nk-2*(eb+(a?ek2:ek));add(stats[a][0],e);if(c.every(x=>x>0))add(stats[a][1],e);if(c.every(x=>x===1||x===2))add(stats[a][2],e)}return}for(let t=0;t<5;t++){v[ids[i]]=t;c[t]++;rec(i+1);c[t]--}}
rec(0);console.log(JSON.stringify(stats));
const S=x=>new Set(x.map(([i,j])=>10*i+j)),b=S(B),k=S(K2);
let n=0,moon=0,both=[],errors={};
for(let off=0;off<5;off++)for(let mask=0;mask<32;mask++){
let p=Array.from({length:10},(_,i)=>2*((Math.floor(i/2)+off)%5)+((i%2)^((mask>>Math.floor(i/2))&1)));
n++;if(p[5]!==5)continue;moon++;
let e=2*(B.filter(([i,j])=>!b.has(10*p[i]+p[j])).length+K2.filter(([i,j])=>!k.has(10*p[i]+p[j])).length);
errors[e]=(errors[e]||0)+1;if(e===0)both.push(p);
}
console.log(JSON.stringify({n,moon,both,errors}));
