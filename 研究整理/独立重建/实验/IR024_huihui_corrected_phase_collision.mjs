import {readFileSync} from 'node:fs';
function run(py,prior,src){
const w=x=>(x%360+360)%360, R=Math.PI/180; const {e,b,r,fittedRatio}=prior.input;
const greek=new Function("e","b","r","R","w","fittedRatio",src.slice(src.indexOf("function eq("),src.indexOf("const models="))+"return eq;")(e,b,r,R,w,fittedRatio);
const read=n=>py.match(new RegExp("^"+n+"=np\\.array\\(\\[([^\\]]+)\\]","m"))[1].split(",").map(Number);
const F=read("F"),G=read("G"),Q=read("R"),W=read("ww");Q[1]=30;
const mirror=x=>Math.min(w(x),360-w(x));
const interp=(a,table)=>{let v=mirror(a)/15,i=Math.floor(v);return i===12?table[i]:table[i]+(table[i+1]-table[i])*(v-i)};
const tab=(L,M,X,weightMode="sparseNearest")=>{const f=interp(X,F)*(w(X)<180?1:-1), m=w(M+f/60),g=interp(m,G),q=interp(m,Q),weight=weightMode==="sparseContinuous"?interp(X,W):Math.floor(interp(Math.floor(mirror(X)+.5),W)+.5),sign=m<180?-1:1,c=sign*(g+weight*q/60);return{L,M,X:w(X),f,m,g,q,weight,c,lon:w(L+c/60),abstractLodge:Math.floor(w(L+c/60)*60/800)}};
const collisions=[0,90,180,270].map(X=>{const m0=60-(w(X)<180?1:-1)*interp(X,F)/60;return tab(125,m0,X)});
const rawFixed=[0,180].map(X=>tab(125,60,X));
const other=[0,180].map(X=>tab(125,90,X));
const grTable=[{X:0,w:0},{X:90,w:26+36/60},{X:180,w:60}].map(({X,w})=>({X,w,correction:-(248+w*123/60)}));
const hist=tab(prior.input.L,prior.input.A,2*prior.input.D),cont=tab(prior.input.L,prior.input.A,2*prior.input.D,"sparseContinuous"),target=prior.input.targetEquation*60;
const values={oldGreek:prior.rows.find(r=>r.mode==="full").now.eq*60,greek:greek(prior.input.A,prior.input.D,"full").eq*60,target,hist,cont,histError:hist.c-target,continuousError:cont.c-target,greekError:greek(prior.input.A,prior.input.D,"full").eq*60-target};
const gap=Math.abs(collisions[0].c-collisions[2].c),otherGap=Math.abs(other[0].c-other[1].c);
const checks={sourceShape:F.length===13&&G.length===13&&Q.length===13&&W.length===13,oldPatch:Q[1]===30,correctedSame:collisions.every(r=>Math.abs(r.m-60)<1e-10),rawSame:rawFixed.every(r=>r.M===60&&r.m===60),phaseOnlyFails:gap===116,weights:collisions.map(r=>r.weight).join()==="0,27,60,27",mirror:collisions[1].c===collisions[3].c,greekReuse:Math.abs(values.greek-values.oldGreek)<1e-8,greekTableDifferent:grTable[0].correction!==collisions[0].c&&grTable[2].correction!==collisions[2].c,nearHistorical:Math.abs(hist.c-target)<15,nearestSensitivity:Math.abs(hist.c-cont.c)<2,otherRow:otherGap===147,downstream:rawFixed[0].abstractLodge!==rawFixed[1].abstractLodge};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify(checks));
return{scope:"sparse 15-degree stored Huihui table interpolation proxy; exact inherited grid entries in collisions, not full original degree table; 319 common inputs conditional; Greek table read from archived GZ491, not independently reread; synthetic corrected-phase collisions not physical same-epoch dates",F,G,Q,W,collisions,rawFixed,other,grTable,values,gap,bound:gap/2,otherGap,otherBound:otherGap/2,checks};
}
const paths=["实验/GZ497_月离误差消融与倍离谐波留出_chatgpt.py","研究整理/独立重建/原始结果/IR022_319_lunar_two_epoch.json","研究整理/独立重建/实验/IR022_319_lunar_two_epoch.mjs"];
const args=paths.map((p,i)=>i===1?JSON.parse(readFileSync(p,'utf8')):readFileSync(p,'utf8'));console.log(JSON.stringify(run(...args),null,2));
