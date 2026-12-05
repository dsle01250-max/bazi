import fs from 'node:fs';
function experiment(g622,g623,g664,g665){
 let checks=0;const ok=x=>{if(!x)throw Error("check "+(checks+1));checks++};
 const U=7290*120,Y=2662626,gz=i=>"甲乙丙丁戊己庚辛壬癸"[i%10]+"子丑寅卯辰巳午未申酉戌亥"[i%12],mod=(n,m)=>(n%m+m)%m,fmt=(t,u,p)=>({day:Math.floor(t/u),pillar:gz(mod(Math.floor(t/u)+p,60)),hour:mod(t,u)/u*24});
 const rows=[];for(const y of g623.rows){const W=y.winter.smallRemainder*120,P=y.winter.integerPhase;for(const [q,v] of y.four.entries()){const s=W+(15+30*q)*Y,j=s+20*Y,m=s+25*Y,b=s+30*Y,t=m-Y,forward=j+12*U,back=b-18*U,fixed36=s+36*U,scaled36=s+12*Y;
 const a=[t,forward,back,scaled36,fixed36].map(x=>fmt(x,U,P));const end=fmt(b,U,P);const delta=[forward-t,back-t].map(x=>x/U);
 ok(a[0].pillar===v.soil.day&&end.pillar===v.end.day&&end.day-a[0].day===v.soilDays);
 const wholeEnd=fmt(forward+18*U,U,P);rows.push({year:y.y,season:v.season,seasonStart:fmt(s,U,P),lastJie:fmt(j,U,P),mid:fmt(m,U,P),native:a[0],forward:a[1],back:a[2],end,scaled36:a[3],fixed36:a[4],forward18End:wholeEnd,delta,civilDiff:[a[1].day-a[0].day,a[2].day-a[0].day,a[4].day-a[3].day],budgets:[end.day-a[0].day,end.day-a[1].day,end.day-a[2].day],forwardGap:wholeEnd.day-end.day});
 }}
 ok(rows.length===240);ok(rows.every(x=>x.delta[0]<0&&x.delta[1]>0));ok(rows.every(x=>x.civilDiff[0]<=0&&x.civilDiff[1]>=0));ok(rows.every(x=>x.budgets[2]===18));
 const freq=a=>Object.fromEntries([...new Set(a)].sort((a,b)=>a-b).map(k=>[k,a.filter(x=>x===k).length]));
 const counts={forward:freq(rows.map(x=>x.civilDiff[0])),back:freq(rows.map(x=>x.civilDiff[1])),yin:freq(rows.map(x=>x.civilDiff[2])),budgets:[0,1,2].map(i=>freq(rows.map(x=>x.budgets[i]))),gap:freq(rows.map(x=>x.forwardGap))};
 const named=rows.filter(x=>x.year===1106);ok(named.length===4);ok(rows.filter(x=>x.year===1100).reduce((a,b)=>a+b.budgets[0],0)===74);
 const T=g664.U,phase=g664.epoch.rem*g664.scale,P=g664.epoch.pillar;const dayRows=g664.seasons.map((x,i)=>{const midIdx=[2,8,14,20][i],jieIdx=midIdx-1;let out={name:x.name};for(let type of ["mean","true"]){let a=x[type+"Start"],b=x[type+"End"],j=g664.terms[jieIdx][type];let A=fmt(phase+a,T,P),B=fmt(phase+b,T,P),F=fmt(phase+j+12*T,T,P),C=fmt(phase+b-18*T,T,P);out[type]={native:A,end:B,forward:F,back:C,diff:[F.day-A.day,C.day-A.day],durations:[B.day-A.day,B.day-F.day,18],delta:[(j+12*T-a)/T,(b-18*T-a)/T]};}return out;});
 ok(dayRows.every((x,i)=>x.mean.native.day===g664.named[i].meanStart.relativeDay&&x.true.native.day===g664.named[i].trueStart.relativeDay));
 // GZ665's saved monthly schedule: calculate native constant-q season overlap of soil labels (Xu), all 60 phases, no re-sorting.
 const stm=s=>s==="戊"||s==="己"||s==="戊己";let whole=[];
 for(const y of g623.rows){const W=y.winter.smallRemainder*120,P=y.winter.integerPhase,start=W+15*Y,end=start+120*Y;const a=Math.floor(start/U),b=Math.floor(end/U);let labels={};for(let i=0;i<12;i++){const s=start+i*10*Y,t=s+10*Y;let cur=s;for(let [k,[stem,n]] of g665.xu[i].entries()){let next=k===g665.xu[i].length-1?t:cur+n*U;for(let d=Math.floor(cur/U);d<Math.floor(next/U);d++)labels[d]=stem;cur=next;}}
 const rr=rows.filter(x=>x.year===y.y),soil=new Set(rr.flatMap(x=>Array.from({length:x.budgets[0]},(_,i)=>x.native.day+i)));let native=0,xu=0,both=0;for(let d=a;d<b;d++){ok(labels[d]!==undefined);let s=soil.has(d),t=stm(labels[d]);native+=+s;xu+=+t;both+=+(s&&t);}whole.push({year:y.y,days:b-a,native,xu,both,extra:xu-both,miss:native-both});
 }
 ok(whole.every(x=>x.native===g623.rows.find(y=>y.y===x.year).soilYear));ok(whole.every(x=>x.extra>0));ok(whole.length===60);
 return {scope:"Ji-yuan exact proportional mean qi from GZ623, historical epoch label 1106 is source-named, not independent dated almanac. Later Ming Zixingzi/Xu schedule counterfactual. Civil floor of endpoints; day 0 is saved tianzheng winter day, sexagenary labels from saved epoch. Dayan true substituted anchors are non-native counterfactual, epoch saved GZ664, no claim of historical promulgated chart. Assertions include per-day coverage, not independent statistical samples.",checks,counts,rows,named,dayRows,whole,wholeStats:{xu:freq(whole.map(x=>x.xu)),extra:freq(whole.map(x=>x.extra)),miss:freq(whole.map(x=>x.miss))},constants:{deltaForward:rows[0].delta[0],deltaBack:rows[0].delta[1],duration:24*Y/U,year:120*Y/U}};
}
console.log(JSON.stringify(experiment(...process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8'))))));
