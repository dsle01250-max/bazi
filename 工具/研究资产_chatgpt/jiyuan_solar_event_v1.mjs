// GZ584 source contract; no native epoch, historical integer rounding, or production authorization.
export function jiyuanSolarEventContract(i){
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const q=(n,d=1n)=>{if(d===0n)throw Error("zero denominator");if(d<0n){n=-n;d=-d}let g=gcd(n,d);return [n/g,d/g]};
 const parse=s=>{if(typeof s!=="string"||!/^[-]?(0|[1-9][0-9]{0,29})(\/[1-9][0-9]{0,29})?$/.test(s))throw Error("exact rational string required");let [a,b="1"]=s.split("/");return q(BigInt(a),BigInt(b))};
 const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),sub=(a,b)=>add(a,[-b[0],b[1]]),mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),cmp=(a,b)=>a[0]*b[1]-b[0]*a[1],fmt=a=>a[0]+"/"+a[1],wrap=(a,c)=>{let n=a[0]*c[1],d=a[1]*c[0],k=n/d;if(n<0n&&n%d!==0n)k--;return sub(a,mul(q(k),c))};
 if(!i||Object.keys(i).sort().join(",")!=="calendarDay,fraction,frame,midnightAngle,nextMidnightAngle,nextSignedDailyYingSuo,phaseIndex,physicalDay,signedDailyYingSuo,table"||i.frame!=="jiyuan.S79.L473.printed_ecliptic_lodge.same_year.conditional"||i.table!=="S79_L313_L325_printed_3652572")throw Error("BLOCKED explicit Ji Yuan solar event frame and table required");
 if(!Number.isInteger(i.phaseIndex)||i.phaseIndex<0||i.phaseIndex>3)throw Error("BLOCKED phase index");
 const n=parse(i.physicalDay),label=parse(i.calendarDay),a=parse(i.fraction),B=parse(i.midnightAngle),e=parse(i.signedDailyYingSuo),B1=parse(i.nextMidnightAngle),e1=parse(i.nextSignedDailyYingSuo),C=q(3652572n,10000n);
 if(n[1]!==1n||label[1]!==1n||cmp(label,n)<0n||cmp(label,add(n,q(1n)))>0n||cmp(a,q(0n))<0n||cmp(a,q(1n))>=0n||[B,B1].some(x=>cmp(x,q(0n))<0n||cmp(x,C)>=0n)||[e,e1].some(x=>cmp(x,q(-10000n))<=0n||cmp(x,q(10000n))>=0n))throw Error("BLOCKED outside declared synthetic domain");
 const names=[..."斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕"],widths=[230000,70000,110000,92572,160000,180000,95000,180000,127500,155000,110000,165000,5000,97500,305000,25000,132500,67500,177500,200000,185000,127500,97500,162500,57500,60000,182500,95000].map(v=>q(BigInt(v),10000n));
 if(cmp(widths.reduce(add,q(0n)),C)!==0n)throw Error("table total mismatch");
 const locate=x=>{let z=wrap(x,C);for(let j=0;j<widths.length;j++){if(cmp(z,widths[j])<0n)return {lodge:names[j],index:j,within:fmt(z)};z=sub(z,widths[j])}throw Error("lodge range")};
 const S=add(B,mul(a,add(q(1n),mul(e,q(1n,10000n))))),phase=q(BigInt(i.phaseIndex)*913143n,10000n),M=add(S,phase);
 const bad=add(B1,mul(a,add(q(1n),mul(e1,q(1n,10000n)))));
 return {scope:"CONDITIONAL_CONTINUOUS_PRINTED_TABLE_ONLY",physicalDay:fmt(n),calendarDay:fmt(label),dayLabelOffset:fmt(sub(label,n)),cycle:fmt(C),phaseAngle:fmt(phase),solarAngle:fmt(wrap(S,C)),solarLodge:locate(S),moonAngle:fmt(wrap(M,C)),moonLodge:locate(M),midnightLodge:locate(B),nextDayCounterfactual:{solarAngle:fmt(wrap(bad,C)),solarLodge:locate(bad),unwrappedDifference:fmt(sub(bad,S))}};
}
export function solarEventSourceChecks(){
 const f=jiyuanSolarEventContract,i={frame:"jiyuan.S79.L473.printed_ecliptic_lodge.same_year.conditional",physicalDay:"0",calendarDay:"1",fraction:"3/4",midnightAngle:"45/2",signedDailyYingSuo:"450",nextMidnightAngle:"4709/200",nextSignedDailyYingSuo:"400",phaseIndex:0,table:"S79_L313_L325_printed_3652572"};
 let a=f(i),b=f({...i,calendarDay:"0"}),c=f({...i,phaseIndex:1}),d=f({...i,fraction:"0",midnightAngle:"23"}),e=f({...i,midnightAngle:"365",fraction:"3/4"});
 const checks={exact:a.solarAngle==="18627/800",cross:a.midnightLodge.lodge==="斗"&&a.solarLodge.lodge==="牛"&&a.solarLodge.within==="227/800",labelInvariant:a.solarAngle===b.solarAngle&&a.moonAngle===b.moonAngle,conjunction:a.solarAngle===a.moonAngle,phase:c.phaseAngle==="913143/10000",boundary:d.solarLodge.lodge==="牛"&&d.solarLodge.within==="0/1",wrap:e.solarLodge.lodge==="斗",negativeControl:a.nextDayCounterfactual.unwrappedDifference==="833/800"};
 for(const [key,patch] of Object.entries({wrongFrame:{frame:"gt"},wrongTable:{table:"exact"},badFraction:{fraction:"1"},badDay:{calendarDay:"2"},badPhase:{phaseIndex:4},badType:{fraction:.75},extra:{extra:"0"}})){try{f({...i,...patch});checks[key]=false}catch{checks[key]=true}}
 return {checks,fixtures:{a,b,c,d,e},scope:"source QA only; no production publication or historical calculation"};
}
