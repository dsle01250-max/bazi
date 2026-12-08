// GZ909 actual V8; frozen GZ908 fields. Node CLI not run.
function run(old){
 const B=[..."子丑寅卯辰巳午未申酉戌亥"],E=[..."木火土金水"],core=[..."水土木木土火火土金金土水"],mod=x=>(x%12+12)%12,idx=b=>B.indexOf(b);
 const kin=[["木","亥","甲",["辰"],"未"],["火","寅","丙",["未"],"戌"],["土","巳","戊",["未","戌","丑"],"辰"],["金","巳","庚",["戌"],"丑"],["水","申","壬",["丑"],"辰"]];
 const K=kin.flatMap(([e,b,s,r,d])=>[[b,e,"父母"],[s,e,"兄弟"],...r.map(x=>[x,e,"姊妹"]),[d,e,"外孙"]]);
 const branch=K.filter(([b])=>B.includes(b));
 const overlaps=B.map(b=>({b,roles:branch.filter(x=>x[0]===b).map(x=>x.slice(1))})).filter(x=>x.roles.length>1);
 const mapped=old.native.map(([b,e,r])=>[b,e,r==="死"?"外孙":"父母"]);
 const offset=kin.map(([e,b,s,r,d])=>({e,parents:b,sisterSteps:r.map(x=>mod(idx(x)-idx(b))),outerStep:mod(idx(d)-idx(b))}));
 const dayiStem=[..."金水木火土"],dayiBranch=[..."火土水木"],dayiDirectional=[..."火金水木"];
 const stemAgrees=old.stemMixed.filter((x,i)=>x.observed===dayiStem[i]).length;
 const branchAgrees=old.branchMixed.filter((x,i)=>x.x===dayiBranch[i]).length;
 const directionalAgrees=old.branchMixed.filter((x,i)=>x.x===dayiDirectional[i]).length;
 const observed={month:1,stem:"甲",dayBranch:"子",hour:"辰",first:"寅",firstUnder:"未",last:"辰",firstGeneral:"勾陳",lastGeneral:"玄武",kin:"外孙"};
 const r=mod(idx(observed.first)-idx(observed.firstUnder)),g=mod(idx(observed.hour)+r);
 const rel=(a,b)=>{let x=E.indexOf(a),y=E.indexOf(b);return (y-x+5)%5===2?"上克下":(x-y+5)%5===2?"下克上":"无克"};
 const p=(b)=>B[mod(idx(b)+r)];
 const lessons=[["甲",p("寅"),"木"],[p("寅"),p(p("寅")),core[idx(p("寅"))]],["子",p("子"),"水"],[p("子"),p(p("子")),core[idx(p("子"))]]].map(([lower,upper,le])=>({lower,upper,relation:rel(core[idx(upper)],le),sameParity:idx(upper)%2===0}));
 const candidates=lessons.filter(x=>x.relation==="上克下"&&x.sameParity);
 const first=candidates[0]?.upper,transmissions=[first,p(first),p(p(first))];
 const roleAt=(b,e)=>branch.find(x=>x[0]===b&&x[1]===e)?.[2]??null;
 const lowerRole=roleAt(observed.firstUnder,"木"),upperRole=roleAt(first,"木"),lastRole=roleAt(observed.last,"木");
 const gen=["天乙","螣蛇","朱雀","六合","勾陳","青龍","天空","白虎","太常","玄武","太陰","天后"];
 let ring=[];for(let anchor=0;anchor<12;anchor++)for(let dir of [1,-1]){const at=s=>B[mod(anchor+dir*gen.indexOf(s))];ring.push({anchor:B[anchor],dir,first:at(observed.firstGeneral),last:at(observed.lastGeneral)});}
 const joint=ring.filter(x=>x.first===observed.first&&x.last===observed.last),firstNative=ring.filter(x=>["丑","未"].includes(x.anchor)&&x.first===observed.first);
 const checks={kin22:K.length===22,branch17:branch.length===17,nativeRoles10:mapped.every(x=>K.some(y=>y.join()===x.join())),ordinaryOffsets:offset.filter(x=>x.e!=="土").every(x=>x.sisterSteps[0]===5&&x.outerStep===8),soilException:offset.find(x=>x.e==="土").outerStep===11,stemFive:stemAgrees===5,dayiBranchThree:branchAgrees===3,dayiDirectionalFour:directionalAgrees===4,rotationSeven:r===7,monthGeneralHai:B[g]==="亥",threeUpperControl:lessons.filter(x=>x.relation==="上克下").length===3,oneParity:candidates.length===1&&first==="寅",transmission:transmissions.join()==="寅,酉,辰",kinLowerOnly:lowerRole==="外孙"&&upperRole===null&&lastRole==="姊妹",noGeneralRing:joint.length===0,noNativeFirst:firstNative.length===0};
 for(let [k,v] of Object.entries(checks))if(!v)throw Error(k);
 return {kin,K,overlaps,mapped,offset,comparison:{stemAgrees,branchAgrees,directionalAgrees,dayiStem,dayiBranch,dayiDirectional},example:{observed,r,impliedMonthGeneral:B[g],lessons,candidates,transmissions,lowerRole,upperRole,lastRole},generals:{ring,joint,firstNative,scope:"one ordinary fixed anchor/direction ring; possible variant or textual error unresolved"},assertions:Object.keys(checks)};
}
console.log(JSON.stringify(run({"native":[["寅","火","生"],["辰","水","死"],["辰","土","死"],["巳","金","生"],["巳","土","寄生"],["未","木","死"],["申","水","生"],["戌","火","死"],["亥","木","生"],["丑","金","死"]],"stemMixed":[{"e":"木","carrier":"乙","partner":"庚","observed":"金","control":"金","child":"火"},{"e":"火","carrier":"丁","partner":"壬","observed":"水","control":"水","child":"土"},{"e":"土","carrier":"己","partner":"甲","observed":"木","control":"木","child":"金"},{"e":"金","carrier":"辛","partner":"丙","observed":"火","control":"火","child":"水"},{"e":"水","carrier":"癸","partner":"戊","observed":"土","control":"土","child":"木"}],"branchMixed":[{"b":"寅","e":"木","x":"火","child":"火","control":"金","nextSeason":"火"},{"b":"巳","e":"火","x":"金","child":"土","control":"水","nextSeason":"金"},{"b":"申","e":"金","x":"水","child":"水","control":"火","nextSeason":"水"},{"b":"亥","e":"水","x":"木","child":"木","control":"土","nextSeason":"木"}]}),null,2));
