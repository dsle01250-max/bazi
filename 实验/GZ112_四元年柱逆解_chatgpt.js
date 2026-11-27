// GZ112 source transcription and exhaustive four-role inverse; not historical efficacy.
const groups={金:"甲子 乙丑 壬申 癸酉 庚辰 辛巳 甲午 乙未 壬寅 癸卯 庚戌 辛亥",火:"丙寅 丁卯 甲戌 乙亥 戊子 己丑 丙申 丁酉 甲辰 乙巳 戊午 己未",木:"戊辰 己巳 壬午 癸未 庚寅 辛卯 戊戌 己亥 壬子 癸丑 庚申 辛酉",土:"庚午 辛未 戊寅 己卯 丙戌 丁亥 庚子 辛丑 戊申 己酉 丙辰 丁巳",水:"丙子 丁丑 甲申 乙酉 壬辰 癸巳 丙午 丁未 甲寅 乙卯 壬戌 癸亥"};
const labels=Object.fromEntries(Object.entries(groups).flatMap(([e,g])=>g.split(" ").map(k=>[k,e])));
const E=["木","火","土","金","水"],N=["金","水","火","土","木"],P=["土","土","木","火","金","水","日","月","水","金","火","木"],L=["木","火","水","日","水","日","水","金","木","土"],lp=[2,3,5,6,5,6,8,9,11,0];
const nf=(s,b)=>N[((s>>1)+(b>>1)%3)%5],mf=b=>P[[2,11,8,5][b%4]];
const rows=Array.from({length:60},(_,i)=>{let s=i%10,b=i%12,name="甲乙丙丁戊己庚辛壬癸"[s]+"子丑寅卯辰巳午未申酉戌亥"[b];return {i,s,b,name,R:E[s>>1],N:labels[name],L:L[s],M:mf(b),Malt:["木","水","金","火"][b%4]}});
if(Object.keys(labels).length!==60||rows.some(r=>r.N!==nf(r.s,r.b))||L.some((v,s)=>v!==P[lp[s]]))throw Error("transcription");
for(const horse of ["M","Malt"]){let fs=["R","N","L",horse],sizes={},hist={};for(let mask=1;mask<16;mask++){let keys=fs.filter((_,i)=>mask>>i&1);sizes[keys.join("+")]=new Set(rows.map(r=>keys.map(k=>r[k]).join(""))).size}for(let r of rows){let d=new Set(fs.map(k=>r[k])).size;hist[d]=(hist[d]||0)+1;}console.log({horse,sizes,hist})}
let inverse=0,a=new Map,b=new Map;
for(const r of rows){let ss=Array.from({length:10},(_,s)=>s).filter(s=>E[s>>1]===r.R&&L[s]===r.L),bs=Array.from({length:12},(_,b)=>b).filter(b=>b%2===ss[0]%2&&nf(ss[0],b)===r.N&&mf(b)===r.M);let i=rows.find(t=>t.s===ss[0]&&t.b===bs[0]).i;inverse+=ss.length===1&&bs.length===1&&i===r.i;let k=[r.R,r.N,r.L,r.M].sort().join(""),k2=[...new Set([r.R,r.N,r.L,r.M])].sort().join("");a.set(k,(a.get(k)||0)+1);b.set(k2,(b.get(k2)||0)+1);}
console.log({inverse,unordered:a.size,sets:b.size});
if(inverse!==60)throw Error("inverse");