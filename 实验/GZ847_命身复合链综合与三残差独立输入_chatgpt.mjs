import {readFileSync} from 'node:fs';
function run(base,star){
 const mod=x=>(x%12+12)%12,R=n=>Array.from({length:n},(_,i)=>i),G=v=>+(v>=3&&v<=8),checks=[],ck=(n,v)=>{if(!v)throw Error(n);checks.push(n)};
 const fields=["k","C","X","M","S","g"];
 function encode(m,h,J,K,v){return {k:mod(J-v),C:mod(J+3-h),X:mod(K+h+3),M:mod(m+1-h),S:mod(m+1+h),g:G(v)}}
 function decode(o){const q=mod(o.S-o.M);if(q%2)return null;const d=mod(o.C-o.k-3),r=q/2,h=G(mod(r+d))===o.g?r:r+6;return [mod(o.M+h-1)||12,h,mod(o.C+h-3),mod(o.X-h-3),mod(h+d)]}
 const res=o=>[mod(o.C+o.S-5),mod(o.X+o.M-5),mod(o.C-o.k-3)];
 const vec=o=>fields.map(k=>o[k]),key=o=>vec(o).join(",");
 ck("frozen GZ846 baseline",base.rows.length===144&&base.rows.every(x=>{let o=encode(x.m,x.h,x.J,x.J,x.h);return o.k===x.k&&o.M===x.M&&o.S===x.S&&o.g===x.g&&o.C===x.C&&res(o).every(v=>!v)}));
 ck("frozen GZ817 star rows",star.rows.length===1728&&star.rows.every(row=>{let [J,K,h,C,X,M,S,ok]=row;return C===mod(J+3-h)&&X===mod(K+h+3)&&ok===(J===K)&&M===mod(2-J-h)&&S===mod(2-J+h)}));
 const classes=[],full=new Set(),dropped=fields.map(()=>new Set()),sample={};let n=0,weak=0,weakFalse=0,double=0,doubleFalse=0,fullMatch=0,allDecode=true,allResidual=true;
 for(const delta of R(12))for(const epsilon of R(12))for(const tau of R(12)){
  let ok=0,weakMatch=0,doubleMatch=0,fullCount=0;
  for(const row of base.rows){let {m,h}=row,J=mod(1-m+delta),K=mod(1-m+epsilon),v=mod(h+tau),o=encode(m,h,J,K,v),input=[m,h,J,K,v],rr=res(o),w=mod(o.k+o.S-2)===0,d=w&&rr[1]===0,f=rr.every(x=>!x);
   const same=decode(o).every((x,i)=>x===input[i]);allDecode&&=same;allResidual&&=rr[0]===delta&&rr[1]===epsilon&&rr[2]===tau;
   ok+=+same;weakMatch+=+w;doubleMatch+=+d;fullCount+=+f;n++;weak+=+w;weakFalse+=+(w&&(delta!==0||tau!==0));double+=+d;doubleFalse+=+(d&&!f);fullMatch+=+f;
   full.add(key(o));const arr=vec(o);for(let i=0;i<fields.length;i++)dropped[i].add(arr.filter((_,j)=>i!==j).join(","));
   if(row.m===1&&row.h===0){const s={input,output:o,residual:rr};if(delta===0&&epsilon===0&&tau===0)sample.base=s;if(delta===1&&epsilon===0&&tau===1)sample.cancel=s;if(delta===0&&epsilon===1&&tau===0)sample.lunar=s;}
  }
  classes.push({delta,epsilon,tau,n:144,decoded:ok,weakMatch,doubleMatch,fullCount});
 }
 const omissions=fields.map((field,i)=>({field,keys:dropped[i].size,fiber:n/dropped[i].size}));
 ck("all independent input residuals recovered",allResidual&&classes.length===1728);
 ck("all independent inputs decoded uniquely",allDecode&&n===248832&&full.size===n);
 ck("all six native address fields required in chosen set",omissions.map(x=>x.fiber).join()==="12,12,12,6,6,2");
 ck("weak matches and cancellation",weak===20736&&weakFalse===19008);
 ck("two apparent equalities still cancel",double===1728&&doubleFalse===1584&&fullMatch===144);
 ck("all residual classes each 144",classes.every(x=>x.decoded===144));
 ck("explicit cancellation witness",sample.cancel.output.k===sample.base.output.k&&sample.cancel.output.S===sample.base.output.S&&sample.cancel.output.M===sample.base.output.M&&sample.cancel.output.X===sample.base.output.X&&sample.cancel.output.C!==sample.base.output.C);
 const gatePair=R(12).map(tau=>({tau,opposed:R(12).filter(h=>G(mod(h+tau))!==G(mod(h+tau+6))).length}));
 ck("divination gate resolves antipodes after time residual known",gatePair.every(x=>x.opposed===12));
 return {scope:"Symbolic independent address inputs m,h,J,K,v; not a historical simultaneous chart, no physical assertion that Sun retains J across distinct times. J shared by construction, residual tau is branch-label difference, not necessarily time-zone shift. X from GZ817 conditional fixed-anchor star body; no whole-chart equivalence. Exhaustive results recorded by residual class, frozen 144-row base and executable formulas reproduce all rows.",fields,n,classes,omissions,weak,weakFalse,double,doubleFalse,fullMatch,sample,gatePair,checks}
}
console.log(JSON.stringify(run(...["原始证据/GZ846_命身天盘联合可逆与昼夜最小门控实际输出_chatgpt.json","原始证据/GZ817_星平日月双输入与紫微历月压缩条件及太阴反例_1728离散输入实际输出_chatgpt.json"].map(p=>JSON.parse(readFileSync(new URL('../'+p,import.meta.url),'utf8')))),null,2));
