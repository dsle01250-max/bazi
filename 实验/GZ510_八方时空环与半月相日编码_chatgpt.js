// GZ510 actual V8 formal tests: NOT an empirical divination validation.
const mod=(x,n)=>(x%n+n)%n;
const category=r=>r===7?"past_A":r===0?"present_A":r===1?"future_A":r===3?"past_B":r===4?"present_B":r===5?"future_B":"unresolved";
let table=Array.from({length:8},(_,t)=>Array.from({length:8},(_,p)=>category(mod(p-t,8))));
let counts={},same=0,opp=0,fine=0,coarse=0;
for(let t=0;t<8;t++)for(let p=0;p<8;p++){let a=table[t][p];counts[a]=(counts[a]||0)+1;for(let k=0;k<8;k++)same+=a===table[mod(t+k,8)][mod(p+k,8)];if(a!=="unresolved")opp+=a.split("_")[0]===table[t][mod(p+4,8)].split("_")[0]&&a!==table[t][mod(p+4,8)];}
for(let p=0;p<32;p++){fine+=mod(p+16,32)===mod(p+4*4,32);coarse+=Math.floor(mod(p+4,32)/4)===mod(Math.floor(p/4)+1,8)}
let kar=Array.from({length:60},(_,k)=>k===0?"Kimstughna":k>=57?["Shakuni","Chatushpada","Naga"][k-57]:["Bava","Balava","Kaulava","Taitila","Gara","Vanija","Vishti"][(k-1)%7]);
let kc={};kar.forEach(x=>kc[x]=(kc[x]||0)+1);
let shift=0;for(let k=0;k<60;k++)shift+=kar[k]===kar[(k+7)%60];
let singleton=Array.from({length:30},(_,i)=>new Set([kar[2*i],kar[2*i+1]]).size).filter(n=>n===1).length;
let five=Array.from({length:15},(_,i)=>i%5).reduce((d,k)=>(d[k]=(d[k]||0)+1,d),{});
console.log({counts,same,opp,fine,coarse,kc,shift,singleton,five});
if(same!==512||opp!==48||counts.unresolved!==16||shift!==49||singleton!==0||Object.keys(kc).length!==11)throw Error("unexpected");
