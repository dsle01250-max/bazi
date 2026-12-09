function run(){
const k=360/365.25,r=Math.PI/180,d=1/r,eps=[22,23.44,24,25];
const raw={X:{u:1,q:32.5,w:53.5},Z:{u:2.5,q:40.75,w:57.08},T:{u:.75,q:28.75,w:71},G:{u:8,q:38,w:49},A:{u:2.5,q:58,w:34.25}};
const pairs=[["X","Z"],["X","T"],["G","A"]];
const E=(a,e)=>Math.atan(Math.tan(e*r)*Math.sin(a*r))*d;
const calc=(a,b,e)=>{const da=(a.u-b.u)*k,obs=((b.q-a.q)-(a.w-b.w))*k,bound=Math.tan(e*r)*Math.abs(da),n=3600,vals=Array.from({length:n},(_,i)=>E(i/10+da,e)-E(i/10,e));return {da,obs,bound,min:Math.min(...vals),max:Math.max(...vals),minimumResidualLowerBound:Math.max(0,Math.abs(obs)-bound)}};
const variants={raw,corrected:{...raw,X:{...raw.X,w:63.5},G:{...raw.G,q:48}}};
const results=Object.entries(variants).map(([variant,data])=>({variant,rows:pairs.map(([x,y])=>({pair:x+y,byEps:eps.map(e=>({eps:e,...calc(data[x],data[y],e)}))}))}));
const sensitivity=[57,57.08,57.25,58].map(w=>({w,raw:calc(raw.X,{...raw.Z,w},25),corrected:calc(variants.corrected.X,{...raw.Z,w},25)}));
const exactRange={lo:raw.Z.w+raw.Z.q-raw.X.q-Math.tan(25*r)*Math.abs(raw.X.u-raw.Z.u),hi:raw.Z.w+raw.Z.q-raw.X.q+Math.tan(25*r)*Math.abs(raw.X.u-raw.Z.u)};
const checks={allRawImpossible:results[0].rows.every(x=>x.byEps.every(z=>z.minimumResidualLowerBound>0)),allCorrectedStillImpossible:results[1].rows.every(x=>x.byEps.every(z=>z.minimumResidualLowerBound>0)),correctionImproves:results[1].rows.every((x,i)=>x.byEps.every((z,j)=>z.minimumResidualLowerBound<results[0].rows[i].byEps[j].minimumResidualLowerBound)),boundVerified:results.every(a=>a.rows.every(b=>b.byEps.every(z=>Math.max(Math.abs(z.min),Math.abs(z.max))<=z.bound+1e-9))),rawSensitive:sensitivity.every(x=>x.raw.minimumResidualLowerBound>10),correctedSensitive:sensitivity.every(x=>x.corrected.minimumResidualLowerBound>0),noForcedEmendation:63.5<exactRange.lo};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,results,sensitivity,exactRange}));
return {raw,variants,eps,k,results,sensitivity,exactRange,checks,scope:"same mansion same epoch, conditional ancient 365.25 unit, fraction qiang 57.08 external table convention and sensitivity, no exact historical dating"};
}
console.log(JSON.stringify(run(),null,2));
