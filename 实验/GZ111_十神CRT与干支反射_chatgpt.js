// GZ111: CRT stem recoding; finite algebra tests, no historical fit
const m=(x,n)=>((x%n)+n)%n,F=(s,a=6)=>m(a*Math.floor(s/2)+5*(s%2),10);
const T=(y,x)=>2*m(Math.floor(x/2)-Math.floor(y/2),5)+m(x-y,2);
let direct=0,both=0,roleOnly=0;
for(let y=0;y<10;y++)for(let x=0;x<10;x++){direct+=T(y,x)===m(x-y,10);both+=F(T(y,x))===m(F(x)-F(y),10);roleOnly+=F(T(y,x))===m(x-y,10);}
const L=Array.from({length:60},(_,i)=>Array.from({length:60},(_,j)=>j).find(j=>j%12===i%12&&j%10===F(i%10)));
const refs=[0,1].map(p=>Array.from({length:60},(_,C)=>C).filter(C=>C%12===2-p).map(C=>({C,Cprime:L[C],match:L.filter((_,i)=>L[m(C-i,60)]===m(L[C]-L[i],60)).length})));
console.log({F:Array.from({length:10},(_,s)=>F(s)),direct,both,roleOnly,distinct:new Set(L).size,refs});
for(const a of [2,4,6,8])console.log({a,fiveComb:Array.from({length:10},(_,s)=>m(F(m(s+5,10),a)-F(s,a),10)),sameElement:Array.from({length:10},(_,s)=>m(F(s^1,a)-F(s,a),10))});
for(let c=0;c<60;c++)for(let i=0;i<60;i++)if(m(L[m(c-i,60)]-L[c]+L[i],60)!==((c%2===0&&i%2===1)?24:0))throw Error("reflection");
if(both!==100||new Set(L).size!==60)throw Error("CRT");