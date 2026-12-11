import {readFileSync} from 'node:fs';
function run(j26,ir22,prior){
const w=x=>(x%360+360)%360,R=Math.PI/180,d=x=>w(x+180)-180;
const seg=j26.match(/LUNAR_SIX_SEGMENTS_ARCMIN=\(([^)]+)\)/)[1].split(",").map(Number),names=j26.match(/LODGES_27=tuple\("([^"]+)"/)[1].split(" ");
const {e,b,r,fittedRatio}=prior.input;
const greek=new Function("e","b","r","R","w","fittedRatio",ir22.slice(ir22.indexOf("function eq("),ir22.indexOf("const models="))+"return eq;")(e,b,r,R,w,fittedRatio);
function jiuzhi(a,truncate=false){a=w(a);let phi=a%180;if(phi>90)phi=180-phi;let n=Math.floor(phi/15),x=seg.slice(0,n).reduce((s,v)=>s+v,0)+(n<6?seg[n]*(phi-15*n)/15:0);return (a<180?-1:1)*(truncate?Math.floor(x):x);}
const arabicHybrid=a=>-60*Math.atan2(Math.sin(296/60*R)*Math.sin(a*R),1+Math.sin(296/60*R)*Math.cos(a*R))/R;
const lodge=x=>{let z=w(x)*60,n=Math.floor(z/800);return {index:n,name:names[n],remainder:z-800*n}};
const row=(L,A,D)=>{let jq=jiuzhi(A),gq=greek(A,D,"full").eq*60,hq=arabicHybrid(A),sun=w(L-D);return{L,A,D,meanSun:sun,jiuzhi:jq,jiuzhiTrunc:jiuzhi(A,true),greek:gq,hybrid:hq,jiuzhiLodge:lodge(L+jq/60),greekLodge:lodge(L+gq/60),relativeMeanSunElongation:{jiuzhi:w(L+jq/60-sun),greek:w(L+gq/60-sun)}}};
const fixed=[0,45,90,135,180,225,270,315].map(D=>row(120,180,D));
const historical=[0,45,90,135,180,prior.input.D].map(D=>row(prior.input.L,prior.input.A,D));
const cross=historical.at(-1),old=prior.rows.find(r=>r.mode==="full").now.eq*60;
const a=fixed[1],brow=fixed[3],gap=Math.abs(a.greek-brow.greek),peakHybrid=90+296/60;
const checks={seg:seg.reduce((a,b)=>a+b,0)===296&&names.length===27,knots:[0,15,30,45,60,75,90].map(x=>jiuzhi(x)).join()==="0,-77,-148,-209,-256,-286,-296",fixedInvariant:fixed.every(q=>q.jiuzhi===0&&q.jiuzhiTrunc===0),greekSigns:a.greek>0&&brow.greek<0,halfPeriod:fixed.slice(0,4).every((q,i)=>Math.abs(q.greek-fixed[i+4].greek)<1e-10),syzygy:Math.abs(fixed[0].greek)<1e-10&&Math.abs(fixed[4].greek)<1e-10,downstream:a.greekLodge.index!==brow.greekLodge.index&&a.jiuzhiLodge.index===brow.jiuzhiLodge.index,greekReuse:Math.abs(cross.greek-old)<1e-8,hybridPeak:Math.abs(arabicHybrid(peakHybrid)+296)<1e-9,hybridNotSame:Math.abs(arabicHybrid(90)-jiuzhi(90))>0.1,onePhaseBound:gap/2>60,conditional319:Math.abs(cross.jiuzhi-30.8)<1e-9&&Math.abs(cross.greek-prior.input.targetEquation*60)<5};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
return {scope:"common-angle counterfactuals, no epoch equivalence or actual Jiuzhi 319 date; historical hybrid geometric proxy not Arabic table reproduction; mean solar elongation only, not true tithi",fixed,historical,gap,minimaxLowerBound:gap/2,peakHybrid,hybrid90:arabicHybrid(90),checks};
}
const paths=["实验/历推J26_九执月藏六段修正与27宿刻独立复算_chatgpt.py","研究整理/独立重建/实验/IR022_319_lunar_two_epoch.mjs","研究整理/独立重建/原始结果/IR022_319_lunar_two_epoch.json"];
const args=paths.map((p,i)=>i===2?JSON.parse(readFileSync(p,'utf8')):readFileSync(p,'utf8'));console.log(JSON.stringify(run(...args),null,2));
