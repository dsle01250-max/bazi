// IR045: Hayanaratna 7.5 printed annual table and monthly/daily label variants.
// All angular boundaries are integer arcseconds, output durations as 1/3600 of native unit.
const J='Jupiter',V='Venus',M='Mercury',R='Mars',S='Saturn';
const rows=[
[[J,6],[V,6],[M,8],[R,5],[S,5]],[[V,8],[M,6],[J,8],[S,5],[R,3]],
[[M,6],[V,6],[J,5],[R,7],[S,6]],[[R,7],[V,6],[M,6],[J,7],[S,4]],
[[J,6],[V,5],[S,7],[M,6],[R,6]],[[M,7],[V,10],[J,4],[R,7],[S,2]],
[[S,6],[M,8],[J,7],[V,7],[R,2]],[[R,7],[V,4],[M,8],[J,5],[S,6]],
[[J,12],[V,5],[M,4],[R,5],[S,4]],[[M,7],[J,7],[V,8],[S,4],[R,4]],
[[M,7],[V,6],[J,7],[R,5],[S,5]],[[V,12],[J,4],[M,3],[R,9],[S,2]]];
const sum=a=>a.reduce((x,y)=>x+y,0), ang=(d,m=0,s=0)=>3600*d+60*m+s;
const monthPrint=rows.map(r=>r.map(([id,w])=>[id===J?V:id,w]));
const dayPrint=rows.map((r,i)=>r.map(([id,w])=>[id===J&&i!==0&&i!==8?V:id,2*w]));
const annualPrint=rows.map(r=>r.map(([id,w])=>[id,12*w]));
function schedule(r,x,k){
  const end=r.map((_,i)=>3600*sum(r.slice(0,i+1).map(y=>y[1])));
  const i=end.findIndex(y=>x<y); if(i<0||x<0)throw Error('outside sign');
  const start=i===0?0:end[i-1], out=[];
  const add=(id,a,kind)=>{if(a>0)out.push({id,duration:a*k,kind})};
  add(r[i][0],end[i]-x,'remaining');
  for(let d=1;d<r.length;d++){let j=(i+d)%r.length;add(r[j][0],3600*r[j][1],'whole')}
  add(r[i][0],x-start,'elapsed');
  let t=0;return out.map(q=>{let z={...q,start:t,end:t+q.duration};t=z.end;return z});
}
const examples=[
{level:'year',sign:4,x:ang(8,53,10),k:12,expected:[ang(25,22),ang(84),ang(72),ang(72),ang(72),ang(34,38)],roles:[V,S,M,R,J,V]},
{level:'month',sign:2,x:ang(15,17),k:1,expected:[ang(1,43),ang(7),ang(6),ang(6),ang(6),ang(3,17)],roles:[J,R,S,M,V,J]},
{level:'day',sign:1,x:ang(12,17),k:2,expected:[ang(3,26),ang(16),ang(10),ang(6),ang(16),ang(8,34)],roles:[M,J,S,R,V,M]}];
const result=examples.map(e=>({...e,actual:schedule(rows[e.sign],e.x,e.k)}));
const lookup=(sched,t)=>sched.find(q=>q.start<=t&&t<q.end)?.id;
const y=result[0],base=y.actual,cut=(ang(30)-y.x)*y.k,globalNext=rows[5][0][0],localNext=lookup(base,cut);
const shifted=schedule(rows[4],y.x+ang(1),12),totalByRole=sc=>Object.fromEntries([J,V,M,R,S].map(id=>[id,sum(sc.filter(q=>q.id===id).map(q=>q.duration))]));
const noSplit=[...base.slice(0,-1)].map(q=>({...q}));noSplit[0].duration+=base.at(-1).duration;
let t=0;for(const q of noSplit){q.start=t;t+=q.duration;q.end=t;}
const mismatch=(a,b,T)=>{const cuts=[...new Set([0,T,...a.map(q=>q.end),...b.map(q=>q.end)])].sort((x,y)=>x-y);return sum(cuts.slice(1).map((z,i)=>lookup(a,cuts[i])!==lookup(b,cuts[i])?z-cuts[i]:0))/3600};
const monthErrors=monthPrint.flatMap((r,i)=>r.flatMap(([id,w],j)=>id!==rows[i][j][0]?[{sign:i,slot:j,printed:id,annual:id===V?J:rows[i][j][0]}]:[]));
const dayErrors=dayPrint.flatMap((r,i)=>r.flatMap(([id,w],j)=>id!==rows[i][j][0]?[{sign:i,slot:j,printed:id,annual:rows[i][j][0]}]:[]));
const dailyLiteral=ang(6)*72/30/3600, dailyCorrect=ang(6)*2/3600;
const checks={allWidths30:rows.every(r=>sum(r.map(x=>x[1]))===30),annualBudget:annualPrint.every(r=>sum(r.map(x=>x[1]))===360),monthlyBudget:monthPrint.every(r=>sum(r.map(x=>x[1]))===30),dailyBudget:dayPrint.every(r=>sum(r.map(x=>x[1]))===60),all18Durations:result.every(e=>e.actual.every((q,i)=>q.duration===e.expected[i])),all18Roles:result.every(e=>e.actual.map(q=>q.id).join()===e.roles.join()),splitBudget:result.every(e=>e.actual.at(-1).end===ang(30)*e.k),localNotGlobal:localNext===J&&globalNext===M,constantTotals:JSON.stringify(totalByRole(base))===JSON.stringify(totalByRole(shifted)),shiftedSequenceDiff:mismatch(base,shifted,ang(360))>0,noSplitDiff:mismatch(base,noSplit,ang(360))>0,monthlyLabelConflict:monthErrors.length===12,dailyLabelConflict:dayErrors.length===10,wrongDailyFactor:dailyLiteral===14.4&&dailyCorrect===12};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
console.log(JSON.stringify({rows,annualPrint,monthPrint,dayPrint,result,yearSignWrap:{cutNativeDays:cut/3600,localNext,globalNext},shiftOneDegree:{totalByRole:totalByRole(base),mismatchNativeDays:mismatch(base,shifted,ang(360))},noSplit:{mismatchNativeDays:mismatch(base,noSplit,ang(360))},monthErrors,dayErrors,dailyLiteral,dailyCorrect,checks},null,2));
