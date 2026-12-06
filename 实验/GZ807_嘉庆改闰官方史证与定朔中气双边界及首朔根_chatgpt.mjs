import fs from "node:fs";
function experiment(data,c){
 const checks=[],ck=(s,v)=>{if(!v)throw Error(s);checks.push(s)},mod=(a,m)=>(a%m+m)%m,D=86400;
 const rows=data.moons.slice(0,-1).map((a,i)=>({i,a,b:data.moons[i+1],instant:data.terms.filter(t=>a[0]<=t[0]&&t[0]<data.moons[i+1][0]).map(t=>t[1]),civil:[1,2,3].map(k=>data.terms.filter(t=>a[k]<=t[k+1]&&t[k+1]<data.moons[i+1][k]).map(t=>t[1]))}));
 const winter=rows.filter(r=>r.civil[0].includes(270)).map(r=>r.i),counts=winter.slice(1).map((v,i)=>v-winter[i]);
 ck("winter months 12 then 13",winter.join()==="1,13,26"&&counts.join()==="12,13");
 ck("civil two empty and one double",rows.filter(r=>r.civil[0].length===0).map(r=>r.i).join()==="11,17"&&rows.filter(r=>r.civil[0].length===2).map(r=>r.i).join()==="12");
 ck("instant empty only second",rows.filter(r=>r.instant.length===0).map(r=>r.i).join()==="17");
 ck("three civil clock models retain term allocations",rows.every(r=>r.civil.every(v=>v.join()===r.civil[0].join())));
 ck("May 1813 moon civil date differs UTC+8",data.moons.filter(r=>r[1]!==r[3]).length===1);
 const frost=data.terms.find(t=>t[1]===210&&t[0]<40000000);
 ck("Frost Descent and next conjunction same civil day, earlier in UT",frost[2]===data.moons[12][1]&&data.moons[12][0]-frost[0]===38123);
 const labels=(leap)=>{let m=11;return rows.slice(1).map(r=>{if(r.i!==1&&r.i!==leap)m=m%12+1;return {i:r.i,m,leap:r.i===leap}})};
 const early=labels(11),late=labels(17);
 ck("early leap labels winter10, later leap labels winter11",early.find(r=>r.i===13).m===10&&late.find(r=>r.i===13).m===11);
 ck("actual leap is second and early alternative eighth",early.find(r=>r.leap).m===8&&late.find(r=>r.leap).m===2);
 ck("six changed month labels between candidates",early.filter((r,i)=>r.m!==late[i].m||r.leap!==late[i].leap).length===7);
 const sex=(h,m,s,mi=0,xi=0,hu=0,ma=0)=>h*3600+m*60+s+mi/60+xi/3600+hu/216000+ma/12960000;
 const S=29*D+sex(12,44,3,1,18,27,4),E=15*D+sex(3,1,54,55,45,24,29),node0=(6*30+23)*3600+36*60+52+49/60+24/3600+1/216000+11/12960000;
 const native=[13,91,92].map(n=>{let days=Math.floor(n*c.year+c.qi)-Math.floor(c.qi),k=Math.ceil((days*D-E)/S),root=E+k*S-days*D,node=mod(node0+k*110413.92441334,1296000);return {n,days,k,root,node,firstMeanDay:Math.floor(root/D)}});
 ck("Qianlong mean root and node agree with vol10 worked example",Math.round(native[0].root)===21*D+sex(13,14,1)&&Math.abs(native[0].node-((3*30+11)*3600+34*60+14+39/60))<.01);
 ck("near-zero mean first moon in 1813 falls in warning window",native[1].root<32*3600&&native[1].root>0);
 return {scope:"Modern Swiss Ephemeris Moshier roots rounded seconds since 1812-11-01 00 UT. civil JDN illustrative 116.4E apparent, mean, and UTC+8. Modern events not historical Qing computed events. Native mean first moon/node only, not actual moon position/true new moon. Historical testimony and computed conditional calendar separated.",checks,data,rows,winter,counts,early,late,frost,mean:{S,E,native}};
}
const d=JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ807_嘉庆改闰官方史证与定朔中气双边界及首朔根实际输出_chatgpt.json","utf8")).data;
const a=JSON.parse(fs.readFileSync(process.argv[3]||"原始证据/GZ805_历象考成后编癸卯元日躔与嘉庆三气用时复装实际输出_chatgpt.json","utf8"));
console.log(JSON.stringify(experiment(d,a.c),null,2));
