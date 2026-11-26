// P481L8F2ag: node this.js frozen-F2x.js; V8 core executed twice; standalone CLI NOT_RUN.
function travel(ctx){
const {U,S,Y,P,A,DAY,start,end,labels,K,num,mod,div}=ctx;const Q=365+(2153+299/300)/8400;
const R=[1012,1026,1042,1060,1078,1096,1115,1134,1153,1172,1191,1209,1223,1234,1234,1220,1203,1185,1167,1149,1131,1112,1093,1074,1056,1039,1024,1012];
const rate=t=>{let p=mod(t,A),half=p>=A/2n;return R[(half?14:0)+Math.min(13,Number(div(p-(half?A/2n:0n),DAY)))];};
const sun=t=>{let p=mod(t,Y),i=0;while(i<23&&p>=K[i+1])i++;return Number(div(t,Y)-div(start*P,Y))*Q+(i+Number(p-K[i])/Number(K[i+1]-K[i]))*Q/24;};
const anchors=[];for(let k=start;k<=end;k++)for(let q=0;q<(k===end?1:4);q++){let v=labels(k,q,false),t=k*P+BigInt(q)*P/4n,lambda=sun(v.dt)+(Number(k-start)*4+q)*Q/4;let f=num(v.f),dawn=num(v.L),r=rate(v.day*DAY),j=Number(v.day);anchors.push({k:String(k),q,j,f,dawn,r,lambda,morning:lambda+(dawn-f)*r/84,evening:lambda+(1-dawn-f)*r/84,t:String(t),dt:String(v.dt)});}
const modes=["instant","evening","morning","mixed"];const groups={};const samples=[];let maxSample=null;
const newStat=()=>({n:0,totalDays:0,minDays:99,maxDays:0,sumAbs:0,sumErr:0,maxAbs:0,sumAbsRate:0,maxRate:0,maxClosed:0,maxRounded:0,maxDistributed:0,sumAbsRounded:0,zeroRounded:0,negativeRates:0});
for(let i=0;i<anchors.length-1;i++){let a=anchors[i],b=anchors[i+1],n=b.j-a.j,rs=Array.from({length:n},(_,d)=>rate(BigInt(a.j+d)*DAY)),base=rs.reduce((a,b)=>a+b,0);
for(let m of modes){let field=m==="mixed"?(a.q<2?"evening":"morning"):m==="instant"?"lambda":m;let D=(b[field]-a[field])*84,E=D-base,c=E/n;let r=Math.round(c),q=Math.round(D)-base,lo=Math.floor(q/n),rem=q-lo*n;let spread=rs.map((v,j)=>v+lo+ +(Math.floor((j+1)*rem/n)>Math.floor(j*rem/n)));let closure=rs.reduce((s,v)=>s+v+c,0)-D,rounded=base+n*r-D,distributed=spread.reduce((a,b)=>a+b,0)-D;let g=groups[m]??=newStat();g.n++;g.totalDays+=n;g.minDays=Math.min(g.minDays,n);g.maxDays=Math.max(g.maxDays,n);g.sumAbs+=Math.abs(E/84);g.sumErr+=E/84;g.maxAbs=Math.max(g.maxAbs,Math.abs(E/84));g.sumAbsRate+=Math.abs(c);g.maxRate=Math.max(g.maxRate,Math.abs(c));g.maxClosed=Math.max(g.maxClosed,Math.abs(closure));g.maxRounded=Math.max(g.maxRounded,Math.abs(rounded));g.maxDistributed=Math.max(g.maxDistributed,Math.abs(distributed));g.sumAbsRounded+=Math.abs(rounded);g.zeroRounded+=+(base+n*r===Math.round(D));g.negativeRates+=spread.filter(v=>v<=0).length;
if(m==="mixed"){if(i<4)samples.push({k:a.k,q:a.q,n,field,D,base,E,c,rounded,distributed,rs,spread});if(!maxSample||Math.abs(E)>Math.abs(maxSample.E))maxSample={k:a.k,q:a.q,n,field,D,base,E,c,rs,spread};}
}}
for(let g of Object.values(groups)){g.mae=g.sumAbs/g.n;g.bias=g.sumErr/g.n;g.meanAbsRate=g.sumAbsRate/g.n;g.roundMAE=g.sumAbsRounded/g.n;}
const gaps={new:[],full:[]};for(let a of anchors)if(a.q===0||a.q===2)gaps[a.q===0?"new":"full"].push(a.evening-a.morning);
return {Q,quarter:Q/4,half:Q/2,threeQuarter:Q*3/4,anchors:anchors.length,groups,samples,maxSample,gap:Object.fromEntries(Object.entries(gaps).map(([k,v])=>[k,{n:v.length,min:Math.min(...v),max:Math.max(...v),mean:v.reduce((a,b)=>a+b,0)/v.length}]))};
}
function audit(source){const src=source.replace("return result;\n}",`result.travel=(${travel.toString()})({U,S,Y,P,A,DAY,start,end,labels,K,num,mod,div});return result;\n}`).replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);/,"return run();");const r=new Function(src)();if(r.travel.anchors!==3513||r.travel.groups.mixed.n!==3512||r.travel.groups.mixed.maxDistributed>.5||Math.abs(r.travel.groups.mixed.mae-1.2237692484672342)>1e-8)throw Error("regression");return r.travel;}
const fs=require('fs');console.log(JSON.stringify(audit(fs.readFileSync(process.argv[2],'utf8')),null,2));
