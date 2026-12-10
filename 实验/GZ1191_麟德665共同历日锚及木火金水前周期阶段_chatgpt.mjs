import {readFileSync} from 'node:fs';
function calc(x,y){
const D=1340,H=670,C=489428/D,q=C/24,W=x.winterFromMoon,t=43,mod=(v,m)=>(v%m+m)%m,gas=v=>Math.floor(mod(v-W,C)/q);
const msg=[0,722,1340,1854,2368,2986,3708,2986,2368,1854,1340,722,0,-722,-1340,-1854,-2368,-2986,-3708,-2986,-2368,-1854,-1340,-722,0];
function M(v){const local=mod(v-W,C);let i=0;while(i<23&&local>=(i+1)*q-msg[i+1]/D)i++;let a=i*q-msg[i]/D,b=(i+1)*q-msg[i+1]/D;return msg[i]+(msg[i+1]-msg[i])*(local-a)/(b-a);}
const sun=v=>mod(12+v-W+M(v)/D,C);
const J=x.rows.find(r=>r.n==="木"),F=x.rows.find(r=>r.n==="火"),V=x.rows.find(r=>r.n==="金"),R=x.rows.find(r=>r.n==="水");
const jm=J.meanFromMoon-J.period,jloc=mod(jm-W,C),jc=jm-6+Math.floor(jloc-2*q)*67/H,jfix=jc-M(jc)/D,jage=t-jfix;
const last=jage-(114+26+42+42+25),vlast=(18*H+509)/114-113/2;
const jphase=mod(sun(jfix)-14+(18*H+509-2*(6*H+12)+last*vlast+last*(last-1)/2)/H,C);
const vm=V.meanFromMoon-V.period+256,vc=vm-3,vfix=vc-M(vc)/D,vage=t-vfix;
const rm=R.meanFromMoon-R.period+52,rc=rm+1,rfix=rc-M(rc)/D,rage=t-rfix;
const fm=F.meanFromMoon-F.period,floc=mod(fm-W,C),fc=fm-27,ffix=fc-M(fc)/D;
const jul=(y,m,d)=>{let a=Math.floor((14-m)/12),Y=y+4800-a,M=m+12*a-3;return d+Math.floor((153*M+2)/5)+365*Y+Math.floor(Y/4)-32083;};
let anchor=jul(664,11,24),target=anchor+43,jan=jul(665,1,22);
const checks={anchorGanzhi:(anchor+49)%60===Number(x.meanMoonDay)%60,targetGanzhi:(target+49)%60===24,nextYearAnchor:jan-anchor===59&&(jan+49)%60===40,monthCarry:Math.floor((Number(x.meanMoonRemainder)+2*39571)/D)===59,jGas:gas(jm)===4,jLast:last>0&&last<114,jCumulative:Math.abs(114*(vlast+113/2)-(18*H+509))<1e-9,venusGas:gas(vm)===17,venusFinal:vage>65&&vage<165,mercuryGas:gas(rm)===21,mercuryHidden:rage>35&&x.mercury.conditionalFixedRange[0]>43,marsGas:gas(fm)===22};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,jm,jloc,jage,vm,vage,rm,rage,fm,floc}));
return {scope:"conditional date anchor from civil tables and mean day ganzhi; previous-year event pursuit with endpoint-linear solar message; stage approximations, not complete native ephemeris; no modern ephemeris output",anchor,target,jan,targetJulian:"665-01-06",targetGregorian:"665-01-09",ganzhi:"戊子",rows:[{name:"木",mean:jm,gas:gas(jm),common:jc,fixed:jfix,age:jage,stage:"后顺 candidate",phase:jphase,lastDays:last},{name:"火",mean:fm,gas:gas(fm),common:fc,fixed:ffix,age:t-ffix,stage:"UNKNOWN: seasonal stage duration and entry convention unresolved",phase:null},{name:"金",mean:vm,gas:gas(vm),common:vc,fixed:vfix,age:vage,stage:"晨疾 candidate",phase:null},{name:"水",mean:rm,gas:gas(rm),common:rc,fixed:rfix,age:rage,stage:"晨伏 candidate; no position",phase:null}],prior:y.rows.map(r=>({model:r.id,sun:r.sunAtTarget,moon:r.result[0].moon,saturn:r.saturnAtTarget})),checks};
}
const read=p=>JSON.parse(readFileSync(p,'utf8'));
console.log(JSON.stringify(calc(read(process.argv[2]||"原始证据/GZ1187_麟德665五星原生平见与半总夜半接口实际输出_chatgpt.json"),read(process.argv[3]||"原始证据/GZ1190_麟德665第43夜半日月土星同刻及月程望距异文实际输出_chatgpt.json")),null,2));
