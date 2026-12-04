import {readFileSync} from 'node:fs';
function run(old,soil){
 const mod=(a,b)=>((a%b)+b)%b, Y=1110343,D=3040;
 const rates=[{name:"气",d:15,f:664,s:7,m:24,n:24},{name:"候",d:5,f:221,s:31,m:72,n:72},{name:"卦",d:6,f:265,s:86,m:120,n:60},{name:"贞悔",d:3,f:132,s:103,m:120,n:120}].map(x=>({...x,num:(x.d*D+x.f)*x.m+x.s,exact:((x.d*D+x.f)*x.m+x.s)*x.n===Y*x.m,days:((x.d*D+x.f)*x.m+x.s)/(D*x.m)}));
 // 1 tick=1/160 day. Jing-style four principal hexagrams consume 73/80 day each.
 const H=487,Q=30*H,N=4*Q,L=3*H;
 const uniform=Array.from({length:120},(_,i)=>i*H),nine=uniform.filter((_,i)=>i%3===0);
 const segments=[],jing=[],jRegular=[];
 for(let q=0;q<4;q++){let a=q*Q;for(let i=0;i<16;i++){let dur=i===0?146:i===15?828:974;const r={q,i,start:a,dur,end:a+dur,kind:i===0?"四正":i===15?"缩短卦":"普通卦"};segments.push(r);jing.push(a,a+dur/2);if(i>0)jRegular.push(a,a+dur/2);a+=dur}}
 const J=new Set(jing),JR=new Set(jRegular),U=new Set(uniform);
 const phase=Array.from({length:L},(_,p)=>{const xs=nine.map(x=>mod(x+p,N));return {p,all:xs.filter(x=>J.has(x)).length,regular:xs.filter(x=>JR.has(x)).length,solstice:xs.filter(x=>x%Q===0).length}});
 const best=Math.max(...phase.map(x=>x.all)),bestPhases=phase.filter(x=>x.all===best);
 const addr=soil.segments.flatMap(s=>["old","new"].map(k=>{const start=mod(s[k+"Start"]+45,360),mid=mod(start+9,360),end=mod(start+18,360);return {season:s.season,model:k,rank:[start,mid,end],ticks:[start,mid,end].map(x=>x/3*H),uniformHalf:[start,mid,end].map(x=>x%6===0?"内卦初":"外卦初"),jingAligned:[start,mid,end].map(x=>J.has(x/3*H)),relativeLichunHalf:[start,mid,end].map(x=>mod(x-45,6)===0?"内卦初":"外卦初")}}));
 const qi=Array.from({length:24},(_,k)=>({k,rank:k*15,tick:k*5*H,dayan:k%2===0?"内卦初":"外卦初",reversed:k%2===0?"外卦初":"内卦初",jing:J.has(k*5*H)}));
 const windows=Array.from({length:30},(_,h)=>({h,ends:[h,h+3,h+6].map(x=>x%2),startParity:h%2,day:h*3}));const parityMatches=windows.filter(x=>x.startParity===0).length;
 const assertions={dayan:rates.every(x=>x.exact),reuseXuanming:old.constants.halfGua*120===old.constants.Y*8,quarterClosure:segments.every(x=>x.i!==15||x.end===(x.q+1)*Q),counts:segments.length===64&&jing.length===128&&jRegular.length===120,uniformAnnual:N===365.25*160,anchored:nine.filter(x=>J.has(x)).length===4&&uniform.filter(x=>J.has(x)).length===4,freePhase:best===40&&bestPhases.length===2&&bestPhases.every(x=>x.solstice===0),soilParity:addr.every(x=>x.uniformHalf.join()==="外卦初,内卦初,外卦初"&&x.relativeLichunHalf.join()==="内卦初,外卦初,内卦初"),soilJing:addr.every(x=>x.jingAligned.every(v=>!v)),qiParity:qi.filter(x=>x.dayan===x.reversed).length===0,nonIdentifiable:parityMatches===15};
 return {scope:"Dà yǎn exact source mixed-radix constants; uniform and Jing comparator use shared 365.25-day reference only, not Dayan actual solar year. Jing sequential allocation is source-based reconstruction with diagnostic equal halving of each segment; no historical Jing half rule asserted. GZ620 ideal masks reused; no new day-epoch calculations.",rates,oldXuanming:old.constants,unit:"1/160 day",Q,N,H,L,segments,uniform,nine,jing,jRegular,phase,best,bestPhases,addr,qi,windows,parityMatches,assertions};
}
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const out=run(read('../原始证据/GZ630_有效日昼夜与九日格实际输出_chatgpt.json'),read('../原始证据/GZ620_中气双九与季末土旺实际输出_chatgpt.json'));if(!Object.values(out.assertions).every(Boolean))throw Error('assertion');console.log(JSON.stringify(out,null,2));
