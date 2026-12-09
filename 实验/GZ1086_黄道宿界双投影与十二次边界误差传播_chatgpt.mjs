function run(){
const names="角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危 室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸".split(" ");
const native=[12.87,9.56,16.40,5.48,6.27,17.95,9.59,23.47,6.90,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.50,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75];
const p=[-.03,.17,.07,-.02,.02,.04,-.07,-.07,-.10,.01,-.03,0,.10,-.13,.17,.10,-.14,-.10,-.11,-.07,.03,-.33,.11,.02,-.04,.06,.18,.16];
const t=[-2.07,1.20,1.71,-.55,2.21,-2.62,-.56,.75,.90,.73,1.10,4.49,-2.42,2.28,-4.34,.81,-3.16,-1.92,-1.12,-1.31,2.84,-.14,2.55,4.23,2.22,.58,-2.89,-5.49];
const tang=[13,9.5,15.75,5,4.75,17,10.25,23.5,7.5,11.25,10,17.75,17.25,9.75,17.5,12.75,14.75,11,16.25,1,9.25,30,2.75,14.25,6.75,18.75,19.25,18.75];
const tp=[-.08,.21,.44,.51,.83,1.47,-.57,.39,-.54,-.14,-.99,-1.70,.78,-.63,.35,-.47,1.08,.27,.75,-.54,-.12,.70,.06,-.88,-.41,-1.23,.48,-.01];
const tt=[-2.20,1.26,2.35,-.07,3.73,-1.67,-1.24,.73,.30,.60,.11,2.70,-1.36,1.90,-4.01,.43,-2.11,-1.86,-.85,-2.27,3.86,.91,1.92,2.99,1.78,-.30,-2.12,-5.53];
const sum=a=>a.reduce((s,x)=>s+x,0), rmse=a=>Math.sqrt(sum(a.map(x=>x*x))/a.length),cum=a=>a.map((x,i)=>sum(a.slice(0,i)));
const boundaries=[["卯","氐",1.1452],["寅","尾",3.0115],["丑","斗",3.7685],["子","女",2.0638],["亥","危",12.6491],["戌","奎",1.7363],["酉","胃",3.7456],["申","毕",6.8805],["未","井",8.3494],["午","柳",3.8680],["巳","张",15.2606],["辰","轸",10.0797]];
const C=cum(native);
const comps=[["projection",p],["trueLongitude",t]].map(([model,e])=>{
 const ec=cum(e);const width=native.map((w,i)=>w+e[i]);
 const rows=boundaries.map(([branch,host,u])=>{let i=names.indexOf(host);return {branch,host,u,native:C[i]+u,fixedOffsetShift:ec[i],fractionShift:ec[i]+u/native[i]*e[i]}});
 const stats=key=>{let vals=rows.map(x=>x[key]),lo=Math.min(...vals),hi=Math.max(...vals);return {lo,hi,minimax:(hi-lo)/2,bestCommonShift:(lo+hi)/2,rmse:rmse(vals)}};
 return {model,closureResidual:sum(e),rmse:rmse(e),negativeWidths:width.map((w,i)=>({name:names[i],w})).filter(x=>x.w<=0),rows,statsFixed:stats("fixedOffsetShift"),statsFraction:stats("fractionShift"),boundaryOrder:rows.every((x,i)=>i===0||x.native+x.fractionShift>rows[i-1].native+rows[i-1].fractionShift)};
});
const checks={nativeTotal:Math.abs(sum(native)-365.2575)<1e-8,nativeBoundaryHosts:boundaries.every(([,h,u])=>u>0&&u<native[names.indexOf(h)]),roundedClosure:comps.every(x=>Math.abs(x.closureResidual)<.15),projectedBetter:comps[0].rmse<comps[1].rmse,bothReverseZui:comps.every(x=>x.negativeWidths.some(y=>y.name==="觜")),trueLargerMinimax:comps[1].statsFraction.minimax>comps[0].statsFraction.minimax,boundaryOrder:comps.every(x=>x.boundaryOrder),tangBoth: tang[19]+tp[19]>0&&tang[19]+tt[19]<0};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
return {names,native,p,t,tang,tp,tt,boundaries,comps,tangStats:{sum:sum(tang),projectionResidual:sum(tp),trueResidual:sum(tt),rmseProjection:rmse(tp),rmseTrue:rmse(tt),negativeProjection:tang.map((x,i)=>({name:names[i],w:x+tp[i]})).filter(x=>x.w<=0),negativeTrue:tang.map((x,i)=>({name:names[i],w:x+tt[i]})).filter(x=>x.w<=0)},checks,scope:"published rounded third-party residual reuse; same corner anchor assumed; signed widths retained, local offset or local fraction only conditional, no actual historical year or crossing computed"};
}
console.log(JSON.stringify(run(),null,2));
