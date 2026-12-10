import {readFileSync} from 'node:fs';
function audit(x){
const C=x.C,H=670,D=1340,W=x.W,q=C/24,mod=(v,m)=>(v%m+m)%m,wrap=v=>mod(v+C/2,C)-C/2;
const Mtab=[0,722,1340,1854,2368,2986,3708,2986,2368,1854,1340,722,0,-722,-1340,-1854,-2368,-2986,-3708,-2986,-2368,-1854,-1340,-722,0];
function M(v){let t=mod(v-W,C),i=0;while(i<23&&t>=(i+1)*q-Mtab[i+1]/D)i++;let a=i*q-Mtab[i]/D,b=(i+1)*q-Mtab[i+1]/D;return Mtab[i]+(Mtab[i+1]-Mtab[i])*(t-a)/(b-a);}
const S=v=>mod(12+v-W+M(v)/D,C);
const k=x.rows[1],n=x.rows[0],s0=12+k.common-W,lo=k.common+2986/D,hi=k.common+3708/D;
function rates(a){return [...Array.from({length:114},(_,i)=>a-i),...Array(26).fill(0),...Array.from({length:42},(_,i)=>-55-2*i),...Array.from({length:42},(_,i)=>-137+2*i),...Array(25).fill(0),...Array.from({length:114},(_,i)=>a-113+i)];}
const rs=rates(k.initial),ns=rates(n.initial),mid=Math.ceil(k.fix),frac=mid-k.fix,steps=x.t-mid;
const fullSum=(v)=>v.reduce((a,b)=>a+b,0);
const dSun=wrap(S(k.fix)-S(Math.floor(k.fix)))-(k.fix-Math.floor(k.fix));
const sol=[{name:"with daily solar correction",sun:S(k.fix)},{name:"Kaiyuan abbreviated interpolation",sun:mod(S(Math.floor(k.fix))+k.fix-Math.floor(k.fix),C)}];
const rows=sol.flatMap(s=>[0,1].map(i=>{const move=(rs[0]*frac+fullSum(rs.slice(i,i+steps)))/H,phase=mod(s.sun-14+move,C);return{model:s.name,firstCompleteDayIndex:i,move,degree:phase-x.zhenStart,residual:phase-x.zhenStart-15}}));
function move(age){let b=age-140;return (18*H+594-55*b-b*(b-1))/H;}
const bound=[mod(s0-722/D-14+move(x.t-lo),C)-x.zhenStart,mod(s0-14+move(x.t-hi),C)-x.zhenStart];
const lastDay=n.fix+ns.length,lastPhase=mod(S(n.fix)-14+fullSum(ns)/H,C),lastGap=wrap(lastPhase-S(lastDay)),targetGap=wrap(lastPhase-S(x.t));
const checks={sameInput:k.degree>16&&x.target===1985537,phaseCompensation:Math.abs(wrap(S(k.fix)-mod(s0+(M(k.fix)-M(k.common))/D,C)))<1e-9,localGas:mod(k.common-W,C)>=17*q+2986/D&&mod(hi-W,C)<18*q+3708/D,fixInside:k.fix>=lo&&k.fix<=hi,monotonic:M(hi)<M(lo),boundContains:k.degree>=bound[0]&&k.degree<=bound[1],boundExcludes15:bound[0]>15,firstCumulative:fullSum(rs.slice(0,114))===18*H+594,retroCumulative:fullSum(rs.slice(140,182))===-(6*H+12),discreteNotExact:rows.every(r=>r.residual>1&&r.residual<2),lastNotProven:ns.length===363&&x.t>lastDay};
if(!Object.values(checks).every(Boolean))throw Error(JSON.stringify({checks,bound,rows,lastGap}));
return {scope:"fixed GZ1194 event and source rate variants; monotonic endpoint bound conditional on same local gas, not universal native solar error bound; two discrete day-index conventions not adjudicated; nominal last day is not true hidden date",lo,hi,bound,solarDailyCorrection:dSun,mid,frac,steps,rows,nominalEnd:{day:lastDay,phase:lastPhase,relativeSun:lastGap,heldPositionTargetGap:targetGap,targetAfter:x.t-lastDay,actualHidden:"UNKNOWN"},checks};
}
console.log(JSON.stringify(audit(JSON.parse(readFileSync(process.argv[2]||"原始证据/GZ1194_开元十二年庚午木星轸宿历史预报双版本判别实际输出_chatgpt.json",'utf8'))),null,2));
