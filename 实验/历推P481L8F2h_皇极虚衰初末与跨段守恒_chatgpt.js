// Conditional node-preserving piecewise linear probes. Not a historical algorithm or ephemeris.
const run = ()=>{
 const A=1242n,B=2263n,M=36677n,T=62356n,P=4n*A,N=1008840n;
 const abs=x=>x<0n?-x:x,mod=(x,m)=>(x%m+m)%m,div=(x,m)=>(x-mod(x,m))/m,gcd=(a,b)=>b?gcd(b,a%b):abs(a),lcm=(a,b)=>a/gcd(a,b)*b;
 const num=(a,b)=>Number(a)/Number(b),near=(a,b)=>(a<0n?-1n:1n)*((2n*abs(a)+b)/(2n*b)),check=(x,m)=>{if(!x)throw Error(m)};
 const special14={impliedTotal:num(122n*A,B),virtualCandidate:num(72n*B-122n*A,B),rawResidual:num(72n*B-122n*A,A),removeFiveResidual:num(67n*B-122n*A,A),firstRequired:num(94n*A,B),lastRequired:num(28n*A,B)};
 const h14=1759n;
 let candidates14=[];
 for(const [name,a,b] of [["raw56_16",56n,16n],["firstMinus5",51n,16n],["lastMinus5",56n,11n],["proportional67_exact",67n*h14,67n*(B-h14)],["proportional67_ninths",67n*7n,67n*2n]]){
 const den=name.endsWith("exact")?B:name.endsWith("ninths")?9n:1n;
 candidates14.push({name,initialResidual:num(94n*A*den-a*B,A*den),terminalResidual:num(28n*A*den-b*B,A*den),totalResidual:num(122n*A*den-(a+b)*B,A*den)});
 }
 const s7=[["prior_3/4",3n,4n],["tai_as_2/3_limit",2n,3n],["tai_as_2/3_of_1/10",2n,30n],["tai_as_2/3_of_1/A",2n,3n*A],["zero",0n,1n]].map(([name,n,d])=>({name,end:num(496n*A*d+(5n*d-n)*B,A*d),residual:num(9n*A*d-(5n*d-n)*B,A*d)}));
 const s21=[-505,-504].map(end=>({end,predicted:-500+(-3+.75)*Number(B)/Number(A),residual:end-(-500+(-3+.75)*Number(B)/Number(A))}));
 const s28={printedFirst:38+1/3,printedComplement:31+2/3,exactFirst:num(70n*1255n,B),ninthFirst:70*5/9,printedEndResidual:num(70n*A*3n-115n*B,3n*A),exactEndResidual:num(70n*A-70n*1255n,A),ninthEndResidual:num(70n*A*9n-350n*B,9n*A)};
 const nodes=[0,123,234,331,408,464,496,505,492,454,391,307,207,94,-28,-148,-256,-347,-419,-471,-500,-505,-487,-446,-381,-293,-188,-70];
 function model(alt){
   let n=nodes.slice();if(alt)n[21]=-504;
   let points=n.map((v,i)=>({x:BigInt(i)*B,y:BigInt(v)*A}));
   points.push({x:6n*B+2011n,y:496n*A+5n*B},{x:13n*B+1759n,y:0n},{x:20n*B+1507n,y:-500n*A-3n*B},{x:T,y:0n});
   points.sort((a,b)=>a.x<b.x?-1:1);
   let L=1n;for(let i=0;i<points.length-1;i++)L=lcm(L,points[i+1].x-points[i].x);
   const den=A*P*L,period=T*P;
   function idx(t){let r=mod(t,period);for(let i=0;i<points.length-1;i++)if(r<points[i+1].x*P)return i;throw Error("idx");}
   function line(i,t){let a=points[i],b=points[i+1];return a.y*P*L+(b.y-a.y)*(t-a.x*P)*(L/(b.x-a.x));}
   function value(t){let r=mod(t,period);return line(idx(t),r);}
   function split(x,y){if(x===y)return {delta:0n,pieces:0};if(y<x){let r=split(y,x);return {delta:-r.delta,pieces:r.pieces};}
     let at=x,sum=0n,pieces=0;while(at<y){let r=mod(at,period),i=idx(at),end=at-r+points[i+1].x*P,to=end<y?end:y;sum+=line(i,r+to-at)-line(i,r);at=to;pieces++;if(pieces>100)throw Error("too many");}return{delta:sum,pieces};}
   let cross=0,total=0,max=0,mae=0;for(const pt of points.slice(0,-1)){for(let d=1n;d<=60n;d++)for(const side of [-1n,1n]){let x=(pt.x+side*d)*P,y=x-side*80n*P;let result=split(x,y),truth=value(y)-value(x);check(result.delta===truth,"partition");total++;if(result.pieces>1)cross++;let r=mod(x,period),bad=line(idx(x),r+y-x)-line(idx(x),r),e=num(abs(bad-truth),den);mae+=e;max=Math.max(max,e);}}
   let am=N*8361n/676n,base=am*M,events={};
   for(const name of ["terminalNative","duplicateConvert","reverse"]){let st={n:0,cross:0,periodCross:0,dateChanged:0,mae:0,max:0,naiveMae:0,naiveMax:0};for(let j=0;j<6440;j++){let t=(4n*base+BigInt(j)*M)*B,x=mod(t,period),f=value(x),shift= name==="duplicateConvert"?near(-f*B*P,den*A):name==="reverse"?near(f*P,den):near(-f*P,den),y=x+shift;let r=split(x,y),truth=value(y)-f;check(r.delta===truth,"event partition");st.n++;if(r.pieces>1)st.cross++;if(y<0n||y>=period)st.periodCross++;let e=num(abs(truth),den);st.mae+=e;st.max=Math.max(st.max,e);let bad=line(idx(x),x+shift)-line(idx(x),x),er=num(abs(bad-truth),den);st.naiveMae+=er;st.naiveMax=Math.max(st.naiveMax,er);
   let day0=div(t*den-f*P,B*P*den),day1=div(t*den-(f+truth)*P,B*P*den);if(day0!==day1)st.dateChanged++;}
   st.mae/=st.n;st.naiveMae/=st.n;events[name]=st;}
   return {alt,segments:points.length-1,stress:{total,cross,naiveMae:mae/total,naiveMax:max},events};
 }
 return {special14,candidates14,s7,s21,s28,models:[model(false),model(true)]};
};
console.log(JSON.stringify(run(),null,2));
