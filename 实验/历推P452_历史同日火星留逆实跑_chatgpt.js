function run(){
const mod=(a,b)=>((a%b)+b)%b,w=x=>mod(x,360),z=x=>w(x+180)-180,RAD=Math.PI/180,sg=x=>Math.sin(x*RAD),cg=x=>Math.cos(x*RAD),arg=(x,y)=>Math.atan2(y,x)/RAD;
function jd(y,m,d,greg=false){if(m<=2){y--;m+=12}const a=Math.floor(y/100),b=greg?2-a+Math.floor(a/4):0;return Math.floor(365.25*(y+4716))+Math.floor(30.6001*(m+1))+d+b-1524.5}
const U=3040,S=1110343,N0=96961740,Y=S/U,C=4441519/12160,D0=Math.floor(N0*S/U),jd0=jd(723,12,18)-108.95/360,An=[0,-2353,-4198,-5588,-6564,-7152,-7366,-7152,-6564,-5588,-4198,-2353,0,2353,4198,5588,6564,7152,7366,7152,6564,5588,4198,2353,0],kn=An.map((a,i)=>i*Y/24+a/U);
function phase(t){let n=N0+Math.trunc((t-jd0)/Y);const winter=n=>jd0+(Math.floor(n*S/U)-D0)+mod(n*S,U)/U;while(t<winter(n))n--;while(t>=winter(n+1))n++;return t-winter(n)}
function sol(t){let p=phase(t),i=kn.findIndex(a=>a>=p);if(i<=0)return 0;return (An[i-1]+(An[i]-An[i-1])*(p-kn[i-1])/(kn[i]-kn[i-1]))/U}
const rs=[1237,1143,991,781,513,187],d=32.02,T=(S+d)/U,Q=T/4,L=T/24,c=2*rs[1]-rs[0]-rs[2],B=[0,...rs.slice(0,4).map((a,i)=>(a+rs[i+1])/2+c/4)];B[0]=2*rs[0]-B[1];B.push(2*rs[4]-B[4],0);B[6]=2*rs[5]-B[5];
function prog(x){x=mod(x,T);let i=Math.floor(x/Q),zz=x-i*Q;if(i%2)zz=Q-zz;let j=Math.min(5,Math.floor(zz/L)),u=(zz-j*L)/L;return (rs.slice(0,j).reduce((a,b)=>a+b,0)+B[j]*u+(B[j+1]-B[j])*u*u/2)*(i<2?1:-1)}
const g=(a,b=0)=>a+b/760;
const base=[[g(71,735),g(54,735),g(38,201)],[214,136,g(113,596)],[60,25,g(31,685)],[13,0,g(6,693)],[31,-g(8,473),g(16,367)],[31,-g(8,473),g(16,367)],[13,0,g(6,693)],[60,25,g(31,685)],[214,136,g(113,596)],[g(71,736),g(54,736),g(38,201)]],K=[[127,30],[127,30],[203,54],[203,54],[203,48],[203,48],[203,48],[203,54],[203,54],[127,30],[127,30]].map(([a,b])=>a/(760*b)),rr=237100386/100;
const cum=a=>a.reduce((b,x)=>(b.push(b.at(-1)+x),b),[0]),ls=cum(base.map(a=>a[2])),ev=[];
for(let n=N0-3;n<N0+102;n++){let Dn=Math.floor(n*S/U),P=(rr-mod(Dn*U,rr))/U; // use integer cents for exact modulo; Dn*U*100 exceeds safe integer
const rn=237100386n;P=(Number(rn-(BigInt(Dn)*304000n%rn)))/304000;
let O=Number(BigInt(n)*3202n%111037975n)/304000; // C*U=1110379.75 => cents 111037975
if(P>=Math.floor((n+1)*S/U)-Dn)continue;
let tc=jd0+Dn-D0+P+prog(P-O)*K[0],a=sol(tc),t=tc+a,x=P-O+prog(P-O)*K[0]+a,bb=ls.map((l,i)=>prog(x+l)*K[i]),ds=bb.slice(1).map((v,i)=>v-bb[i]),D=base.map((v,i)=>v[0]+ds[i]),V=base.map((v,i)=>v[1]+(v[1]?ds[i]:0));for(let i of [3,6])V[i===3?2:7]+=ds[i];ev.push({t,D,V,x})}
const BI=1577917828,offset=714402296627,jdK=jd(1860,1,1,true)-(5*3600+3*60+8)/86400-1811945,TI=[0,225,449,671,890,1105,1315,1520,1719,1910,2093,2267,2431,2585,2728,2859,2978,3084,3177,3256,3321,3372,3409,3431,3438];
function angle(t,r,den=BI){let a=t-jdK,i=Math.floor(a),f=a-i;let n=(BigInt(i+offset)*BigInt(r))%BigInt(den);return w(360*(Number(n)+f*r)/den)}
function aya(t){let p=w(360*600*(t-jdK)/BI);return -.3*(p<=90?p:p<=270?180-p:p-360)}
function tab(x){let a=w(x),sign=a<=180?1:-1;a=mod(a,180);a=Math.min(a,180-a)/3.75;let i=Math.floor(a);return sign*(i===24?TI[i]:TI[i]+(a-i)*(TI[i+1]-TI[i]))}
function inv(x){let a=Math.abs(x),i=TI.findIndex(v=>v>=a);if(i<0)throw Error("inv");return Math.sign(x)*(i===0?0:3.75*(i-1+(a-TI[i-1])/(TI[i]-TI[i-1])))}
function eq(x,u,p,kind,mode){let q=mode==="rounded"?v=>Math.floor(v+.5):v=>v,s=mode==="trig"?v=>3438*sg(v):tab,iv=mode==="trig"?v=>Math.asin(v/3438)/RAD:inv,k=w(u-x),b=q(s(k)),c=q(s(k+90)),per=q(60*p[0]+60*(p[1]-p[0])*Math.abs(b)/3438)/60,bb=q(b*per/360),cc=q(c*per/360),H=q(Math.hypot(3438+cc,bb));return q(iv(q(kind==="s"?3438*bb/H:bb))*60)/60}
function india(t,mode="trig"){let m=angle(t,2296832),u=angle(t,4320000),ap=angle(t,204,BI*1000),x=m+eq(m,u,[235,232],"s",mode)/2,y=x+eq(x,ap,[75,72],"m",mode)/2,zz=m+eq(y,ap,[75,72],"m",mode);return w(zz+eq(zz,u,[235,232],"s",mode)+aya(t))}
function isun(t,mode="trig"){let m=angle(t,4320000),a=angle(t,387,BI*1000);return w(m+eq(m,a,[14,13+2/3],"m",mode)+aya(t))}
const sex=(...a)=>a.reduce((v,x,i)=>v+x/60**i,0),mg=sex(0,31,26,36,53,51,33),ng=sex(0,27,41,40,19,20,58),ns=mg+ng,jg=jd(-746,2,26)+.5-29.9/360;
function greek(t,delta=0){let x=t-jg-delta,M=w(sex(3,32)+x*mg),a=w(sex(327,13)+x*ng),ap=sex(106,40)+x/36525,k=w(M-ap),rho=-6*cg(k)+Math.sqrt(3600-36*sg(k)**2);return w(ap+arg(12+rho*cg(k)+39.5*cg(k+a),rho*sg(k)+39.5*sg(k+a)))}
function gsun(t,delta=0){let x=t-jg-delta,M=w(sex(330,45)+x*ns),k=M-sex(65,30);return w(M+arg(1+cg(k)/24,-sg(k)/24))}
function bis(f,a,b){let fa=f(a);for(let i=0;i<38;i++){let m=(a+b)/2;if(m===a||m===b)break;let fm=f(m);if(fa*fm>0){a=m;fa=fm}else b=m}return(a+b)/2}
function roots(f,a,b,step,angular=false){let res=[],pa=a,p=f(a),zero=0,zeroRuns=0,zstart=null;for(let t=a+step;t<=b+1e-8;t+=step){let v=f(t);if(v===0){zero++;if(zstart===null){zstart=pa;zeroRuns++}}else{if(zstart!==null){zstart=null}if(p*v<0&&(!angular||Math.abs(p-v)<180))res.push({t:bis(f,pa,t),dir:p>0?1:-1});}pa=t;p=v}return{res,zero,zeroRuns}}
const configs=[["india",t=>india(t),t=>isun(t),.001],["india_table",t=>india(t,"table"),t=>isun(t,"table"),1],["india_rounded",t=>india(t,"rounded"),t=>isun(t,"rounded"),1],["greek",t=>greek(t),t=>gsun(t),.001],["greek_greenwich",t=>greek(t,29.9/360),t=>gsun(t,29.9/360),.001],["greek_plus_hour",t=>greek(t,1/24),t=>gsun(t,1/24),.001]];
let rows=[],masks=Array(10).fill(0),days=Array(10).fill(0),arcs=Array(10).fill(0);
for(let j=0;j<ev.length-1;j++){let {t,D,V,x}=ev[j],nt=ev[j+1].t;if(t<jd(724,1,1)||nt>=jd(820,1,1))continue;let B=cum(D),A=cum(V);for(let i=0;i<10;i++)if(B[i+1]<=nt-t){masks[i]++;days[i]+=D[i];arcs[i]+=V[i]*360/C}
let row={id:rows.length+1,cnStart:t,cnNext:nt,phase:x,firstStart:t+B[3],firstEnd:t+B[4],lastStart:t+B[6],lastEnd:t+B[7],strict:D[4]+D[5],half:D[4]+D[5]+(D[3]+D[6])/2,full:D[4]+D[5]+D[3]+D[6],arc:-(V[4]+V[5])*360/C,D,V};
for(const [key,planet,sun,h] of configs){let a=t+B[3]-120,b=t+B[7]+120,op=roots(s=>z(planet(s)-sun(s)-180),a,b,.25,true),v=s=>z(planet(s+h)-planet(s-h))/(2*h),sr=roots(v,a,b,.25),opp=op.res.length===1?op.res[0].t:null,pairs=sr.res.slice(0,-1).flatMap((r,i)=>r.dir===1&&sr.res[i+1].dir===-1?[[r.t,sr.res[i+1].t]]:[]),pair=opp===null?null:pairs.find(([l,r])=>l<=opp&&opp<=r);let net=z(planet(row.lastStart)-planet(row.firstEnd));row[key]={opp,oppCount:op.res.length,rootCount:sr.res.length,zero:sr.zero,zeroRuns:sr.zeroRuns,first:pair?.[0]??null,last:pair?.[1]??null,days:pair?pair[1]-pair[0]:null,arc:pair?-z(planet(pair[1])-planet(pair[0])):null,sameArc:-net,firstCover:pair?+(row.firstStart<=pair[0]&&pair[0]<=row.firstEnd):null,lastCover:pair?+(row.lastStart<=pair[1]&&pair[1]<=row.lastEnd):null};}
rows.push(row)}
const avg=a=>a.reduce((s,x)=>s+x,0)/a.length,stat=a=>({n:a.length,mean:avg(a),mae:avg(a.map(Math.abs)),min:Math.min(...a),max:Math.max(...a)});
let summary={jd0,jdK,jg,n:rows.length,masks,stageDays:days.map((x,i)=>x/masks[i]),stageArcs:arcs.map((x,i)=>x/masks[i]),cn:Object.fromEntries(["strict","half","full","arc"].map(k=>[k,stat(rows.map(r=>r[k]))])),branches:{}};
if(rows.length!==44||masks[9]!==38||Math.abs(summary.cn.strict.mean-64.657387542)>1e-5||Math.abs(summary.cn.arc.mean-14.377419143)>1e-5)throw Error("baseline "+JSON.stringify(summary));
for(let [key] of configs){let v=rows.filter(r=>r[key].days!==null);let o=summary.branches[key]={valid:v.length,extra:rows.filter(r=>r[key].rootCount!==2).length,zero:rows.reduce((s,r)=>s+r[key].zero,0),zeroRuns:rows.reduce((s,r)=>s+r[key].zeroRuns,0),days:stat(v.map(r=>r[key].days)),arc:stat(v.map(r=>r[key].arc)),sameArcDiff:stat(rows.map(r=>r[key].sameArc-r.arc)),arcDiff:stat(v.map(r=>r[key].arc-r.arc)),strictDiff:stat(v.map(r=>r[key].days-r.strict)),halfDiff:stat(v.map(r=>r[key].days-r.half)),fullDiff:stat(v.map(r=>r[key].days-r.full)),firstCover:v.reduce((s,r)=>s+r[key].firstCover,0),lastCover:v.reduce((s,r)=>s+r[key].lastCover,0),firstMidDiff:stat(v.map(r=>r[key].first-(r.firstStart+r.firstEnd)/2)),lastMidDiff:stat(v.map(r=>r[key].last-(r.lastStart+r.lastEnd)/2))}}
return{summary,rows};
}
console.log(JSON.stringify(run(),null,2));
