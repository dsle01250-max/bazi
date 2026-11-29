const raw=[18,16,14,12,10,13,17,15,13,11,14,12,16,14,12,15,13,11,15,13,16,14,12,10,14,17,15,13,11,9,18,16,14,12,10,13,17,15,13,11,14,12,16,14,12,15,13,11,15,13,16,14,12,10,14,17,15,13,11,9];
const calc=(raw)=>{
 const mod=(a,n)=>(a%n+n)%n,S=[..."甲乙丙丁戊己庚辛壬癸"],B=[..."子丑寅卯辰巳午未申酉戌亥"],G=Array.from({length:60},(_,i)=>S[i%10]+B[i%12]),P=n=>18-n%5-n%6;
 const rows=Array.from({length:120},(_,i)=>{let n=i>>1,f=i%2,e=n%2===f?1:-1,b=mod(n%12+6+e,12),s=mod(2*(n%5)+b,10),a=mod(n+30+e,60),bb=G.indexOf(S[mod(n%10+(n%2===0?1:-1),10)]+B[b]),c=G.indexOf(S[s]+B[b]);return {n,f,b,a,B:bb,c,inputs:G[n],outA:G[a],outB:G[bb],outC:G[c]};});
 const freq=Object.fromEntries(Array.from({length:10},(_,i)=>[i+9,raw.filter(x=>x===i+9).length]));
 const anchors=["辛未","己巳","壬午","甲申"];
 return {counts:raw.map((x,n)=>({n,input:G[n],observed:x,predicted:P(n),match:x===P(n)})),matches:raw.filter((x,n)=>x===P(n)).length,freq,period30:raw.slice(0,30).every((x,i)=>x===raw[i+30]),periods:Array.from({length:60},(_,i)=>i+1).filter(k=>raw.every((x,n)=>x===raw[(n+k)%60])),AC:rows.filter(x=>x.a===x.c).length,BC:rows.filter(x=>x.B===x.c).length,all:rows.filter(x=>x.a===x.B&&x.B===x.c).length,Cdistinct:[0,1].map(f=>new Set(rows.filter(x=>x.f===f).map(x=>x.c)).size),Cinvolution:rows.filter(x=>rows.find(y=>y.n===x.c&&y.f===x.f)?.c===x.n).length,Canchors:rows.slice(0,4).map((x,i)=>({prediction:x.outC,target:anchors[i],match:x.outC===anchors[i]})),rows,sourceAnomaly:{input:"丙申男",target:"丁卯",targetCountInReference:11,targetCountAtNatal:12}};
};
console.log(JSON.stringify(calc(raw),null,2));
