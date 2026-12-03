// Exact phase measure, using millionths of original day-law part. Static geometry only.
const configs=[["纪元",7290n,200873099000n],["大明",5230n,144110606600n],["庚午",5230n,144110602060n]];
const mod=(a,m)=>(a%m+m)%m;
const out=[];
for(const [name,d,T] of configs){const D=d*1000000n,L=T-27n*D,bs=Array.from({length:28},(_,i)=>BigInt(i)*D);const rows=[];
for(const n of [1,6,7,8])for(const k of [-1,0,1]){const dur=BigInt(n)*D+BigInt(k)*D/10n;const cuts=[...new Set([0n,T,...bs,...bs.map(x=>mod(x-dur,T))])].sort((a,b)=>a<b?-1:a>b?1:0);const counts={};for(let i=1;i<cuts.length;i++){const a=cuts[i-1],b=cuts[i],x=a+b;let count=0;for(const v of [...bs,...bs.map(z=>z+T)])if(2n*v>x&&2n*v<=x+2n*dur)count++;const key=count-n;counts[key]=(counts[key]??0n)+b-a;}if(Object.values(counts).reduce((a,b)=>a+b,0n)!==T)throw Error("coverage");const e=D/10n,N=BigInt(n),plus=k===0?N*(D-L):k===1?N*(D-L)+28n*e:N*(D-L-e),minus=k===-1?(28n-N)*e:0n;
if((counts[1]??0n)!==plus||(counts[-1]??0n)!==minus||(counts[0]??0n)!==T-plus-minus)throw Error("formula");
rows.push({n,deltaDays:k/10,cuts:cuts.length,counts:Object.fromEntries(Object.entries(counts).map(([k,v])=>[k,{length:String(v),fraction:Number(v)/Number(T)}]))})}out.push({name,D:String(D),T:String(T),shortDayFraction:Number(L)/Number(D),shortfallFraction:Number(D-L)/Number(D),rows});}
console.log(JSON.stringify(out,null,2));
