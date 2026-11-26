// P481L8F2ad. node script.js frozen-F2x.js frozen-F2z.json frozen-F2aa.json; V8 core executed, saved CLI NOT_RUN.
function audit(source,dates,geometry){
 const X=new Function(source.replace("return {x,side,u,L,d,i,daily,anchor,B,add,peak,rr,sgn,ks};","return {x,side,u,L,d,i,daily,anchor,B,add,peak,rr,sgn,ks,phase:Number(z)/Number(J),front:p>J/4n};").replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);/,"return run();"))().X;
 const jdn=s=>{let [y,m,d]=s.split("-").map(Number),a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)-32083};
 const truth=new Set(dates.map(jdn)),falsep=new Set(geometry.rows.map(r=>r[0])),key="anchor/-1/peak/all",group={};
 const rows=X.events.filter(e=>truth.has(e.jdn)||falsep.has(e.jdn)).map(e=>[e.jdn,e.c.u,e.c.peak,e.c.x,e.c.side,e.c.phase,e.branches[key].y,e.branches[key].M,truth.has(e.jdn)?1:0]);
 for(const e of X.events){let q=(e.c.side===1?"yin":"yang")+"_"+(e.c.front?"before":"after");let g=group[q]??={all:0,near:0,positive:0,overlap:0,truth:0,flip:0};g.all++;g.near+=+e.near;g.positive+=+(e.branches[key].M>0);g.overlap+=+e.branches[key].overlap;g.truth+=+truth.has(e.jdn);g.flip+=+(e.c.side*e.branches[key].y<0);}
 if(rows.length!==37||truth.size!==26)throw Error("count");
 return {columns:["jdn","u","peak","x","side","phase","y","M","truth"],rows,group};
}
const fs=require('fs');console.log(JSON.stringify(audit(fs.readFileSync(process.argv[2],'utf8'),JSON.parse(fs.readFileSync(process.argv[3],'utf8')).localDates.yangcheng,JSON.parse(fs.readFileSync(process.argv[4],'utf8')).geometry),null,2));
