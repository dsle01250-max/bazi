function calc(){
const mod=(x,m)=>(x%m+m)%m, range=n=>Array.from({length:n},(_,i)=>i);
const stem=[3,3,2,2,5,5,4,4,1,1],branch=[1,5,3,3,5,2,2,5,4,4,5,1],ny=[..."金火木土金火水土金木水土火木水金火木土金火水土金木水土火木水"].map(x=>[..."水火木金土"].indexOf(x)+1), f=k=>2*k+5;
const P=range(60).map(n=>f(stem[n%10])+f(branch[n%12])+f(ny[n>>1]));
const idx=(s,b)=>range(60).find(n=>n%10===mod(s,10)&&n%12===b);
const freq=a=>Object.fromEntries([...new Set(a)].sort((a,b)=>a-b).map(v=>[v,a.filter(x=>x===v).length]));
const dh=[],ym=[];for(let n=0;n<60;n++)for(let b=0;b<12;b++){let h=idx(2*(n%5)+b,b),m=idx(2*(n%5)+2+mod(b-2,12),b);let r=mod(P[n]+P[h]+55,60),q=mod(n-r+1,60);dh.push({n,h,r,q,sum:P[n]+P[h]});ym.push(P[n]+P[m])}
const hex=Array(64).fill(0),qianParity=[0,0];for(const a of ym)for(const b of dh){let g=mod(a+b.sum+55,64);hex[g]++;if(g===1)qianParity[b.q%2]++}
const E=[5,4,1,3,2],start=[6,5,8,11,2];const qi=6,k=E[qi%5],a=start[qi%5],age=30,t=Math.max(0,age-k),big=mod(a+Math.ceil(t/10),12),small=mod(a-t,12);
const lines=(L,b)=>L[b%L.length];const examples={P:[10,7,0,2].map(n=>P[n]),r:55,q:qi,age,k,big,small,bigYear:mod(t-1,10)+1,hex:1,annual:31,qianLiteral:lines([1,2,3,4,5,6],6),qianPosition:lines([1,3,5],6),xianLiteral:lines([3,4,5],8),xianPosition:lines([1,3,5],8),qianAge30Line:Math.ceil(30/9),qianAge30LineYear:(30-1)%9+1};
return {Pfreq:freq(P),Pmin:Math.min(...P),Pmax:Math.max(...P),pairLegal:dh.length,R:freq(dh.map(x=>x.r)),Rfree:freq(P.flatMap(a=>P.map(b=>mod(a+b+55,60)))),Q:freq(dh.map(x=>x.q)),Qparity:dh.filter(x=>x.q%2===x.n%2).length,hex:Object.fromEntries(hex.flatMap((v,i)=>v?[[i,v]]:[])),hexTotal:hex.reduce((a,b)=>a+b,0),qianParity,examples,monthHoursLegal:[idx(2*(10%5)+2+mod(7-2,12),7),idx(2*(0%5)+2,2)],hua:range(10).map(s=>stem[mod(2*(s%5)+4,10)]),huaExpected:range(10).map(s=>E[s%5])}
}
console.log(JSON.stringify(calc(),null,2));
