// GZ586: GZ531 C4 forward and analytical inverse, with explicit cross-frame red-axis candidate.
// No historical point is evaluated by the synthetic source QA.
export function solarFrameBridgeKernel(i){
 const {CA,CB,WA,WB,redA,redB,points}=i;
 const tol=1e-9,D=x=>x*(101-x)/1000;
 const validEdges=(a,c)=>Array.isArray(a)&&a.length>=2&&a[0]===0&&Math.abs(a.at(-1)-c)<tol&&a.every((x,j)=>Number.isFinite(x)&&(j===0||x>a[j-1]));
 if(![CA,CB,WA,WB].every(Number.isFinite)||CA<=0||CB<=0||Math.max(CA,CB)/8>=101||WA<0||WA>=CA||WB<0||WB>=CB||!validEdges(redA,CA)||!validEdges(redB,CB)||redA.length!==redB.length||redA.slice(0,-1).some((x,j)=>Math.abs(x-redB[j])>tol)||!Array.isArray(points)||points.some(x=>!Number.isFinite(x)||x<0||x>=CA))throw Error("BLOCKED common-red frame and points required");
 const make=(C,W)=>{
   const Q=C/4;
   const local=(x,inverse)=>{let j=Math.min(Math.floor(x/Q),3),u=x-j*Q,even=j%2===0,h=Q/2,s=even?-1:1;
     if(!inverse){let m=Math.min(u,Q-u);return j*Q+u+s*D(m)}
     // GZ531 inverse, rationalized to avoid subtraction cancellation.
     const first=u<=h+s*D(h),z=first?u:Q-u,minus=even===first;
     const m=minus?1000*z/(Math.sqrt(202050.25+1000*z)+449.5):1000*z/(550.5+Math.sqrt(303050.25-1000*z));
     return j*Q+(first?m:Q-m)
   };
   const lift=(x,inverse)=>{const k=Math.floor(x/C),u=x-k*C;return k*C+local(u,inverse)};
   const P0=W+lift(-W,false),F=x=>W+lift(x-W,false)-P0,inv=y=>W+lift(y+P0-W,true);
   return {F,inv,Q,W,P0,H:F(W)};
 };
 const A=make(CA,WA),B=make(CB,WB),last=redA.at(-2);
 const L=(x,c,d)=>x<=last?x:last+(x-last)*(d-last)/(c-last);
 const forward=y=>B.F(L(A.inv(y),CA,CB)),back=y=>A.F(L(B.inv(y),CB,CA));
 const ea=redA.map(A.F),eb=redB.map(B.F);
 // Compare only to frozen stored tables; these are boundary contract checks, not regenerated annual ephemerides.
 if(i.savedA&&(!validEdges(i.savedA,CA)||i.savedA.length!==ea.length||ea.some((x,j)=>Math.abs(x-i.savedA[j])>tol)))throw Error("BLOCKED source A boundary contract mismatch");
 if(i.savedB&&(!validEdges(i.savedB,CB)||i.savedB.length!==eb.length||eb.some((x,j)=>Math.abs(x-i.savedB[j])>tol)))throw Error("BLOCKED source B boundary contract mismatch");
 const edgeResidual=ea.map((x,j)=>forward(x)-eb[j]),globalEdgeResidual=ea.map((x,j)=>x*CB/CA-eb[j]);
 const maxabs=a=>Math.max(...a.map(Math.abs)),locate=(x,e)=>{const j=e.findIndex((v,k)=>k>0&&x<v)-1;return {index:j,within:j<0?null:x-e[j]}};
 const rows=points.map(S=>{const r=A.inv(S),red=L(r,CA,CB),target=B.F(red),global=S*CB/CA,restored=back(target);
  return {source:S,redA:r,redB:red,target,globalControl:global,bridgeMinusGlobal:target-global,roundTripError:restored-S,sourceHost:locate(S,i.savedA||ea),targetHost:locate(target,i.savedB||eb),globalHost:locate(global,i.savedB||eb)}
 });
 const qCuts=(m,C)=>Array.from({length:8},(_,j)=>((m.W+j*m.Q/2)%C+C)%C);
 const branchResiduals=[...qCuts(A,CA).map(x=>A.inv(A.F(x))-x),...qCuts(B,CB).map(x=>B.inv(B.F(x))-x)];
 const boundaryMax=maxabs(edgeResidual),branchMax=maxabs(branchResiduals),roundTripMax=maxabs(rows.map(x=>x.roundTripError));
 if(boundaryMax>tol||branchMax>tol||roundTripMax>tol||rows.some(x=>x.sourceHost.index!==x.targetHost.index))throw Error("BLOCKED bridge boundary/round-trip contract");
 return {scope:"CONDITIONAL_SHARED_RED_CONTINUOUS_FRAMES_ONLY",CA,CB,WA,WB,QA:A.Q,QB:B.Q,projectionZeroA:A.P0,projectionZeroB:B.P0,winterA:A.H,winterB:B.H,lastRedBoundary:last,tailSlope:(CB-last)/(CA-last),boundaryMax,branchMax,roundTripMax,globalBoundaryMax:maxabs(globalEdgeResidual),boundaryResiduals:edgeResidual,globalBoundaryResiduals:globalEdgeResidual,rows};
}
export function jiyuanSolarFrameBridgeContract(i){
 const expected={"frame":"jiyuan.S79.continuous.exact_to_C0.shared_red_conditional","year":1135,"resultKey":"b54c96602214e72696805f3d5746d82bd8301a246e95f03e25916d9521678e23","resultBlob":"54eebee7a4fa0286de8d51a042c60ef0f6b2e91c","hostBlob":"0f550ad7e174866d7b0cdc51df40a572055d9e62","sourceModelBlob":"48a120009c145eea5a95273f73d4c1257ec5b712","civilSourceBlob":"e04ac599b93872fc63a5e9ddf4b037a10799c493","eventRows":[0,1,2,3],"mode":"common_red_piecewise_last_host_vs_global_angle_control","printedTablePolicy":"BLOCKED_UNPROVEN_HISTORICAL_PARTITION"};
 if(!i||Object.keys(i).length!==Object.keys(expected).length||Object.entries(expected).some(([k,v])=>JSON.stringify(i[k])!==JSON.stringify(v)))throw Error("BLOCKED exact frozen bridge source contract");
 // Stored GZ585 angle strings and GZ448 widths are frozen inputs, part of this helper's hashed implementation.
 const data={"exactCycle":"213018017/583200","printedCycle":365.2572,"printedWinter":2.311256790123423,"exactWinterAnchor":"708520180078249/340122240000000","exactEdges":["0/1","3910576241220649/170061120000000","5083878879343249/170061120000000","6939914874616249/170061120000000","170304739139143740841/3401222400000000000","224856372635673420841/3401222400000000000","286566371846576940841/3401222400000000000","319094218455939199159/3401222400000000000","379913704031426959159/3401222400000000000","422982839116436239159/3401222400000000000","475441762900697839159/3401222400000000000","42763107571028905057/283435200000000000","47428022587013725057/283435200000000000","47560722027613285057/283435200000000000","50314673514604045057/283435200000000000","176959669202440249829/850305600000000000","178983682907446849829/850305600000000000","190305748442483149829/850305600000000000","784101328796410419041/3401222400000000000","844664915733075579041/3401222400000000000","912790726653798579041/3401222400000000000","325314853950921813653/1133740800000000000","339858397918767573653/1133740800000000000","350846195467982013653/1133740800000000000","69254819057381386249/212576400000000000","70454364714357466249/212576400000000000","71742275459331466249/212576400000000000","75604692113501386249/212576400000000000","213018017/583200"],"continuousWidths":[22.99512097639361,6.899299276543211,10.91393422222222,9.26326904791074,16.038830939506177,18.1434758691358,9.56357495309355,17.881655774074076,12.66284056296297,15.423550703703725,11.088816330011952,16.458489159259273,0.46818265679013393,9.716335792592588,30.595644910956565,2.380336716049385,13.315289438271606,6.726503300079145,17.806417490740728,20.029801620370392,18.567981722218462,12.827926962962977,9.69163120061728,16.328987931558117,5.642891953086462,6.0585782098765435,18.169545886419712,9.598286392592627],"points":[{"index":0,"annual":false,"angle":"3176832128788971974928864252979/17429782079610000000000000000","lodge":"井"},{"index":0,"annual":true,"angle":"180452649204634756712463147204217383926839/990058473376077991680000000000000000000","lodge":"井"},{"index":1,"annual":false,"angle":"3176731445809657995625413548197/17429782079610000000000000000","lodge":"井"},{"index":1,"annual":true,"angle":"180446930140773874292050779497105329910839/990058473376077991680000000000000000000","lodge":"井"}],"redWidths":[25,7.25,11.25,9.2572,15.5,17,8.75,16.5,12,15,11.25,17.25,0.5,10.5,33.25,2.5,13.75,6.75,17.25,18.75,17,12,9.25,16,5.75,6.25,19.25,10.5]};
 const n=s=>{const [a,b]=s.split("/");return Number(a)/Number(b)},CA=n(data.exactCycle),CB=data.printedCycle;
 const a=28613460n+BigInt(i.year)-1100n,mod=(x,c)=>(x%c+c)%c;
 const WA=Number(mod(101n*291600n+mod(-a*7937n,213018017n),213018017n))/583200,WB=data.printedWinter;
 const cum=a=>a.reduce((e,x)=>[...e,e.at(-1)+x],[0]),redB=cum(data.redWidths),redA=redB.slice();redA[redA.length-1]=CA;redB[redB.length-1]=CB;
 const result=solarFrameBridgeKernel({CA,CB,WA,WB,redA,redB,points:data.points.map(x=>n(x.angle)),savedA:data.exactEdges.map(n),savedB:cum(data.continuousWidths)});
 if(Math.abs(result.winterA-n(data.exactWinterAnchor))>1e-9||result.rows.some((x,j)=>x.sourceHost.index!==14||data.points[j].lodge!=="井"))throw Error("BLOCKED stored GZ585 zero or host mismatch");
 return {...result,sourcePins:{resultKey:i.resultKey,resultBlob:i.resultBlob,hostBlob:i.hostBlob,sourceModelBlob:i.sourceModelBlob,civilSourceBlob:i.civilSourceBlob},rows:result.rows.map((x,j)=>({...x,rateIndex:data.points[j].index,annualRateAllocation:data.points[j].annual,sourceAngleRational:data.points[j].angle})),printedHistoricalTable:{status:i.printedTablePolicy},limitations:"binary64 conditional common-red candidate; no historical printed-table coordinates, original integer rounding, independent observation or nine roads"};
}
export function solarFrameBridgeSourceChecks(){
 const i={CA:360,CB:359.9,WA:2,WB:2.1,redA:[0,10,100,200,350,360],redB:[0,10,100,200,350,359.9],points:[0,1,50,155,200,349,350,359.99]};
 const v=solarFrameBridgeKernel(i),same=solarFrameBridgeKernel({...i,CB:360,WB:2,redB:i.redA}),reverse=solarFrameBridgeKernel({...i,CA:i.CB,CB:i.CA,WA:i.WB,WB:i.WA,redA:i.redB,redB:i.redA,points:v.rows.map(x=>x.target)});
 const checks={boundary:v.boundaryMax<1e-9,branchCuts:v.branchMax<1e-9,roundtrip:v.roundTripMax<1e-9,identity:same.rows.every(x=>Math.abs(x.target-x.source)<1e-9),reversed:reverse.rows.every((x,j)=>Math.abs(x.target-i.points[j])<1e-9),redIdentity:v.rows.filter(x=>x.redA<350).every(x=>x.redA===x.redB),tail:v.rows.some(x=>x.redA>350&&x.redA!==x.redB),host:v.rows.every(x=>x.sourceHost.index===x.targetHost.index),globalNegative:v.globalBoundaryMax>1e-3,zero:Math.abs(v.rows[0].target)<1e-9};
 for(const [k,p] of Object.entries({badPoints:{points:[360]},badRed:{redB:[0,11,100,200,350,359.9]},badCycle:{CB:0},badSaved:{savedA:[0,360]}})){try{solarFrameBridgeKernel({...i,...p});checks[k]=false}catch{checks[k]=true}}
 try{jiyuanSolarFrameBridgeContract({});checks.frozenInput=false}catch{checks.frozenInput=true}
 return {scope:"synthetic source QA only",checks,diagnostics:{boundaryMax:v.boundaryMax,branchMax:v.branchMax,roundTripMax:v.roundTripMax,globalBoundaryMax:v.globalBoundaryMax}};
}
