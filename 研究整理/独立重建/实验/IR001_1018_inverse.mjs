const mod=(x,n)=>((x%n)+n)%n;
const J0=2093196, fields=['M','B','D','R','H','W','Q'];
// Relative month and year anchors; R uses ninth-month first mansion as zero.
const rows=[];
for(let j=0;j<30;j++)for(let h=0;h<12;h++)for(const mode of ['raw','civil']){
 const b=mode==='civil'&&j===0?8:9, d=mode==='raw'?j+1:j===0?30:j;
 const M=mod(b-h,12),B=mod(b+h,12);
 rows.push({j,J:J0+j,h,mode,b,d,M,B,D:mod(-M,12),R:mod((b===8?0:2)+d-1,27),H:h,W:mod(J0+j,7),Q:mod(J0+j,60)});
}
function subsets(){return Array.from({length:1<<fields.length},(_,m)=>fields.filter((_,i)=>m>>i&1)).sort((a,b)=>a.length-b.length)}
function groups(rs,fs){const g=new Map();for(const r of rs){const k=fs.map(f=>r[f]).join(',');if(!g.has(k))g.set(k,[]);g.get(k).push(r)}return g}
function audit(rs, fs, target){const g=groups(rs,fs);const counts=[...g.values()].map(a=>new Set(a.map(r=>target.map(f=>r[f]).join(','))).size);return {distinct:g.size,ambiguous:counts.filter(n=>n>1).length,max:Math.max(...counts)}}
function minimal(rs,target){const ok=[];for(const fs of subsets()){if(ok.some(x=>x.every(f=>fs.includes(f))))continue;if(audit(rs,fs,target).ambiguous===0)ok.push(fs)}return ok}
const raw=rows.filter(r=>r.mode==='raw'),civil=rows.filter(r=>r.mode==='civil');
const targets=['j','h','mode'];const keySets=[['M','B','D','R'],['M','B','R','W'],['M','B','R','Q'],['M','R','Q'],['M','B','R','H','W'],['M','B','R','H','Q'],fields];
const summary={count:rows.length,rawMinimal:minimal(raw,['j','h']),civilMinimal:minimal(civil,['j','h']),jointMinimal:minimal(rows,targets),jointWithoutClock:minimal(rows,targets).filter(fs=>!fs.includes('Q')&&!fs.includes('W')),diagnostic:keySets.map(fs=>({fs,raw:audit(raw,fs,['j','h']),civil:audit(civil,fs,['j','h']),joint:audit(rows,fs,targets)})),firstDay:{raw:raw[0],civil:civil[0]},dAlias:rows.every(r=>mod(r.D+r.M,12)===0)};
const checks=[rows.length===720,raw.length===360,civil.length===360,summary.firstDay.raw.R===summary.firstDay.civil.R,summary.firstDay.raw.M!==summary.firstDay.civil.M,summary.dAlias,summary.jointMinimal.length>0,summary.jointWithoutClock.length===0];
summary.collisions={weekday:[...groups(rows,['M','B','R','W']).values()].filter(a=>a.length>1),singlePalace:[...groups(rows,['M','R','Q']).values()].filter(a=>a.length>1)};
checks.push(summary.collisions.weekday.length===24,summary.collisions.singlePalace.length===12,summary.collisions.weekday.every(a=>a.length===2&&Math.abs(a[0].j-a[1].j)===28),summary.collisions.singlePalace.every(a=>a.length===2&&a.every(r=>r.j===0)));
if(checks.some(x=>!x))throw Error(JSON.stringify({checks}));summary.assertions=checks.length;
console.log(JSON.stringify(summary,null,2));
