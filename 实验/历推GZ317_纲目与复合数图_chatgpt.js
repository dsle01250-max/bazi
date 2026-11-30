function run(){
 const L=[4,9,2,3,5,7,8,1,6], M=Array.from({length:9},(_,r)=>Array.from({length:9},(_,c)=>9*(L[3*Math.floor(r/3)+Math.floor(c/3)]-1)+L[3*(r%3)+(c%3)]));
 const keys=new Set(), counts=new Map();for(let t=0;t<6561;t++){const d=t.toString(3).padStart(8,"0").split("").map(Number),p=[0,2,4,6].map(i=>3*d[i]+d[i+1]+1),a=9*(p[0]-1)+p[1],b=9*(p[2]-1)+p[3];keys.add(`${a},${b}`);counts.set(a,(counts.get(a)||0)+1)}
 const sums=m=>({r:m.map(r=>r.reduce((a,b)=>a+b,0)),c:m[0].map((_,c)=>m.reduce((s,r)=>s+r[c],0)),d:[m.reduce((s,r,i)=>s+r[i],0),m.reduce((s,r,i)=>s+r[m.length-1-i],0)]});
 const natural=Array.from({length:9},(_,r)=>Array.from({length:9},(_,c)=>9*r+c+1));
 const anchors=Array.from({length:9},(_,i)=>({code:`${i+1}${i+1}`,equal80:365.25*i/8,equal81:365.25*10*i/81,regular4_5:45*i}));
 const b72=Array.from({length:9},(_,p)=>Array.from({length:8},(_,k)=>9*k+(k%2?9-p:p+1)));
 const s72=b72.map(r=>r.reduce((a,b)=>a+b,0));
 return {joint:keys.size,big:counts.size,perBig:[...new Set(counts.values())],magic:sums(M),opposite:M.flat().filter((v,i)=>v+M.flat()[80-i]===82).length,natural:sums(natural),sameCells:M.flat().filter((v,i)=>v===i+1).length,anchors,blocks72:{distinct:new Set(b72.flat()).size,sums:s72,macro:sums([s72.slice(0,3),s72.slice(3,6),s72.slice(6,9)]),contiguous:Array.from({length:9},(_,i)=>64*i+36),interleaved:Array.from({length:9},(_,i)=>252+8*(i+1))}};
}
console.log(JSON.stringify(run(),null,2));
