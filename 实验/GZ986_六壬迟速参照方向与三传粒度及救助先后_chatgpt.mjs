function experiment(){
 const mod=x=>((x%12)+12)%12;
 const source=[{id:"四月戊寅午时",J:8,h:6,stem:5,day:2,g:11,q:1,sign:1,use:4,want:"fast"},{id:"正月壬子辰时",J:11,h:4,stem:11,day:0,g:10,q:5,sign:-1,use:6,want:"slow"}];
 const front=(d,k)=>d===0?"anchor":d<=k?"fast":"slow";
 const cases=source.map(x=>{let r=mod(x.J-x.h),p=b=>mod(b+r),ground=[x.stem,x.day,mod(x.use-r)],sky=ground.map(p),directed=ground.map(b=>mod(x.sign*(b-x.g))),skyDirected=sky.map(b=>mod(x.sign*(b-x.q))),fixed=ground.map(b=>mod(b-x.g));return {...x,r,ground,sky,directed,skyDirected,fixed,k5:directed.map(d=>front(d,5)),k6:directed.map(d=>front(d,6)),fixed6:fixed.map(d=>front(d,6)),qCheck:p(x.g)===x.q};});
 const shifts=[];for(let g=0;g<12;g++)for(let x=0;x<12;x++)for(const s of [1,-1])shifts.push({g,x,s,d:mod(s*(x-g)),f5:front(mod(s*(x-g)),5),f6:front(mod(s*(x-g)),6)});
 const grain=[];for(let m=0;m<4;m++)for(let e=0;e<4;e++)grain.push({seq:[0,m,e],bothMonthDay:[1,2].includes(m)&&[1,2].includes(e),anyMonthDay:[1,2].includes(m)||[1,2].includes(e),monotone:m<=e});
 const precedence=[];for(let r=1;r<=3;r++)for(let h=1;h<=3;h++)precedence.push({rescue:r,hazard:h,rule:r<h?"early":r>h?"late":"tie-open"});
 const permutations=[["R","H","N"],["R","N","H"],["H","R","N"],["H","N","R"],["N","R","H"],["N","H","R"]].map(seq=>({seq,early:seq.indexOf("R")<seq.indexOf("H")}));
 const tests={anchors:cases.every(x=>x.qCheck),sameFrame:cases.every(x=>JSON.stringify(x.directed)===JSON.stringify(x.skyDirected)),k5Conflict:cases[0].k5.includes("slow"),k6Fits:cases.every(x=>x.k6.every(y=>y===x.want)),fixedFails:cases[1].fixed6.every(y=>y==="fast"),oppositeOnly:shifts.filter(x=>x.f5!==x.f6).length===24&&shifts.filter(x=>x.f5!==x.f6).every(x=>x.d===6),grainBoth:grain.filter(x=>x.bothMonthDay).length===4,grainAny:grain.filter(x=>x.anyMonthDay).length===12,grainReversal:grain.filter(x=>x.bothMonthDay&&!x.monotone).length===1,precedence: ["early","late","tie-open"].every(k=>precedence.filter(x=>x.rule===k).length===3),bagCollision:permutations.filter(x=>x.early).length===3&&permutations.every(x=>x.seq.slice().sort().join("")==="HNR")};
 if(!Object.values(tests).every(Boolean))throw Error(JSON.stringify(tests));return {cases,shifts,grain,precedence,permutations,tests};
}
console.log(JSON.stringify(experiment(),null,2));
