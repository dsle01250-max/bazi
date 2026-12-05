import {readFileSync} from 'node:fs';
function run(old){
let checks=0;const ck=v=>{if(!v)throw Error("check "+checks);checks++};const sum=a=>a.reduce((s,v)=>s+v,0),range=a=>[Math.min(...a),Math.max(...a)],mod=(x,m)=>(x%m+m)%m;
const D=874800,U=240,quarter=21915,year=87660,wind=["坎","艮","震","巽","离","坤","兑","乾"];
ck(D%240===0);ck(73*3===219&&11*20===220&&12*20===240);
const widths=[{name:"Jing73",c:219,first:1461,donor:1242},{name:"Exact11",c:220,first:1461,donor:1241},{name:"Yu80",c:240,first:1440,donor:1242}];
let schemes=widths.map(w=>{let rows=[],t=0;for(let i=0;i<4;i++){let prior=old.models.jing.filter(z=>z.s===i);ck(prior.length===16);let widths=[w.c,w.first,...Array(13).fill(1461),w.donor];for(let j=0;j<16;j++){let a=t;t+=widths[j];rows.push({s:i,n:prior[j].n,a,b:t})}ck(t===(i+1)*quarter)}ck(t===year);return {...w,rows}});
let joint=[];for(let t=0;t<year;t++){let lab=schemes.map(z=>z.rows.find(x=>x.a<=t&&t<x.b).n);joint.push({t,j11:lab[0]!==lab[1],jYu:lab[0]!==lab[2],eYu:lab[1]!==lab[2]});}
let changes=["j11","jYu","eYu"].map(k=>({k,ticks:joint.filter(x=>x[k]).length,days:joint.filter(x=>x[k]).length/U}));ck(changes[0].ticks===60&&changes[1].ticks===84);
let civil=[];for(let p=0;p<U;p++){let j=0,y=0,e=0;for(let t=p;t<year;t+=U){let x=joint[t];j+=+x.j11;y+=+x.jYu;e+=+x.eYu}civil.push({p,j,y,e})}ck(sum(civil.map(x=>x.j))===changes[0].ticks);ck(sum(civil.map(x=>x.y))===84);
const intervals=[Array(8).fill(45),[46,46,46,45,46,46,46,45],Array(8).fill(365.25/8)];
let winds=intervals.map((lens,i)=>{let t=0;return {name:["Wuxing360","Lingshu366","Quarter365.25"][i],rows:lens.map((v,k)=>{let a=t;t+=v;return {pal:wind[k],a,b:t}}),total:t}});ck(winds.map(x=>x.total).join()==="360,366,365.25");
let boundaries=wind.map((n,i)=>({n,wuxing:winds[0].rows[i].a,ling:winds[1].rows[i].a,scaled:winds[2].rows[i].a,lingError:winds[1].rows[i].a-winds[2].rows[i].a}));
let season=["冬","春","夏","秋"],cases=old.cases.map(r=>{let k=season.indexOf(r.season);ck(k>=0);let nativeEnd=r.end,origin=r.origin;let model=winds.map(w=>{let offset=w.rows[2*k+1].a-w.rows[2*k].a,estimate=origin+Math.round(offset*D);return {name:w.name,offset,delta:(estimate-nativeEnd)/D,sameDay:Math.floor(estimate/D)===Math.floor(nativeEnd/D)}});
return {year:r.year,season:r.season,origin,relativeEnd:(nativeEnd-origin)/D,relativeStart:(r.start-origin)/D,model}});
let byWind=winds.map(w=>{let rows=cases.flatMap(x=>x.model.filter(y=>y.name===w.name));return {name:w.name,delta:range(rows.map(x=>x.delta)),same:rows.filter(x=>x.sameDay).length,total:rows.length}});ck(cases.length===240);ck(byWind.every(x=>x.total===240));
const phaseRows=Array.from({length:240},(_,p)=>({p,cover73:Array.from({length:12},(_,i)=>mod(p+i*20,240)).filter(t=>t<219).length,cover11:Array.from({length:12},(_,i)=>mod(p+i*20,240)).filter(t=>t<220).length,cover80:12}));ck(sum(phaseRows.map(x=>x.cover73))===219*12);ck(sum(phaseRows.map(x=>x.cover11))===220*12);
const hist=key=>civil.reduce((a,x)=>(a[x[key]]=(a[x[key]]||0)+1,a),{});
return {scope:"Exact equal 12 chen diagnostic, not assertion textual 'yu' reading. 11-chen transfer counterfactual increases cardinal by 1/240 day and decreases donor by same, preserving year. Yu and Jing reuse GZ712. Wind rows are native Wuxing 45 and Lingshu 46/45; 365.25 normalized comparator. Cross-era comparison uses GZ712 prior cardinal origin and separate seasonal reanchor, not historical absolute calendar. Samples same algorithm repeated at different civil phases.",checks,schemes,changes,civil,winds,boundaries,cases,phaseRows,summary:{unitGapMinutes:6,changes,civil:{j11:hist("j"),jYu:hist("y"),eYu:hist("e")},byWind,relativeEnd:range(cases.map(x=>x.relativeEnd)),phaseChen73:range(phaseRows.map(x=>x.cover73)),phaseChen11:range(phaseRows.map(x=>x.cover11))}};
}
console.log(JSON.stringify(run(JSON.parse(readFileSync(process.argv[2],'utf8')))));
