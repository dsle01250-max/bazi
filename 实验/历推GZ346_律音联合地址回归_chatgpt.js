// GZ344–346 replay; Node.js, no dependencies; source transcription after 2012 printed pp262–263.
const g="甲乙丙丁戊己庚辛壬癸",b="子丑寅卯辰巳午未申酉戌亥",T=["商","羽","徵","宮","角"];
const W=n=>18-n%5-n%6,P=n=>W(n-n%2)+W(n-n%2+1),tone=n=>T[(Math.floor(n%10/2)+Math.floor(n%12/2)%3)%5];
const groups={"宮":"丙辰 丙戌 丁巳 丁亥 戊寅 戊申 己卯 己酉 庚子 庚午 辛丑 辛未","徵":"甲辰 甲戌 乙巳 乙亥 丙寅 丙申 丁卯 丁酉 戊子 戊午 己丑 己未","羽":"壬辰 壬戌 癸巳 癸亥 甲寅 甲申 乙卯 乙酉 丙子 丙午 丁丑 丁未","商":"庚辰 庚戌 辛巳 辛亥 壬寅 壬申 癸卯 癸酉 甲子 甲午 乙丑 乙未","角":"戊辰 戊戌 己巳 己亥 庚寅 庚申 辛卯 辛酉 壬子 壬午 癸丑 癸未"};
const src=Object.fromEntries(Object.entries(groups).flatMap(([t,s])=>s.split(" ").map(k=>[k,t])));
const D=Array.from({length:60},(_,n)=>({n,k:g[n%10]+b[n%12],w:W(n),p:P(n),t:tone(n),b:n%12,par:n%2}));
const freq=(fn,arr=D)=>{let m=new Map;for(const d of arr){let k=fn(d);m.set(k,(m.get(k)||0)+1)}return {keys:m.size,fibers:[...new Set(m.values())].sort((a,b)=>a-b)}};
const s=D.flatMap(d=>Array.from({length:5},(_,i)=>d.w+i+5));
const q=[3,7,5,6,9,8,1,4,2],luo=[4,9,2,3,5,7,8,1,6],mod=(x,m)=>((x%m)+m)%m;
function transformed(q,k){return q.map((_,i)=>{let r=Math.floor(i/3),c=i%3;if(k>=4)c=2-c;for(let j=0;j<k%4;j++)[r,c]=[c,2-r];return q[3*r+c]})}
let full=0,max=0;
for(let k=0;k<8;k++)for(const a of [1,2,4,5,7,8])for(let z=0;z<9;z++){const matches=transformed(q,k).filter((x,i)=>mod(a*x+z,9)===mod(luo[i],9)).length;max=Math.max(max,matches);full+=+(matches===9)}
const direct={4:"商",1:"徵",3:"角",5:"羽",2:"宮"};
const out={sourceKeys:Object.keys(src).length,toneMatch:D.filter(d=>d.t===src[d.k]).length,elementMatch:D.filter(d=>["商","宮"].includes(d.t)).length,pairedSumMatch:D.filter(d=>direct[mod(d.p-1,5)+1]===d.t).length,parityReductionMatch:D.filter(d=>mod(d.p-(2*d.w-2+4*d.par),5)===0).length,period30Match:D.filter(d=>tone((d.n+30)%60)===d.t).length,keys:{w:freq(d=>d.w),wt:freq(d=>[d.w,d.t].join()),wb:freq(d=>[d.w,d.b].join()),bt:freq(d=>[d.b,d.t].join()),wbt:freq(d=>[d.w,d.b,d.t].join()),wpar:freq(d=>[d.w,d.par].join())},sumValues:[...new Set(s)].sort((a,b)=>a-b),sumFreq:freq(x=>x,s),mod9Before:freq(x=>x%9,s),mod9After:freq(x=>3*x%9,s),row:[0,1,2].map(i=>q.slice(i*3,i*3+3).reduce((a,b)=>a+b)),col:[0,1,2].map(i=>q[i]+q[i+3]+q[i+6]),diag:[q[0]+q[4]+q[8],q[2]+q[4]+q[6]],affine:{total:432,full,max},rows:D};
console.log(JSON.stringify(out,null,2));