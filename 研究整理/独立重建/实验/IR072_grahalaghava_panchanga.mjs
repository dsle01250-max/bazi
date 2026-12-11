// IR072 actual V8 double execution. Frozen IR071 prefix.
const result=(()=>{
// IR071: Grahalaghava chapters 1 and 2. Mean sunrise on standard meridian; no local sunrise corrections.
const mod=(x,m)=>(x%m+m)%m, F=Math.floor, deg=(s,d,m=0,z=0)=>30*s+d+m/60+z/3600;
const date=(y,m,d)=>Date.UTC(y,m-1,d)/86400000;
const epoch=date(1520,3,29), target=date(1894,9,15), A=target-epoch;
const c=F((1816-1442)/11), yr=mod(1816-1442,11), m=5, tau=14;
const solarMonths=12*yr+m, leap=F((solarMonths+2*c+10)/33), t=30*(solarMonths+leap)+tau+F(c/6), a=t-F(t/64), week=mod(a+5*c,7);
const adj=[-1,0,1].filter(d=>mod(a+d+5*c,7)===5);
const g={sun:[deg(11,19,41),deg(0,1,49,11),1-1/70-1/9000],moon:[deg(11,19,6),deg(0,3,46,11),14-14/17-1/8400],apogee:[deg(5,17,33),deg(9,2,45),1/9+1/4200]};
const v={sun:[deg(11,19,47,13),deg(0,1,49,8),g.sun[2]],moon:[deg(11,18,53,25),deg(0,3,46,37),g.moon[2]],apogee:[deg(5,16,4,41),deg(9,2,45,20),g.apogee[2]]};
function mean(x,n,mode){const q=F(n/4016),r=mod(n,4016);return mod(x[0]+(mode==='single'?n*x[2]:r*x[2]-q*x[1]),360)}
function correction(k,isSun){k=mod(k,360);const half=k%180,b=Math.min(half,180-half),z=b/(isSun?9:6),p=((isSun?20:30)-z)*z;return (k<180?1:-1)*p/((isSun?57:56)-p/(isSun?9:20))}
function state(n,params,mode){let s=mean(params.sun,n,mode),m=mean(params.moon,n,mode),p=mean(params.apogee,n,mode),st=mod(s+correction(78-s,true),360),mt=mod(m+correction(p-m,false),360);return {s,m,p,st,mt,meanTithi:F(mod(m-s,360)/12)+1,trueTithi:F(mod(mt-st,360)/12)+1,nakshatra:F(mt/(360/27))+1,yoga:F(mod(mt+st,360)/(360/27))+1}}
const obs=[1,2,3,4,5,6,7,8,9,10,11,12,13,13,14,15,16,17,18,19,20,21,23,24,25,26,27,28,29,30];
const nak=[11,12,13,14,15,16,17,18,19,20,21,21,22,23,24,25],yog=[21,22,23,24,25,26,27,1,2,3,4,5,6,7,8,9];
const start=date(1894,8,31);
const rows=obs.map((o,i)=>({date:new Date((start+i)*86400000).toISOString().slice(0,10),obs:o,obsNak:nak[i]??null,obsYoga:yog[i]??null,n:start+i-epoch,g:state(start+i-epoch,g,'cycle'),v:state(start+i-epoch,v,'cycle'),single:state(start+i-epoch,g,'single')}));

const latitude=18.52, deltaLon=75+46/60-(73+55/60), shadow=12*Math.tan(latitude*Math.PI/180), ayan=(1816-444)/60;
const chunks=[10,8,10/3].map(x=>x*shadow), lunarPlace=4800*deltaLon/360/360;
const meanVel=[(59+8/60)/60,(790+35/60)/60];
function velocity(k,solar){k=mod(k,360);const h=k%180,b=Math.min(h,180-h),z=(90-b)/20,q=(11-z)*z;return meanVel[solar?0:1]+(k>=90&&k<270?1:-1)*q*(solar?1/13:7/3)/60}
function cara(st){const k=mod(st+ayan,360),h=k%180,b=Math.min(h,180-h),i=Math.min(2,F(b/30));return (k<180?-1:1)*(chunks.slice(0,i).reduce((a,b)=>a+b,0)+chunks[i]*(b-i*30)/30)}
const fields=['tithi','nak','yoga','karana'];
const times=[
[[43,59],[40,16],[31,22],[16,30]],
[[39,47],[37,57],[25,23],[11,53]],
[[36,31],[36,29],[19,31],[8,9]],
[[34,23],[36,7],[14,50],[5,27]],
[[33,26],[36,52],[11,7],[3,54]],
[[33,58],[38,58],[8,24],[3,42]],
[[35,29],[42,19],[6,36],[4,44]],
[[38,16],[46,48],[5,49],[6,53]],
[[42,9],[52,13],[6,2],[10,13]],
[[46,48],[58,11],[6,53],[14,28]],
[[51,43],[60,0],[8,1],[19,16]],
[[56,44],[4,35],[9,29],[24,14]],
[[60,0],[10,59],[10,58],[29,3]],
[[1,23],[16,45],[11,54],[1,23]],
[[5,18],[21,52],[12,26],[5,18]],
[[8,11],[26,4],[12,7],[8,11]]];
const karNames=['Kimstughna','Balava','Taitila','Vanij','Bava','Kaulava','Gara','Vishti','Balava','Taitila','Vanij','Bava','Kaulava','Taitila','Vanij','Bava'];
const karId=k=>k===0?'Kimstughna':k>=57?['Sakuni','Catuspada','Naga'][k-57]:['Bava','Balava','Kaulava','Taitila','Gara','Vanij','Vishti'][(k-1)%7];
const native=(n,params,mode,local,meanOnly=false)=>{
 const z=state(n,params,mode),mu=correction(78-z.s,true),omega=cara(z.st);
 const s=z.st+(local?omega/3600:0),mmean=mod(z.m+(local?lunarPlace+omega*2/9/60+mu/27:0),360),m=mod(mmean+correction(z.p-mmean,false),360);
 const vs=meanOnly?meanVel[0]:velocity(z.s-78,true),vm=meanOnly?meanVel[1]:velocity(mmean-z.p,false);
 return {s:mod(s,360),m,vs,vm,omega,mmean,mu};
};
function calc(z){
 const E=mod(z.m-z.s,360),S=mod(z.m+z.s,360),w=360/27;
 const vals=[E,z.m,S,E],widths=[12,w,w,6],speeds=[z.vm-z.vs,z.vm,z.vm+z.vs,z.vm-z.vs];
 return Object.fromEntries(fields.map((f,i)=>[f,{label:i===3?karId(F(vals[i]/widths[i])):F(vals[i]/widths[i])+1,minutes:(widths[i]-mod(vals[i],widths[i]))/speeds[i]*1440}]));
}
const specs=[['base',g,'cycle',false,false],['local',g,'cycle',true,false],['localMeanSpeed',g,'cycle',true,true],['vLocal',v,'cycle',true,false],['singleLocal',g,'single',true,false]];
const results=Object.fromEntries(specs.map(([key,p,mode,l,ms])=>[key,rows.map((r,i)=>{
 const z=native(r.n,p,mode,l,ms),pred=calc(z),label=[r.obs,r.obsNak,r.obsYoga,karNames[i]??null];
 const obsTimes=i<16?times[i].map(([g,p])=>g===60&&p===0?null:(60*g+p)*.4):null;
 const errors=Object.fromEntries(fields.map((f,j)=>[f,obsTimes===null||obsTimes[j]===null||pred[f].label!==label[j]?null:pred[f].minutes-obsTimes[j]]));
 return {date:r.date,z,pred,labels:label,obsTimes,errors,sentinels:i<16?fields.filter((f,j)=>obsTimes[j]===null).map(f=>({f,pass:pred[f].minutes>=1440})):[]};
})]));
const stats=Object.fromEntries(Object.entries(results).map(([k,rs])=>[k,{tithiHits:rs.filter(r=>r.pred.tithi.label===r.labels[0]).length,fields:Object.fromEntries(fields.map((f,j)=>{const a=rs.slice(0,16),es=a.map(r=>r.errors[f]).filter(x=>x!==null);return [f,{labels:a.filter(r=>r.pred[f].label===r.labels[j]).length,n:es.length,mae:es.reduce((s,x)=>s+Math.abs(x),0)/es.length,max:Math.max(...es.map(Math.abs)),sentinels:a.flatMap(r=>r.sentinels).filter(x=>x.f===f)}]})),sun15Arcsec:(rs[15].z.s-deg(4,29,27,9))*3600,sun15SpeedArcsec:(rs[15].z.vs-(58+30/60)/60)*3600,sun29Arcsec:(rs[29].z.s-deg(5,13,10,7))*3600,sun29SpeedArcsec:(rs[29].z.vs-(59+1/60)/60)*3600}]));
const checks={localAllFirst16Labels:fields.every(f=>stats.local.fields[f].labels===16),localAll30Tithi:stats.local.tithiHits===30,localAll62TimesWithinOneMinute:fields.every(f=>stats.local.fields[f].max<1),localImprovesFourMAE:fields.every(f=>stats.local.fields[f].mae<stats.base.fields[f].mae),nativeSunBothWithinArcsecond:Math.abs(stats.local.sun15Arcsec)<1&&Math.abs(stats.local.sun29Arcsec)<1,nativeSpeedBothWithinArcsecond:Math.abs(stats.local.sun15SpeedArcsec)<1&&Math.abs(stats.local.sun29SpeedArcsec)<1,meanSpeedBothSentinels:fields.every(f=>stats.localMeanSpeed.fields[f].sentinels.every(x=>x.pass)),vLocalAll30:stats.vLocal.tithiHits===30,singleLocalAll30:stats.singleLocal.tithiHits===30,singleLocalAllFourWorse:fields.every(f=>stats.singleLocal.fields[f].mae>stats.local.fields[f].mae)};
return {scope:'first 16 source transcription, chapter 1–2 candidate, no fit; approximate local geography; first 16 label/time fields and two sun position/motion values; 30 tithi labels inherited',sourceBlob:'0ee295d595576618f565ca4a855a8c3ffc67daf1',latitude,deltaLon,shadow,ayan,chunks,lunarPlace,meanVel,stats,checks,results};

})();
console.log(JSON.stringify(result,null,2));
