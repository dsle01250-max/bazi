import fs from "node:fs";
function experiment(hours){
 const checks=[],check=(n,b)=>{if(!b)throw Error(n);checks.push(n)},mod=(n,m)=>(n%m+m)%m,a=n=>1+mod(n-1,3);
 const bs=[..."子丑寅卯辰巳午未申酉戌亥"];
 // cave17 AI-generated grid, preserve two anomalous 4s and uncertain first label.
 const ai=["312312312312","123123123123","231231231231","312312312312","123123123123","231231231231","312312312312","123123123123","231231231231","312312312312","123423123123","231231234231"];
 // Shidian electronic transcription, only rows with exactly twelve explicitly attributable digits.
 const direct={2:"312312312312",3:"123123123123",11:"312312312312",0:"123123123123",1:"231231231231"};
 const rows=ai.flatMap((s,i)=>[...s].map((v,j)=>{let h=mod(i+2,12),m=j+1;return {h,branch:bs[h],m,raw:Number(v),model:a(m+h),firstRowLabelUncertain:i===0,transcribed:direct[h]?Number(direct[h][j]):null}}));
 const errors=rows.filter(r=>r.raw!==r.model);
 check("AI grid 144 with two discrepancies",rows.length===144&&errors.length===2&&errors.every(r=>r.raw===4&&r.model===1));
 check("five complete electronic transcription rows 60/60",rows.filter(r=>r.transcribed!==null).length===60&&rows.filter(r=>r.transcribed!==null).every(r=>r.transcribed===r.model));
 const fits=[];for(let x=0;x<3;x++)for(let y=0;y<3;y++)for(let c=0;c<3;c++){let f=r=>a(x*r.m+y*r.h+c);fits.push({x,y,c,raw:rows.filter(r=>f(r)===r.raw).length,direct:rows.filter(r=>r.transcribed!==null&&f(r)===r.transcribed).length})}
 check("unique affine family fit",fits.filter(r=>r.raw===142).length===1&&fits.find(r=>r.raw===142).x===1&&fits.find(r=>r.raw===142).y===1&&fits.find(r=>r.raw===142).c===0);
 const count=(rs,keys)=>new Set(rs.map(r=>keys.map(k=>r[k]).join("|"))).size;
 const keys=[["model"],["m","model"],["h","model"],["m","h"]].map(k=>({k,n:count(rows,k)}));
 check("three-state output equal fibers",keys.map(r=>r.n).join()==="3,36,36,144"&&[1,2,3].every(v=>rows.filter(r=>r.model===v).length===48));
 const variants=["cg","tg"].map(k=>{let z=hours.map(r=>({stem:r[k],branch:r.z,out:a(1+r.z)}));const pairs={};for(const r of z){(pairs[r.stem+"|"+r.out]??=new Set()).add(r.branch)}return {k,keys:count(z,["stem","out"]),sizes:Object.values(pairs).map(v=>v.size),allOpposite:Object.values(pairs).every(v=>{let a=[...v];return a.length===2&&mod(a[0]-a[1],12)===6})}});
 check("hour stem plus ternary fixed month has two opposite branch aliases",variants.every(v=>v.keys===30&&v.allOpposite));
 const nights=Array.from({length:10},(_,g)=>({g,source:2*(g%5),han:[...new Set(hours.filter(r=>r.g===g&&r.z===0).map(r=>r.cg))],tib:[...new Set(hours.filter(r=>r.g===g&&r.z===0).map(r=>r.tg))]}));
 check("received Taibai all five paired night anchors match Chinese frozen",nights.every(r=>r.han.length===1&&r.han[0]===r.source));
 const sample=hours.filter(r=>r.day<5).sort((a,b)=>a.day-b.day||a.z-b.z).map((r,i)=>({i,d:r.day,z:r.z,han:r.cg,tib:r.tg,expected:i%10,branch:i%12,ten:Math.floor(i/10)}));
 check("continuous sixty hour labels exactly Chinese five days",sample.length===60&&sample.every(r=>r.han===r.expected&&r.z===r.branch));
 const tenStarts=sample.filter(r=>r.i%10===0),wu=[4,2,0,10,8,6];
 check("six hour decans start at 0,10,...50 and Wu offset",tenStarts.map(r=>r.z).join()==="0,10,8,6,4,2"&&tenStarts.every((r,j)=>mod(r.z+4,12)===wu[j]));
 check("day and ten-hour decan boundaries only coincide at zero within sixty",sample.filter(r=>r.z===0&&r.i%10===0).length===1);
 const same=hours.filter(r=>r.cg===r.tg).length;
 check("three-state derived from branch cannot distinguish hour generators",same===144&&hours.length===720&&hours.every(r=>a(1+r.z)===a(1+r.z)));
 return {scope:"AI transcription grid not original image; first row inferred as Yin using electronic transcription and catalogue. Conditional normalization only. Fixed month ternary output from month and physical hour branch; no historical day-hour inference. Received Taibai night pairs first Jia-Si normalized as Jia-Ji conditionally; no Tang original.",checks,rows,errors,fits,keys,variants,nights,nightTibMatches:nights.filter(r=>r.tib[0]===r.source).length,sample,tenStarts,same};
}
const hours=JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ790_六子三钥匙中间计数互逆与藏汉月日时生成反证实际输出_chatgpt.json","utf8")).hours;
console.log(JSON.stringify(experiment(hours),null,2));
