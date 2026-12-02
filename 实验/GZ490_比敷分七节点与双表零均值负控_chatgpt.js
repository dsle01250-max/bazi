// GZ490, ChatGPT-Web. Run node this file. V8 arithmetic executed in conversation.
// Sparse manual readings; not full historical table.
const w=[0,3,13,27,43,55,60],k=11/9;
let rows=w.map((v,i)=>{let x=i*Math.PI/6,c=Math.cos(x),a=30*(1-c),b=60*(1-c)/(1-c+k*(1+c));return {x:i*30,w:v,cos:a,ratio:b,cosRound:Math.round(a),ratioRound:Math.round(b)}});
console.log(rows);
let lo=0,hi=Infinity;
for(let i of [1,2,3,4,5]){let c=Math.cos(i*Math.PI/6),p=1-c,q=1+c,v=w[i];lo=Math.max(lo,p/q*(60/(v+.5)-1));hi=Math.min(hi,p/q*(60/(v-.5)-1));}
console.log({lo,hi});
let max=0,maxShift=0;const N=21600;
for(let x=0;x<360;x++){let a=x*Math.PI/180,c=Math.cos(a),wt=Math.round(60*(1-c)/(1-c+k*(1+c))),shift=Math.round(300*Math.sin(a));let sum=0,sum2=0;for(let m=0;m<N;m++){let j=(m+shift+N)%N,t=j*Math.PI*2/N;let C=-Math.round(300*Math.sin(t))-wt*Math.round(150*Math.sin(t))/60;sum+=C;sum2+=C+.658*60*Math.sin(a);}max=Math.max(max,Math.abs(sum/N));maxShift=Math.max(maxShift,Math.abs(sum2/N-.658*60*Math.sin(a)));}
console.log({maxMeanArcmin:max,maxAddedResidualArcmin:maxShift,N,xCount:360,points:N*360});
// Actual V8 output: lo=1.1818181818181814 hi=1.2352941176470584
// maxMeanArcmin=2.0142570738917804e-14, maxAddedResidualArcmin=7.801470580659498e-11; 7776000 points.
// Synthetic sin functions, not historical g/r/f. Proof in study; no claim that all original entries were reconstructed.