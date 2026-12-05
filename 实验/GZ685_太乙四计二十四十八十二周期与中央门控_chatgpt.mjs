// pass GZ684 actual JSON
import fs from 'node:fs';
function experiment(old){
 const mod=(x,m)=>(x%m+m)%m;let checks=0;const ok=x=>{if(!x)throw Error("check "+(checks+1));checks++};
 const palace=[1,2,3,4,6,7,8,9],branches="子丑寅卯辰巳午未申酉戌亥".split(""),ring=["子","丑","艮","寅","卯","辰","巽","巳","午","未","坤","申","酉","戌","乾","亥"];
 const eye=(start,hold)=>Array.from({length:16},(_,i)=>ring[(ring.indexOf(start)+i)%16]).flatMap(x=>hold.includes(x)?[x,x]:[x]);
 const yp=eye("申",["乾","坤"]),yn=eye("寅",["艮","巽"]);ok(yp.length===18&&yn.length===18);
 const row=(n,sign=1)=>({n,sign,phase24:mod(n,24),phase18:mod(n,18),phase12:mod(n,12),palace:(sign===1?palace:[...palace].reverse())[Math.floor(mod(n,24)/3)],eye:(sign===1?yp:yn)[mod(n,18)],ji:branches[mod((sign===1?2:8)-n,12)],cycle:mod(n,72)+1});
 const rows=[1,-1].flatMap(s=>Array.from({length:360},(_,n)=>row(n,s)));
 const distinct=(a,keys)=>new Set(a.map(x=>keys.map(k=>x[k]).join("|"))).size;
 const joint= [1,-1].map(s=>{const a=rows.filter(x=>x.sign===s&&x.n<72);let groups={};for(const x of a){const k=[x.palace,x.eye,x.ji].join("|");(groups[k]??=[]).push(x.n)};return {sign:s,phase:distinct(a,["phase24","phase18","phase12"]),two:distinct(a,["phase24","phase18"]),palEye:distinct(a,["palace","eye"]),palEyeJi:Object.keys(groups).length,ambiguous:Object.values(groups).filter(v=>v.length>1),period:Array.from({length:72},(_,i)=>i+1).filter(p=>a.every((x,i)=>["palace","eye","ji"].every(k=>x[k]===a[(i+p)%72][k]))),palaceHist:palace.map(p=>a.filter(x=>x.palace===p).length),eyeHist:ring.map(p=>a.filter(x=>x.eye===p).length)}});
 ok(joint.every(x=>x.phase===72&&x.two===72));ok(joint.every(x=>x.period.join()==="72"));ok(rows.every(x=>x.palace!==5));ok(joint.every(x=>x.palaceHist.every(v=>v===9)));ok(joint.every(x=>x.eyeHist.filter(v=>v===8).length===2&&x.eyeHist.filter(v=>v===4).length===14));ok(rows.every(x=>x.phase12===x.phase24%12));
 const examples=[{name:"隋大业七年",ju:68,palace:8,eye:"巳",ji:"未"},{name:"汉延光二年",ju:12,palace:4,eye:"辰",ji:"卯"},{name:"晋义熙十四年",ju:19,palace:8,eye:"申",ji:"申"}].map(x=>{let pred=row(x.ju-1);return {...x,pred,matches:["palace","eye","ji"].map(k=>pred[k]===x[k])}});ok(examples.every(x=>x.matches.every(Boolean)));
 const age=1937601;const named={age,remainder360:age%360,remainder72:age%72,zeroBased:(age-1)%72+1,yearLabel:(age-1)%60};ok(named.remainder360===81&&named.remainder72===9&&named.zeroBased===9);
 const hour=[];for(let d=0;d<72;d++)for(let h=0;h<12;h++)hour.push({d,h,day:mod(d,72)+1,hour:mod(12*d+h,72)+1});ok(distinct(hour,["day","hour"])===864);ok(new Set(hour.filter(x=>x.h===0).map(x=>x.hour)).size===6);ok(hour.every(x=>x.hour===hour[mod(x.d+6,72)*12+x.h].hour));
 const windows=[];for(let len of [360,365,366])for(let offset=0;offset<72;offset++){let a=Array.from({length:len},(_,d)=>row(d+offset));windows.push({len,offset,counts:palace.map(p=>a.filter(x=>x.palace===p).length),central:a.filter(x=>x.palace===5).length,lag:len%72})}ok(windows.every(x=>x.central===0));ok(windows.filter(x=>x.len===360).every(x=>x.counts.every(n=>n===45)));ok(windows.every(x=>x.counts.reduce((a,b)=>a+b)===x.len));
 const old36=old.support.slice(0,72).map((x,i)=>({i,fourGod:x.addresses[0],core:row(i).palace}));ok(old36.filter(x=>x.fourGod==="5").length===6);ok(old36.every(x=>x.core!==5));
 const door=Array.from({length:720},(_,n)=>({n,core:row(n).cycle,door:Math.floor(mod(n,240)/30)}));ok(distinct(door,["core","door"])===576); // test joint distinct: period 720, 72*8 possible, each core 10 values, door all 8? gcd72,240=24, 30 >=24 yes.
 return {scope:"Received arithmetic, no prediction validity; same-zero diagnostic, n zero-based, palace/eye/ji labels from cited transmitted texts. Annual/month/day/hour input normalization and polarity anchors not historically reconstructed; source examples are year-count labels, not independently verified historical dates.",checks,yp,yn,rows,joint,examples,named,hour,windows,old36,door};
}
console.log(JSON.stringify(experiment(JSON.parse(fs.readFileSync(process.argv[2],'utf8')))));
