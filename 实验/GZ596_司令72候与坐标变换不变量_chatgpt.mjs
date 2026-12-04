// GZ596 direct research; run at repo root.
import {readFileSync} from 'node:fs';
function research(state,probes){
const mod=(n,m)=>(n%m+m)%m,E=[..."木火金水土"],months=[..."寅卯辰巳午未申酉戌亥子丑"];
if(!state.includes("土94火65木水金各67")||!state.includes("静态外司令63/360日")||!state.includes("连续与每节重置360/360")||probes.pairs.length!==3)throw Error("reuse pins");
const raw=[[["艮","土",5],["丙","火",5],["甲","木",20]],[["甲","木",7],["乙","木",23]],[["乙","木",7],["壬","水",5],["戊","土",18]],[["戊","土",7],["庚","金",5],["丙","火",18]],[["丙","火",7],["丁","火",23]],[["丁","火",7],["甲","木",5],["己","土",18]],[["坤","土",5],["壬","水",5],["庚","金",20]],[["庚","金",7],["辛","金",23]],[["辛","金",7],["丙","火",5],["戊","土",18]],[["戊","土",5],["甲","木",5],["壬","水",20]],[["壬","水",7],["癸","水",23]],[["癸","水",7],["庚","金",5],["己","土",18]]];
const day=raw.flatMap((r,i)=>r.flatMap(([stem,element,n])=>Array.from({length:n},()=>({stem,element,month:months[i]}))));
const A=day.map(x=>x.element),S=day.map(x=>x.stem),B=Array.from({length:360},(_,i)=>i%90<72?E[Math.floor(i/90)]:"土"),Y=Array.from({length:360},(_,i)=>i%90<36?"阳"+E[Math.floor(i/90)]:i%90<72?"阴"+E[Math.floor(i/90)]:"土");
const counts=x=>Object.fromEntries([...new Set(x)].map(k=>[k,x.filter(z=>z===k).length]));
const boundaries=x=>x.flatMap((v,i)=>v!==x[mod(i-1,x.length)]?[i]:[]),runs=x=>{let b=boundaries(x);return b.map((v,i)=>({start:v,length:mod(b[(i+1)%b.length]-v,x.length),label:x[v]}))};
const perms=a=>a.length===0?[[]]:a.flatMap((v,i)=>perms(a.filter((_,j)=>j!==i)).map(r=>[v,...r]));
const ps=perms(E),ba=new Set(boundaries(A));let best={matches:-1,transforms:[]},bestRelabel={matches:-1,transforms:[]},bestBoundary={matches:-1,transforms:[]};
const histA=counts(A),histB=counts(B),histUpper=E.reduce((s,k)=>s+Math.min(histA[k],histB[k]),0);
const update=(obj,n,v)=>{if(n>obj.matches){obj.matches=n;obj.transforms=[v]}else if(n===obj.matches)obj.transforms.push(v)};
for(const e of [1,-1])for(let o=0;o<360;o++){
const b=A.map((_,i)=>B[mod(e*i+o,360)]),m=E.map(a=>E.map(k=>A.reduce((n,x,i)=>n+(x===a&&b[i]===k),0)));
update(best,A.reduce((n,x,i)=>n+(x===b[i]),0),{e,o});
update(bestBoundary,boundaries(b).filter(i=>ba.has(i)).length,{e,o});
for(const p of ps)update(bestRelabel,E.reduce((n,k,i)=>n+m[E.indexOf(p[i])][i],0),{e,o,labels:p.join("")});
}
const quarters=E.slice(0,4).map((season,i)=>{
const a=A.slice(i*90,i*90+90),base=B.slice(i*90,i*90+90),relative=a.map(x=>x==="土"?"土":String(mod(E.indexOf(x)-i,4))),seg=[];for(let t=0;t<90;t++){let v=relative[t];if(!seg.length||seg.at(-1).role!==v)seg.push({role:v,n:1});else seg.at(-1).n++}
return {season,segments:seg,overlay:a.flatMap((x,t)=>x!==base[t]?[t]:[]),earth:a.filter(x=>x==="土").length,mainDays:a.filter(x=>x===season).length,agreement:a.filter((x,t)=>x===base[t]).length};
});
const grids=[0,1,2,3,4].map(o=>{const cells=Array.from({length:72},(_,i)=>Array.from({length:5},(_,j)=>A[mod(o+5*i+j,360)]));return {phase:o,contained:boundaries(A).filter(i=>mod(i-o,5)===0).length,mixed:cells.filter(c=>new Set(c).size>1).length,bestReadout:cells.reduce((n,c)=>n+Math.max(...Object.values(counts(c))),0)}});
const conflict=probes.pairs.map(p=>({address:[p.palace,p.lodge,p.degree],conditions:p.conditions,outputs:p.C,anyFixedMapImpossible:p.C[0]!==p.C[1]}));
if(day.length!==360||raw.some(r=>r.reduce((s,x)=>s+x[2],0)!==30)||histUpper!==338||quarters.map(q=>q.agreement).join()!=="75,73,75,75"||boundaries(A).length!==16||boundaries(B).length!==8||boundaries(S).length!==22||boundaries(Y).length!==12)throw Error(JSON.stringify({histA,histUpper,quarters,counts:[boundaries(A).length,boundaries(B).length,boundaries(S).length,boundaries(Y).length]}));
return {scope:"New coordinate test on ideal 360 ordered days, five element projection of first San Ming table. No new ephemeris, no historical mapping from lodge degree to month time. Relabel is negative control, not proposed transmission.",raw,day,counts:{A:histA,B:histB,upperBoundAnyLabelPreservingBijection:histUpper},runs:{A:runs(A),B:runs(B),S:runs(S),Y:runs(Y)},best,bestRelabel,bestBoundary,quarters,grids,conflict,oldReuse:"GZ310/250 298/360 and 94/65/67/67/67 verified from source transcription; GZ339/GZ311 summaries reused, not rerun."};
}
const paths=["状态.md","原始证据/GZ595_宫宿度条件取用实际输出_chatgpt.json"];
console.log(JSON.stringify(research(readFileSync(paths[0],'utf8'),JSON.parse(readFileSync(paths[1],'utf8'))),null,2));
