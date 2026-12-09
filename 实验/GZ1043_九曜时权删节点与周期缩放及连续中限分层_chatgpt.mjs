function experiment(){
const w={Sun:10,Venus:8,Mercury:13,Moon:9,Saturn:11,Jupiter:12,Mars:7,North:3,South:2},orders={day:["Sun","Venus","Mercury","Moon","Saturn","Jupiter","Mars","North","South"],night:["Moon","Saturn","Jupiter","Mars","Sun","Venus","Mercury","North","South"]},U=175;let checks=0;const check=(v,m)=>{if(!v)throw Error(m);checks++};
function schedule(order,num=25,den=25){let b=0;return order.map(p=>{const n=w[p]*U*num/den;if(!Number.isInteger(n))throw Error("noninteger");let row={p,start:b,end:b+n};b+=n;return row})}
function state(s,t){return s.find(x=>x.start<=t&&t<x.end)?.p??null}
const out={unitsPerYear:U,weights:w,models:{},checks:0};
for(const [sect,order] of Object.entries(orders)){
const a=schedule(order),d=schedule(order.filter(x=>x!=="North")),r=schedule(order,24);
check(a.at(-1).end===75*U,"75");check(d.at(-1).end===72*U,"delete 72");check(r.at(-1).end===72*U,"scale 72");check(w.North+w.South===5,"nodes");
const arc=a.map(x=>({p:x.p,start:x.start*24/U/5,end:x.end*24/U/5}));
const grid=(s,n)=>s.filter(x=>x.start*n%(75*U)===0).map(x=>x.p);
const counts={same:0,different:0,byPair:{}};
for(let t=0;t<72*U;t++){let x=state(d,t),y=state(r,t);if(x===y)counts.same++;else counts.different++;let k=x+"/"+y;counts.byPair[k]=(counts.byPair[k]??0)+1;}
check(counts.same+counts.different===72*U,"coverage");check(counts.different>0,"nonidentical");check(r.every((x,i)=>x.start*25===a[i].start*24&&x.end*25===a[i].end*24),"affine boundaries");check(d.slice(0,7).every((x,i)=>x.start===a[i].start&&x.end===a[i].end),"delete retains planets");
const sub=a.flatMap(x=>{let i=order.slice(0,7).indexOf(x.p);return i<0?[{major:x.p,minor:null,start:x.start,end:x.end}]:Array.from({length:7},(_,j)=>({major:x.p,minor:order[(i+j)%7],start:x.start+(x.end-x.start)*j/7,end:x.start+(x.end-x.start)*(j+1)/7}))});
check(sub.length===51,"49+2");check(sub.every((x,i)=>i===0||x.start===sub[i-1].end),"sub contiguous");
out.models[sect]={original:a,deleteNorth:d,scale24over25:r,angularBoundaries75:arc,weightedStartCoincidentWithTwelveEqual:grid(a,12),weightedStartCoincidentWithNineEqual:grid(a,9),comparison:counts,subperiods:sub};
}
check(Object.values(w).reduce((a,b)=>a+b,0)===75,"sum");check(Object.values(w).slice(0,7).reduce((a,b)=>a+b,0)===70,"seven sum");out.ocrHeadOneTotal=73;check(out.ocrHeadOneTotal!==72,"OCR");out.checks=checks;return out;
}
console.log(JSON.stringify(experiment(),null,2));
