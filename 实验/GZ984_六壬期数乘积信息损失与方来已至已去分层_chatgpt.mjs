import fs from 'node:fs';
function run(old){
const z="子丑寅卯辰巳午未申酉戌亥",mod=(x,n)=>(x%n+n)%n,w=b=>9-b%6,checks=[],check=(v,n)=>{if(!v)throw Error(n);checks.push(n)};
const rows=Array.from({length:144},(_,i)=>{let u=Math.floor(i/12),l=i%12;return {u:z[u],l:z[l],un:u,ln:l,r:mod(u-l,12),wu:w(u),wl:w(l),days:w(u)*w(l)}});
const hist={};for(let x of rows)hist[x.days]=(hist[x.days]||0)+1;
const byR=Array.from({length:12},(_,r)=>{let a=rows.filter(x=>x.r===r);return {r,distinct:new Set(a.map(x=>x.days)).size,forty:a.filter(x=>x.days===40).map(x=>x.u+x.l)}});
const forty=rows.filter(x=>x.days===40),source=rows.find(x=>x.u==="戌"&&x.l==="未"),both=rows.filter(x=>x.days===40&&x.r===source.r);
const phases=[{season:"春",element:"木",body:"王",life:null,event:"方来"},{season:"孟夏",element:"金",body:"死",life:"生于巳",event:"已至"},{season:"季夏土王时",element:"火",body:"休",life:null,event:"已去"}];
const factors36=rows.filter(x=>x.days===36);const factorPairs36=[...new Set(factors36.map(x=>[x.wu,x.wl].sort((a,b)=>a-b).join("*")))];
check(source.days===40&&source.r===3,"source 40-day upper bound and r3");
check(rows.every(x=>rows[x.ln*12+x.un].days===x.days),"swap preserves product");
check(rows.every(x=>rows[mod(x.un+6,12)*12+mod(x.ln+6,12)].days===x.days),"opposition rotation preserves product");
check(rows.every(x=>rows[mod(x.un+6,12)*12+mod(x.ln+6,12)].r===x.r),"opposition rotation preserves offset");
check(Object.keys(hist).length===20&&Object.values(hist).reduce((a,b)=>a+b,0)===144,"20 distinct products in 144 ordered addresses");
check(forty.length===8&&both.length===4,"40 has eight addresses four with same offset");
check(factorPairs36.length===2&&factors36.length===12,"36 has distinct unordered numerical factorizations");
check(byR.every(x=>x.distinct<=6),"fixed offset still many-to-one");
check(old.fits.length===1&&old.fits[0].inclusive===1,"GZ906 reuse inclusive distance not product");
check(phases[1].body==="死"&&phases[1].life==="生于巳","different typed seasonal and life states");
return {round:"GZ984",scope:"All 144 formal ordered upper/lower branch pairs using native branch numbers; not all selected initial transmissions or proven historical applications. Product interpreted as upper bound, no exact date. Three phase examples qualitative and typed, not a complete event rule. GZ906 frozen fit reused.",checks,source,hist,byR,forty,both,factorPairs36,phases,rows,priorFit:old.fits[0]};}
console.log(JSON.stringify(run(JSON.parse(fs.readFileSync("原始证据/GZ906_神定经迁官四级期限与包含端点计数实际输出_chatgpt.json",'utf8'))),null,2));
