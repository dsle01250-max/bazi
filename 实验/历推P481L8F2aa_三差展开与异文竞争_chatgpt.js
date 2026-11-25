// P481L8F2aa. node this.js frozen-F2x.js frozen-F2z-summary.json. V8 core actually executed; saved CLI NOT_RUN.
function audit(X,dates){
 const jdn=s=>{let [y,m,d]=s.split("-").map(Number),a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)-32083};
 const truth=new Set(dates.map(jdn)),key="anchor/-1/peak/all";
 const counts=fn=>{let a=[0,0,0,0];for(let e of X.events){let g=truth.has(e.jdn),p=fn(e);a[g?(p?0:2):(p?1:3)]++}return a};
 function calc(e,mode){let c=e.c,u=c.peak,B=c.B;if(mode==="49.5_plateau" && !(c.i<3||c.i>=12&&c.i<15||c.i>=9&&c.i<12||c.i>=21))B=49.5;if(mode==="49.5_cap")B=Math.min(B,49.5);
 let initial=c.side*c.x,gas=c.sgn*c.anchor*(1-Math.abs(u)/c.L),ke=c.ks*B*u,add=-c.add*Math.max(0,u);
 if(mode==="no_gas")gas=0;if(mode==="no_ke")ke=0;if(mode==="no_add")add=0;if(mode==="reverse_ke")ke=-ke;if(mode==="reverse_gas")gas=-gas;
 let y=initial+gas+ke+add,M=y<=0||y>=8700?0:y<=2640?y/176:15-(y-2640)/404,dur=M*18/15*(1+c.rr/8400),on=u-dur/2,off=u+dur/2;
 return {initial,gas,ke,add,y,M,u,L:c.L,on,off,overlap:M>0&&off>=-c.L&&on<=c.L,near:e.near,i:c.i,B};}
 const modes=["base","49.5_plateau","49.5_cap","no_gas","no_ke","no_add","reverse_ke","reverse_gas"];
 let errors=X.events.filter(e=>e.branches[key].overlap!==truth.has(e.jdn));
 for(let e of X.events){let b=calc(e,"base");if(Math.abs(b.y-e.branches[key].y)>1e-8||b.overlap!==e.branches[key].overlap)throw Error("base mismatch");}
 return {n:X.events.length,truth:truth.size,order:["tp","fp","fn","tn"],variants:modes.map(m=>({m,overlap:counts(e=>calc(e,m).overlap),positive:counts(e=>calc(e,m).M>0),nearOverlap:counts(e=>e.near&&calc(e,m).overlap)})),existing:Object.keys(X.branches).filter(k=>k.endsWith("/all")).map(k=>({k,overlap:counts(e=>e.branches[k].overlap)})),plateauMaskDifference:X.events.filter(e=>calc(e,"49.5_plateau").overlap!==calc(e,"49.5_cap").overlap).length,errors:errors.map(e=>({month:e.k,jdn:e.jdn,truth:truth.has(e.jdn),...calc(e,"base"),meanClock:e.c.u,deltaTimeKe:e.c.peak-e.c.u,variants:modes.map(m=>({m,y:calc(e,m).y,overlap:calc(e,m).overlap}))}))};
}
const fs=require('fs');const X=new Function(fs.readFileSync(process.argv[2],'utf8').replace(/console\.log\(JSON\.stringify\(run\(\),null,2\)\);/,'return run();'))().X;
console.log(JSON.stringify(audit(X,JSON.parse(fs.readFileSync(process.argv[3],'utf8')).localDates.yangcheng),null,2));
