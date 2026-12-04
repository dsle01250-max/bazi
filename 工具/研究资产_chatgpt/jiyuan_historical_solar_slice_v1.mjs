// GZ585 bounded migration of GZ532 e04ac599b93872fc63a5e9ddf4b037a10799c493.
// Exact Fraction-equivalent civil slice, no modern ephemeris; no historical evaluation in source QA.
export function civilSliceKernel(i){
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const q=(a,b=1n)=>{if(!b)throw Error("zero divisor");if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]};
 const n=x=>q(BigInt(x)),parse=s=>{if(typeof s!=="string"||!/^[-]?\d+(?:\/[1-9]\d*)?$/.test(s))throw Error("rational required");const [a,b="1"]=s.split("/");return q(BigInt(a),BigInt(b))};
 const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]),cmp=(a,b)=>a[0]*b[1]-b[0]*a[1],floor=a=>a[0]/a[1]-(a[0]<0n&&a[0]%a[1]!==0n?1n:0n),ceil=a=>-floor([-a[0],a[1]]),wrap=(a,c)=>sub(a,mul(q(floor(div(a,c))),c)),fmt=a=>a[0]+"/"+a[1],min=(a,b)=>cmp(a,b)<=0n?a:b;
 const Y=q(2662626n,7290n),C=q(213018017n,583200n),T=div(Y,n(24)),k=q(119n,1811n),D=x=>div(mul(x,sub(n(101),x)),n(1000));
 const raw=[7060,5920,4717,3451,2122,730,-730,-2122,-3451,-4717,-5920,-7060,-7060,-5920,-4717,-3451,-2122,-730,730,2122,3451,4717,5920,7060];
 const w=parse(i.w0),w1=parse(i.w1),f=parse(i.winterFraction),a=parse(i.eventFraction),A=sub(D(w),D(w1)),H=sub(w,D(w));
 if(!Number.isSafeInteger(i.winterJDN)||!Array.isArray(i.days)||i.days.length!==2||!i.days.every(Number.isSafeInteger)||i.days[1]!==i.days[0]+1||cmp(w,n(0))<0n||cmp(w,n(25))>=0n||cmp(w1,n(0))<0n||cmp(w1,n(25))>=0n||cmp(f,n(0))<0n||cmp(f,n(1))>=0n||cmp(a,n(0))<0n||cmp(a,n(1))>=0n)throw Error("BLOCKED same-Dou, consecutive civil days, in-year fraction contract");
 // The exact branch uses GZ532's C/4 and research-only final-host precision remainder.
 const names=[..."斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕"];
 const widths=[250000,72500,112500,92572,155000,170000,87500,165000,120000,150000,112500,172500,5000,105000,332500,25000,137500,67500,172500,187500,170000,120000,92500,160000,57500,62500,192500,105000].map(x=>q(BigInt(x),10000n));
 widths[27]=add(widths[27],sub(C,widths.reduce(add,n(0))));
 const Q=div(C,n(4)),project=t=>{const u=wrap(sub(t,w),C),j=Number(floor(div(u,Q))),v=wrap(u,Q),d=D(min(v,sub(Q,v)));return j%2===0?sub(t,d):add(t,d)};
 let red=n(0),edges=[n(0)],p0=project(red);for(const width of widths){red=add(red,width);edges.push(sub(project(red),p0))}
 if(cmp(edges[28],C)!==0n||edges.some((x,j)=>j>0&&cmp(x,edges[j-1])<=0n))throw Error("BLOCKED exact ring closure");
 const locate=x=>{const z=wrap(x,C);const j=edges.findIndex((e,h)=>h>0&&cmp(z,e)<0n)-1;if(j<0)throw Error("lodge range");return {angle:fmt(z),lodge:names[j],index:j,within:fmt(sub(z,edges[j]))}};
 const address=day=>{const j=Number(ceil(div(sub(n(day-i.winterJDN),f),T)))-1;if(j<0||j>=24)throw Error("BLOCKED outside in-year anchor slice");const t=add(f,mul(n(j),T)),anchorDay=i.winterJDN+Number(floor(t))+1,nextT=add(t,T),nextDay=i.winterJDN+Number(floor(nextT))+1;if(day<anchorDay||day>=nextDay)throw Error("anchor address mismatch");return {j,t,anchorDay,nextDay,offset:day-anchorDay}};
 const daily=(day,idx,annual)=>{const {j,t,anchorDay,nextDay,offset}=address(day),delta=[5,11,17,23].includes(j)?raw[j]-raw[j-1]:raw[(j+1)%24]-raw[j],m=mul(k,q(BigInt(raw[j]),10000n)),step=mul(mul(k,k),q(BigInt(delta),10000n)),v0=add(sub(m,div(step,mul(n(2),k))),div(step,n(2))),corr=q(BigInt(raw.slice(0,j).reduce((s,x)=>s+x,0)),10000n),annualRate=annual?div(A,Y):n(0);
  const L=add(add(add(H,mul(n(j),T)),corr),div(mul(n(j),A),n(24))),anchor=add(L,mul(sub(n(1),wrap(t,n(1))),add(add(n(1),v0),annualRate))),slope=add(add(add(n(1),v0),mul(n(idx),step)),annualRate),eRaw=add(v0,mul(n(idx+offset),step)),rate=add(add(n(1),eRaw),annualRate),B=add(add(anchor,mul(n(offset),slope)),div(mul(step,n(offset*(offset-1))),n(2)));
  return {B,rate,day,j,anchorDay,nextDay,offset,step,slope,anchor,eRaw,annualRate};
 };
 const rows=[];for(const idx of [0,1])for(const annual of [false,true]){const [d0,d1]=i.days.map(day=>daily(day,idx,annual)),S=add(d0.B,mul(a,d0.rate)),bad=add(d1.B,mul(a,d1.rate)),seam=sub(sub(d1.B,d0.B),d0.rate),diff=sub(bad,S),rateDelta=sub(d1.rate,d0.rate);
 if(cmp(diff,add(add(d0.rate,seam),mul(a,rateDelta)))!==0n)throw Error("counterfactual identity");
 const encode=d=>({day:d.day,qiIndex:d.j,anchorDay:d.anchorDay,nextAnchorDay:d.nextDay,offset:d.offset,midnightUnwrapped:fmt(d.B),midnight:locate(d.B),rate:fmt(d.rate),eRaw:fmt(mul(n(10000),d.eRaw)),eEffective:fmt(mul(n(10000),sub(d.rate,n(1)))),annualRate:fmt(d.annualRate),anchor:fmt(d.anchor),firstSlope:fmt(d.slope),step:fmt(d.step)});
 rows.push({rateIndex:idx,annualRateAllocation:annual,days:[encode(d0),encode(d1)],seam:fmt(seam),solar:locate(S),moonAtConjunction:locate(S),nextDayCounterfactual:locate(bad),unwrappedDifference:fmt(diff),rateDelta:fmt(rateDelta)});
 }
 return {scope:"GZ532_CONDITIONAL_EXACT_RING_TWO_DAY_SLICE",cycle:fmt(C),zero:"annual projected Dou boundary",winterAnchor:fmt(H),annualDifference:fmt(A),winterJDN:i.winterJDN,eventFraction:fmt(a),redLastWidth:fmt(widths[27]),hostEdges:edges.map(fmt),rows};
}
export function jiyuanHistoricalSolarSliceContract(i){
 // Frozen input exactly from the reviewed plan; no arbitrary years or caller-provided historical constants.
 const expected={frame:"jiyuan.S79.L274.L329.L334.L473.civil_slice.conditional",calculationYear:1135,eventLabel:"1135五月",eventBlob:"ff9c9351edff14960ed44d6186f654f36a8238d8",eventRowIndex:2,physicalDay:"癸酉",calendarDay:"甲戌",eventModel:"continuous",eventRemainderDecimal:"5361.919055687527",day法:7290,dayOffsets:[0,1],rateIndex:[0,1],annualRateAllocation:[false,true],civilSourceBlob:"e04ac599b93872fc63a5e9ddf4b037a10799c493",hostSourceBlob:"0f550ad7e174866d7b0cdc51df40a572055d9e62",hostFrames:["GZ448_y1135_div1000_printed_ring_continuous","GZ532_exact_ring_annual_C4_candidate"],phaseIndex:0};
 if(!i||Object.keys(i).length!==Object.keys(expected).length||Object.entries(expected).some(([k,v])=>JSON.stringify(i[k])!==JSON.stringify(v)))throw Error("BLOCKED explicit frozen GZ585 historical input required");
 const epoch=28613460n+BigInt(i.calculationYear)-1100n,mod=(a,b)=>(a%b+b)%b,W=year=>{const a=28613460n+BigInt(year)-1100n;return mod(101n*291600n+mod(-a*7937n,213018017n),213018017n)+"/583200"};
 const U=7290n,winter=mod(epoch*2662626n,60n*U),winterDay=2135600,physicalDay=2135780,calendarDay=2135781;
 if(winter%U!==5010n||mod(winter/U+15n,60n)!==mod(BigInt(winterDay)+49n,60n)||4404n+7n*215278n!==207n*U+2320n||2135573+207!==physicalDay||mod(BigInt(physicalDay)+49n,60n)!==9n||mod(BigInt(calendarDay)+49n,60n)!==10n)throw Error("BLOCKED frozen source address mismatch");
 const a=i.eventRemainderDecimal.replace(".","")+"/"+(U*10n**BigInt(i.eventRemainderDecimal.split(".")[1].length));
 const exact=civilSliceKernel({w0:W(i.calculationYear),w1:W(i.calculationYear+1),winterFraction:(winter%U)+"/7290",winterJDN:winterDay,days:[physicalDay,calendarDay],eventFraction:a});
 return {scope:"CONDITIONAL_HISTORICAL_DATE_NOT_NATIVE_INTEGER_OR_OBSERVATION",sourcePins:{event:i.eventBlob,civil:i.civilSourceBlob,host:i.hostSourceBlob,address:"72f63965683789f503767ffa68533c41df67f446"},physicalJDN:physicalDay,calendarJDN:calendarDay,exactRing:exact,printedRing:{status:"BLOCKED_FRAME_MISMATCH",storedTable:"GZ448_y1135_div1000_printed_ring_continuous",cycle:"913143/2500",reason:"Stored GZ448 widths use C0 and different winter zero; GZ532 daily B/r use exact C and C/4. No implicit scaling or re-anchoring; no printed-ring position computed."}};
}
export function historicalSolarSliceSourceChecks(){
 // Synthetic W and civil addresses only, deliberately not the historical fixture.
 const i={w0:"2/1",w1:"199/100",winterFraction:"1/2",winterJDN:0,days:[15,16],eventFraction:"3/4"};
 const v=civilSliceKernel(i),same=civilSliceKernel({...i,days:[10,11]}),zero=civilSliceKernel({...i,eventFraction:"0/1"});
 const parse=s=>s.split("/").map(BigInt),eq=(a,b)=>a[0]*b[1]===b[0]*a[1],plus=(a,b)=>[a[0]*b[1]+b[0]*a[1],a[1]*b[1]],times=(a,b)=>[a[0]*b[0],a[1]*b[1]],minus=(a,b)=>plus(a,[-b[0],b[1]]);
 let recurrence=true;for(const row of v.rows){for(const d of row.days){let x=parse(d.anchor),s=parse(d.firstSlope),step=parse(d.step);for(let j=0;j<d.offset;j++){x=plus(x,s);s=plus(s,step)}recurrence&&=eq(x,parse(d.midnightUnwrapped))&&eq(s,parse(d.rate))}}
 const checks={fourBranches:v.rows.length===4,anchorCross:v.rows.every(r=>r.days[0].qiIndex===0&&r.days[1].qiIndex===1),sameQiSeam:same.rows.every(r=>r.seam==="0/1"),recurrence,edgeClosure:v.hostEdges.length===29&&v.hostEdges[0]==="0/1"&&v.hostEdges[28]===v.cycle,zeroFraction:zero.rows.every(r=>r.solar.angle===r.days[0].midnight.angle),conjunction:v.rows.every(r=>JSON.stringify(r.solar)===JSON.stringify(r.moonAtConjunction)),rateLedger:v.rows.every(r=>r.days.every(d=>eq(parse(d.eEffective),plus(parse(d.eRaw),times(parse(d.annualRate),[10000n,1n]))))),annualOff:v.rows.filter(r=>!r.annualRateAllocation).every(r=>r.days.every(d=>d.annualRate==="0/1")),counterfactual:v.rows.every(r=>eq(parse(r.unwrappedDifference),plus(plus(parse(r.days[0].rate),parse(r.seam)),times(parse(r.rateDelta),[3n,4n])))),crossSeam:v.rows.some(r=>r.seam!=="0/1")};
 for(const [name,patch] of Object.entries({badDays:{days:[15,17]},badFraction:{eventFraction:"1/1"},wrongHost:{w0:"25/1"},outYear:{days:[-1,0]}})){try{civilSliceKernel({...i,...patch});checks[name]=false}catch{checks[name]=true}}
 try{jiyuanHistoricalSolarSliceContract({});checks.frozenInput=false}catch{checks.frozenInput=true}
 return {scope:"synthetic source QA only; no historical result",checks,synthetic:{input:i,rows:v.rows.map(r=>({rateIndex:r.rateIndex,annualRateAllocation:r.annualRateAllocation,qiIndices:r.days.map(d=>d.qiIndex),seam:r.seam}))}};
}
