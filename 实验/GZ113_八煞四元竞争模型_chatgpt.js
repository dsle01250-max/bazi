// GZ113 competing year-stage models; no historical fitting beyond one source example.
const m=(x,n)=>((x%n)+n)%n,E=["木","火","土","金","水"],N=["金","水","火","土","木"],L=["木","火","水","日","水","日","水","金","木","土"];
const J=(q,s)=>m(8-4*q-(s>>1)+6*(s%2),12);
for(const model of ["minus","plus","minusOpp","plusOpp","jump"]){
let rows=Array.from({length:60},(_,i)=>{let q=i/10|0,s=i%10,b=i%12,A=m(8-4*q,12),H=model==="jump"?J(q,s):m(A+(model.startsWith("minus")?-s:s)+(model.endsWith("Opp")?6:0),12),u=m(10-2*q,12);return {i,q,s,b,H,u,R:E[s>>1],N:N[((s>>1)+(b>>1)%3)%5],L:L[s],M:["木","木","水","水"][b%4]}});let sizes={};for(let f of ["H","qH","bH","sH","NH","RH","LH","MH","RNLH","RNMH","RLMH","NLMH"])sizes[f]=new Set(rows.map(r=>[...f].map(k=>r[k]).join(","))).size;
console.log({model,sizes,hist:Array.from({length:12},(_,h)=>rows.filter(r=>r.H===h).length),empty:rows.filter(r=>r.H===r.u||r.H===m(r.u+1,12)).length,sequence:rows.slice(0,10).map(r=>r.H),example:m(rows[4].H+6+14+6,12),half:rows.filter(r=>r.H===rows[(r.i+30)%60].H).length});}
if(m(J(0,4)+6+14+6,12)!==8)throw Error("example");