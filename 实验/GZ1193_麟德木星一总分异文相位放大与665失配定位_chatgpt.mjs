import {readFileSync} from 'node:fs';
function run(x,y,z){
const C=489428/1340,q=C/24,W=x.winterFromMoon,H=670,D=1340,T=BigInt(x.T)*200n;
const msg=[0,722,1340,1854,2368,2986,3708,2986,2368,1854,1340,722,0,-722,-1340,-1854,-2368,-2986,-3708,-2986,-2368,-1854,-1340,-722,0];
const mod=(v,m)=>(v%m+m)%m,wrap=v=>mod(v+180,360)-180;
function M(v){const local=mod(v-W,C);let i=0;while(i<23&&local>=(i+1)*q-msg[i+1]/D)i++;let a=i*q-msg[i]/D,b=(i+1)*q-msg[i+1]/D;return msg[i]+(msg[i+1]-msg[i])*(local-a)/(b-a);}
const prior=y.linde.find(r=>r.name==="木"),sun0=z.prior[0].sun;
const rows=[["新唐",106896690n,4806345n,52],["开元占经",106896490n,4806245n,53],["仅伏分替换",106896690n,4806245n,52],["仅总率替换",106896490n,4806345n,52]].map(([id,p,f,k])=>{
let n=(T-f)/p,r=p-(T-f)%p,next=Number(r)/268000,prev=Number(r-p)/268000,local=mod(prev-W,C),gas=Math.floor(local/q),days=Math.floor(local-17*q);
let result={id,p:Number(p)/200,f:Number(f)/200,quotient:String(n),next,prev,fromWinter:next-W,gas,daysSinceBailu:days};
if(gas===18){let common=prev-k*days/H,fix=common-M(common)/D,age=43-fix,initial=(18*H+509)/114+113/2,move=(initial*age-age*(age-1)/2)/H,sun=mod(12+fix-W+M(fix)/D,C),phase=mod(sun-14+move,C),rel=wrap((phase-sun0)*360/C);Object.assign(result,{common,fix,age,initial,move,phase,rel,residual:wrap(rel-prior.modernLon),scope:"first direct continuous approximation; shared Linde trajectory from new Tang; Kaiyuan event constants and BaiLu slope, not complete Kaiyuan native version"});}
return result;});
const main=rows[1],old=rows[0],rate=rows[3],offset=rows[2],delta=main.next-old.next,period=old.p/D,rawCycles=Number(BigInt(old.quotient)+1n),exactDifference=(main.p-old.p)*rawCycles/D+(main.f-old.f)/D;
const checks={newClosure:old.p===398*D+1163.45,kaiClosure:main.p===398*D+1162.45,previousReproduced:Math.abs(old.next-x.rows[0].meanFromMoon)<1e-10,ratePhaseShift:Math.abs(delta-214.44100746268657)<1e-8,offsetSmall:Math.abs(offset.next-old.next)<.001,rateOnlyNear:Math.abs(rate.next-main.next)<.001,cycleQuotientIncrements:Number(main.quotient)-Number(old.quotient)===1,firstDirect:main.age>0&&main.age<114,cumulative:Math.abs(114*(main.initial-113/2)-(18*H+509))<1e-8,externalResidual:Math.abs(main.residual)<2,oldCounterexample:Math.abs(prior.residual)>140};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,rows,delta}));
return {scope:"source-constrained variant intervention, same target, fixed existing modern output; no tuning; shared New Tang trajectory and conditional linear messages; not independent blind validation after prior mismatch known",rows,delta,period,rawCycles,exactDifference,originalResidual:prior.residual,modern:prior.modernLon,checks};
}
const read=p=>JSON.parse(readFileSync(p,'utf8'));
console.log(JSON.stringify(run(read("原始证据/GZ1187_麟德665五星原生平见与半总夜半接口实际输出_chatgpt.json"),read("原始证据/GZ1192_665同日Moshier外验及戊寅麟德木星反证实际输出_chatgpt.json"),read("原始证据/GZ1191_麟德665共同历日锚及木火金水前周期阶段实际输出_chatgpt.json")),null,2));
