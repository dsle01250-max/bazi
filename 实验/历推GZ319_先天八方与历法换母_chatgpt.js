function run(){
 const ring=p=>[p,36+p,55-p,54+p,73-p,37-p,18+p,19-p], k=n=>Math.floor((n-1)/9)+1, j=n=>(n-1)%9+1;
 const layer=ring(1).map(k), first=[2,1,5,6,7,8,4,3], removed=[4,9,2,7,6,1,8,3].map(x=>x>5?x-1:x);
 const transforms=a=>[1,-1].flatMap(d=>Array.from({length:8},(_,s)=>({d,s,seq:Array.from({length:8},(_,i)=>a[(s+d*i+8)%8])})));
 const compare=a=>transforms(a).map(x=>({...x,match:x.seq.filter((v,i)=>v===layer[i]).length}));
 let count=0,paired=0;function perm(a,used){if(a.length===8){count++;if(a.slice(0,4).every((v,i)=>v+a[i+4]===9))paired++;return}for(let i=1;i<=8;i++)if(!used.has(i)){used.add(i);perm([...a,i],used);used.delete(i)}}perm([],new Set());
 const numerics=Array.from({length:9},(_,i)=>ring(i+1).map(n=>({k:k(n),j:j(n),expected:k(n)%2?i+1:9-i}))).flat();
 const allocations=[24,60,72,90,360].map(m=>({m,xiantian:22680/m,taixuan:13608/m,days:5.25/m,minutes:7560/m}));
 const edges=Array.from({length:73},(_,i)=>i*(5*4320+315));
 return {layer,first,firstMatches:compare(first).filter(x=>x.match===8),removed,removedBest:Math.max(...compare(removed).map(x=>x.match)),paired,count,parity:numerics.filter(x=>x.j===x.expected).length,allocations,yearTicks:edges[72],days:edges[72]/4320,phase60:{period:80,unique:new Set(Array.from({length:80},(_,i)=>Math.floor(i*365.25)%60)).size},anchorDates:edges.filter((_,i)=>i%9===0).map(x=>x/4320)};
}
console.log(JSON.stringify(run(),null,2));
