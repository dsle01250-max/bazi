// GZ853 exact V8 function; replay from repository root with Node
import fs from 'node:fs';
function experiment(old){
const E="木火土金水",mod=(x,n)=>(x%n+n)%n,sgn=Math.sign;
const pairs={O:[1,0],X:[0,1],OX:[1,1],OO:[2,0],XX:[0,2],OOO:[3,0]};
const peb=(x,d)=>[x===2||x===4?"O":"X","OX","OO","XX","OOO"][d];
const stages=["受孕","胚","胎","出生","沐浴","衣","工作","成长","衰","病","死","墓"],cn=["绝/受气","胎","养/成形","长生","沐浴","冠带","临官","帝旺","衰","病","死","墓"];
const stage=["OX","O","OX","OO","O","OOO","OO","OOO","XX","X","XX","X"];
const alt=[...stage];[alt[1],alt[2]]=[alt[2],alt[1]];
const net=p=>pairs[p][0]-pairs[p][1];
const hist={};for(const p of stage)hist[p]=(hist[p]||0)+1;
const per=[],witness={};const outcomes={};let total=0;
for(let x=0;x<5;x++){let counts={total:0,positive:0,negative:0,tie:0,omitChanged:0,strictReversal:0,unweightedChanged:0,variantChanged:0};const sums={};for(let v=0;v<3125;v++){let z=v,ds=[];for(let k=0;k<5;k++){ds.push(z%5);z=Math.floor(z/5)}const p=ds.map(d=>peb(x,d)),N=p.reduce((s,t)=>s+net(t),0),U=p.reduce((s,t)=>s+sgn(net(t)),0);
for(let k=0;k<12;k++){const A=N+net(stage[k]),B=N+net(alt[k]),W=sgn(A),Q=sgn(U+sgn(net(stage[k])));counts.total++;counts[W>0?"positive":W<0?"negative":"tie"]++;if(W!==sgn(N))counts.omitChanged++;if(W*sgn(N)===-1)counts.strictReversal++;if(W!==Q)counts.unweightedChanged++;if(W!==sgn(B))counts.variantChanged++;sums[A]=(sums[A]||0)+1;const ex={x:E[x],d:ds,stage:stages[k],p,stagePebble:stage[k],before:N,after:A,unweighted:Q,variant:B};if(W*sgn(N)===-1&&!witness.reversal)witness.reversal=ex;if(W!==Q&&!witness.unweighted)witness.unweighted=ex;if(W!==sgn(B)&&!witness.variant)witness.variant=ex;}}
total+=counts.total;per.push({x:E[x],counts,sums});}
const totals=Object.fromEntries(Object.keys(per[0].counts).map(k=>[k,per.reduce((s,v)=>s+v.counts[k],0)]));
const flags=Array.from({length:16},(_,i)=>({bits:Array.from({length:4},(_,j)=>(i>>j)&1),allWhite:i===15,allBlack:i===0,override:i===0||i===15}));
const checks={reuse:old.checks.example1&&old.checks.example2&&old.fields.join(",")==="power,life,body,fortune,spirit",relation:old.pairs.every(p=>p.r.length===5&&p.p.length===5),stagePairs:Object.values(hist).length===6&&Object.values(hist).every(n=>n===2),phaseVariant:stage.filter((p,i)=>p!==alt[i]).length===2,grid:total===5*3125*12,partition:totals.positive+totals.negative+totals.tie===total,stageMatters:totals.strictReversal>0,weightsMatter:totals.unweightedChanged>0,variantMatters:totals.variantChanged>0,override:flags.filter(f=>f.override).length===2,classificationMismatch:6!==4};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));return {scope:"Conditional one-role interface: five independent relation inputs plus one of twelve stage labels; not historical charts, probabilities, or proof of full 24-cell reconstruction. Tie unresolved. Alternative stage weights swap embryo/foetus as a stress test based on glossary sign conflict, not a verified alternate complete native grade table.",stages,cn,stage,alt,hist,per,totals,witness,flags,checks};
}
const old=JSON.parse(fs.readFileSync('原始证据/GZ852_藏汉身元素关系重编码与五角色筹子门控实际输出_chatgpt.json','utf8'));
console.log(JSON.stringify(experiment(old),null,2));
