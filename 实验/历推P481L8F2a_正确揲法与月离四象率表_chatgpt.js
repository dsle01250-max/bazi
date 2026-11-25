// ChatGPT-Web; standalone Node/V8 arithmetic; no ephemeris.
const run = ()=>{
 const U=3040n,M=89773n,T=6701279n,S=1110343n,N=96961737n,D=80n*U;
 const mod=(x,m)=>(x%m+m)%m; const ok=(x,msg)=>{if(!x)throw Error(msg)};
 ok(80n*M-T===80n*(U+2967n)+1n,"next moon");ok(T===80n*(27n*U+1685n)+79n,"cycle");
 const cuts=[2701,2363,2024,1686],days=[6,13,20,27];
 const quarter=days.map((d,i)=>{let num=BigInt(i+1)*T-4n*BigInt(d)*D;ok((num+160n)/320n===BigInt(cuts[i]),"cut");return {day:d+1,exact:Number(num)/320,printed:cuts[i]}});
 const nodes=[0,297,556,776,956,1095,1192,1234,1170,1064,916,727,498,231,-66,-355,-605,-816,-987,-1117,-1204,-1222,-1149,-1033,-876,-678,-441,-165,0];
 const changes=[297,259,220,180,139,97,[48,-6],-64,-106,-148,-189,-229,-267,[-231,-66],-289,-250,-211,-171,-130,-87,[-36,18],73,116,157,198,237,276,[165,0]];
 let cum=0;const extrema=[],errors=[];
 for(let i=0;i<28;i++){let a=changes[i];if(Array.isArray(a)){let j=days.indexOf(i);extrema.push({day:i+1,t:Number(BigInt(j+1)*T)/4/Number(D),signedNode:cum+a[0]});cum+=a[0]+a[1];}else cum+=a;errors.push(cum-nodes[i+1]);}ok(errors.every(x=>x===0),"table");
 const rates=[917,930,943,956,970,984,1000,1018,1037,1051,1065,1079,1092,1105,1112,1099,1086,1073,1059,1045,1028,1010,992,978,964,950,937,924];
 const ordinary=changes.flatMap((v,i)=>Array.isArray(v)?[]:[{day:i+1,actual:v,current:v-3*(1016-rates[i]),next:v-3*(1016-rates[i+1]),quarterSwitch:v-3*(1016-rates[i+([1,3].includes(Math.floor(i/7))?1:0)])}]);
 const summarize=k=>({mae:ordinary.reduce((a,r)=>a+Math.abs(r[k]),0)/ordinary.length,max:Math.max(...ordinary.map(r=>Math.abs(r[k]))),within1:ordinary.filter(r=>Math.abs(r[k])<=1).length});
 const phase=mm=>{let A=N*S;A-=mod(A,mm);let init=mod(80n*A,T),p=init,step=20n*mm;let counts=[0,0,0,0],night=0;for(let i=0;i<1610;i++)for(let q=0;q<4;q++){let k=BigInt(4*i+q),abs=80n*A+k*step,x=mod(abs,T),y=mod(abs-mod(abs,D),T);ok(x===p,"quarter recurrence");ok(y===mod(x-mod(abs,D),T),"midnight");counts[q]++;night++;p=mod(p+step,T);}return{start:String(A),init:String(init),counts,night,step:String(step),monthlyAdvance:String(mod(80n*mm,T))}};
 const correct=phase(M),wrong=phase(89973n);
 return {quarter,tableNodes:errors.length,nodeFailures:errors.filter(Boolean).length,extrema,ordinary,rateDiagnostics:{current:summarize("current"),next:summarize("next"),quarterSwitch:summarize("quarterSwitch")},correct,wrong,monthlyAdvanceErrorDays:200/3040,after1609MonthsUnwrappedDays:1609*200/3040,cycleDays:Number(T)/Number(D),synodicDays:Number(M)/Number(U),nextMonthDays:Number(80n*M-T)/Number(D)};
};
console.log(JSON.stringify(run(),null,2));
