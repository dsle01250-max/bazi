// pass GZ685 and GZ613 actual JSON
import fs from 'node:fs';
function experiment(old,g613){
 let checks=0;const ok=x=>{if(!x)throw Error("check "+(checks+1));checks++};const mod=(n,m)=>(n%m+m)%m;
 const E=["木","火","土","金","水"],ring=["子","丑","艮","寅","卯","辰","巽","巳","午","未","坤","申","酉","戌","乾","亥"];
 const partial={寅:"木",卯:"木",巳:"火",午:"火",丑:"土",艮:"土",辰:"土",未:"土",坤:"土",戌:"土",申:"金",酉:"金",乾:"金",亥:"水",子:"水"};
 ok(Object.keys(partial).length===15&&!partial["巽"]);
 const bySign=[];for(let sign of [1,-1])for(let candidate of E){const a=old.rows.filter(x=>x.sign===sign&&x.n<72);const counts=E.map(e=>a.filter(x=>(partial[x.eye]??candidate)===e).length);bySign.push({sign,candidate,counts,soil:counts[2],year360:counts.map(n=>n*5)});}
 ok(bySign.every(x=>x.counts.reduce((a,b)=>a+b,0)===72));
 ok(bySign.every(x=>x.soil>=28&&x.soil<=36));ok(bySign.every(x=>x.year360[2]!==72));
 const role={1:"金",2:"火",3:"土",4:"木",5:"土",6:"金",7:"土",8:"水",9:"木"};const five=[1,8,3,9,7];
 const mk=(start,hold)=>Array.from({length:16},(_,i)=>ring[(ring.indexOf(start)+i)%16]).flatMap(x=>hold.includes(x)?[x,x]:[x]);const heaven=mk("申",["乾","艮","巽","坤"]),imperial=mk("戌",["子","卯","午","酉"]);ok(heaven.length===20&&imperial.length===20);
 const rows=old.rows.filter(x=>x.sign===1).map(x=>({...x,five:five[x.n%5],fiveIndex:x.n%5,fivePalElement:role[five[x.n%5]],heaven:heaven[x.n%20],imperial:imperial[x.n%20],bird:x.n%9+1,seasonSoil:g613.days[x.n].macro==="土"}));
 const distinct=(rows,keys)=>new Set(rows.map(x=>keys.map(k=>x[k]).join("|"))).size;
 ok(rows.length===360&&distinct(rows,["cycle","five"])===360);
 const perFive=five.map(p=>({p,e:role[p],n:rows.filter(x=>x.five===p).length,soilIntersection:rows.filter(x=>x.five===p&&x.seasonSoil).length}));ok(perFive.every(x=>x.n===72));ok(rows.filter(x=>x.fivePalElement==="土").length===144);ok(rows.filter(x=>x.seasonSoil).length===72);ok(perFive.reduce((s,x)=>s+x.soilIntersection,0)===72);
 const info={fiveCore:distinct(rows,["cycle","five"]),heavenCore:distinct(rows,["cycle","heaven"]),fullPhases:distinct(rows.map(x=>({...x,p20:x.n%20,p9:x.n%9})),["cycle","p20","p9"]),fiveDeterminedBy20:rows.every(x=>x.fiveIndex===x.n%20%5),elementCounts:E.map(e=>rows.filter(x=>x.fivePalElement===e).length),soilIntersection:rows.filter(x=>x.seasonSoil&&x.fivePalElement==="土").length};
 ok(info.fullPhases===360&&info.fiveDeterminedBy20);ok(info.elementCounts.join()==="72,0,144,72,72");
 const shifts=[];for(let offset=0;offset<72;offset++)for(let candidate of E){let n=0,intersection=0;let a=[0,0,0,0,0];for(let d=0;d<360;d++){let s=d<180?1:-1;let row=old.rows.find(x=>x.sign===s&&x.n===mod(d+offset,72));let e=partial[row.eye]??candidate;a[E.indexOf(e)]++;if(e==="土"){n++;if(g613.days[d].macro==="土")intersection++;}}shifts.push({offset,candidate,n,intersection,counts:a});}
 ok(shifts.length===360);ok(shifts.every(x=>x.n!==72&&x.counts.reduce((a,b)=>a+b,0)===360));
 const relation=(a,b)=>{let diff=mod(E.indexOf(b)-E.indexOf(a),5);return ["旺","休","囚","死","相"][diff]};const relations=E.map(a=>({a,states:E.map(b=>relation(a,b))}));ok(relations.every(x=>new Set(x.states).size===5));ok(relation("木","土")==="囚"&&relation("木","水")==="相");
 return {scope:"Historical arithmetic only. Source wood example fixes 15 of 16, Xun deliberately enumerated all 5 candidates; two half-year signs diagnostic not ephemeris, common epoch assumed. Five-phase Taiyi labels are addresses not a bijective element taxonomy. Twenty-slot emperor start 戌 conditional due OCR, full phase unaffected; bird 9 assumes forward 1. No military/meteorological prediction validity.",checks,E,partial,bySign,heaven,imperial,rows,perFive,info,shifts,relations};
}
console.log(JSON.stringify(experiment(...process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8'))))));
