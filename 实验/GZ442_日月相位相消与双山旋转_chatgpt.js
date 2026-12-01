// GZ442: ideal phase cancellation, frozen spherical geometry and typed rotations; not a historical ephemeris or proof of transmission.
function run(){
 const R=n=>Array.from({length:n},(_,i)=>i),mod=(x,n=12)=>(x%n+n)%n,err=(a,b,n=360)=>mod(a-b+n/2,n)-n/2,rad=x=>x*Math.PI/180,deg=x=>x*180/Math.PI,eps=rad(23.4393),round=x=>+x.toFixed(6);
 let rows=[];for(let s=0;s<12;s++)for(let k=0;k<12;k++)for(let h=0;h<12;h++){let moon=mod(s-k),M=mod(s+3-h),fixed=mod(moon+9-h),rise=mod(moon+3+k-h),set=mod(moon+9+k-h);rows.push({s,k,h,M,moon,fixed,rise,set,deltaFixed:mod(fixed-M),deltaRise:mod(rise-M),deltaSet:mod(set-M)})}
 const eq=(l,b)=>{let L=rad(l),B=rad(b),x=Math.cos(B)*Math.cos(L),y=Math.cos(B)*Math.sin(L)*Math.cos(eps)-Math.sin(B)*Math.sin(eps),z=Math.cos(B)*Math.sin(L)*Math.sin(eps)+Math.sin(B)*Math.cos(eps);return [mod(deg(Math.atan2(y,x)),360),Math.asin(z)]};
 const asc=(p,theta)=>{let t=rad(theta),a=Math.atan2(-Math.cos(t),Math.sin(t)*Math.cos(eps)+Math.tan(rad(p))*Math.sin(eps));if(-Math.sin(t)*Math.cos(a)+Math.cos(t)*Math.cos(eps)*Math.sin(a)<0)a+=Math.PI;return mod(deg(a),360)};
 const geo=[];for(let phi of [0,20,40,55])for(let l of R(12).map(i=>i*30))for(let b of [-5,0,5]){let [a,d]=eq(l,b),H=deg(Math.acos(-Math.tan(rad(phi))*Math.tan(d))),east=asc(phi,a-H),west=mod(asc(phi,a+H)+180,360);geo.push({phi,l,b,east:round(east),west:round(west),eastErr:round(err(east,l)),westErr:round(err(west,l))})}
 const metrics=a=>({n:a.length,eastMAE:round(a.reduce((s,x)=>s+Math.abs(x.eastErr),0)/a.length),eastMax:round(Math.max(...a.map(x=>Math.abs(x.eastErr)))),westMAE:round(a.reduce((s,x)=>s+Math.abs(x.westErr),0)/a.length),westMax:round(Math.max(...a.map(x=>Math.abs(x.westErr))))});
 const phaseGroups=[["合照",[1], [0]],["对照",[15],[180]],["三方",[10,20],[120,240]],["支干夹",[5,6,25,26],[60,300]],["贴身夹",[2,3,28,29],[30,330]]];
 const phase=phaseGroups.map(([name,ds,targets])=>({name,days:ds,targets,offsets:[0,0.5,1].map(a=>({a,errors:ds.map(d=>Math.min(...targets.map(t=>Math.abs(err(12*(d-1+a),t)))))}))}));
 const mountains="子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬";
 const daily=R(24).map(t=>mountains[mod(t-6,24)]),annual=R(24).map(q=>mountains[mod(20-q,24)]),joint=R(24).flatMap(q=>R(24).map(t=>({q,t,A:mod(20-q,24),D:mod(t-6,24),combined:mod(20-q+t-6,24)})));
 const out={discrete:{n:rows.length,riseEqual:rows.filter(x=>x.rise===x.M).length,setOpposite:rows.filter(x=>x.deltaSet===6).length,fixedEqual:rows.filter(x=>x.deltaFixed===0).length,fixedOpposite:rows.filter(x=>x.deltaFixed===6).length,fixedDeltas:new Set(rows.map(x=>x.deltaFixed)).size},geo:{zero:metrics(geo.filter(x=>x.b===0)),nonzero:metrics(geo.filter(x=>x.b!==0)),byLat:[0,20,40,55].map(phi=>({phi,...metrics(geo.filter(x=>x.phi===phi&&x.b!==0))}))},phase,daily:{sequence:daily,annual,keys:new Set(joint.map(x=>`${x.A}/${x.D}`)).size,combinedKeys:new Set(joint.map(x=>x.combined)).size,combinedMultiplicity:R(24).map(i=>joint.filter(x=>x.combined===i).length),same:joint.filter(x=>x.A===x.D).length},rows,geometry:geo};
 if(out.discrete.riseEqual!==1728||out.discrete.setOpposite!==1728||out.discrete.fixedEqual!==144||out.geo.zero.eastMax!==0||out.geo.zero.westMax!==0||out.daily.keys!==576||!out.daily.combinedMultiplicity.every(x=>x===24)||daily.slice(6,10).join("")!=="子癸丑艮")throw Error("regression");
 return out;
}
console.log(JSON.stringify(run(),null,2));
