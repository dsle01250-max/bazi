function run(){
const mod=(x,m)=>(x%m+m)%m, name="室 壁 奎 娄 胃 昴 毕 觜 参 井 鬼 柳 星 张 翼 轸 角 亢 氐 房 心 尾 箕 斗 牛 女 虚 危".split(" ");
const rows={A:[1,3,5,7,10,12,15,17,20,22,24,26],B:[1,3,5,7,10,12,14,17,19,21,24,26],C:[1,3,5,8,10,12,15,17,19,22,24,26],H:[1,[3,4],5,7,10,14,15,18,20,22,25,27],W:[1,2,4,7,10,12,14,16,18,21,24,26],solar:[1,3,5,7,10,12,14,16,19,21,24,26],proposed:[1,4,6,8,11,13,15,18,20,22,25,27]};
const w={shi:[16,9,16,12,14,11,16,2,9,33,4,15,7,18,18,17,12,9,15,5,5,18,11.25,26,8,12,10,17],gan:[20,15,12,15,11,15,15,6,9,29,5,18,13,13,13,16,12,9,17,7,12,9,10,22,9,10,14,9],ruyin:[20,15,11,15,11,15,15,6,9,29,5,18,13,13,13,16,12,11,17,7,11,9,10,22,9,10,14,9]};
const is=(x,y)=>Array.isArray(y)?y.includes(x):x===y;
const res={};
// Scale all distances by 48: widths, own-circle step, 365.25/12, half-month anchor all exact on this grid except fixed anchors for own 365 /12 half step is also integer.
for(const [key,ws] of Object.entries(w)){
 let u=ws.map(x=>x*48),L=u.reduce((s,x)=>s+x,0),starts=[0];for(let x of u)starts.push(starts.at(-1)+x);
 const ix=(x)=>{x=mod(x,L);return 1+starts.slice(1).findIndex(y=>x<y)};
 res[key]={L:L/48,room:starts.map(x=>x/48),steps:{}};
 for(const step of [...new Set([L/12,365.25*48/12])]){
 const edges=[...new Set([0,L,...Array.from({length:12},(_,i)=>starts.slice(0,-1).map(x=>mod(x-i*step,L))).flat()])].sort((a,b)=>a-b);
 const out={};
 for(const [r,rr] of Object.entries(rows)){
 const seg=edges.slice(0,-1).map((a,i)=>{let b=edges[i+1],pred=rr.map((_,j)=>ix((a+b)/2+j*step));return {a:a/48,b:b/48,pred,hit:pred.filter((v,j)=>is(v,rr[j])).length}});
 const best=Math.max(...seg.map(s=>s.hit));const bestSeg=seg.filter(s=>s.hit===best);
 out[r]={best,measure:bestSeg.reduce((s,x)=>s+x.b-x.a,0),segments:bestSeg};
 }
 const anchors={winterNiu:mod(starts[24]-10.5*step,L),autumnJiaoMid:mod(starts[16]-7.5*step,L),room5OneBased:4*48,room5ZeroBased:5*48,autumnJiaoShiftHalf:mod(starts[16]-7*step,L)};
 const fixed=Object.fromEntries(Object.entries(anchors).map(([k,p])=>{const pred=Array.from({length:12},(_,i)=>ix(p+i*step));return [k,{p:p/48,pred,hits:Object.fromEntries(Object.entries(rows).map(([r,rr])=>[r,pred.filter((v,i)=>is(v,rr[i])).length]))}]}));
 res[key].steps[(step/48).toFixed(8)]={free:out,fixed,partitions:edges.length-1};
 }
}
const diffs=Object.fromEntries(Object.entries(rows).filter(([k])=>["A","B","C","proposed"].includes(k)).map(([k,v])=>[k,v.map((x,i)=>mod(v[(i+1)%12]-x,28))]));
const heart=rows.B.map(x=>mod(21-x,28)+1);
const lunar={};
for(const [k,ds] of Object.entries(diffs)){
 const agg={};for(let mask=0;mask<4096;mask++){let lens=Array.from({length:12},(_,i)=>29+((mask>>i)&1)),N=lens.reduce((s,x)=>s+x,0);if(N!==354&&N!==355)continue;let err=ds.map((x,i)=>x-(lens[i]%28)),hits=err.filter(x=>x===0).length;let rec=agg[N]??={n:0,min:12,max:0,hist:Array(13).fill(0)};rec.n++;rec.min=Math.min(rec.min,hits);rec.max=Math.max(rec.max,hits);rec.hist[hits]++}
 lunar[k]=agg;
}
return {name,rows,w,res,diffs,heart,lunar,comparisons:Object.fromEntries(Object.entries(rows).map(([k,v])=>[k,{W:v.filter((x,i)=>is(rows.W[i],x)).length,solar:v.filter((x,i)=>is(rows.solar[i],x)).length}]))};
}
console.log(JSON.stringify(run(),null,2));
