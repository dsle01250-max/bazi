import {readFileSync} from 'node:fs';
function run(I){
 const r=I.frozen,m=I.modern,C=4441519/12160,fac=360/C,mod=(x,y)=>((x%y)+y)%y,wrap=x=>mod(x+180,360)-180,sum=a=>a.reduce((s,v)=>s+v,0),rad=Math.PI/180,sg=x=>Math.sin(x*rad),cg=x=>Math.cos(x*rad),arg=(x,y)=>Math.atan2(y,x)/rad,w=x=>mod(x,360),U=3040,S=1110343,Y=S/U,N=96961740,jd0=I.constants.jd0,D0=Math.floor(N*S/U),A=[0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0],kn=A.map((a,i)=>i*Y/24+a/U);
 function phase(t){let n=N+Math.trunc((t-jd0)/Y),winter=n=>jd0+(Math.floor(n*S/U)-D0)+mod(n*S,U)/U;while(t<winter(n))n--;while(t>=winter(n+1))n++;return t-winter(n)}
 function sun(t){let p=phase(t),i=kn.findIndex(v=>v>=p);if(i<=0)i=1;let a=(A[i-1]+(A[i]-A[i-1])*(p-kn[i-1])/(kn[i]-kn[i-1]))/U;return w(270+360*(p-a)/Y)}
 function china(t){let u=t-r.cnStart,v=0,i=0;while(i<r.D.length&&u>=r.D[i]){u-=r.D[i];v+=r.V[i++]}if(i===r.D.length||u<0)throw Error("out of cycle");return {lon:w(sun(r.cnStart)+(v+r.V[i]*u/r.D[i])*fac),stage:i+1,speed:r.V[i]/r.D[i]*fac}}
 const BI=1577917828,offset=714402296627,jdK=I.constants.jdK,jg=I.constants.jg;
 function angle(t,r,den=BI){let a=t-jdK,i=Math.floor(a),ff=a-i,n=BigInt(i+offset)*BigInt(r)%BigInt(den);return w(360*(Number(n)+ff*r)/den)}
 function eq(x,u,p,kind){let k=w(u-x),b=3438*sg(k),c=3438*cg(k),per=p[0]+(p[1]-p[0])*Math.abs(b)/3438,bb=b*per/360,cc=c*per/360,H=Math.hypot(3438+cc,bb);return Math.asin((kind==="s"?3438*bb/H:bb)/3438)/rad}
 function india(t){let m=angle(t,2296832),u=angle(t,4320000),ap=angle(t,204,BI*1000),x=m+eq(m,u,[235,232],"s")/2,y=x+eq(x,ap,[75,72],"m")/2,z=m+eq(y,ap,[75,72],"m"),p=w(360*600*(t-jdK)/BI),aya=-.3*(p<=90?p:p<=270?180-p:p-360);return w(z+eq(z,u,[235,232],"s")+aya)}
 const sex=(...a)=>sum(a.map((x,i)=>x/60**i)),mg=sex(0,31,26,36,53,51,33),ng=sex(0,27,41,40,19,20,58);
 function greek(t){let x=t-jg,M=w(sex(3,32)+x*mg),a=w(sex(327,13)+x*ng),ap=sex(106,40)+x/36525,k=w(M-ap),rho=-6*cg(k)+Math.sqrt(3600-36*sg(k)**2);return w(ap+arg(12+rho*cg(k)+39.5*cg(k+a),rho*sg(k)+39.5*sg(k+a)))}
 const t0=I.calendar.jd,T=m[2],ep=I.ephemeris;
 function truth(t){let x=t-t0;let j=ep.findIndex(v=>v[0]>=x-1e-9);if(j<0||x<ep[0][0]-1e-9)throw Error("outside truth");j=Math.max(j,1);let [a,y0,v0]=ep[j-1],[b,y1,v1]=ep[j],h=b-a,u=(x-a)/h;
 let y=(2*u**3-3*u**2+1)*y0+(u**3-2*u*u+u)*h*v0+(-2*u**3+3*u*u)*y1+(u**3-u*u)*h*v1;
 let v=((6*u*u-6*u)*y0+(3*u*u-4*u+1)*h*v0+(-6*u*u+6*u)*y1+(3*u*u-2*u)*h*v1)/h;return {y,v}}
 const fs={china:t=>china(t).lon,india,greek},anchors={china_start:r.lastStart,china_mid:(r.lastStart+r.lastEnd)/2,china_end:r.lastEnd,india:r.india.last,greek:r.greek.last},vel=(f,t)=>wrap(f(t+.01)-f(t-.01))/.02,truth0=truth(T),results=[];
 for(let [key,s] of Object.entries(anchors)){
 const name=key.split("_")[0],f=fs[name],v0=vel(f,T),vs=vel(f,s);
 let rows=I.offsets.map(d=>{let target=truth(T+d),actual=wrap(target.y-truth0.y),same=wrap(f(T+d)-f(T)),event=wrap(f(s+d)-f(s)),tangent=same-(v0-truth0.v)*d;return {d,actual,truthSpeed:target.v,sameDateRelative:same,sameDateError:same-actual,tangentRelative:tangent,tangentError:tangent-actual,eventRelative:event,eventError:event-actual,identity:(same-actual)-((v0-truth0.v)*d+(tangent-actual)),eventStage:name==="china"?china(s+d).stage:null}});
 const mae=k=>sum(rows.map(v=>Math.abs(v[k])))/rows.length;
 results.push({key,anchor:s,phaseDelay:s-T,initialAbsError:wrap(f(T)-truth0.y),sameDateVelocity:v0,eventVelocityCentered:vs,eventVelocityLeft:wrap(f(s)-f(s-.01))/.01,eventVelocityRight:wrap(f(s+.01)-f(s))/.01,rows,MAE:{sameDate:mae("sameDateError"),sameDateTangent:mae("tangentError"),event:mae("eventError")}})
 }
 let left=T-.5,right=T+.5;for(let j=0;j<60;j++){let x=(left+right)/2;if(truth(x).v<0)left=x;else right=x}const hermiteRoot=(left+right)/2;
 const control=Object.fromEntries(Object.entries(fs).map(([k,f])=>[k,sum(ep.map(([d,y])=>Math.abs(wrap(f(t0+d)-y))))/ep.length]));
 const checks={frozenAbsoluteReproduction:Object.keys(control).every(k=>Math.abs(control[k]-I.oldStats[k].absoluteMAE)<1e-8),hermiteNodes:ep.every(([d,y,v])=>Math.abs(truth(t0+d).y-y)<1e-8&&Math.abs(truth(t0+d).v-v)<1e-8),rootProximity:Math.abs(hermiteRoot-T)<.1,originAll:results.every(r=>r.rows.find(v=>v.d===0).eventError===0&&r.rows.find(v=>v.d===0).sameDateError===0),tangentIdentity:results.every(r=>r.rows.every(v=>Math.abs(v.identity)<1e-10)),chinaThreeCandidates:results.filter(r=>r.key.startsWith("china")).length===3,commonNineOffsets:results.every(r=>r.rows.length===9),stationOrder:r.lastStart<r.lastEnd&&m[1]<m[2],finite:results.every(r=>Object.values(r.MAE).every(Number.isFinite)),sameDateChinaInvariant:results.slice(0,3).every(r=>Math.abs(r.MAE.sameDate-results[0].MAE.sameDate)<1e-12)};
 return {modernRoot:T,truthAtRoot:truth0,hermiteRoot,hermiteRootDelta:hermiteRoot-T,control,results,checks};
}
const I=JSON.parse(readFileSync(new URL("../原始证据/GZ1169_火星后留事件对齐与切线消融输入_chatgpt.json",import.meta.url),'utf8'));const o=run(I);if(!Object.values(o.checks).every(Boolean))throw Error('check failed');console.log(JSON.stringify(o,null,2));
