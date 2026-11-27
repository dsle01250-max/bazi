// Node
function run(){
const mod=(x,n=12)=>(x%n+n)%n;
const branches="子丑寅卯辰巳午未申酉戌亥";
const P={日:[2,28],火:[2,28],月:[1,24],水:[1,24],木:[3,30],金:[4,26],土:[5,26]};
const last=(p,star)=>{const [k,L]=P[star];return mod(p-2*k+(star==="木"?0:L-21))};
const example=[{s:"日",p:6,a:2,next:11,nextAge:33},{s:"木",p:11,a:33,next:1,nextAge:65}].map(z=>{let e=last(z.p,z.s),end=z.a+P[z.s][1]-1;return {star:z.s,end,terminal:branches[e],target:branches[z.next],gap:z.nextAge-end-1,advance:mod(z.next-e),reverse:mod(e-z.next),endToStart:z.nextAge-end}});
const candidates=[];
for(let g1=0;g1<12;g1++)for(let g2=0;g2<12;g2++){
let a=51+g1+g2,t=69-a;if(t<0||t>=28)continue;
for(let p=0;p<12;p++){let pos=mod(p-2*Math.min(2,Math.floor(t/10))+Math.max(0,t-20));if(pos===2)candidates.push({g1,g2,start:a,t,fireOrigin:branches[p]})}}
const D={日:28,月:24,水:24,金:26,火:28,木:30,土:26};
const vectors={希腊:[19,25,20,8,15,12,30],波斯:[10,9,13,8,7,12,11],印度:[6,10,17,20,7,16,19]};
const z=Object.values(D);const compare=Object.fromEntries(Object.entries(vectors).map(([k,v])=>[k,{sum:v.reduce((a,b)=>a+b,0),exact:v.filter((x,i)=>x===z[i]).length,scaleInvariant:z.every((x,i)=>x*v[0]===z[0]*v[i])}]));
const H=(y,b)=>mod(2*y+2+mod(b-2),10);let stemCheck={pre:0,post:0,mirror:0,legal:0};for(let y=0;y<10;y++)for(let j=0;j<12;j++)for(let a=0;a<2;a++){let B=j+2,S=mod(2-B-a),m=H(y,B),p=H(y,S);stemCheck[a?"post":"pre"]+=+(mod(m,2)===mod(S,2));stemCheck.legal+=+(mod(p,2)===mod(S,2));stemCheck.mirror+=+(p===mod(4*y+4-a-m+2* +(j>10-a),10))}
return {example,candidateCount:candidates.length,fireStarts:[...new Set(candidates.map(x=>x.fireOrigin))],distinctStartAges:[...new Set(candidates.map(x=>x.start))].sort((a,b)=>a-b),zeroGap:candidates.find(x=>x.g1===0&&x.g2===0),compare,stemCheck};
}
console.log(JSON.stringify(run(),null,2));
