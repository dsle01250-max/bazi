function run(){
const d=Math.PI/180,R=180/Math.PI,wrap=x=>((x%360)+360)%360;
const stars={Alioth:[193.51,55.96],Mizar:[200.98,54.92],Alkaid:[206.89,49.31],Xuange:[(14+16/60+23.018408/3600)*15,46+5/60+17.89546/3600],Seginus:[(14+32/60+4.6718/3600)*15,38+18/60+29.7043/3600],Arcturus:[(14+15/60+39.67207/3600)*15,19+10/60+56.673/3600]};
const v=([a,b])=>[Math.cos(b*d)*Math.cos(a*d),Math.cos(b*d)*Math.sin(a*d),Math.sin(b*d)];
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],unit=a=>a.map(x=>x/Math.hypot(...a)),clamp=x=>Math.max(-1,Math.min(1,x));
const V=Object.fromEntries(Object.entries(stars).map(([k,x])=>[k,v(x)]));
const chain=["Alkaid","Xuange","Seginus","Arcturus"];
const gaps=chain.slice(1).map((k,i)=>({pair:[chain[i],k],distance:Math.acos(clamp(dot(V[chain[i]],V[k])))*R}));
const arcs=["Mizar","Alioth"].map(start=>{let a=V[start],b=V.Alkaid,n=unit(cross(a,b)),t=unit(cross(n,b));return {start,end:"Alkaid",targets:chain.slice(1).map(k=>({k,crossTrack:Math.asin(clamp(dot(n,V[k])))*R,along:Math.atan2(dot(t,V[k]),dot(b,V[k]))*R}))}});
const bin=x=>Math.floor(wrap(x+15)/30);
const phases=chain.slice(1).map(k=>{let offset=stars[k][0]-stars.Alkaid[0];let rows=Array.from({length:3600},(_,i)=>{let a=(i+.5)/10;return [bin(a),bin(a+offset)]});let counts=Array.from({length:12},(_,s)=>rows.filter(([a,b])=>a===(b+s)%12).length);return {k,raDifference:offset,polarDistance:90-stars[k][1],same:counts[0],best:Math.max(...counts),bestShift:counts.indexOf(Math.max(...counts))}});
const checks={outwardPolar:chain.every((k,i)=>i===0||stars[k][1]<stars[chain[i-1]][1]),nonCollinear:arcs.every(a=>a.targets.every(x=>Math.abs(x.crossTrack)>0.1)),forward:arcs.every(a=>a.targets.every(x=>x.along>0)),arcOrder:arcs.every(a=>a.targets.every((x,i)=>i===0||x.along>a.targets[i-1].along)),allPolarOffsetsNonzero:phases.every(x=>Math.abs(x.raDifference)>0.1),noneExact:phases.every(x=>x.best<3600),nearestShiftZero:phases.every(x=>x.bestShift===0)};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,arcs,phases}));
return {scope:"J2000 fixed stellar geometry, not historical date reconstruction; 0.1-degree conditional phase grid",stars,chain,gaps,arcs,phases,checks};
}
console.log(JSON.stringify(run(),null,2));
