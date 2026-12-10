function experiment(){
const m=(x,n)=>((x%n)+n)%n,R=[..."子癸丑艮寅甲卯乙辰巽巳丙午丁未坤申庚酉辛戌乾亥壬"],units=[1,5,7,11,13,17,19,23];
const src=[23,1,5,15,11,7],target=[23,1,5,15,11,9];
const maps=[];for(let a of units)for(let c=0;c<24;c++){const f=x=>m(a*x+c,24),n=src.filter((v,i)=>f(v)===target[i]).length;maps.push({a,c,n,first5:src.slice(0,5).every((v,i)=>f(v)===target[i]),anchor:f(21)===21,sky:f(7)})}
const fives=maps.filter(x=>x.first5);const swap=x=>x===7?9:x===9?7:x;let comm=0;for(let x=0;x<24;x++)for(let k=0;k<12;k++)comm+=swap(m(x+2*k,24))===m(swap(x)+2*k,24);
const layout=Array.from({length:12},(_,k)=>m(21+2*k,24));const local=layout.slice();local[6]=7;
const anchorCases=[{source:"地理",h:15,a:1,j:10},{source:"武经电子",h:16,a:1,j:10},{source:"三历",h:3,a:7,j:10}].map(x=>({...x,p:m(x.h+2*(x.a-x.j),24),required:m(21+2*(x.j-x.a),24)}));
const A=[1,7],G=[{e:"水",b:4,s:8},{e:"火",b:10,s:2},{e:"金",b:1,s:5},{e:"木",b:7,s:11}];
let joint=[];for(let a of A){const delta=m(21-2*a,24),f=x=>m(2*x+delta,24),p=x=>m(Math.ceil(x/2),12);let pairs=G.map(g=>({...g,q:f(g.b),qLabel:R[f(g.b)],projected:R[2*p(f(g.b))],strict:p(f(g.b))===g.s}));joint.push({a,delta,pairs,nStrict:pairs.filter(x=>x.strict).length,allCorners:pairs.every(x=>x.q%6===3),nLabels:36})}
const all={n:maps.length,best:Math.max(...maps.map(x=>x.n)),full:maps.filter(x=>x.n===6),first5:fives,swapMatches:src.filter((x,i)=>swap(x)===target[i]).length,swapCommutes:comm,swapTotal:288,layout:layout.map(x=>R[x]),local:local.map(x=>R[x]),localDistinct:new Set(local).size,collision:layout[5]===local[6],anchorCases,joint};
const checks={affine192:all.n===192,noAffine:all.full.length===0,first5Two:fives.length===2,skyFixed:fives.every(x=>x.sky===7),swapFits:all.swapMatches===6,swapFailsCommute:comm<288,collision:all.collision&&all.localDistinct===11,evenHour:anchorCases[1].p===22&&anchorCases[1].required===15,anchors:anchorCases[0].p===21&&anchorCases[2].p===21,wide:joint.every(x=>x.allCorners),strictSplit:joint[0].nStrict===0&&joint[1].nStrict===4};
return{...all,maps,checks};
}
console.log(JSON.stringify(experiment(),null,2));
