function run(){
const D=["木","金","火","水","土"], X=["水","木","金","火"], rowsD=[["木",0,"水木金火水木金火水木金火"],["火",2,"金火水木金火水木金火水木"],["土",4,"水木金火水木金火水木金火"],["金",1,"木金火水木金火水木金火水"],["水",3,"火水木金火水木金火水木金"]];
const table=rowsD.flatMap(([d,n,x])=>Array.from(x,(v,j)=>({n:n+5*j,d,x:v}))).sort((a,b)=>a.n-b.n);
const m=(n,k)=>(n%k+k)%k,name=n=>"甲乙丙丁戊己庚辛壬癸"[m(n,10)]+"子丑寅卯辰巳午未申酉戌亥"[m(n,12)];
const period=f=>[...Array(60).keys()].map(i=>i+1).filter(p=>table.every((r,i)=>f(r)===f(table[(i+p)%60])));
const S=["斗 牛","女 虚 危","室 壁","奎 娄","胃 昴 毕","觜 参","井 鬼","柳 星 张","翼 轸","角 亢","氐 房","尾 箕"].map(x=>x.split(" "));
const G=["建 女","虚 危","室 壁","奎 娄","胃 昴 毕","参 罚","弧","注 张","星 翼","轸 角 亢","氐 房","心 尾"].map(x=>x.split(" "));
const T=["室 壁","奎 娄","胃 昴","参 罚","井 鬼","注 张 星","翼 轸","角 亢","氐 房 心","尾 箕","建 牛","女 虚 危"].map(x=>x.split(" "));
const eq=(a,b)=>a.length===b.length&&a.every(x=>b.includes(x));
const cmp=(B)=>[1,-1].flatMap(e=>Array.from({length:12},(_,k)=>{let pairs=S.map((a,i)=>{let b=B[m(e*i+k,12)],I=a.filter(v=>b.includes(v)).length;return {i,b:b.join(""),I,J:I/new Set([...a,...b]).size,eq:eq(a,b)}});return {e,k,exact:pairs.filter(p=>p.eq).length,overlap:pairs.filter(p=>p.I>0).length,jaccard:pairs.reduce((s,p)=>s+p.J,0)/12,pairs}}));
const late="癸亥 己巳 乙亥 辛巳 丁亥 癸巳 己亥 乙巳 辛亥 丁巳".split(" ");
let U=Array.from({length:60},(_,n)=>({n,ideal:name(6*n-1),late:late[n%10],latestReal:name(6*Math.floor(365.25*n/6)-1)}));
const prev=h=>6*Math.floor(h/6)-1;
const dates=[["辛丑","己亥"],["丙午","乙巳"]].map(([spring,obs])=>{let h=Array.from({length:60},(_,i)=>i).find(i=>name(i)===spring);return {spring,obs,pred:name(prev(h)),prior:h-prev(h)}});
const daySeq="庚子 丙午 壬子 戊午 甲子 庚午 丙子 壬午 戊子 甲午 庚子 丙午 壬子 戊午 甲子 庚午 丙子 壬午 戊子 甲午 庚子 丙午".split(" ");
let counts=[];for(let p=0;p<240;p++){let h=Array.from({length:80},(_,n)=>m(prev((p+1461*n)/4)-(6*n-1),60));let hist=Array.from({length:60},(_,i)=>h.filter(v=>v===i).length);counts.push({p,zero:hist[0],best:Math.max(...hist)})}
const yangStemElement=["木","火","土","金","水"];
const suiDe=Array.from({length:60},(_,n)=>({n,stem:name(6*n)[0],element:yangStemElement[m(6*n,10)/2],d:D[n%5],yun:["土","金","水","木","火"][n%5]}));
return {table,matches:[table.filter(r=>r.d===D[r.n%5]).length,table.filter(r=>r.x===X[r.n%4]).length],periods:{d:period(r=>r.d),x:period(r=>r.x),dx:period(r=>r.d+r.x)},pairCount:new Set(table.map(r=>r.d+r.x)).size,branchPlusDe:new Set(table.map(r=>[r.n%12,r.d].join())).size,suiDeMatch:suiDe.filter(r=>r.element===r.d).length,yunMatch:suiDe.filter(r=>r.yun===r.d).length,late:U.filter(r=>r.ideal===r.late).length,U,dates,dayMatches:daySeq.filter((v,i)=>v===name(36+6*i)).length,dayStartOffsets:[0,1,11,21].map(i=>[i,daySeq[i],i*6]),zeroPhase80:counts[0],phaseBestMax:Math.max(...counts.map(r=>r.best)),phaseBestMin:Math.min(...counts.map(r=>r.best)),sameRealFirst60:U.filter(r=>r.ideal===r.latestReal).length,counts,raw:{S,G,T},ST:cmp(T),SG:cmp(G)};
}
console.log(JSON.stringify(run(),null,2));
