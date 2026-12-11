// IR046: Hayanaratna 7.3 and 2.3. Source weights and a separate anonymous 7.2 chart.
const chart=[{"id":"Moon","a":162850},{"id":"Asc","a":308450},{"id":"Sun","a":361540},{"id":"Mercury","a":442100},{"id":"Venus","a":498630},{"id":"Jupiter","a":678345},{"id":"Saturn","a":957055},{"id":"Mars","a":1080000}];
const A=3600,P=30*A,C=12*P,mod=(x,n)=>(x%n+n)%n,sum=a=>a.reduce((s,x)=>s+x,0),close=(x,y)=>Math.abs(x-y)<1e-9;
const examples=[
 {level:'year',unit:'solar_day',T:360,w:[['Sun',50],['Moon',40],['Mercury',30],['Jupiter',20],['Saturn',10]],expected:[120,96,72,48,24]},
 {level:'month',unit:'solar_day',T:30,w:[['Sun',40],['Mars',25],['Venus',15],['Moon',10]],expected:[40/3,25/3,5,10/3]},
 {level:'day',unit:'ghati',T:60,w:[['Moon',45],['Jupiter',30],['Venus',20],['Saturn',15],['Mars',10]],expected:[22.5,15,10,7.5,5]}
];
function allocate(w,T){
 const eligible=w.filter(x=>x[1]>0).sort((a,b)=>b[1]-a[1]);
 const total=sum(eligible.map(x=>x[1]));
 if(!total)return {status:'ZERO_ASPECT_BUDGET',total,periods:[]};
 let start=0;
 const periods=eligible.map(([id,weight])=>{const duration=T*weight/total;const v={id,weight,duration,start,end:start+duration};start=v.end;return v;});
 return {status:'OK',total,periods};
}
const original=examples.map(e=>({...e,...allocate(e.w,e.T)}));
const points=[60,0,40,15,45,0,60,0,45,15,10,0,60];
function linear(d){const k=Math.floor(d/P),f=mod(d,P)/P;return points[k]+f*(points[k+1]-points[k]);}
function tuka(d){const k=Math.floor(d/P),u=mod(d,P)/A;return [0,6].includes(k)?60-2*u:[2,10].includes(k)?15-u/2:[3,9].includes(k)?30-u:[4,8].includes(k)?45-1.5*u:0;}
function balabhadra(d){const k=Math.floor(d/P),u=mod(d,P)/A;return [60-2*u,u/2,15+u/2,30+u/2,45-1.5*u,2*u,60-2*u,1.5*u,(90-u)/2,(60-u)/2,(30-u)/2,2*u][k];}
const asc=chart.find(x=>x.id==='Asc').a;
function generate(c,fn){const rows=c.filter(x=>x.id!=='Asc').map(x=>{const d=mod(asc-x.a,C);return {id:x.id,a:x.a,d,sector:Math.floor(d/P),signDifference:mod(Math.floor(asc/P)-Math.floor(x.a/P),12),weight:fn(d)};});return {rows,...allocate(rows.map(x=>[x.id,x.weight]),360)};}
const models={linear:generate(chart,linear),tuka:generate(chart,tuka)};
const shifted=chart.map(x=>x.id==='Mars'?{...x,a:x.a+A}:x),after=generate(shifted,tuka);
const sourcePair=160*A,sourceExample={difference:160,linear:linear(sourcePair),balabhadra:balabhadra(sourcePair),tuka:tuka(sourcePair)};
const d=(r,id)=>r.periods.find(q=>q.id===id)?.duration??0;
const delta=models.tuka.rows.map(q=>({id:q.id,weightBefore:q.weight,weightAfter:after.rows.find(x=>x.id===q.id).weight,durationBefore:d(models.tuka,q.id),durationAfter:d(after,q.id)}));
const scale=allocate(examples[0].w.map(([id,w])=>[id,3*w]),360);
const noAspect=allocate([['Sun',0],['Moon',0]],360);
const checks={all14:original.every(e=>e.periods.every((q,i)=>close(q.duration,e.expected[i]))),allClose:original.every(e=>close(e.periods.at(-1).end,e.T)),sourceExample:sourceExample.balabhadra===20&&sourceExample.linear===20&&sourceExample.tuka===0,zeroBlocked:noAspect.status==='ZERO_ASPECT_BUDGET',scaleInvariant:scale.periods.every((q,i)=>close(q.duration,original[0].periods[i].duration)),modelsClose:Object.values(models).every(e=>close(e.periods.at(-1).end,360)),eligibilityDiff:models.linear.periods.length!==models.tuka.periods.length,onlyMarsWeightChanges:delta.filter(q=>!close(q.weightBefore,q.weightAfter)).map(q=>q.id).join()==='Mars',unchangedOthersReallocated:delta.filter(q=>q.id!=='Mars'&&q.weightBefore>0).every(q=>!close(q.durationBefore,q.durationAfter)),shiftedClose:close(after.periods.at(-1).end,360)};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
console.log(JSON.stringify({scope:'source score-to-duration examples; source aspect example; conditional cross-section recombination of anonymous 7.2 inputs with literal 2.3 formulas; not historical chart reconstruction',chart,original,sourceExample,models,delta,after,scale,noAspect,checks},null,2));
