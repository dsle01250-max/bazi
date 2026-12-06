// GZ777; frozen input values copied from GZ773 and GZ703, see evidence hashes.
function run(gua,pillars){
 const mod=(x,m)=>(x%m+m)%m,checks=[],ck=(k,v)=>{if(!v)throw Error(k);checks.push(k)};
 const age=[];let i=0;for(let n=1;n<=240;n++){if(n>1)i=mod(i+1,8);let raw=i;if(n%10===8&&i===7)i=0;if(n%10===1&&i===1)i=0;age.push({n,raw,i,m:gua[mod(4+i,8)].g,f:gua[mod(-i,8)].g,gate:raw!==i})}
 const period=(a,key)=>Array.from({length:120},(_,j)=>j+1).find(p=>a.slice(p).every((v,j)=>key(v)===key(a[j])));
 const decades=age.filter(x=>x.n%10===0),naive=age.map(x=>({n:x.n,i:mod(x.n-1,8)}));
 ck("male first 10",age.slice(0,10).map(x=>x.m).join("")==="離坤兌乾坎艮震離坤兌");
 ck("female first 8 by analogous reverse rule",age.slice(0,8).map(x=>x.f).join("")==="坎乾兌坤離巽震坎");
 ck("decades all cardinal; naive all diagonal",decades.every(x=>x.i%2===0)&&naive.filter(x=>x.n%10===0).every(x=>x.i%2===1));
 const agePeriod=period(age,x=>x.i),jointPeriod=period(age,x=>`${x.i}/${x.n%60}`);
 ck("period 40 and joint 120",agePeriod===40&&jointPeriod===120);
 ck("gate states repeat with decimal phase",age.slice(40).every((x,j)=>x.i===age[j].i&&x.raw===age[j].raw&&x.gate===age[j].gate)||age.slice(41).every((x,j)=>x.i===age[j+1].i&&x.raw===age[j+1].raw&&x.gate===age[j+1].gate));
 const anchors=[0,10,20,30,40,50].map(q=>({q,m:pillars[mod(q+2,60)],f:pillars[mod(q+8,60)],sum:mod(2*q+10,60)}));
 ck("six source pairs",anchors.map(x=>x.m+x.f).join(" ")==="丙寅壬申 丙子壬午 丙戌壬辰 丙申壬寅 丙午壬子 丙辰壬戌");
 const standing=anchors.flatMap(({q})=>age.slice(0,120).map(x=>({q,n:x.n,m:mod(q+x.n+1,60),f:mod(q+9-x.n,60),fHead:mod(q-x.n,60),mg:x.m,fg:x.f})));
 ck("tail alternative difference nine",standing.every(x=>x.m===mod(x.q+2+x.n-1,60)&&x.f===mod(x.q+8-x.n+1,60)&&mod(x.f-x.fHead,60)===9));
 ck("sex pair sum invariant",standing.every(x=>mod(x.m+x.f,60)===mod(2*x.q+10,60)));
 const fibers=anchors.map(({q})=>{let s=standing.filter(x=>x.q===q);return {q,mJoint:new Set(s.map(x=>x.m+"/"+x.mg)).size,fJoint:new Set(s.map(x=>x.f+"/"+x.fg)).size}});
 ck("each fixed xun joint 120 of 480",fibers.every(x=>x.mJoint===120&&x.fJoint===120));
 const by=Object.fromEntries(gua.map(x=>[x.g,x]));
 const examples=[["禍害","乾","巽",1],["禍害","坎","兌",1],["絶命","震","兌",2],["絶命","艮","巽",2],["生氣","乾","兌",4],["生氣","震","離",4]].map(([kind,from,to,want])=>({kind,from,to,want,xor:by[from].mask^by[to].mask}));
 ck("six examples ordinal bit 1/2/4 all one-bit",examples.every(x=>x.xor===x.want));
 const phase=["木","火","土","金","水"],edges=[1,2,4].flatMap(bit=>gua.map(u=>{let v=gua.find(v=>v.mask===(u.mask^bit));return {bit,from:u.g,to:v.g,relation:["same","generates","controls","controlledBy","generatedBy"][mod(phase.indexOf(v.phase)-phase.indexOf(u.phase),5)]}}));
 ck("middle all control but directions differ, top same/generate in either direction",edges.filter(x=>x.bit===2).every(x=>["controls","controlledBy"].includes(x.relation))&&edges.filter(x=>x.bit===4).every(x=>["same","generates","generatedBy"].includes(x.relation)));
 const ranks=Array.from({length:25},(_,j)=>({j:j+1,original:Math.floor(j/5),qi:j<7?"王":j<15?"相":j<20?"休":"囚"}));
 ck("25 repartition 7/8/5/5",["王","相","休","囚"].map(k=>ranks.filter(x=>x.qi===k).length).join(",")==="7,8,5,5"&&new Set(ranks.filter(x=>x.original===1).map(x=>x.qi)).size===2);
 return {scope:"Conditional sequential decimal-unit gate, no dated age rollover, six xun anchors illness-specific, female tail origin inferred not explicit, no prediction. Frozen gua and pillars.",checks,age,decades,naive,agePeriod,jointPeriod,anchors,standing,fibers,examples,edges,ranks,gates:age.filter(x=>x.gate),earthFirst40:age.slice(0,40).filter(x=>["坤","艮"].includes(x.m)).length};
}
const gua=[{"g":"坎","mask":2,"phase":"水"},{"g":"艮","mask":4,"phase":"土"},{"g":"震","mask":1,"phase":"木"},{"g":"巽","mask":6,"phase":"木"},{"g":"離","mask":5,"phase":"火"},{"g":"坤","mask":0,"phase":"土"},{"g":"兌","mask":3,"phase":"金"},{"g":"乾","mask":7,"phase":"金"}];
const pillars=["甲子","乙丑","丙寅","丁卯","戊辰","己巳","庚午","辛未","壬申","癸酉","甲戌","乙亥","丙子","丁丑","戊寅","己卯","庚辰","辛巳","壬午","癸未","甲申","乙酉","丙戌","丁亥","戊子","己丑","庚寅","辛卯","壬辰","癸巳","甲午","乙未","丙申","丁酉","戊戌","己亥","庚子","辛丑","壬寅","癸卯","甲辰","乙巳","丙午","丁未","戊申","己酉","庚戌","辛亥","壬子","癸丑","甲寅","乙卯","丙辰","丁巳","戊午","己未","庚申","辛酉","壬戌","癸亥"];
console.log(JSON.stringify(run(gua,pillars),null,2));
