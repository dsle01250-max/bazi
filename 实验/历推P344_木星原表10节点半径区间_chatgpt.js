// P344 core executed in V8; saved file not independently rerun.
// Transcription is provisional, from scanned pages 18/26, not a critical edition.
const train=[[1,9],[181,13]],hold=[[2,18],[3,28],[4,37],[5,46],[182,25],[183,38],[184,51],[185,64]];
const rad=Math.PI/180;
const q=(a,r)=>Math.abs(Math.atan2(r*Math.sin(a*rad),1+r*Math.cos(a*rad))/rad*60);
const inv=(a,m)=>{let A=a*rad,Q=Math.sign(Math.sin(A))*m/60*rad;return Math.sin(Q)/Math.sin(A-Q)};
const intervals=[...train,...hold].map(([a,m])=>({a,m,lo:inv(a,m-.5),hi:inv(a,m+.5)}));
const intersection=xs=>[Math.max(...xs.map(x=>x.lo)),Math.min(...xs.map(x=>x.hi))];
const [lo,hi]=intersection(intervals.slice(0,2)),rho=(lo+hi)/2;
const stats=(r,arr)=>({r,mae:arr.reduce((s,[a,m])=>s+Math.abs(q(a,r)-m),0)/arr.length,max:Math.max(...arr.map(([a,m])=>Math.abs(q(a,r)-m))),rounded:arr.filter(([a,m])=>Math.round(q(a,r))===m).length});
console.log({intervals,lo,hi,rho,all:intersection(intervals),near0:intersection(intervals.filter(x=>x.a<10)),near180:intersection(intervals.filter(x=>x.a>180)),hold:hold.map(([a,m])=>({a,m,pred:q(a,rho)})),stats:[rho,.175,.18,11.5/60,.1923036967926417,11.5/62.75,11.5/65.5].map(r=>stats(r,hold))});
if(intersection(intervals)[0]<=intersection(intervals)[1])throw Error('fixed-radius counterexample not reproduced');
