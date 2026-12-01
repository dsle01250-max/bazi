function run(){
const mod=(a,n)=>(a%n+n)%n;
const S=["斗 牛","女 虚 危","室 壁","奎 娄","胃 昴 毕","觜 参","井 鬼","柳 星 张","翼 轸","角 亢","氐 房","尾 箕"].map(s=>s.split(" "));
const H=S.map(x=>x.slice());H[10].push("心");
const T=["室 壁","奎 娄","胃 昴","参 罚","井 鬼","注 张 星","翼 轸","角 亢","氐 房 心","尾 箕","建 牛","女 虚 危"].map(s=>s.split(" "));
const G=["建 女","虚 危","室 壁","奎 娄","胃 昴 毕","参 罚","弧","注 张","星 翼","轸 角 亢","氐 房","心 尾"].map(s=>s.split(" "));
const K=["建 斗 牛 女","虚 危","室 壁","奎 娄 胃","毕 昴","觜 参 罚","井 鬼","柳 星 张","翼 轸","轸 角 亢","氐 房","心 尾 箕"].map(s=>s.split(" "));
const W=["斗 牛","女 虚 危","室 壁","奎 娄","胃 昴 毕","觜 参 罚","井 鬼","柳 星 张","翼 轸","角 亢","氐 房 心","尾 箕"].map(s=>s.split(" "));
const B=["室","奎 娄","胃","毕","井","张","翼","亢","房","尾","牛","虚"].map(s=>s.split(" "));
const eq=(a,b)=>a.length===b.length&&a.every(v=>b.includes(v));
function cmp(A,B,k=0,e=1){const p=A.map((a,i)=>{let b=B[mod(k+e*i,12)],n=a.filter(x=>b.includes(x)).length;return {i,a,b,n,j:n/new Set([...a,...b]).size,eq:eq(a,b),sub:b.every(x=>a.includes(x))}});return {k,e,exact:p.filter(x=>x.eq).length,overlap:p.filter(x=>x.n).length,meanJ:p.reduce((v,x)=>v+x.j,0)/12,subset:p.filter(x=>x.sub).length,p}}
function rank(A,B){return [1,-1].flatMap(e=>Array.from({length:12},(_,k)=>cmp(A,B,k,e))).sort((a,b)=>b.meanJ-a.meanJ)}
const widths=[26,8,12,10,17,16,9,16,12,14,11,16,2,9,30,4,15,7,18,18,17,12,9,15,5,5,18,11.25];
const groups=[34,39,25,28,41,11,34,40,35,21,25,29.25];
const span=groups.map((_,i)=>(groups[i]+groups[(i+1)%12])*360/365.25);
const annual=[{name:"三统",rate:1/144},{name:"唐84年代理",rate:1/84},{name:"印度",rate:44/3750},{name:"现代11.862年代理",rate:12/11.862-1}].map(x=>({...x,yearsTwo:2/x.rate,phaseBetween246and104:142*x.rate,phaseBetween139and104:35*x.rate}));
const month=Array.from({length:12},(_,i)=>({year:"寅卯辰巳午未申酉戌亥子丑"[i],sMonth:i+1,hMonth:mod(i+10,12)+1,s:S[i],h:H[i],t:T[i],hSameMonth:H[mod(i+2,12)]}));
return {SH:cmp(S,H),THyear:cmp(H,T),THbest:rank(H,T),GK:rank(G,K),HW:cmp(H,W),TSolar:cmp(T,B),HSolar:cmp(H,B,10),month,groupSum:groups.reduce((a,b)=>a+b,0),widthSum:widths.reduce((a,b)=>a+b,0),span,annual}
}
console.log(JSON.stringify(run(),null,2));
