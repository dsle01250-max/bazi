// IR113: expanded secondary transcription from lhttjdr qizheng,
// not an independent original-plate reading. Prior P374 four rows = development only.
const H='角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸', B='子丑寅卯辰巳午未申酉戌亥';
const R=[12.1,9.2,16.3,5.6,6.5,19.1,10.4,25.2,7.2,11.35,8.9575,15.4,17.1,8.6,16.6,11.8,15.6,11.3,17.4,.05,11.1,33.3,2.2,13.3,6.3,17.25,18.75,17.3];
const Y=[12.87,9.56,16.4,5.48,6.27,17.95,9.59,23.47,6.9,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.5,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75];
const edges=[['女',2.0638],['斗',3.7685],['尾',3.0115],['氐',1.1452],['轸',10.0797],['张',15.2606],['柳',3.868],['井',8.3494],['毕',6.8805],['胃',3.7456],['奎',1.7363],['危',12.6491]];
const segs=[
 [['危',11,1],['虚',9,1],['女',11,2]],
 [['女',1,0],['牛',6,0],['斗',23,3]],
 [['斗',2,0],['箕',10,0],['尾',18,3]],
 [['尾',2,1],['心',6,1],['房',5,0],['氐',16,1]],
 [['氐',0,0],['亢',9,1],['角',12,1],['轸',17,10]],
 [['轸',9,1],['翼',19,1],['张',16,15]],
 [['张',14,1],['星',6,1],['柳',13,4]],
 [['柳',3,0],['鬼',2,0],['井',30,8]],
 [['井',7,0],['参',10,1],['觜',0,0],['毕',16,6]],
 [['毕',5,0],['昴',10,0],['胃',15,3]],
 [['胃',2,1],['娄',12,1],['奎',16,1]],
 [['奎',0,0],['壁',8,1],['室',17,1],['危',15,12]]
];
const rows=segs.map(s=>s.flatMap(([h,a,b])=>Array.from({length:a-b+1},(_,i)=>h+(a-i))));
if(rows.some(r=>r.length!==30))throw Error('row');
const flat=rows.flat(),counts=[...H].map(h=>flat.filter(s=>s[0]===h).length);
const mod=(x,m)=>(x%m+m)%m,round=x=>+x.toFixed(6);
const train=[0,1,5,6],hold=[2,3,4,7,8,9,10,11];
let adjacent=0,cross=[],same=0;
for(let i=0;i<360;i++){
 const a=flat[i],b=flat[(i+1)%360];
 if(a[0]===b[0]){same++;if(+a.slice(1)-+b.slice(1)===1)adjacent++}
 else cross.push({a,b,correctOrder:mod(H.indexOf(a[0])-H.indexOf(b[0]),28)===1});
}
function quotas(w){
 const c=w.reduce((a,b)=>a+b,0),q=w.map(x=>x*360/c),base=q.map(Math.floor);
 const rank=q.map((x,i)=>[x-base[i],i]).sort((a,b)=>b[0]-a[0]||a[1]-b[1]);
 const n=360-base.reduce((a,b)=>a+b,0);for(let j=0;j<n;j++)base[rank[j][1]]++;
 const nearest=q.map(Math.round);
 const result={};
 for(const [k,v] of [['largestRemainder',base],['nearest',nearest],['rawNearest',w.map(Math.round)]])result[k]={total:v.reduce((a,b)=>a+b,0),matchingLodges:v.filter((x,i)=>x===counts[i]).length,L1:v.reduce((a,x,i)=>a+Math.abs(x-counts[i]),0),perLodge:v};
 return result;
}
const cum=[0];for(const x of Y)cum.push(cum.at(-1)+x);const C=cum.at(-1);
const pos=(h,d)=>cum[H.indexOf(h)]+d, e=edges.map(x=>pos(...x));
const label=(x,fn)=>{x=mod(x,C);let j=cum.findLastIndex((v,i)=>i<28&&v<=x+1e-9);return H[j]+fn(x-cum[j]);};
const rules=[];
for(const model of ['globalUniform','palaceUniform','oldDegreeFromBoundary'])
 for(const offset of [0,.5,1])
  for(const [quant,fn] of [['floor',x=>Math.floor(x+1e-9)],['nearest',Math.round],['ceil',x=>Math.ceil(x-1e-9)]]){
 const pred=rows.map((r,i)=>{let hi=e[(i+11)%12],lo=e[i],width=mod(hi-lo,C);return r.map((_,k)=>label(model==='globalUniform'?e[11]-(30*i+k+offset)*C/360:hi-(k+offset)*(model==='palaceUniform'?width/30:1),fn))});
 const per=rows.map((r,i)=>r.filter((v,k)=>v===pred[i][k]).length);
 rules.push({model,offset,quant,per,train:train.reduce((t,i)=>t+per[i],0),holdout:hold.reduce((t,i)=>t+per[i],0)});
}
const bestTrain=Math.max(...rules.map(r=>r.train)),best=rules.filter(r=>r.train===bestTrain);
const countRows=[...H].map((h,i)=>({h,count:counts[i],min:Math.min(...flat.filter(x=>x[0]===h).map(x=>+x.slice(1))),max:Math.max(...flat.filter(x=>x[0]===h).map(x=>+x.slice(1))),R:R[i],Y:Y[i]}));
const result={scope:'modern full transcription, previous 4 rows development, newly accessible 8 rows held out from selection; not an original-plate blind test',rows,countRows,ring:{cells:flat.length,unique:new Set(flat).size,same,adjacent,cross},quota:{R:quotas(R),Y:quotas(Y)},rules,bestTrain,best,postHocHoldoutBest:Math.max(...rules.map(r=>r.holdout))};
if(result.ring.unique!==360||cross.length!==28||adjacent!==332||!cross.every(r=>r.correctOrder)||bestTrain!==92||best[0].holdout!==103)throw Error('ring or model regression');
console.log(JSON.stringify(result,null,2));
