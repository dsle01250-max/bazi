// GZ861 independent research. Replay with node.
function experiment(){
 const t=["离","坤","兑","乾","坎","艮","震","巽"],q=[4,2,6,1],p=["火星","木星","土星","水星"],week=[2,4,6,3],c=["火","土","金","金","水","土","木","木"],native=["火","土","金","土","水","土","木","土"],symbol=["火","土","金","天","水","山","木","风"],bits=[5,0,3,7,2,4,1,6],F=i=>q[i%4],weekdayElements=["火","风","土","水"];
 const rows=t.map((n,i)=>({n,i,axis:i%4,planet:p[i%4],weekday:week[i%4],weekdayElement:weekdayElements[i%4],out:t[F(i)],chinese:c[i],tibetanFolded:native[i],tibetanSymbol:symbol[i],outEl:c[F(i)],path:[i,F(i),F(F(i)),F(F(F(i)))].map(x=>t[x])}));
 const pairs=t.flatMap((_,i)=>t.slice(i+1).map((_,j)=>[i,i+j+1]));
 const compare=a=>({falseMerge:pairs.filter(([i,j])=>a[i]===a[j]&&i%4!==j%4).map(([i,j])=>[t[i],t[j]]),falseSplit:pairs.filter(([i,j])=>a[i]!==a[j]&&i%4===j%4).map(([i,j])=>[t[i],t[j]])});
 const cn=compare(c),tb=compare(native),sy=compare(symbol),hm=[0,1,2,3].map(i=>((bits[i]^bits[i+4]).toString(2).match(/1/g)||[]).length);
 const f=rows.filter(x=>x.n===x.out).map(x=>x.n);
 const counts={source:8,axes:new Set(rows.map(x=>x.axis)).size,planets:new Set(rows.map(x=>x.planet)).size,outputs:new Set(rows.map(x=>x.out)).size,joint:new Set(rows.map(x=>[x.planet,x.out].join())).size,weekdayElements:new Set(rows.map(x=>x.weekdayElement)).size,outElements:new Set(rows.map(x=>x.outEl)).size};
 const checks={fourAxes:[0,1,2,3].every(i=>rows[i].planet===rows[i+4].planet&&F(i)===F(i+4)),outputBijection:counts.axes===4&&counts.planets===4&&counts.outputs===4&&counts.joint===4,weekdayElementBijection:counts.weekdayElements===4&&counts.outElements===4,notChineseFactor:cn.falseMerge.length===2&&cn.falseSplit.length===3,notFoldedFactor:tb.falseMerge.length===4&&tb.falseSplit.length===2,symbolIsRefinement:sy.falseMerge.length===0&&sy.falseSplit.length===4,notBitComplement:hm.join()==="3,1,1,1",fixed:f.join()==="坎,震",iterate:rows.every(x=>x.path[3]==="坎"||x.path[3]==="震")&&rows.filter(x=>x.path[2]!==x.path[3]).length===2,notIdempotent:rows.filter(x=>F(F(x.i))!==F(x.i)).length===4};
 if(Object.values(checks).some(x=>!x))throw Error(JSON.stringify(checks));
 return {scope:"White Beryl ff237b–238a Plate8 fig7, prose L2800 fixes row alignment. 8 input trigrams, 4 joint outputs, no calendar or actual wedding samples. Chinese five-element and sometimes-used Tibetan earth fold are separate competing partitions. Iteration is formal diagnostic only, not historical procedure.",rows,counts,cn,tb,sy,hamming:hm,fixed:f,checks};
}
console.log(JSON.stringify(experiment(),null,2));
