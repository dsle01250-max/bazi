import fs from 'node:fs';
// Usage: node <script> <GZ619 output> <GZ918 output> <GZ614 output>
function run(t,k,n){
 const A={木:11,火:2,土:8,金:5,水:8},mod=(x,n)=>(x%n+n)%n;
 const p=i=>n.sex[i].pillar,C=t.rows.map(x=>x.combinedIndex),role=new Map(k.role.map(x=>[x.e,x]));
 const counts={},examples={},assertions=[];const add=(key,ex)=>{counts[key]=(counts[key]||0)+1;if(!examples[key])examples[key]=ex};
 const check=(name,v)=>{if(!v)throw Error(name);assertions.push(name)};
 for(let y=0;y<60;y++){let z=role.get(n.sex[y].element),ab=[A[z.father],A[z.mother]];
 for(let j=0;j<12;j++){let m=mod(12*(y%5)+2+j,60),f=mod(m-9,60),ex=[p(y),p(m),p(f)];
 for(let g of ["same","combine","adjacent"]){let dg=mod(m-y,10);if(!(g==="same"?dg===0:g==="combine"?dg===5:dg===1||dg===9))continue;
 add("father."+g+".stem",ex);
 if(ab.includes(y%12)&&ab.includes(m%12))add("father."+g+".bothEither",ex);
 if(y%12===m%12&&ab.includes(y%12))add("father."+g+".sameAddress",ex);
 if(y%12===ab[0]&&m%12===ab[1])add("father."+g+".fatherMother",ex);
 if(y%12===ab[1]&&m%12===ab[0])add("father."+g+".motherFather",ex);
 }}}
 for(let g of ["same","combine","adjacent"])for(let field of ["stem","bothEither","sameAddress","fatherMother","motherFather"])counts["father."+g+"."+field]??=0;
 for(let d=0;d<60;d++)for(let b=0;b<12;b++){
 let u=mod(12*(d%5)+b,60),ex=[p(d),p(u)];
 if(d===u)add("dayHourSame",ex);
 if(C[d]===u)add("dayCombinedHour",ex);
 if(C[u]===d)add("hourCombinedDay",ex);
 if(C[d]===d)add("CdayEqualsDay",ex);
 if(C[u]===u)add("ChourEqualsHour",ex);
 if(C[d]===d&&C[d]===u)add("CdayEqualsBoth",ex);
 if(C[u]===d&&C[u]===u)add("ChourEqualsBoth",ex);
 }
 const maternal={};for(let y=0;y<60;y++){let e=n.sex[y].element,z=role.get(e);for(let j=0;j<12;j++){let m=mod(12*(y%5)+2+j,60),f=mod(m-9,60);
 for(let d=0;d<60;d++)for(let b=0;b<12;b++){let u=mod(12*(d%5)+b,60);
 for(let [label,v] of [["F",f],["CD",C[d]],["CH",C[u]]]){
 let eqD=v===d,eqH=v===u;
 let gates=[["any",true]];
 for(let offset of [2,3])for(let [axis,el] of [["year",e],["mother",z.mother],["own",n.sex[v].element]])gates.push([axis+"Minus"+offset,v%12===mod(A[el]-offset,12)]);
 for(let [gate,ok] of gates){if(!ok)continue;let key=label+"."+gate;let z=maternal[key]??={eligible:0,day:0,hour:0,either:0,both:0};z.eligible++;z.day+=+eqD;z.hour+=+eqH;z.either+=+(eqD||eqH);z.both+=+(eqD&&eqH);}
 }}}}
 const zeroKeys=["CdayEqualsDay","ChourEqualsHour","CdayEqualsBoth","ChourEqualsBoth"];for(let x of zeroKeys)counts[x]??=0;
 check("oldCfixedFree",C.every((x,i)=>x!==i));check("oldCReciprocal",C.every((x,i)=>C[x]===i));check("twoParentStemDisjoint",["same","combine","adjacent"].reduce((s,x)=>s+counts["father."+x+".stem"],0)<720);
 check("CcannotEqualSelf",zeroKeys.every(x=>counts[x]===0));check("CcrossSymmetry",counts.dayCombinedHour===counts.hourCombinedDay);
 check("FbothReachable",maternal["F.any"].both===144);check("CDbothImpossible",maternal["CD.any"].both===0);check("CHbothImpossible",maternal["CH.any"].both===0);check("maternalCounts",Object.values(maternal).every(z=>z.either===z.day+z.hour-z.both));check("formalSpace",maternal["F.any"].eligible===518400);
 check("parentGateSeparates",counts["father.same.bothEither"]===0&&counts["father.combine.fatherMother"]===2&&counts["father.adjacent.motherFather"]===2);
 check("phaseOffsetsDiffer",JSON.stringify(maternal["F.ownMinus2"])!==JSON.stringify(maternal["F.ownMinus3"]));
 return {scope:"Formal symbolic addresses, not actual birth records or probability. Received-phase offsets birth minus 2 and minus 3 are rival proxies, not asserted native equivalence. Parent birth addresses use water-earth Shen shared forward anchors. F fixed month proxy and C transforms reused; source does not identify F or C for this rule.",counts,examples,maternal,assertions};
}
const inputs=process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8')));if(inputs.length!==3)throw Error('Need three frozen inputs');console.log(JSON.stringify(run(...inputs),null,2));
