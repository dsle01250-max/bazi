// Electronic source QA only; no astronomical time/position engine. Raw is immutable.
function inspect(rows){
 const segs=[],daily=[],bad=[];
 for(let i=0;i<rows.length;i++){
 const [day,_,V,a,A,p,P]=rows[i];
 const sign=j=>day>=15||day===14&&j===1?-1:1;
 const as=Array.isArray(a)?a:[a],ps=Array.isArray(p)?p:[p];
 let aa=A,pp=P;
 for(let j=0;j<as.length;j++){
 if(as[j]===null||ps[j]===null)continue;
 const da=sign(j)*as[j],dp=sign(j)*ps[j],qa=1000*pp-5453*aa,qd=1000*dp-5453*da;
 segs.push({day,part:j,angle:aa,time:pp,da,dp,nodeOK:Math.abs(qa)*2<5453,rateOK:Math.abs(qd)*2<5453,qNode:qa,qRate:qd});
 aa+=da;pp+=dp;
 }
 const next=rows[i+1];
 if(next&&(aa!==next[4]||pp!==next[6]))bad.push({day,angleResidual:next[4]-aa,timeResidual:next[6]-pp});
 const delta=aa-A;
 daily.push({day,expectedV:day===28?1337+Math.round(delta*7290/4043):1337+delta,actualV:V});
 }
 return {segments:segs.length,allNodes:segs.every(x=>x.nodeOK),allRates:segs.every(x=>x.rateOK),nodeBad:segs.filter(x=>!x.nodeOK),rateBad:segs.filter(x=>!x.rateOK),endBad:bad,dailyBad:daily.filter(x=>x.expectedV!==x.actualV),specialStarts:segs.filter(x=>x.part===1),allEnd:segs.at(-1).angle+segs.at(-1).da===0&&segs.at(-1).time+segs.at(-1).dp===0};
}
function audit(raw){
 const rows=raw.rows;const fixed=JSON.parse(JSON.stringify(rows));fixed[12][3]=-123;fixed[18][6]=-2492;
 const a=inspect(rows),b=inspect(fixed);
 const q=rows.map(x=>1000*Math.abs(x[6])-5453*Math.abs(x[4]));
 const rateChange=rows.map((x,i)=>({day:x[0],printed:x[1],computed:rows[(i+1)%28][2]-x[2]}));
 if(a.segments!==31||a.rateBad.length!==1||a.rateBad[0].day!==13||a.endBad.length!==3||a.dailyBad.length!==1||!b.allNodes||!b.allRates||b.endBad.length||b.dailyBad.length||!b.allEnd)throw Error("static audit regression");
 return {scope:"Static consistency of frozen electronic source fields only; not production historical ephemeris; no raw changes",q,reverseNearest:q.filter(x=>Math.abs(x)*2<5453).length,forwardNearest:q.filter(x=>Math.abs(x)<500).length,bothNearest:q.filter(x=>Math.abs(x)*2<6453).length,bothTruncate:q.filter(x=>x>-1000&&x<5453).length,raw:a,candidate:b,rateChangeMatch:rateChange.filter(x=>x.printed===x.computed).length,rateChangeBad:rateChange.filter(x=>x.printed!==x.computed),candidateEdits:[{day:13,field:"angle difference",raw:-122,candidate:-123},{day:19,field:"signed time accumulation",raw:-2490,candidate:-2492}],boundary:"nominal initial 4043 only; actual turn remainder 4043.099, missing tail retained"};
}
if(typeof require!=="undefined"&&require.main===module){const fs=require("node:fs");const p=process.argv[2]||"原始证据/GZ583_纪元月离二十八行电子原表结构化_chatgpt.json";console.log(JSON.stringify(audit(JSON.parse(fs.readFileSync(p,"utf8"))),null,2));}
