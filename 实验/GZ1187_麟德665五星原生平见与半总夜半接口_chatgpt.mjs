function calc(){
 const D=1340n,H=670n,N=269881n,Y=489428n,M=39571n,A=N*Y,Q=A/M*M,T=Q-Q%D,scale=200n;
 const gas=Number(Y)/Number(D)/24,winter=Number(A-T)/Number(D);
 const specs=[["木",106896690n,4806345n,398,1163.45],["火",209016120n,19418060n,779,1220.60],["土",101324658n,4566329n,378,103.29],["金",156489818n,11244909n,583,1229.09],["水",31055732n,4539866n,115,1178.66]];
 const day=x=>Number(x)/Number(D*scale),mod=(a,b)=>(a%b+b)%b;
 const rows=specs.map(([n,p,F,d,r])=>{const rem=mod(T*scale-F,p),v=p-rem;return {n,p:Number(p)/200,offset:Number(F)/200,period:day(p),meanFromMoon:day(v),fromWinter:day(v)-winter,previousFromWinter:day(v-p)-winter,terminal:d+r/1340,phase:n==="金"||n==="水"?"夕":"晨",meanNumerator:String(v)}});
 const goldBad=156889818n,goldF=11244909n,goldBadMean=day(goldBad-mod(T*scale-goldF,goldBad));
 const s=rows[2],elapsed=Math.floor(s.fromWinter),sCommon=s.meanFromMoon-4-elapsed*89/670;
 const sLocal=sCommon-winter,lo=sCommon-1340/1340,hi=sCommon-722/1340;
 const rate= (7*670+290)/83 + (83-1)*.5/2;
 const next=Math.floor(lo)+1;
 const shift=[(next-hi)*rate/670,(next-lo)*rate/670];
 const water=rows[4],wm=water.meanFromMoon,waterMorning=wm+52;
 const wlo=wm-1340/1340,whi=wm-722/1340,wnext=Math.floor(wlo)+1;
 const checks={meanMoon:T%D===0n,moonRemainder:Q-T===382n,winterRemainder:A%D===568n,terminalClosure:rows.every(r=>Math.abs(r.period-r.terminal)<1e-10),goldVariant:goldBad-specs[3][1]===400000n,halfTotal:H*2n===D,saturnSeason:Math.floor(s.fromWinter/gas)===1&&Math.floor(sLocal/gas)===1,saturnMidnight:Math.floor(hi)+1===next,saturnInitialRate:rate===80.5,waterSeason:Math.floor(water.fromWinter/gas)===1,waterMidnight:Math.floor(whi)+1===wnext,waterCycle:Math.abs(water.period-52-(63+1178.66/1340))<1e-10,saturnShiftPositive:shift[0]>0&&shift[1]<rate/670};
 if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
 return {scope:"665 Linde native mean events relative to mean new moon midnight; total rate odd denominator 100 (half odd /200); no absolute date assigned; Saturn seasonal direction inferred from endpoint, solar message bracket assumes monotonic adjacent table, no exact solar table or lunar trajectory; midnight relative displacement only",N:String(N),A:String(A),winterDay:String(A/D),winterRemainder:String(A%D),meanMonth:String(A/M),meanMoonQ:String(Q),T:String(T),meanMoonDay:String(T/D),meanMoonRemainder:String(Q%D),winterFromMoon:winter,rows,goldBad:{rate:Number(goldBad)/200,period:day(goldBad),meanFromMoon:goldBadMean,deltaFromMain:goldBadMean-rows[3].meanFromMoon},saturn:{elapsed,commonFromMoon:sCommon,commonFromWinter:sLocal,conditionalFixedRange:[lo,hi],firstMidnight:next,initialRate:rate,shiftDegrees:shift,relativePosition:"S(t)-17 + shift"},mercury:{commonFromMoon:wm,conditionalFixedRange:[wlo,whi],firstMidnight:wnext,nextMorningMean:waterMorning,nextMorningFromWinter:waterMorning-winter,rate:"blocked: first-stage duration adjustment and rounding"},checks};
}
console.log(JSON.stringify(calc(),null,2));
