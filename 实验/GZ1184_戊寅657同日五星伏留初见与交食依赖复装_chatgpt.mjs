import {readFileSync} from 'node:fs';
function solve(x){
 const A=BigInt(x.S),D=9464n,Y=3456675n,C2=6913691n,W=BigInt(x.phase2),target=BigInt(x.correctedUnits);
 const names=["木","火","土","金","水"],periods=[3775023n,7381223n,3578246n,5526200n,1096683n];
 const day=n=>Number(n)/Number(D),mod=(a,b)=>(a%b+b)%b,q=x.q;
 const get=(p,k=0)=>p-mod(A,p)+BigInt(k)*p;
 const mean=periods.map((p,i)=>({name:names[i],P:String(p),period:day(p),next:day(get(p)),prev:day(get(p,-1))}));
 const bounds=(t,origin)=>Math.floor(day(t)-origin+1e-10);
 const j0=get(periods[0]),j1=j0+BigInt(-5411+120*bounds(j0,0))*14n;
 const s0=get(periods[2],-1),sl=s0+Y,s1=s0+BigInt(6002-133*bounds(sl,17*q))*14n;
 const mars0=get(periods[1],-1),marsLocal=mars0+2n*Y,mars1=mars0+BigInt(19392-213*bounds(marsLocal,9*q))*14n;
 const v0=get(periods[3],-1),v1=v0-3n*D,ve0=v0+periods[3]-256n*D,ve1=ve0+BigInt(100*bounds(ve0,12*q))*14n;
 const marsNext=get(periods[1]),marsNext1=marsNext+BigInt(19392-213*bounds(marsNext,9*q))*14n;
 const phase=(t,off,delta)=>Number(mod(W+2n*t+2n*D*BigInt(off)+28n*BigInt(delta),C2))/Number(2n*D);
 const jdelta=19*676+209,sd=7*676+248-(6*676+44),jAge=day(target-j1),sAge=day(target-s1),mAge=day(target-mars1),vAge=day(target-v1);
 const mj=phase(j1,-14,jdelta),ms=phase(s1,-17,sd);
 const maxMarsVisible=177+60+13+60+(12+626/676+3/9464)+20+60+267,maxVenusVisible=10+9+40+21+170;
 const marsGap=day(marsNext1-target),venusGap=day(ve1-target);
 const check={woodFirstHold:jAge>=114&&jAge<140,earthSecondHold:sAge>=221&&sAge<258,woodRate:114*(171+58)/2===jdelta,earthRate:83*60===7*676+248,earthRetro:100*41===6*676+44,marsPriorSeason:Math.floor(day(marsLocal)/q)===9,marsCorrectedSeason:Math.floor(day(mars1+2n*Y)/q)===10,marsBound:mAge>maxMarsVisible+2&&marsGap>0,venusBound:vAge>maxVenusVisible+2&&venusGap>0,venusPrevSeason:Math.floor(day(v0+Y)/q)===17,venusNextEveningSeason:Math.floor(day(ve0)/q)===15,marsBelow40:marsGap+1<40,venusAbove22:venusGap-1>22,waterReuse:Number(x.initial2)/18928===x.initialPhase};
 if(!Object.values(check).every(Boolean))throw Error(JSON.stringify(check));
 return {scope:"conditional Wuyin continuous event model; floor elapsed days for seasonal per-day corrections, inclusive counting unresolved; Mars/Venus visibility bounds not full daily ephemerides; no original mansion labels or modern inputs",mean,target:day(target),rows:[{name:"木",mean:day(j0),corrected:day(j1),age:jAge,state:"first hold",phase:mj,delta:jdelta/676},{name:"火",mean:day(mars0),corrected:day(mars1),age:mAge,state:"hidden (conditional upper-bound)",phase:null,maxVisible:maxMarsVisible,nextMean:day(marsNext),nextCorrected:day(marsNext1),nextGap:marsGap},{name:"土",mean:day(s0),corrected:day(s1),age:sAge,state:"second hold",phase:ms,delta:sd/676},{name:"金",mean:day(v0),corrected:day(v1),age:vAge,state:"morning hidden (conditional upper-bound)",phase:null,maxVisible:maxVenusVisible,nextMean:day(ve0),nextCorrected:day(ve1),nextGap:venusGap},{name:"水",mean:x.meanEvening,corrected:x.t1,age:0,state:"evening initial",phase:x.initialPhase}],check,gate:{mars40:false,venusMorningHidden22:true,scope:"date-only conditional input predicate; not eclipse claim or completed eclipse algorithm"}};
}
console.log(JSON.stringify(solve(JSON.parse(readFileSync(process.argv[2]||"原始证据/GZ1182_戊寅657辰星晨夕平见定见及初见连续宿度复装实际输出_chatgpt.json",'utf8'))),null,2));
