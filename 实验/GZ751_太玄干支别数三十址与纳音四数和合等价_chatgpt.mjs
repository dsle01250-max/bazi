import {readFileSync} from "node:fs";
function run(f){
const mod=(x,n)=>(x%n+n)%n,E=["水","火","木","金","土"],gen={水:"木",木:"火",火:"土",土:"金",金:"水"},D=["水","火","土","木","金"],st="甲乙丙丁戊己庚辛壬癸",br="子丑寅卯辰巳午未申酉戌亥",ck=[],ok=(n,b)=>{if(!b)throw Error(n);ck.push(n)};
const rows=Array.from({length:60},(_,i)=>({i,pillar:st[i%10]+br[i%12],g:9-i%5,b:9-i%6,pol:i%2,element:f.sex[i].element}));
ok("frozen identity",rows.every((r,i)=>r.pillar===f.sex[i].pillar));
const direct=s=>D[mod(s,5)],mother=s=>E[mod(49-s-1,5)],dayan=s=>gen[mother(s)];
const pairs=Array.from({length:30},(_,i)=>{let a=rows[i*2],b=rows[i*2+1],s=a.g+a.b+b.g+b.b;return{i,pillars:[a.pillar,b.pillar],input:[a.g,a.b,b.g,b.b],s,mother:mother(s),direct:direct(s),dayan:dayan(s),expected:[a.element,b.element]}});
ok("two methods agree 60",pairs.every(p=>p.direct===p.dayan&&p.expected.every(e=>e===p.direct)));
const fibers=key=>{let m={};for(let r of rows)(m[key(r)]??=[]).push(r.i);return Object.values(m)};
const gb=fibers(r=>`${r.g}/${r.b}`),gbp=fibers(r=>`${r.g}/${r.b}/${r.pol}`),sum=fibers(r=>r.g+r.b);
ok("30-fold alias not polarity",gb.length===30&&gbp.length===30&&gb.every(x=>x.length===2&&x[1]-x[0]===30));
const recovered=rows.map(r=>{let d=mod((9-r.g)+5*mod((9-r.g)-(9-r.b),6),30);return {i:r.i,d,half:Math.floor(r.i/30),back:d+30*Math.floor(r.i/30)}});
ok("CRT inverse",recovered.every(r=>r.i===r.back));
const scores=["direct","dayan"].map(k=>({k,days:rows.filter(x=>(k==="direct"?direct(x.g+x.b):dayan(x.g+x.b))===x.element).length}));
const phase=Array.from({length:60},(_,p)=>({p,hits:rows.filter((r,i)=>{let k=mod(i+p,60);let a=rows[k-k%2],b=rows[k-k%2+1];return direct(a.g+a.b+b.g+b.b)===r.element}).length}));
const sums=Array.from(new Set(pairs.map(x=>x.s))).sort((a,b)=>a-b).map(s=>({s,count:pairs.filter(x=>x.s===s).length,nayin:direct(s)}));
const source=Array.from({length:5},(_,i)=>({r:i,direct:direct(i),mother:mother(i),after:dayan(i)}));
const seasonal=Array.from({length:6},(_,i)=>({b:9-i,pair:br[i]+br[i+6],parity:i%2,count:rows.filter(x=>x.b===9-i).length}));
const stemCounts=Array.from({length:5},(_,i)=>({g:9-i,pair:st[i]+st[i+5]}));
const pairFibers=new Set(pairs.map(x=>x.input.join(","))).size;
const alternates=Array.from({length:10},(_,k)=>({k,match:pairs.filter(p=>gen[E[mod(k-p.s-1,5)]]===p.direct).length}));
ok("residue constant class",alternates.filter(x=>x.match===30).map(x=>x.k).join()==="4,9");
ok("pair input 15",pairFibers===15);
const totals={stem:stemCounts.reduce((s,x)=>s+2*x.g,0),yang:seasonal.filter(x=>x.parity===0).reduce((s,x)=>s+2*x.b,0),yin:seasonal.filter(x=>x.parity===1).reduce((s,x)=>s+2*x.b,0)};
ok("source branch total",totals.yang===42&&totals.yin===36&&totals.stem===70);
return {scope:"Received Tai Xuan numeric encoding; later Xieji direct remainder and Dayan formulas compared against frozen GZ614. No claim that these later rules are Xiao Ji's own or unique historic derivation. Daily single sums tested diagnostically; CRT inverse requires half-cycle bit. No actual historical date or seasonal strength scaling.",checks:ck,rows,pairs,gb,gbp,sum,recovered,scores,phase,sums,source,seasonal,stemCounts,pairFibers,alternates,totals};
}
console.log(JSON.stringify(run(JSON.parse(readFileSync(new URL("../"+"原始证据/GZ614_五方配筹与纳音实际输出_chatgpt.json",import.meta.url),"utf8"))),null,2));
