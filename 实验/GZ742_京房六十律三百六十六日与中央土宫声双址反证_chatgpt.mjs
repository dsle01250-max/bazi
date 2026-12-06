function run(){
 const groups=[
 ["黃鐘 色育 執始 丙盛 分動 質末",[1,6,6,6,6,6]],["大呂 分否 凌陰 少出",[8,8,8,6]],["太蔟 未知 時息 屈齊 隨期 形晉",[1,6,6,6,6,6]],["夾鐘 開時 族嘉 爭南",[6,8,8,8]],["姑洗 南授 變虞 路時 形始 依行",[1,6,6,6,5,7]],["中呂 南中 內負 物應",[8,7,8,7]],["蕤賓 南事 盛變 離宮 制時",[1,7,7,7,8]],["林鐘 謙待 去滅 安度 歸嘉 否與",[1,5,7,6,6,5]],["夷則 解形 去南 分積",[8,8,8,7]],["南呂 白呂 結躬 歸期 未卯 夷汗",[1,5,6,6,6,7]],["無射 閉掩 鄰齊 期保",[8,8,7,8]],["應鐘 分烏 遲內 未育 遲時",[1,7,8,8,6]]];
 const checks=[],ok=(n,b)=>{if(!b)throw Error(n);checks.push(n)},mod=(x,n)=>(x%n+n)%n;
 let cursor=0;const rows=[],months=groups.map(([names,ds],m)=>{let start=cursor;names.split(" ").forEach((name,j)=>{rows.push({i:rows.length,name,m,days:ds[j],start:cursor,end:cursor+ds[j],canGong:!["南事","分烏"].includes(name)});cursor+=ds[j]});return {m,base:names.split(" ")[0],start,end:cursor,days:cursor-start,n:ds.length}});
 const hist={};rows.forEach(x=>hist[x.days]=(hist[x.days]||0)+1);
 ok("60 actual rows",rows.length===60);ok("two explicit nongong",rows.filter(x=>!x.canGong).length===2);
 ok("366 total and half 183",cursor===366&&months[5].end===183);ok("duration histogram",JSON.stringify(hist)==='{"1":7,"5":4,"6":21,"7":11,"8":17}');
 const offsets=[0,2,4,7,9],roles=["宮","商","角","徵","羽"],baseNames=months.map(x=>x.base);
 const rotation=Array.from({length:12},(_,b)=>({base:baseNames[b],b,tones:offsets.map((v,i)=>({role:roles[i],pipe:baseNames[mod(b+v,12)]}))}));
 const h=rotation.flatMap(x=>x.tones.filter(t=>t.pipe==="黃鐘").map(t=>({base:x.base,role:t.role})));
 ok("one pipe has five roles",h.length===5&&new Set(h.map(t=>t.role)).size===5);
 const huainan=Array.from({length:24},(_,i)=>baseNames[i<=12?mod(-i,12):i-12]);
 const fixed=Array.from({length:24},(_,i)=>baseNames[Math.floor(i/2)]);
 const hfreq=Object.fromEntries(baseNames.map(n=>[n,huainan.filter(v=>v===n).length]));
 ok("Huainan 24 all twice",Object.values(hfreq).every(n=>n===2));
 const T=cursor,windows=[[27,45],[117,135],[207,225],[297,315]], edges=rows.map(x=>x.start);
 const bound=windows.flat(),scaled=bound.map(x=>({nominal:x,actualNumerator:x*T,denominator:360,exact:edges.some(e=>e*360===x*T)}));
 const raw=bound.map(x=>({nominal:x,hit:edges.includes(x),nearest:Math.min(...edges.map(e=>Math.abs(e-x)))}));
 const mask=Array.from({length:T},(_,d)=>windows.some(([a,b])=>d>=a&&d<b));
 const dp=Array(73).fill(null);dp[0]={hits:0,ids:[]};
 for(const r of rows){const hit=mask.slice(r.start,r.end).filter(Boolean).length;for(let k=72;k>=r.days;k--){if(dp[k-r.days]&&(!dp[k]||dp[k-r.days].hits+hit>dp[k].hits))dp[k]={hits:dp[k-r.days].hits+hit,ids:[...dp[k-r.days].ids,r.i]}}}
 const best=dp[72];ok("raw soil best 64",best&&best.hits===64&&best.ids.reduce((n,i)=>n+rows[i].days,0)===72);
 ok("raw one of eight scaled zero",raw.filter(x=>x.hit).length===1&&scaled.every(x=>!x.exact));
 const baseHits=months.filter(m=>m.start%30===0).length;
 return {scope:"Received Hou Han shu 60-lu table literal day counts; no calendar correction. Twelve-tone rotation is octave-reduced cyclic pitch-class abstraction, not equal temperament or exact physical retuning. Huainan 24 seasonal index distinct from 12-month readout. Soil windows nominal solstice-origin integer proxy, no actual historical term dates. DP arbitrary 72-day union upper bound.",checks,rows,months,hist,total:T,rotation,huangzhongRoles:h,huainan,fixed,comparison:huainan.filter((v,i)=>v===fixed[i]).length,hfreq,scaled,raw,raw72Best:best,baseHits};
}
console.log(JSON.stringify(run(),null,2));
