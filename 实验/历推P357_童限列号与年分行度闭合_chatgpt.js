// P357 numerical core executed in V8; consolidated script not separately run.
const dec=(n,a,b)=>Array.from({length:a-b+1},(_,i)=>n+(a-i));
const rows={子:[...dec("危",11,1),...dec("虚",9,1),...dec("女",11,2)],丑:["女1","女0",...dec("牛",6,0),...dec("斗",23,3)],巳:[...dec("轸",9,1),...dec("翼",19,1),"张16","张15"],午:[...dec("张",14,1),...dec("星",6,1),...dec("柳",13,4)]};
const age=k=>11+Math.floor((30-k)/3);
let tests=[...Array.from({length:9},(_,i)=>["子","女"+(i+2),11+Math.floor(i/3)]),["午","星5",15],["午","柳3",11],["午","柳4",11],["午","柳5",11],["午","张11",20],["午","张12",20],["午","张13",20],["巳","翼10",13]];
let out=tests.map(([p,s,expected])=>{let k=rows[p].indexOf(s)+1;return{p,s,k,expected,pred:k?age(k):null}});console.log(out,{hits:out.filter(r=>r.pred===r.expected).length,miss:out.filter(r=>r.pred!=null&&r.pred!==r.expected).length,missing:out.filter(r=>r.pred==null).length});
let Y=[15,10,11,15,8,7,11,4.5,4.5,4.5,5,5], alt=[15,10,10,15,9,7,11,4.5,4.5,4.5,5,5];let cumulative=(arr,start)=>arr.slice(1).reduce((a,v)=>(a.push(a.at(-1)+v),a),[start]);
const yrs=[10,15,11,8,7,4.5,5],rates=[3,2,2.7207,3.75,4.285,6.6006,6],mult=[1,1,2,1,1,3,2],days=[120,180,132,96,84,54,60];
let a=yrs.map((y,i)=>y*rates[i]);
console.log({total:Y.reduce((a,b)=>a+b),std:cumulative(Y,13),alternativeFirstSeven:cumulative(alt,13).slice(0,7),rates:yrs.map((y,i)=>({y,rate:rates[i],expected:30/y,product:a[i],days:days[i],fromDays:360/days[i],exactDayIdentity:12*y===days[i]})),mae30:a.reduce((s,x)=>s+Math.abs(x-30),0)/7,maeAnc:a.reduce((s,x)=>s+Math.abs(x-365.25/12),0)/7,weightedMAE30:a.reduce((s,x,i)=>s+mult[i]*Math.abs(x-30),0)/11,weightedAnc:a.reduce((s,x,i)=>s+mult[i]*Math.abs(x-365.25/12),0)/11,totalOther:a.reduce((s,x,i)=>s+x*mult[i],0),ranges:[11,20].map(x=>x-1+85.5)});
