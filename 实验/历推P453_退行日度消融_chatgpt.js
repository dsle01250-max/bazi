const fs=require('fs');
function run(data,modern){
const M=modern.split(";").map(x=>x.split(",").map(Number)),C=4441519/12160,fac=360/C,D0=[71+735/760,214,60,13,31,31,13,60,214,71+736/760],V0=[54+735/760,136,25,0,-8-473/760,-8-473/760,0,25,136,54+736/760],sum=a=>a.reduce((s,x)=>s+x,0),mean=a=>sum(a)/a.length,mae=a=>mean(a.map(Math.abs)),corr=(a,b)=>{let x=a.map(v=>v-mean(a)),y=b.map(v=>v-mean(b)),d=Math.sqrt(sum(x.map(v=>v*v))*sum(y.map(v=>v*v)));return d>1e-12?sum(x.map((v,i)=>v*y[i]))/d:null},cum=a=>a.reduce((s,v)=>(s.push(s.at(-1)+v),s),[0]);
const modes=[
["raw",0,0,0,false,false],["day_only",1,0,0,false,false],["P452",1,1,0,true,false],["literal_double",1,1,2,true,false],["opposite_double",1,1,-2,true,false],["flip_retro_arc",1,-1,0,true,false],["flip_retro_day", -1,1,0,true,false],["flip_retro_day_conserve", -1,1,0,true,true],["freeze_retro_day",0,1,0,true,true],["flip_all_day", -1,1,0,true,false]];
const result={};
for(let [name,ds,vs,h,stay,conserve] of modes){let rows=data.rows.map((r,i)=>{
let delta=r.D.map((v,j)=>v-D0[j]);let D=D0.map((v,j)=>v+(name==="raw"?0:name==="flip_all_day"?-delta[j]:[4,5].includes(j)?ds*delta[j]:delta[j]));
let V=V0.map((v,j)=>v===0?v:v+(name==="raw"||name==="day_only"?0:[4,5].includes(j)?vs*delta[j]:delta[j]));
if(stay){V[2]+=delta[3];V[7]+=delta[6]}
for(let j of [4,5]){let k=j===4?1:8;V[k]+=h*(Math.abs(V[j])-Math.abs(V0[j]));if(conserve)D[k]+=(1-ds)*delta[j];}
let B=cum(D),t=r.cnStart,a=t+B[4],b=t+B[6],arc=-(V[4]+V[5])*fac,strict=D[4]+D[5],half=strict+(D[3]+D[6])/2,full=strict+D[3]+D[6],fm=(t+B[3]+a)/2,lm=(t+B[7]+b)/2,[mf,ml,op,marc]=M[i];
let mismatch=2*Math.abs(Math.abs(V[4])/D[4]-Math.abs(V[5])/D[5])*fac; // triangular peak mismatch with both outer rates zero
let sNom=5/(6*760),vstart=-Math.abs(V[4])/D[4]+sNom*D[4]/2,vend=-Math.abs(V[5])/D[5]+sNom*D[5]/2;
return {id:r.id,D,V,strict,half,full,arc,dayClosure:sum(D)-(r.cnNext-t),dayDelta:sum(D)-sum(r.D),arcDelta:(sum(V)-sum(r.V))*fac,first:a,last:b,firstMid:fm,lastMid:lm,coverFirst:+(t+B[3]<=mf&&mf<=a),coverLast:+(b<=ml&&ml<=t+B[7]),invalid:D.some(x=>x<=0)||V.some((x,j)=>x*V0[j]<0),triangleMismatch:mismatch,nomOuterSpeed:Math.abs(vstart)*fac+Math.abs(vend)*fac,ref:{first:mf,last:ml,days:ml-mf,arc:marc,opp:op},india:r.india,greek:r.greek};
});
let st=rows.map(r=>r.strict),ar=rows.map(r=>r.arc),valid=rows.filter(r=>!r.invalid);
const refs=["ref","india","greek"],metrics=Object.fromEntries(refs.map(key=>[key,{duration:mae(rows.map(r=>r.strict-r[key].days)),half:mae(rows.map(r=>r.half-r[key].days)),arc:mae(rows.map(r=>r.arc-r[key].arc)),firstMid:mae(rows.map(r=>r.firstMid-r[key].first)),lastMid:mae(rows.map(r=>r.lastMid-r[key].last)),durationCorr:corr(st,rows.map(r=>r[key].days)),arcCorr:corr(ar,rows.map(r=>r[key].arc))}]));
result[name]={invalid:rows.length-valid.length,meanDays:mean(st),meanArc:mean(ar),corr:corr(st,ar),dayClosure:mae(rows.map(r=>r.dayClosure)),dayDelta:mae(rows.map(r=>r.dayDelta)),arcDelta:mae(rows.map(r=>r.arcDelta)),triangleMismatch:mean(rows.map(r=>r.triangleMismatch)),nomOuterSpeed:mean(rows.map(r=>r.nomOuterSpeed)),coverFirst:sum(rows.map(r=>r.coverFirst)),coverLast:sum(rows.map(r=>r.coverLast)),metrics,rows};
}
return result;
}
const d=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));const m=fs.readFileSync(process.argv[3],'utf8').trim().split('\n').slice(1).map(l=>l.split(',').slice(1).join(',')).join(';');console.log(JSON.stringify(run(d,m),null,2));
