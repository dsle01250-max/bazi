// GZ190: original arrays and frozen result JSON, no modern inputs.
function phaseLabels(rows,W,B){
const Y=365.2425,mid=91310.625;
const sizes=[30,30,29,29,30,29,29,30,29,30,30,29,30],starts=[2280273];
for(const d of sizes)starts.push(starts.at(-1)+d);
const D=[[1,8,15,23],[1,8,15,23],[1,7,14,22],[1,8,15,23],[1,8,16,23],[1,7,15,23],[1,8,16,23],[1,8,16,24],[1,8,16,23],[1,9,17,23],[1,9,16,23],[1,8,15,22]].flat();
const mod=(x,m)=>((x%m)+m)%m;
function table(u){let t=mod(u,Y),s=t>=Y/2,x=t-(s?Y/2:0),a=s?B:W,b=s?W:B,i=Math.min(182,Math.floor(x));return(i===182?a[i]+(b[0]-a[i])*(x-i)/(Y/2-182):a[i]+(a[i+1]-a[i])*(x-i))/1e6}
const baseline=rows.find(r=>r.mode==="E"&&r.full==="old"&&r.quarter==="old");
return rows.filter(r=>r.mode==="E").map(r=>{let labels=r.anchors.filter(([i,t])=>i>=8&&i<56).map(([i,t],j)=>{let d=Math.floor(t+.06)-.06,jd=2188926+Math.floor(t+.06),rise=table(d-mid)+.025,n=jd-starts[Math.floor(j/4)]+1,ret=+(i%4!==0&&t-d<=rise),label=n-ret;return {i,j,obs:D[j],n,ret,label,margin:(t-d-rise)*1440,t,delta:(t-baseline.anchors.find(a=>a[0]===i)[1])*1440}});let fail=labels.filter(p=>p.label!==p.obs);return {full:r.full,quarter:r.quarter,hits:48-fail.length,nightHits:labels.filter(p=>p.n===p.obs).length,fail:fail.map(p=>({i:p.i,obs:p.obs,label:p.label,margin:p.margin})),labels,phase24:r.audit190[0],phase50:r.audit190[1]}})}

const fs=require('fs'),p=require('path');const src=fs.readFileSync(p.join(__dirname,'GZ177_连续差分日率原JS_chatgpt.js'),'utf8');const {W,B}=new Function(src.slice(0,src.indexOf('function run('))+'\nreturn {W,B};')();const {rows}=JSON.parse(fs.readFileSync(p.join(__dirname,'GZ190_弦望交叉及月道分项实际输出_chatgpt.json'),'utf8'));console.log(JSON.stringify(phaseLabels(rows,W,B),null,2));