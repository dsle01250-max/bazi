import fs from 'node:fs';
// Usage: node <script> <GZ900 output> <GZ905 output>
function run(old,ten){
 const M=x=>(x%12+12)%12, B="子丑寅卯辰巳午未申酉戌亥";
 const axes=["Y","B","D","H"], layout=(r,q)=>q.flatMap(a=>[M(a+r),M(a+2*r),M(a+3*r)]);
 const invariant=v=>{let r=M(v[1]-v[0]);return [0,3,6,9].every(i=>M(v[i+1]-v[i])===r&&M(v[i+2]-v[i+1])===r);};
 const recover=v=>{let d={J:0};for(let j=0;j<8;j++)for(let i of old.rankTree){let [a,b]=old.edges[i];if(d[a]!==undefined&&d[b]===undefined)d[b]=M(d[a]-v[i]);if(d[b]!==undefined&&d[a]===undefined)d[a]=M(d[b]+v[i]);}return old.edges.every(([a,b],i)=>d[a]!==undefined&&d[b]!==undefined&&M(d[a]-d[b])===v[i]);};
 let intersection=[],count=0,absolute=new Set(),relative=new Set(),byR={};
 for(let r=0;r<12;r++)for(let y=0;y<12;y++)for(let b=0;b<12;b++)for(let d=0;d<12;d++)for(let h=0;h<12;h++){
  let v=layout(r,[y,b,d,h]);count++;absolute.add(v.join());relative.add(v.map(x=>M(x-v[0])).join());if(recover(v)){intersection.push({r,anchors:[y,b,d,h],v});byR[r]=(byR[r]||0)+1;}
 }
 const sequence=(start,first)=>{let p=start,a=[p];for(let i=0;i<12;i++){p=M(p+(i%2===0?first:2-first));a.push(p);}return a;};
 const alternation=[-3,5].map(first=>{let a=sequence(0,first);return {first,second:2-first,addresses:a,branches:a.map(i=>B[i]),distinct:new Set(a.slice(0,12)).size,returnAt12:a[12]===a[0],even:a.filter((_,i)=>i%2===0),odd:a.filter((_,i)=>i%2===1)};});
 const witness=old.witness.rotations;const original=old.witness.input;const sample=layout(M(original.J-original.H),[original.Y,original.B,original.D,original.H]);
 const comparison={sameRawAtIndex:sample.filter((x,i)=>x===witness[i]).length,sample,witness,witnessFitsFourAxis:invariant(witness),sampleFitsGuestGraph:recover(sample)};
 const assertions=[];const check=(k,v)=>{if(!v)throw Error(k);assertions.push(k);};
 check("reuseOldGraph",old.global.rank===7&&ten.graph.rank===7);check("oldWitnessValid",recover(witness));check("oldTenDuplicate",ten.graph.distinctEdges===9);
 check("count",count===12**5);check("injective",absolute.size===count);check("relative",relative.size===12**4);check("invariantSample",invariant(sample));check("oldWitnessNotFourAxis",!invariant(witness));
 check("intersectionStrict",intersection.length<count&&intersection.length<old.global.relativeStates);check("intersectionInvariants",intersection.every(x=>invariant(x.v)&&recover(x.v)));
 check("bothAlternateCover",alternation.every(x=>x.distinct===12&&x.returnAt12));check("decemberExample",alternation[0].branches.slice(0,3).join("")==="子酉寅");
 check("evenSameOddDifferent",alternation[0].even.join()===alternation[1].even.join()&&alternation[0].odd.every((x,i)=>x!==alternation[1].odd[i]));
 check("twoStepCommutes",M(-3+5)===M(5-3));check("firstStepDistinct",M(-3)!==M(5));
 return {scope:"Four-anchor three-transmission conditional ordinary P translation; excludes exceptional transmission rules and real calendrical constraints. Raw vector intersection is numerical only, not equivalence of rotations and upper addresses. Alternation assumes successive offsets; December example supports first three only.",axes,oldGuestRelative:old.global.relativeStates,oldTenRank:ten.graph.rank,count,absoluteCount:absolute.size,relativeCount:relative.size,ratioRelative:old.global.relativeStates/relative.size,intersectionCount:intersection.length,intersection,byR,alternation,comparison,assertions};
}
console.log(JSON.stringify(run(...process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8')))),null,2));
