// P345 numerical core executed in V8; saved consolidation not separately run.
const rad=Math.PI/180;
const B=[[0,0],[30,4],[60,15],[90,29],[120,45],[150,56],[180,60],[210,56],[240,45],[270,29],[300,15],[330,4]];
// B(0) conditional; E1(90) provisional single scan transcription.
const e=Math.tan((5+5/60)*rad);
const d=(m,e)=>Math.sqrt(1+e*e+2*e*Math.cos(m*rad));
const f=(m,e)=>60*(1+e-d(m,e))/(2*e);
const models={cos:m=>30*(1-Math.cos(m*rad)),distance:m=>f(m,e),half:m=>f(m,e/2),inverse:m=>60*(1/d(m,e)-1/(1+e))/(1/(1-e)-1/(1+e))};
const stats=fn=>{const a=B.map(([m,b])=>[m,b,fn(m),Math.round(fn(m))-b]);return {rows:a,mae:a.reduce((s,x)=>s+Math.abs(x[2]-x[1]),0)/a.length,pass:a.filter(x=>x[3]===0).length,max:Math.max(...a.map(x=>Math.abs(x[2]-x[1])))}};
for(const [k,fn] of Object.entries(models))console.log(k,stats(fn));
let lo=null,hi=null;
for(let i=1;i<=200000;i++){let v=i/1e6;if(B.every(([m,b])=>Math.abs(f(m,v)-b)<=.5+1e-9)){lo??=v;hi=v}}
const eq=e/Math.sqrt(4+e*e);
function equantRaw(m){let a=m*rad,t=-eq*Math.cos(a)+Math.sqrt(1-eq*eq*Math.sin(a)**2);return 60*(1+eq-Math.hypot(t*Math.cos(a)+2*eq,t*Math.sin(a)))/(2*eq)}
console.log({lo,hi,e,half:e/2,eq,equantRaw:stats(equantRaw)});
// equantRaw indexes uncorrected M; historical B lookup indexes M-prime, so this is not a complete equant-model test.
