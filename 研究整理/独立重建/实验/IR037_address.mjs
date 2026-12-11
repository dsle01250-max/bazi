// IR037 finite typed-address and year-step diagnostic. Node: node IR037_address.mjs
const mod=(x,n)=>((x%n)+n)%n;
const checks=[];
const ck=(name,ok)=>{checks.push({name,pass:!!ok});if(!ok)throw Error(name)};
const lodges=Array.from("角亢氐房心尾箕斗牛女虛危室壁奎婁胃昴畢觜參井鬼柳星張翼軫");
const chain=(start,counts,inc)=>{let i=lodges.indexOf(start);return [start,...counts.map(n=>lodges[i=mod(i+n-(inc?1:0),28)])]};
const examples=[
 {start:"畢",counts:[7,10,10],target:["畢","星","尾","奎"]},
 {start:"婁",counts:[4,7,4,4,5],target:["婁","畢","星","軫","氐","箕"]}
];
const chains=examples.map(e=>({...e,inclusive:chain(e.start,e.counts,true),exclusive:chain(e.start,e.counts,false)}));
ck("two original numerical chains inclusive",chains.every(e=>String(e.inclusive)===String(e.target)));
ck("exclusive fails both",chains.every(e=>String(e.exclusive)!==String(e.target)));
const signs=["白羊","金牛","雙子","巨蟹","獅子","雙女","天秤","天蝎","人馬","磨羯","寶瓶","雙魚"];
// Jin 2023 article table 2, manually read; null means empty printed sign cell.
const observed=[8,9,null,11,0,1,2,4,5,6,7,null,8,9,10,11,0,1,2,3,4,5,6,7,8,9,10,11,0,1,2,3,4,5,6,7,8,9,10,11];
const rows=observed.map((obs,i)=>{const age=37+i,base=mod(8+i,12);return {age,obs,base,fault:mod(base+(age>=44&&age<=47?1:0),12),reverse:mod(8-i,12)}});
const hold=rows.slice(1).filter(r=>r.obs!==null);
const score=(fn)=>hold.filter(r=>fn(r)===r.obs).length;
const offsets=Array.from({length:12},(_,d)=>score(r=>mod(r.base+d,12)));
const annual={rows,holdout:hold.length,baseline:score(r=>r.base),fault:score(r=>r.fault),reverse:score(r=>r.reverse),offsets,blank:rows.filter(r=>r.obs===null).map(r=>r.age)};
ck("two blank rows remain unknown",String(annual.blank)==="39,48");
ck("baseline 33/37",annual.baseline===33&&annual.holdout===37);
ck("reported skip diagnostic 37/37",annual.fault===37);
ck("no uniform offset improves",Math.max(...offsets)===33);
const indian={first:132,secondFixedOffset:162,secondHouseDegree:160};
ck("Indian sign label identical",Math.floor(indian.secondFixedOffset/30)===Math.floor(indian.secondHouseDegree/30));
ck("Indian degree differs by two",indian.secondFixedOffset-indian.secondHouseDegree===2);
// Hypothetical nonuniform 28-bin circle, NOT an historical lodge table.
const widths=[10,20,...Array(18).fill(13),...Array(8).fill(12)];
const edges=[0];for(const w of widths)edges.push(edges.at(-1)+w);
const q=(x)=>edges.findIndex((v,i)=>i<28&&v<=mod(x,360)&&mod(x,360)<edges[i+1]);
const lot=(a,b,c)=>mod(a+b-c,360);
const tests=[{a:0,b:0,c:10},{a:10,b:10,c:30}].map(({a,b,c})=>({a,b,c,ordinalDifference:mod(q(c)-q(b),28),arc:mod(c-b,360),ordinalResult:mod(q(a)+q(c)-q(b),28),continuousResult:mod(a+c-b,360),continuousLodge:q(a+c-b)}));
ck("synthetic widths sum 360",edges.at(-1)===360);
ck("same ordinal increment different arcs",tests[0].ordinalDifference===tests[1].ordinalDifference&&tests[0].arc!==tests[1].arc);
const counter={a:9,b:0,c:9,ordinal:mod(q(9)+q(9)-q(0),28),continuous:q(lot(9,9,0))};
ck("quantizing before transport differs",counter.ordinal!==counter.continuous);
ck("no step-preserving 28 to 12 map with unit step",mod(28,12)!==0);
const result={chains,annual,indian,synthetic:{widths,tests,counter},checks};
console.log(JSON.stringify(result,null,2));
