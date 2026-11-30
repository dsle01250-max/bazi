// GZ306 V8/Node actual finite enumerations.
function experiment(){
const mod=(x,n)=>(x%n+n)%n,sum=a=>a.reduce((x,y)=>x+y,0);
const M4=[16,2,3,13,5,11,10,8,9,7,6,12,4,14,15,1];
function siam(n){let a=Array(n*n).fill(0),r=0,c=n>>1;for(let x=1;x<=n*n;x++){a[r*n+c]=x;let u=mod(r-1,n),v=mod(c+1,n);if(a[u*n+v])r=mod(r+1,n);else{r=u;c=v}}return a}
function lines(n){let a=[];for(let i=0;i<n;i++){a.push(Array.from({length:n},(_,j)=>i*n+j));a.push(Array.from({length:n},(_,j)=>j*n+i));}a.push(Array.from({length:n},(_,i)=>i*n+i),Array.from({length:n},(_,i)=>i*n+n-1-i));return a}
function test(a,n,target){let ls=lines(n),S=n*(n*n+1)/2,delta=n*(target-S),sol=[],count=0;function dfs(left,max,g){if(left===0){count++;let arr=a.map(v=>v+g.filter(k=>v>n*n-k).length);if(ls.every(l=>sum(l.map(i=>arr[i]))===target))sol.push({g:[...g],arr});return}for(let k=Math.min(left,max,n*n);k>=1;k--)dfs(left-k,k,[...g,k]);}if(delta>=0)dfs(delta,n*n,[]);return {n,target,count,solutions:sol.length,first:sol.slice(0,3)}}
let candidates=[];function perm(a,b=[]){if(!a.length){if(b.filter((v,i)=>v===i).length===1&&b.filter((v,i)=>v===3-i).length===1)candidates.push(b);return}for(let i=0;i<a.length;i++)perm(a.filter((_,k)=>k!==i),[...b,a[i]])}perm([0,1,2,3]);
let four=candidates.map(p=>{let a=M4.map((v,i)=>2*v+1+(p[Math.floor(i/4)]===i%4?1:0));return {p,a,sums:lines(4).map(l=>sum(l.map(i=>a[i]))),unique:new Set(a).size}});
let five=test(siam(5),5,73);
const groups=[[12,19,6,20,8],[4,21,23,1,16],[11,18,14,15,7],[13,2,17,24,9]],groups2=[[13,6,19,5,17],[21,4,2,24,9],[14,7,11,10,18],[12,23,8,1,16]];
function shared(groups,center){let target=sum(groups[0]),sol=[];for(let i=0;i<5;i++)for(let j=0;j<5;j++)for(let k=0;k<5;k++)for(let l=0;l<5;l++){let a=[groups[0][i],groups[1][j],groups[2][k],groups[3][l]];if(sum(a)+center===target)sol.push(a)}return {groups,center,target,total:sum(groups.flat())+center,distinct:new Set([...groups.flat(),center]).size,solutions:sol.length,allCombinations:sol,chosenColumn:groups[0].map((_,i)=>sum(groups.map(g=>g[i]))+center)}}
const na=["金","火","木","土","金","火","水","土","金","木","水","土","火","木","水","金","火","木","土","金","火","水","土","金","木","水","土","火","木","水"];
let rows=Array.from({length:30},(_,i)=>{let t=2*i,weight=j=>9-j%5+9-j%6,w=weight(t)+weight(t+1),r=w%5;return {i,w,r,element:["水","火","土","木","金"][r],expected:na[i],d49:mod(49-w,5),element49:["金","木","土","火","水"][mod(49-w,5)]}});
let ab=Array.from({length:28},(_,i)=>(i%9+1)*10**Math.floor(i/9)),collision={};for(let i=0;i<28;i++){let k=ab[i]%28;(collision[k]??=[]).push(i+1)}
let results=[];for(let l=1;l<=4;l++){let a=new Map(),b=new Map(),counts=0;function rec(i,s,o,k){if(k===l){counts++;let v=a.get(s)||new Set();v.add(o);a.set(s,v);let z=b.get(o)||new Set();z.add(s);b.set(o,z);return}for(let j=i;j<28;j++)rec(j,s+ab[j],o+j+1,k+1)}rec(0,0,0,0);let amb=[...a].filter(([k,v])=>v.size>1);results.push({length:l,counts,weightSums:a.size,ordinalSums:b.size,weightAmb:amb.length,ordinalAmb:[...b.values()].filter(v=>v.size>1).length,examples:amb.slice(0,4).map(([k,v])=>[k,[...v]])})}
return {five,four,shared:[shared(groups,5),shared(groups2,20)],nayin:{rows,match:rows.filter(x=>x.element===x.expected).length,match49:rows.filter(x=>x.element49===x.expected).length,period30Pillars:rows.slice(0,15).every((x,i)=>x.w===rows[i+15].w),weights:new Set(rows.map(x=>x.w)).size,distribution:Object.fromEntries([0,1,2,3,4].map(k=>[k,rows.filter(x=>x.r===k).length]))},abjad:{collision,results}}
}
console.log(JSON.stringify(experiment(),null,2));
