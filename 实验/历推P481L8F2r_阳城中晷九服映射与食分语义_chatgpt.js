// P481L8F2r. Standalone V8 calculation. Original text transcription; modern tan diagnostic only.
function run(){
const Q=[115.20,114.35,111.90,108.05,103.20,97.30,91.30,85.30,79.40,74.55,70.70,68.25,67.40],L=[12.7150,12.2277,11.2182,9.7351,8.2106,6.7384,5.4319,4.3211,3.3047,2.5331,1.9576,1.603,1.4779],A=[0,10,25,45,70,100,135,175,220,270,325,385,450];
const deg=Q.map(x=>x-56.825),H=8,C=365.25;
const z=deg.map(d=>H*Math.tan(d*2*Math.PI/C));
const rows=deg.map((d,i)=>({i,d,shadow:L[i],geom:z[i],error:z[i]-L[i],inferredH:L[i]/Math.tan(d*2*Math.PI/C)}));
function inv(y){for(let i=0;i<12;i++)if(y<=L[i]&&y>=L[i+1])return {a:A[i]+(A[i+1]-A[i])*(L[i]-y)/(L[i]-L[i+1]),segment:i};return null;}
const cases=[-25,-23,-22,-21,-15,-10,-5,0,5,10,15].map(delta=>({delta,anchors:[0,6,12].map(i=>{let d=deg[i]+delta,shadow=H*Math.tan(d*2*Math.PI/C);return {d,shadow,match:inv(Math.abs(shadow)),sign:Math.sign(shadow)}})}));
const sourceReplay=L.map((v,i)=>inv(v).a===A[i]);if(sourceReplay.some(x=>!x))throw Error("table");
const zeroShift=deg.map((d,i)=>({d,a:inv(L[i]).a}));
// Shift of signed ancient-degree zenith distances, piecewise table only, never extrapolated.
function invDegree(d){for(let i=0;i<12;i++)if(d<=deg[i]&&d>=deg[i+1])return A[i]+(A[i+1]-A[i])*(deg[i]-d)/(deg[i]-deg[i+1]);return null;}
const signedShift=[-25,-23,-22,-21,-15,-10,-5,0,5,10,15].map(delta=>({delta,anchors:[0,6,12].map(i=>{let d=deg[i]+delta;return {d,sign:Math.sign(d),unsignedProxy:invDegree(Math.abs(d)),signedNorthOnly:invDegree(d)}})}));
// Text's sign convention a=W-E,b=E-S, subtract accumulated rate.
// Compare the sign-flipped positive-increment convention of F2q.
const rateSign=[];for(const [W,E,S] of [[0,135,450],[20,170,500],[100,100,100],[300,180,50]]){
let a=W-E,b=E-S,summer=(a+b)/12,total=(b-a)/6,d=total/6,winter=summer+d/2-total;
let n=W,nodes=[W];for(let i=0;i<12;i++){n-=winter+i*d;nodes.push(n);}
rateSign.push({anchors:[W,E,S],a,b,summer,total,d,winter,nodes,err:[nodes[6]-E,nodes[12]-S]});}
return {rows,mae:rows.reduce((s,x)=>s+Math.abs(x.error),0)/13,rawWinter:H*Math.tan((117.2-56.825)*2*Math.PI/C),correctedWinter:z[0],cases,sourceReplay,zeroShift,signedShift,rateSign};
}
console.log(JSON.stringify(run(),null,2));
