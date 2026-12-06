import {readFileSync} from "node:fs";
function run(m,a){
const ck=[],ok=(n,b)=>{if(!b)throw Error(n);ck.push(n)},mod=(x,n)=>(x%n+n)%n;
const g=m.grid,by=Object.fromEntries(g.map(x=>[x.d,x])),loc=(t,r,c,p)=>g.find(x=>x.t===t&&x.r===mod(r,5)&&x.c===mod(c,3)&&x.p===p);
const anchor=[6,7,4,5,2,3,6,7,4,5,2,3],coarse={1:"土",3:"火",5:"水",7:"金",9:"木"};
const independent=g.map(x=>{let n=mod(anchor[x.b]-x.s,10)+1;return{d:x.d,pillar:x.pillar,anchor:anchor[x.b],n,e:coarse[n],same:coarse[n]===x.e&&n===a.out[x.d].n}});
ok("Liuw ei complete stop agrees",independent.every(x=>x.same)&&a.anchors.every(x=>x.stem===anchor[x.branch]));
const triples=g.map(x=>{let stem=Array.from({length:3},(_,k)=>by[mod(x.d+20*k,60)]),row=Array.from({length:3},(_,k)=>loc(x.t,x.r,x.c-k,x.p));return {d:x.d,stem:stem.map(y=>y.pillar),row:row.map(y=>y.pillar),stemElements:stem.map(y=>y.e),rowStems:row.map(y=>y.s),rowSteps:row.map((y,k)=>mod(row[(k+1)%3].d-y.d,60)),stemRows:stem.map(y=>y.r)}});
ok("fixed stem triplet",triples.every(x=>new Set(x.stem.map(y=>y[0])).size===1&&new Set(x.stemElements).size===3)&&triples.find(x=>x.d===0).stem.join()==="甲子,甲申,甲辰"&&triples.find(x=>x.d===10).stem.join()==="甲戌,甲午,甲寅");
ok("same row distinct stems and steps",triples.every(x=>new Set(x.rowStems).size===3&&x.rowSteps.slice().sort((a,b)=>a-b).join()==="8,8,44"));
ok("two 3-cycles never same directed step",triples.every(x=>x.stem[1]!==x.row[1]));
const maps=g.map(x=>{let partner=by[x.d+(x.p===0?1:-1)],opp=by[mod(x.d+30,60)];return{d:x.d,partner:partner.d,opp:opp.d,both:mod(partner.d+30,60),p:x.p,t:x.t}});
ok("pair and opposite commute",maps.every(x=>maps.find(y=>y.d===x.opp).partner===x.both&&maps.find(y=>y.d===x.partner).opp===x.both));
const cells=[0,1].flatMap(t=>Array.from({length:5},(_,r)=>Array.from({length:3},(_,c)=>({t,r,c,forward:4*(r+1),reverseUniform:8,reverseComplement:20-4*(r+1),humanUniform:40,additiveUniform:2*(8+4*(r+1))}))).flat());
const sum=(k)=>cells.reduce((s,x)=>s+x[k],0);const sums=Object.fromEntries(["forward","reverseUniform","reverseComplement","humanUniform","additiveUniform"].map(k=>[k,sum(k)]));
ok("count witnesses",sums.forward===360&&sums.reverseUniform===240&&sums.reverseComplement===240&&sums.humanUniform===1200&&sums.additiveUniform===1200);
const byRow=[0,1].flatMap(t=>Array.from({length:5},(_,r)=>{let a=cells.filter(x=>x.t===t&&x.r===r);return {t,r,forward:a.reduce((s,x)=>s+x.forward,0),reverseUniform:a.reduce((s,x)=>s+x.reverseUniform,0),reverseComplement:a.reduce((s,x)=>s+x.reverseComplement,0),humanAdditive:a.reduce((s,x)=>s+x.additiveUniform,0),humanTarget:120}}));
ok("total equality no row equality",byRow.filter(x=>x.humanAdditive===120).length===2&&cells.filter(x=>x.reverseComplement===0).length===6);
const columnMatrix=Array.from({length:5},(_,r)=>Array.from({length:3},(_,c)=>40+(r===0?(c===0?1:c===1?-1:0):r===1?(c===0?-1:c===1?1:0):0)));
ok("row and column marginals not unique",columnMatrix.every(r=>r.reduce((s,v)=>s+v,0)===120)&&[0,1,2].every(c=>columnMatrix.reduce((s,r)=>s+r[c],0)===200)&&columnMatrix[0][0]!==40);
return{scope:"GZ757 matrix frozen, Wuxing jingji received text stop independent formula not necessarily independent lineage. +20 three-stem orbit vs fixed-element local column permutation distinguished; no claim of native time sequence. Count measures are constructed competing witnesses; forward uses GZ757 doubled fine count, uniform reverse and human artificial; source only margins and named starts.",checks:ck,independent,triples,maps,cells,sums,byRow,columnMatrix};
}
const read=p=>JSON.parse(readFileSync(new URL("../"+p,import.meta.url),"utf8"));
console.log(JSON.stringify(run(...["原始证据/GZ757_翼玄顺布矩阵隔八进位与秦乙丑列独立释文实际输出_chatgpt.json","原始证据/GZ754_翼玄隔八纳音与十二土锚顺数停止原术复原实际输出_chatgpt.json"].map(read)),null,2));
