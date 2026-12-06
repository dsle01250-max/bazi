import {readFileSync} from 'node:fs';
function run(prev,old){
 const checks=[],ok=(s,v)=>{if(!v)throw Error(s);checks.push(s)},gcd=(a,b)=>b?gcd(b,a%b):a,lcm=(a,b)=>a/gcd(a,b)*b,mod=(a,b)=>(a%b+b)%b;
 const jing=[10,12,28],ma=[2,2,4,5,12,24],clockPeriod=jing.reduce(lcm,1);
 ok("source additive identities",jing.reduce((a,b)=>a+b,0)===50&&ma.reduce((a,b)=>a+b,0)===49);
 const triples=Array.from({length:clockPeriod},(_,i)=>jing.map(n=>i%n)),cartesian=jing[0]*jing[1]*jing[2],legal=[];
 for(let x=0;x<10;x++)for(let y=0;y<12;y++)for(let z=0;z<28;z++)if(mod(x-y,2)===0&&mod(y-z,4)===0)legal.push([x,y,z]);
 const key=x=>x.join(",");
 ok("same-unit fixed-origin CRT complete",new Set(triples.map(key)).size===420&&legal.length===420&&legal.every(x=>triples.some(t=>key(t)===key(x))));
 const pairRows=Array.from({length:60},(_,d)=>({d,stems:d%10,branches:d%12,su:triples.filter(x=>x[0]===d%10&&x[1]===d%12).map(x=>x[2]).sort((a,b)=>a-b)}));
 ok("seven compatible 28-slot addresses per 60-day pair",pairRows.every(x=>x.su.length===7&&x.su.every(y=>y%4===x.d%4)));
 const cosets={};for(let x=0;x<10;x++)for(let y=0;y<12;y++)for(let z=0;z<28;z++){const k=[mod(x-y,2),mod(y-z,4)].join(",");cosets[k]=(cosets[k]||0)+1}
 ok("eight equally sized phase classes",Object.keys(cosets).length===8&&Object.values(cosets).every(n=>n===420));
 const total=Array.from({length:10},(_,i)=>i+1).reduce((a,b)=>a+b,0),removal={zheng:{removedWeights:[5,1],remain:total-5-1},jiugong:{removedWeights:[1,2,3],remain:total-1-2-3,then:total-1-2-3-4}};
 // Labelled block deletion is a diagnostic, not the literal original meaning of "并数".
 const base=Array.from({length:10},(_,i)=>i+1),za=base.filter(n=>![5,1].includes(n)),ja=base.filter(n=>![1,2,3].includes(n)),jb=ja.filter(n=>n!==4);
 ok("same 49 total with nonidentical labelled support; 45 is separate",za.reduce((a,b)=>a+b,0)===49&&ja.reduce((a,b)=>a+b,0)===49&&jb.reduce((a,b)=>a+b,0)===45&&key(za)!==key(ja));
 ok("frozen five-origin nine-counter budget",old.counters.tokens.length===45&&prev.base.join()==="6,7,8,9,10");
 const rem4=x=>x%4||4;
 function yarrow(N){let hist={[N]:1},rounds=[];for(let k=0;k<3;k++){let next={},edges={};for(const [ns,count] of Object.entries(hist)){let n=+ns;for(let left=1;left<=n-2;left++){let right=n-left-1,r=1+rem4(left)+rem4(right),v=n-r;if(v<=0)continue;next[v]=(next[v]||0)+count;const e=n+"→"+v;edges[e]=(edges[e]||0)+1}}rounds.push({remaining:Object.keys(next).map(Number).sort((a,b)=>a-b),pathCounts:next,splitMultiplicity:edges});hist=next}return{initial:N,rounds,lineValues:Object.keys(hist).map(Number).sort((a,b)=>a-b).map(x=>x/4)}}
 const y49=yarrow(49),y45=yarrow(45);
 ok("three changes with 49 reproduce four source line values",key(y49.lineValues)==="6,7,8,9");
 ok("same operations with 45 produce shifted line set",key(y45.lineValues)==="5,6,7,8");
 const lineTypes=[{v:6,pol:"阴",active:true},{v:7,pol:"阳",active:false},{v:8,pol:"阴",active:false},{v:9,pol:"阳",active:true}];
 const encoded=lineTypes.map(x=>({...x,after:x.active?(x.v===6?7:8):x.v}));
 ok("same yin-yang projection loses moving-state information",new Set(lineTypes.map(x=>x.pol)).size===2&&new Set(lineTypes.map(x=>x.pol+":"+x.active)).size===4);
 return {scope:"Classical text totals and explicitly conditional common-tick CRT, labelled block removal, and Song Zhu Xi repeated-hang yarrow algorithm. No claim that 28 lunar mansions were a one-day clock in Jing Fang, or that Zheng literally deleted entire numbered blocks, or that the Song algorithm is the exact Sui implementation. Counts of split paths are not probabilities. Both piles nonempty after hanging one, multiples of four remainder four.",checks,jing,ma,clockPeriod,cartesian,legalCount:legal.length,cosets,pairRows,removal,labelledDiagnostic:{za,ja,jb,intersection:za.filter(n=>ja.includes(n)),difference:[za.filter(n=>!ja.includes(n)),ja.filter(n=>!za.includes(n))]},yarrow:{y49,y45},lineTypes:encoded,maConditionalPeriod:ma.reduce(lcm,1)};
}
const a=JSON.parse(readFileSync(new URL("../原始证据/GZ764_五行大义体性生成双解释与相生双层提升实际输出_chatgpt.json",import.meta.url),'utf8'));
const b=JSON.parse(readFileSync(new URL("../原始证据/GZ613_五方九筹与休旺双输出实际结果_chatgpt.json",import.meta.url),'utf8'));
console.log(JSON.stringify(run(a,b),null,2));
