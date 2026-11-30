// GZ373, compare full Table 23 and Chinese branch-horse candidate
const mod=(x,n)=>(x%n+n)%n,E="木火土金水",B="水土木木土火火土金金土水",N="金火木土金火水土金木水土火木水",M=[2,11,8,5];
const src=`木水金木金 木土金水火 火木火金水 火木火火水 土土木木火 土火木水木 金火土金木 金土土火火 水金金木土 水金金水土 木土火金火 木水火火金
火水水木金 火土水水火 土木土金水 土木土火水 金土金木火 金火金水木 水火木金木 水土木火火 木金水木土 木金水水土 火土土金火 火水土火金
土水火木金 土土火水火 金木木金水 金木木火水 水土水木火 水火水水木 木火金金木 木土金火火 火金火木土 火金火水土 土土木金火 土水木火金
金水土木金 金土土水火 水木金金水 水木金火水 木土火木火 木火火水木 火火水金木 火土水火火 土金土木土 土金土水土 金土金金火 金水金火金
水水木木金 水土木水火 木木水金水 木木水火水 火土土木火 火火土水木 土火火金木 土土火火火 金金木木土 金金木水土 水土水金火 水水水火金`.split(/\s+/);
let matches=[0,0,0,0,0],rows=Array.from({length:60},(_,g)=>{let b=g%12,q=Math.floor(g/2),p=E[q%5],l=B[b],n=N[q%15],f=B[M[b%4]],s=E[mod(E.indexOf(l)-1,5)];let a=p+l+n+f+s;for(let k=0;k<5;k++)matches[k]+=a[k]===src[g][k];return {g,a,b}});
const hist=ks=>{let m={};for(let {a} of rows){let k=ks.map(i=>a[i]).join("");m[k]=(m[k]||0)+1}let h={};for(let v of Object.values(m))h[v]=(h[v]||0)+1;return {n:Object.keys(m).length,h}};
let injective=[];for(let mask=1;mask<32;mask++){let k=[0,1,2,3,4].filter(i=>mask>>i&1);if(hist(k).n===60)injective.push(k)}
const periods=[0,1,2,3,4].map(k=>Array.from({length:60},(_,i)=>i+1).find(d=>rows.every((r,i)=>r.a[k]===rows[(i+d)%60].a[k])));
let offsets=Array.from({length:12},(_,i)=>rows.filter(r=>r.a[3]===B[mod(M[r.b%4]+i,12)]).length);
let alt=rows.filter(r=>r.a[3]===(r.b%3===1?"火":B[M[r.b%4]])).length;
console.log(JSON.stringify({matches,periods,three:hist([0,1,2]),four:hist([0,1,2,3]),lf:hist([1,3]),injective,offsets,alt,collision:rows.filter(r=>r.a.slice(0,3)==="木土金")},null,2));