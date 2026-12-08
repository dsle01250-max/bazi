function experiment(){
 const stems=["甲","乙","丙","丁","戊","己","庚","辛","壬","癸"],branches=["子","丑","寅","卯","辰","巳","午","未","申","酉","戌","亥"],p=[2,4,5,7,5,7,8,10,11,1],mod=(x,n)=>((x%n)+n)%n;
 const days=Array.from({length:60},(_,i)=>({i,pillar:stems[i%10]+branches[i%12],stem:i%10,branch:i%12,host:p[i%10]}));
 const cells=days.flatMap(d=>Array.from({length:12},(_,u)=>({i:d.i,u,day:u===d.host,branch:u===d.branch})));
 const counts=[0,0,0];for(const c of cells)counts[Number(c.day)+Number(c.branch)]++;
 const named=[{pillar:"戊子",u:0,type:"旬"},{pillar:"甲子",u:2,type:"朝晚"},{pillar:"丙寅",u:5,type:"氣"},{pillar:"庚午",u:8,type:"候"}].map(x=>{const d=days.find(y=>y.pillar===x.pillar);return {...x,...d,dayMatch:x.u===d.host,branchMatch:x.u===d.branch}});
 const sameSpring=Array.from({length:15},(_,k)=>({k,pillar:days[(named[2].i+k)%60].pillar,isFish:k>=10,fishExample:days[(named[2].i+k)%60].pillar==="庚午"}));
 const phase=Array.from({length:15},(_,k)=>({k,hou:Math.floor(k/5),qiRemaining:15-k,houRemaining:5-k%5,rollingQi:15,rollingHou:5}));
 const tests={sixty:days.length===60,hostEight:new Set(p).size===8,counts:JSON.stringify(counts)==="[605,110,5]",collision:days.filter(d=>d.branch===d.host).length===5,named:named.every((d,i)=>i===0?!d.dayMatch&&d.branchMatch:d.dayMatch&&!d.branchMatch),delta:mod(named[3].i-named[2].i,60)===4,sameSpring:!sameSpring.some(x=>x.isFish&&x.fishExample),fishOnlyDay4:sameSpring.filter(x=>x.fishExample).map(x=>x.k).join(",")==="4",qiBoundary:phase.filter(x=>x.qiRemaining===x.rollingQi).length===1,houBoundary:phase.filter(x=>x.houRemaining===x.rollingHou).length===3,containment:phase.every(x=>x.houRemaining<=x.qiRemaining)};
 if(!Object.values(tests).every(Boolean))throw Error(JSON.stringify({tests,counts,named}));return {days,cells,counts,named,sameSpring,phase,tests};
}
console.log(JSON.stringify(experiment(),null,2));
