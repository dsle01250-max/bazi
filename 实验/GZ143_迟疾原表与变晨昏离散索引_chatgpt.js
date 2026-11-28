// GZ143 source-conditioned test, not official ephemeris.
const run=(speed,tab)=>{
const Y=365.2425,S=29.530593,T=27.5546,C=365.2575,Q=C/4,H=C/2,k=360/C,mod=(x,m)=>(x%m+m)%m,rad=x=>x*Math.PI/180,deg=x=>x*180/Math.PI;
const p=x=>x*(11110000-(325*x+28100)*x)/1e8,q=g=>.11081575-.0005815*g-.00000975*g*(g-1),ps=x=>x*(5133200-(31*x+24600)*x)/1e8,ns=x=>x*(4870600-(27*x+22100)*x)/1e8;
function lunar(u){u=mod(u,T);let h=T/2;return u<6.888?-p(u/.082):u<h?-p((h-u)/.082):u<h+6.888?p((u-h)/.082):p((T-u)/.082)}
function v(u){u=mod(u,T);return u<=6.642?1.0962+q(u/.082):u<=7.052?1.0962:u<=20.4193?1.0962-q(Math.abs(T/2-u)/.082):u<=20.8293?1.0962:1.0962+q((T-u)/.082)}
function solar(t){t=mod(t,Y);let h=Y/2;return t<=88.909225?ps(t):t<h?ns(h-t):t<=h+93.712025?-ns(t-h):-ps(Y-t)}
const sum=x=>x.reduce((a,b)=>a+b,0),stat=x=>({n:x.length,rmse:Math.sqrt(sum(x.map(y=>y*y))/x.length),max:Math.max(...x.map(Math.abs)),mean:sum(x)/x.length});
const ep=rad(23.9*k),idx=t=>Math.floor(mod(t,T)),day=t=>Math.floor(t+.06)-.06;
function fraction(d,mid,dusk){let sy=(d-mid+solar(d-mid))*k,decl=deg(Math.asin(-Math.sin(ep)*Math.cos(rad(sy)))),rise=.25-.059204*decl/(23.9*k),dawn=rise-.025;return dusk?1-dawn:dawn;}
function params(a){a=mod(a,C);let s=a>=H?1:0,u=a-s*H,first=u<=Q,x=first?u:H-u,g=14.66*(1-x/Q);return {N:(s?3:1)*Q+(s?-1:1)*(first?1:-1)*g,K:98+(s?1:-1)*24*x/Q};}
function F(r,p){let a=mod(r-p.N,C),j=Math.floor(a/Q),u=a-j*Q,x=Math.min(u,Q-u);return r+(j%2?-1:1)*x*(p.K-x)/1000;}
function red(y){let r=deg(Math.atan2(Math.sin(rad(y*k+270))*Math.cos(ep),Math.cos(rad(y*k+270))));return y+mod((r+90)/k-y+H,C)-H;}
const windows=[],rows=[];
for(let N of [0,19,313,166,319])for(let [R,U,E] of [[20.185,13.1904,26.018786],[20.205,13.0205,26.0388]]){
let mid=N*(Y-Math.floor(N/100)*.0001),start=mid-mod(mid+R,S),anchors=[],events=[];
for(let j=Math.ceil((mid-60+E)/27.212224);j<Math.ceil((mid+Y+60+E)/27.212224);j++){let t=j*27.212224-E,ss=start+Math.floor((t-start)/S)*S;events.push({t:t+.082*lunar(t+U)/v(t+U),p:params(ss-mid+13.36875*(t-ss))});}
for(let i=-8;i<=64;i++){let t=start+i*S/4,tt=t+.082*(solar(t-mid)+lunar(t+U))/v(t+U);anchors.push({i,t:tt,y:tt-mid+solar(tt-mid)+i*Q});}
function anchor(a,dusk){let d=day(a.t),f=fraction(d,mid,dusk),ph=idx(d+U),rate=speed[ph]/10000;let i=events.findIndex(e=>e.t>a.t)-1;return {d,f,u:idx(d+f+U),w:F(red(a.y),events[i].p)+(f-(a.t-d))*rate};}
const counts={},anomalies=[];let samples=0,valid=0,missing=0,rr=[];
for(let j=0;j<anchors.length-1;j++){let a=anchors[j],b=anchors[j+1];if(a.t<mid||a.t>=mid+Y)continue;
let dusk=mod(a.i,4)<2,A=anchor(a,dusk),B=anchor(b,dusk),n=Math.round(B.d-A.d),m=mod(B.u-A.u,28),key=n+"/"+m;counts[key]=(counts[key]||0)+1;samples++;
let indexes=Array.from({length:m},(_,l)=>mod(A.u+l,28)),extra=m===n+1&&indexes.includes(27),hist=indexes.filter(x=>!extra||x!==27),daily=Array.from({length:n},(_,l)=>idx(A.d+l+fraction(A.d+l,mid,dusk)+U)),seq=Array.from({length:n},(_,l)=>mod(A.u+l,28));
if(hist.length!==n){anomalies.push({i:a.i,n,m,start:A.u,end:B.u,firstFraction:A.f,lastFraction:B.f,daily,firstPhase:mod(A.d+A.f+U,T),lastPhase:mod(B.d+B.f+U,T),blindCorrectionResidual:(sum(daily.map(i=>speed[i]))-(m>=6&&m<=8?tab[A.u][m-6]-(m===n+1?speed[27]:0):NaN))/10000});continue;}
valid++;let ar=sum(hist.map(i=>speed[i])),raw=m>=6&&m<=8?tab[A.u][m-6]-(extra?speed[27]:0):null;if(raw===null){missing++;continue;}
let c=(B.w-A.w-raw/10000)/n,residual=(ar-raw)/10000,actual=(sum(daily.map(i=>speed[i]))-raw)/10000,naive=(sum(seq.map(i=>speed[i]))-raw)/10000;
let row={N,R,i:a.i,dusk,n,m,start:A.u,end:B.u,hist,daily,raw,correction:c,residual,actual,naive};rows.push(row);rr.push(row);}
windows.push({N,R,samples,valid,missing,counts,anomalies,tabdiff:rr.filter(x=>x.residual!==0).length,historical:stat(rr.map(r=>r.residual)),daily:stat(rr.map(r=>r.actual)),sequential:stat(rr.map(r=>r.naive)),correction:stat(rr.map(r=>r.correction))});}
return {windows,rows,comparison:{n:rows.length,historical:stat(rows.map(r=>r.residual)),daily:stat(rows.map(r=>r.actual)),sequential:stat(rows.map(r=>r.naive)),correction:stat(rows.map(r=>r.correction)),differentDaily:rows.filter(r=>r.hist.join()!=r.daily.join()).length,extra:rows.filter(r=>r.m===r.n+1).length}};
};
const speed=[146764,145573,144029,142130,139877,137271,134446,132353,129475,126948,124777,122960,121496,120462,120852,122122,123752,125730,128063,130753,133377,135712,138511,140955,143046,144782,146163,147154];
const tab=[[855644,990090,1122443],[843326,975679,1105154],[830106,959581,1086529],[815552,942500,1067277],[800370,925147,1048107],[785270,908230,1029726],[770959,892455,1012917],[758009,878471,999323],[746118,866970,989092],[737495,859617,983369],[732669,856421,982151],[731644,857374,985437],[734414,862477,993230],[740981,871734,1005111],[751272,884649,1020361],[763997,899509,1038020],[777387,915898,1056853],[792146,933101,1076107],[807371,950417,1095199],[822354,967136,1113299],[836383,982546,1129700],[849168,996323,1143078],[860611,1007375,1152948],[868864,1014437,1158466],[873482,1017511,1159641],[874465,1016595,1156472],[871813,1011690,1148961],[865527,1002798,1137244]];
console.log(JSON.stringify(run(speed,tab),null,2));
