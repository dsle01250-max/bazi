// GZ432: 子=0, T(x)=b+x-a mod12; input is branch, not stem or civil month. OCR-normalized table conditional.
function run(){
 const mod=x=>(x%12+12)%12,A=[0,9,3,6,0],names=["宫","商","角","徵","羽"];
 const rules={kill:[10,[5,9,1]],road:[4,[2,8]],heavy:[10,[5,11]],light:[4,[6,0]],dragon:[8,[4]],tiger:[8,[10]]};
 const cells=A.flatMap((a,i)=>[4,-2].map((d,j)=>({s:names[i],grave:j?"small":"large",m:mod(a+d)})));
 const ys=(m,a,xs)=>xs.map(x=>mod(m+a-x)).sort((a,b)=>a-b);
 const rows=cells.map(c=>({...c,...Object.fromEntries(Object.entries(rules).map(([k,[a,xs]])=>[k,ys(c.m,a,xs)]))}));
 const table=[[1,5,9],[3,7,11],[2,6,10],[0,4,8],[0,4,8],[2,6,10],[3,7,11],[1,5,9],[1,5,9],[3,7,11]],clean=[false,true,false,true,false,true,true,true,false,true];
 const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
 const anchors=Array.from({length:12},(_,a)=>({a,score:cells.filter((c,i)=>eq(ys(c.m,a,[5,9,1]),table[i])).length}));
 const pair=(x,y)=>[...new Set([...x,...y])].sort((a,b)=>a-b);
 const overlaps=names.map((s,i)=>{let a=rows[2*i],b=rows[2*i+1],k=pair(a.kill,b.kill);return {s,killUnion:k,roadUnion:pair(a.road,b.road),heavyUnion:pair(a.heavy,b.heavy),lightUnion:pair(a.light,b.light),dragonTigerUnion:pair(a.dragon,a.tiger),heavyInKill:pair(a.heavy,b.heavy).every(x=>k.includes(x)),heavyInLargeKill:a.heavy.filter(x=>a.kill.includes(x)).length,heavyInSmallKill:b.heavy.filter(x=>b.kill.includes(x)).length,roadSame: eq(a.road,b.road),heavySame:eq(a.heavy,b.heavy),lightSame:eq(a.light,b.light),dragonTigerSwap:eq(a.dragon,b.tiger)&&eq(a.tiger,b.dragon)}});
 const reverse=cells.filter((c,i)=>eq([5,9,1].map(x=>mod(c.m-10+x)).sort((a,b)=>a-b),table[i])).length;
 const palaceExact=[[5,9,1],[35,39,31]].map(a=>a.sort((a,b)=>a-b));
 const palace=rows.slice(0,2).map((c,i)=>({grave:c.grave,coarse:Array.from({length:60},(_,j)=>j).filter(j=>c.kill.includes(j%12)),exact:palaceExact[i],subset:palaceExact[i].every(j=>c.kill.includes(j%12)),xun:[...new Set(palaceExact[i].map(j=>Math.floor(j/10)))]}));
 const scope={n:0,openLarge:0,openSmall:0,newGrave:0,wrongGlobal:0};for(let i=0;i<5;i++)for(let y=0;y<12;y++)for(let m=0;m<12;m++)for(const op of ["large","small","new"]){scope.n++;let l=rows[2*i].kill.includes(y)||rows[2*i].kill.includes(m),s=rows[2*i+1].kill.includes(y)||rows[2*i+1].kill.includes(m);if(op==="large")scope.openLarge+=+l;if(op==="small")scope.openSmall+=+s;if(op==="new"){scope.newGrave+=0;scope.wrongGlobal+=+(l||s)}}
 const out={rows,tableStrict:{n:clean.filter(Boolean).length,matched:rows.filter((c,i)=>clean[i]&&eq(c.kill,table[i])).length},tableNormalized:rows.filter((c,i)=>eq(c.kill,table[i])).length,anchors,reverse,overlaps,palace,scope,limits:"OCR normalized not original image; scope OR hypothetical; no historical stem rule inferred"};
 if(out.tableStrict.matched!==6||out.tableNormalized!==10||reverse!==0||scope.wrongGlobal!==540||!overlaps.every(o=>o.heavyInKill&&o.dragonTigerSwap&&eq(o.lightUnion,o.dragonTigerUnion)))throw Error("regression");
 return out;
}
console.log(JSON.stringify(run(),null,2));
