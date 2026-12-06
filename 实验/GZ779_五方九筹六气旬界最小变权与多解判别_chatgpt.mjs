// GZ779 frozen GZ613 origins; see source hashes.
function run(orig){
 const checks=[],ck=(k,v)=>{if(!v)throw Error(k);checks.push(k)};
 ck("five frozen source budgets",orig.length===5&&orig.every(([_,p,q,m])=>p===9-m));
 function solve(requiredCuts,blocks){
  const segments=Array.from(new Set([0,90,...requiredCuts,...blocks.map(x=>x[0])])).sort((a,b)=>a-b);
  const dp=new Map(), key=(t,n)=>`${t}/${n}`, fixed=new Map(blocks);
  dp.set("0/0",{cost:0,count:1n,w:[]});
  for(let t=0;t<90;t++)for(let n=0;n<45;n++){
   const a=dp.get(key(t,n));if(!a)continue;
   const next=segments.find(x=>x>t);
   for(const w of [1,2,3]){
    const end=t+w,nn=n+1;
    if(end>next||end>90||(fixed.has(end)&&fixed.get(end)!==nn))continue;
    const k=key(end,nn),cost=a.cost+(w!==2?1:0),o=dp.get(k);
    if(!o||cost<o.cost)dp.set(k,{cost,count:a.count,w:[...a.w,w]});
    else if(cost===o.cost)o.count+=a.count;
   }
  }
  const res=dp.get("90/45");if(!res)return null;
  const bounds=[0];res.w.forEach(w=>bounds.push(bounds.at(-1)+w));
  return {cuts:segments,blocks,minChanged:res.cost,count:String(res.count),witness:res.w,bounds,odd:res.w.map((w,i)=>({i:i+1,w})).filter(x=>x.w!==2),qiCounts:Array.from({length:6},(_,i)=>bounds.indexOf(15*(i+1))-bounds.indexOf(15*i)),sourceCounts:Array.from({length:5},(_,i)=>{const x=bounds.indexOf(18*i),y=bounds.indexOf(18*(i+1));return x<0||y<0?null:y-x})};
 }
 const qi=[15,30,45,60,75],xun=Array.from({length:8},(_,i)=>10*(i+1)),allSrc=[[18,9],[36,18],[54,27],[72,36],[90,45]],soil=[[72,36],[90,45]];
 const results=[["qi",qi,[[90,45]]],["qi_soil",qi,soil],["qi_all_sources",qi,allSrc],["qi_xun_soil",[...qi,...xun],soil],["qi_xun_all_sources",[...qi,...xun],allSrc]].map(([name,cuts,blocks])=>({name,...solve(cuts,blocks)}));
 ck("uniform two-day tokens miss three odd qi boundaries",qi.filter(x=>x%2).join()==="15,45,75");
 ck("each odd-length qi needs odd token; six changes lower bound attained",results.every(x=>x.minChanged===6));
 ck("witnesses attain all cuts and count constraints",results.every(x=>x.witness.length===45&&x.bounds.at(-1)===90&&x.cuts.every(y=>x.bounds.includes(y))&&x.blocks.every(([t,n])=>x.bounds[n]===t)));
 ck("minimal models nonunique",results.every(x=>BigInt(x.count)>1n));
 ck("balanced changed weights at every optimum",results.every(x=>x.odd.filter(a=>a.w===1).length===3&&x.odd.filter(a=>a.w===3).length===3));
 const final=results.at(-1);ck("all five sources fixed nine tokens and 18 days",final.sourceCounts.every(x=>x===9));
 const daySplit=qi.filter(x=>x%2).map(x=>({boundary:x,token:(x+1)/2,from:x-1,to:x+1}));ck("uniform alternative splits three distinct tokens",new Set(daySplit.map(x=>x.token)).size===3);
 // independent enumeration: each of six odd 15-day segments at the optimum has
 // exactly one odd token; select three with one 1-day token (8 tokens), three
 // with one 3-day token (7 tokens). Enumerate placements, then filter endpoints.
 let count=Array(5).fill(0), masks=0;
 for(let mask=0;mask<64;mask++){
  const lens=Array.from({length:6},(_,j)=>(mask>>j)&1?8:7);
  if(lens.reduce((a,b)=>a+b,0)!==45)continue;masks++;
  function rec(j,ws){
   if(j===6){
    let t=0;const ends=[0];for(const w of ws){t+=w;ends.push(t)}
    for(let k=0;k<results.length;k++){const x=results[k];if(x.cuts.every(z=>ends.includes(z))&&x.blocks.every(([d,n])=>ends[n]===d))count[k]++}
    return;
   }
   for(let k=0;k<lens[j];k++){const w=Array(lens[j]).fill(2);w[k]=lens[j]===8?1:3;rec(j+1,ws.concat(w))}
  }rec(0,[]);
 }
 ck("independent exhaustive placements agree with DP all five",results.every((x,i)=>BigInt(x.count)===BigInt(count[i]))&&masks===20);
 return {scope:"Conditional nominal 90-day season; 45 sequential tokens, weights 1,2,3 integer nominal days, selected cuts align with token endpoints. Contiguous source order and equal 18-day block constraint counterfactual, not textual. Xun grid nominal; not actual day/hour or 36 animals.",checks,orig,results,daySplit,independent:{masks,count}};
}
const orig=[["水",1,8,8],["木",3,6,6],["土",5,4,4],["金",7,2,2],["火",9,null,0]];
console.log(JSON.stringify(run(orig),null,2));
