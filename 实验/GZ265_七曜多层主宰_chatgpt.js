function audit(){
 const mod=(a,b)=>((a%b)+b)%b;
 const week=["日","月","火","水","木","金","土"],orbit=["土","木","火","日","金","水","月"];
 const g=a=>[mod(a,7),mod(2*Math.floor(a/30),7),mod(3*Math.floor(a/360),7)];
 const hour=(a,h)=>orbit[mod(3+24*a+h,7)];
 const counts=(arr)=>Object.fromEntries([...new Set(arr)].sort((a,b)=>a-b).map(x=>[x,arr.filter(y=>y===x).length]));
 const fibers=new Map(),joint=new Map(),noDay=new Map(),monthOnly=new Map(),yearMonth=new Map(),base=new Map(),baseY=new Map(),baseM=new Map();
 let exact=[0,0,0],boundary=0;
 for(let a=0;a<2520;a++){
 const v=g(a),keys=[v.join(),[...v,a%60].join(),v.slice(1).join(),v[1],v[2],[v[0],a%60].join(),[v[0],v[2],a%60].join(),[v[0],v[1],a%60].join()];
 for(const [m,k] of [[fibers,keys[0]],[joint,keys[1]],[noDay,keys[2]],[monthOnly,keys[3]],[yearMonth,keys[4]],[base,keys[5]],[baseY,keys[6]],[baseM,keys[7]]])m.set(k,(m.get(k)||0)+1);
 exact[0]+=+(week[v[0]]===hour(a,0));exact[1]+=+(week[v[1]]===hour(Math.floor(a/30)*30,0));exact[2]+=+(week[v[2]]===hour(Math.floor(a/360)*360,0));
 if(a%360===0)boundary+=+(v[0]===v[1]&&v[1]===v[2]);
 }
 const summarize=m=>({keys:m.size,fibers:counts([...m.values()])});
 const p=[7,30,360].map((_,i)=>{for(let k=1;k<=2520;k++)if(Array.from({length:2520},(_,a)=>g(a)[i]===g(a+k)[i]).every(Boolean))return k});
 const full=Array.from({length:2520},(_,a)=>g(a).join());let jointPeriod=0;for(let k=1;k<=2520;k++)if(full.every((x,a)=>x===full[(a+k)%2520])){jointPeriod=k;break}
 const idealVsFour={yearStart:[],monthStart:[],yearDaily:0,monthDaily:0,total:29220};
 for(let n=0;n<80;n++){const a=Math.floor(n*1461/4);idealVsFour.yearStart.push(+ (g(a)[2]===mod(a,7)));for(let m=0;m<12;m++){let d=Math.floor((n*12+m)*487/16);idealVsFour.monthStart.push(+(g(d)[1]===mod(d,7)));}}
 for(let a=0;a<29220;a++){const y=Math.floor(((a+1)*4-1)/1461),m=Math.floor(((a+1)*16-1)/487);idealVsFour.yearDaily+=+(g(a)[2]===mod(Math.floor(y*1461/4),7));idealVsFour.monthDaily+=+(g(a)[1]===mod(Math.floor(m*487/16),7))}
 let Y=new Map(),M=new Map(),D=new Map(),H=new Map();
 for(let y=0;y<35;y++)for(let m=0;m<12;m++){let b=(m+2)%12,stem=mod(2*y+2+m,10),w=g(360*y+30*m);for(const [map,key,value] of [[Y,y%5,w[2]],[M,`${b},${stem}`,w[1]],[D,w[2],y%5]]){if(!map.has(key))map.set(key,new Set());map.get(key).add(value)}}
 for(let d=0;d<35;d++)for(let h=0;h<12;h++){const s=mod(2*d+h,10),v=hour(d,2*h);let k=`${s},${h}`;if(!H.has(k))H.set(k,new Set());H.get(k).add(v)}
 const sz=m=>({keys:m.size,sizes:counts([...m.values()].map(s=>s.size))});
 return {periods:p,jointPeriod,exact,boundary,fibers:summarize(fibers),withSexagenary:summarize(joint),dayAndSexagenary:summarize(base),dayAndSexagenaryAndYear:summarize(baseY),dayAndSexagenaryAndMonth:summarize(baseM),monthYear:summarize(noDay),monthOnly:summarize(monthOnly),yearOnly:summarize(yearMonth),four:{yearStartMatches:idealVsFour.yearStart.reduce((a,b)=>a+b,0),yearStartTotal:80,monthStartMatches:idealVsFour.monthStart.reduce((a,b)=>a+b,0),monthStartTotal:960,yearDaily:idealVsFour.yearDaily,monthDaily:idealVsFour.monthDaily,total:29220},chinese:{yearClassToYearLord:sz(Y),monthPillarToMonthLord:sz(M),yearLordToYearClass:sz(D),hourPillarToFirstHora:sz(H)},day16Step:16%7,day24Step:24%7};
}
console.log(JSON.stringify(audit(),null,2));
