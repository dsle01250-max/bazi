// GZ908 frozen GZ907 table only; independent Node not run.
function run(old){
 const B=[..."子丑寅卯辰巳午未申酉戌亥"],E=[..."木火土金水"],main=[..."水土木木土火火土金金土水"];
 // Actual p137 numbered entries, order retained. Death not silently equated to tomb.
 const native=[["寅","火","生"],["辰","水","死"],["辰","土","死"],["巳","金","生"],["巳","土","寄生"],["未","木","死"],["申","水","生"],["戌","火","死"],["亥","木","生"],["丑","金","死"]];
 const later=old.ten, key=([b,e])=>b+e, set=a=>new Set(a.map(key)),ns=set(native),ls=set(later);
 const match=[...ns].filter(x=>ls.has(x)),onlyNative=[...ns].filter(x=>!ls.has(x)),onlyLater=[...ls].filter(x=>!ns.has(x));
 const offsets=E.map(e=>{let a=native.find(x=>x[1]===e&&x[2]!=="死"),d=native.find(x=>x[1]===e&&x[2]==="死");return {e,birth:a[0],death:d[0],step:(B.indexOf(d[0])-B.indexOf(a[0])+12)%12}});
 const yin=[..."乙丁己辛癸"],partner=[..."庚壬甲丙戊"],observed=[..."金水木火土"],stemMixed=E.map((e,i)=>({e,carrier:yin[i],partner:partner[i],observed:observed[i],control:E[(i+3)%5],child:E[(i+1)%5]}));
 const branchMixed=[["寅","木","火"],["巳","火","金"],["申","金","水"],["亥","水","木"]].map(([b,e,x])=>({b,e,x,child:E[(E.indexOf(e)+1)%5],control:E[(E.indexOf(e)+3)%5],nextSeason:E[(E.indexOf(e)+(e==="火"?2:1))%5]}));
 const hidden=["水","土金水","木火土","木","土木水","火金土","火土","土火木","金水土","金","土金火","水木"];
 const target=new Set(hidden.flatMap((s,i)=>[...s].map(e=>B[i]+e))), base=main.map((e,i)=>[B[i],e]),rema=[["辰","木"],["未","火"],["戌","金"],["丑","水"]];
 const n1=set([...base,...native]),n2=set([...base,...native,...rema]),both=new Set([...n2,...ls]);
 const missing=s=>[...target].filter(x=>!s.has(x));
 const affine=[];for(let a of [1,5,7,11])for(let t=0;t<12;t++){let mapped=native.map(([b,e])=>[B[(a*B.indexOf(b)+t)%12],e]);if([...set(mapped)].every(x=>ls.has(x)))affine.push([a,t]);}
 const q={season:90,soilEach:18,soilYear:4*18,otherEach:90-18,otherYear:4*(90-18),total:4*90,conditionalEqualMonthRemainder:30-18};
 const checks={numberedTen:native.length===10&&ns.size===10,positionNine:match.length===9,soleChange:onlyNative.join()==="巳土"&&onlyLater.join()==="申土",soilStep11:offsets.find(x=>x.e==="土").step===11,otherStep8:offsets.filter(x=>x.e!=="土").every(x=>x.step===8),noCommonAffine:affine.length===0,stemControlFive:stemMixed.every(x=>x.observed===x.control),stemNotChild:stemMixed.every(x=>x.observed!==x.child),branchChildThree:branchMixed.filter(x=>x.x===x.child).length===3,branchFireSkipsSoil:branchMixed.every(x=>x.x===x.nextSeason),noOverlapCarrierRules:branchMixed.every(x=>x.x!==x.control),quarter72:q.soilYear===72&&q.otherEach===72&&q.total===360,projection25:n2.size===25&&missing(n2).join()==="寅土,午土,申土",union26:both.size===26&&missing(both).join()==="寅土,午土"};
 for(const [k,v] of Object.entries(checks))if(!v)throw Error(k);
 return {native,later,match,onlyNative,onlyLater,offsets,affine,stemMixed,branchMixed,q,projection:{target:target.size,baseNative:n1.size,withRemainder:n2.size,missing:missing(n2),unionLater:both.size,unionMissing:missing(both)},assertions:Object.keys(checks)};
}
console.log(JSON.stringify(run({"ten":[["亥","木","生"],["未","木","墓"],["寅","火","生"],["戌","火","墓"],["申","土","生"],["辰","土","墓"],["巳","金","生"],["丑","金","墓"],["申","水","生"],["辰","水","墓"]]}),null,2));
