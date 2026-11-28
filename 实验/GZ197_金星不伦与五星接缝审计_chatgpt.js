// GZ195 actual V8 implementation. First-read data preserved; post-run re-read separately evaluated.
const Y=365.2425,C=365.2575,win=2280236.685,mod=(x,m)=>(x%m+m)%m,sum=x=>x.reduce((a,b)=>a+b,0),H=C/2;
const widths=[12.87,9.56,16.4,5.48,6.27,17.95,9.59,23.47,6.9,11.12,9.0075,15.95,18.32,9.34,17.87,12.36,15.81,11.08,16.5,.05,10.28,31.03,2.11,13,6.31,17.79,20.09,18.75], names=[..."角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸"],starts=[2280273,2280303,2280333,2280362,2280391,2280421,2280450,2280479,2280509,2280538,2280568,2280598,2280627,2280657],rt=[0,1.0865,2.1728,3.2588,4.3445,5.4294,6.5137,7.597,8.6793,9.7605,10.8406,11.9192,12.9964,14.0719,15.1459,16.2179,17.2883,18.3567,19.423,20.4872,21.5494,22.6093,23.6668,24.7222,25.7752,26.8258,27.874,28.9196,29.9628,31.0036,32.0418,33.0773,34.1105,35.1411,36.1691,37.1945,38.2174,39.2377,40.2554,41.2706,42.2832,43.2934,44.3009,45.3058,46.3085,47.3085,48.3059,49.301,50.2935,51.2836,52.2712,53.2563,54.239,55.2193,56.1973,57.1728,58.1459,59.1167,60.0852,61.0513,62.0152,62.9768,63.9362,64.8934,65.8485,66.8014,67.7523,68.701,69.648,70.593,71.5357,72.4769,73.4161,74.3546,75.2899,76.2242,77.1571,78.0886,79.019,79.9476,80.8751,81.8016,82.7271,83.6515,84.5753,85.4981,86.4203,87.3418,88.263,89.184,90.1044,91.0248];
const inv=x=>{let i=rt.findIndex(v=>v>=x);return i-1+(x-rt[i-1])/(rt[i]-rt[i-1])},anchor=sum(widths.slice(0,6))+inv(10-250*(C-Y));
const data=[
["火",7799290,6869580.43,18807.5,567545,5472938,2401400,3845789.35,1,[[69,50,46.50],[59,41.80,38.87],[57,39.08,36.34],[53,34.16,31.77],[47,27.04,25.15],[39,17.72,16.48],[29,6.20,5.77],[8,0,0],[28.9645,-8.65675,6.46325]],[.73,.72,.70,.67,.62,.53,.38,0,0,-.44,0,0,.38,.53,.62,.67,.70,.72,.73]],
["土",3780916,107478845.66,294255,175643,52240561,2064734,106003799.02,1,[[20.40,2.40,1.49],[31,3.40,2.11],[29,2.75,1.71],[26,1.50,.83],[30,0,0],[52.6458,-3.62545,.28455]],[.12,.11,.10,.08,0,0,-.10,0,0,.08,.10,.11,.12]],
["金",5839026,3652575,10000,5716330,119639,2379415,104189,2,[[39,49.50,47.64],[52,65.50,63.04],[49,61,58.71],[42,50.25,48.36],[39,42.50,40.90],[33,27,25.99],[16,4.25,4.09],[5,0,0],[10.9531,-3.6987,1.5913],[6,-4.35,1.63]],[1.275,1.275,1.255,1.235,1.16,1.02,.62,0,0,-.61,-.82,-.61,0,0,.62,1.02,1.16,1.235,1.255,1.265,1.275]],
["水",1158760,3652575,10000,700437,2055161,303212,2039711,3,[[17.75,34.25,29.08],[15,21.38,18.16],[12,10.12,8.59],[2,0,0],[11.188,-7.812,2.108]],[2.1558,1.7034,1.1472,0,0,-1.0346,0,0,1.1472,1.7034,2.1558]]];
const obs={"火":[[0,"尾",8,"S"],[1,"斗",2,"S"],[2,"牛",0,"S"],[3,"虚",3,"S"],[4,"危",5,"S"],[5,"壁",2,"S"],[6,"奎",6,"S"],[7,"娄",3,"S"],[8,"娄",5,"R"],[9,"奎",15,"R"],[10,"奎",9,"L"],[11,"奎",4,"S"],[12,"娄",9,"S"]],"土":[[0,"毕",4,"L"],[1,"毕",4,"S"],[2,"毕",6,"S"],[3,"毕",9,"S"],[5,"参",0,null],[6,"参",3,"S"],[7,"参",6,"S"],[8,"参",9,"S"],[9,"参",9,"L"],[10,"参",8,"R"],[12,"参",2,"R"]],"金":[[0,"室",13,"S"],[1,"壁",6,"L"],[2,"室",9,"R"],[4,"奎",10,"S"],[5,"胃",11,"S"],[6,"参",3,"S"],[7,"井",25,"S"],[8,"张",9,"S"],[9,"轸",8,"S"]],"水":[[0,"斗",20,null],[1,"室",1,"S"],[2,"奎",3,null]]};
const ev={"金":[[1,2,8],[2,6,12],[2,11,13]],"火":[],"土":[],"水":[]};
function E(p,q){let u=mod(q,C),sg=u<H?1:-1,x=u%H,z=Math.min(x,H-x);if(p==="火"){let cut=(sg===1?4:8)*C/24,short=(x<=cut)===(sg===1);z=x<=cut?x:H-x;return sg*(short?z*(88478400-831189*z+1135*z*z):z*(29976300-Math.abs(30235-851*z)*z))/1e8;}let [a,b,c]=p==="土"?(sg===1?[-283,-41022,15146100]:[-331,-15126,11017500]):p==="金"?[-141,-3,3515500]:[-141,-2165,3877000];return sg*((a*z+b)*z+c)*z/1e8;}

// GZ196: first read preserved; separate February water print reread. Entries day, mansion, floor degree.
const waterNew=[[1,"室",11],[2,"室",13],[3,"室",14],[4,"室",15],[7,"壁",1],[8,"壁",2],[9,"壁",3],[11,"壁",6],[12,"壁",7],[13,"壁",8],[14,"奎",0]];
const flags={火:{h:9,near:[6,11],stay:[7,10],retro:[8,9]},土:{h:6,near:[3,8],stay:[4,7],retro:[5,6]},金:{h:10,near:[6,13],stay:[7,12],retro:[8,9,10,11]},水:{h:5,near:[2,7],stay:[3,6],retro:[4,5]}};
function shape(p,rows,mode){const n=rows.slice(1).map((r,i)=>r.day-rows[i].day),m=n.map((v,i)=>(rows[i+1].pos-rows[i].pos)/v),L=n.length,z=flags[p],g=m.map((v,i)=>i===0||i===L-1?0:(m[i-1]-m[i+1])/5);
if(mode==="linear")return {n,m,g:g.map(()=>0),flags:[]};
for(const i of z.stay)g[i]=0;
const slope=i=>-2*g[i]/(n[i]-1),first=i=>m[i]+g[i],last=i=>m[i]-g[i];
g[0]=m[0]-(first(1)-slope(1)/2);g[L-1]=last(L-2)+slope(L-2)/2-m[L-1];
const [a,b]=z.near;
g[a]=last(a-1)+2*slope(a-1)-m[a];g[b]=m[b]-(first(b+1)-2*slope(b+1));
if(p==="火"||p==="土"){g[z.retro[0]]=-.6*m[z.retro[0]];g[z.retro[1]]=.6*m[z.retro[1]];}
if(p==="水"){g[4]=-.5*m[4];g[5]=.5*m[5];}
if(p==="金"){g[9]=-.15*m[9];g[10]=.15*m[10];g[8]=m[8]-(first(9)-slope(9));g[11]=last(10)+slope(10)-m[11];}
let fl=[];for(const i of z.near){if(Math.abs(g[i])>Math.abs(m[i])){fl.push({i,n:n[i],g:g[i],m:m[i]});if(mode==="guard"){let k={14:.86761,15:.87496,16:.88231,17:.88885}[n[i]];if(p==="金"||p==="火"){if(k!==undefined)g[i]=Math.sign(g[i])*Math.abs(m[i])*k;} }}}
return {n,m,g,flags:fl};}

const venusObs=[[0,3,"室",14],[0,4,"室",15],[0,6,"室",16],[0,7,"室",17],[0,9,"壁",0],[0,17,"壁",4],[0,20,"壁",5],[0,26,"壁",6],[2,3,"室",8],[2,18,"室",9],[2,22,"室",10],[2,24,"室",11],[2,27,"室",12],[2,28,"室",13]];
const venusEvents=[[0,27,7],[1,2,8],[2,6,12],[2,11,13],[2,27,14]];
const all=[["木",3988800,43312964.865,118582,1179726,18999481,2432301,5382572.215,1,[[16.86,3.86,2.93],[28,6.11,4.64],[28,5.51,4.19],[28,4.31,3.28],[28,1.91,1.45],[24,0,0],[46.58,-4.88125,.32875]],[.23,.22,.21,.18,.12,0,0,-.16,0,0,.12,.18,.21,.22,.23]],...data];
function EE(p,q){if(p!=="木")return E(p,q);let u=mod(q,C),z=Math.min(u%H,H-u%H);return (u<H?1:-1)*z*(10897000-25912*z-236*z*z)/1e8}
function cyclesOf(row,tf,xf,mode){let [p,si,li,ri,ao,bo,an,bn,f,half,v]=row,S=si/1e4,N=147*Y*1e4,pc=(si-mod(N+an,si))/1e4,full=half.concat(half.slice().reverse()),len=full.length,cycles=[];for(let k=-3;k<=Math.ceil(384/S)+2;k++){let t=pc+k*S,q=mod(N+bn+t*1e4,li)/ri,dm=t,dp=t,dq=q,rows=[];for(let i=0;i<=len;i++){let e=EE(p,dq),dt=win+dm+tf*e;rows.push({i,dm,dp,dq,e,dt,day:Math.floor(dt),pos:dp+xf*e-v[i]*mod(dt,1)+anchor});if(i<len){dm+=full[i][0];dp+=full[i][1];dq+=full[i][2];}}let sh=p==="木"?null:shape(p,rows,mode);cycles.push({k,rows,...sh});}return cycles;}
const wrap=x=>mod(x+C/2,C)-C/2;
const audits=all.map(row=>{let [p,si,li,ri,ao,bo,an,bn,f,half]=row,full=half.concat(half.slice().reverse()),S=si/1e4,cs=cyclesOf(row,1,f,"guard");
let span=full.reduce((a,b)=>a.map((v,i)=>v+b[i]),[0,0,0]),seams=[];for(let i=0;i<cs.length-1;i++){let a=cs[i].rows.at(-1),b=cs[i+1].rows[0];if(a.day<starts[0]-2||a.day>=starts.at(-1)+2)continue;seams.push({k:cs[i].k,a,b,dayGap:b.day-a.day,timeGap:b.dt-a.dt,meanPosGap:wrap(b.dp-a.dp),posGap:wrap(b.pos-a.pos),qGap:wrap(b.dq-a.dq)});}
let cover={zero:[],multiple:[]};for(let j=starts[0];j<starts.at(-1);j++){let n=cs.filter(c=>c.rows[0].day<=j&&j<c.rows.at(-1).day).length;if(n===0)cover.zero.push(j);if(n>1)cover.multiple.push(j);}
return {p,S,span,meanTimeDelta:S-span[0],meanPosDelta:wrap(S-span[1]),meanQDelta:wrap(S*1e4/ri-span[2]),seams,cover}});
function pred(cs,j){let valid=cs.filter(c=>c.rows[0].day<=j&&j<c.rows.at(-1).day);if(valid.length!==1)return {j,coverage:valid.length};let c=valid[0],i=c.rows.findIndex((r,i)=>i<c.rows.length-1&&r.day<=j&&j<c.rows[i+1].day),a=j-c.rows[i].day,n=c.n[i],m=c.m[i],g=c.g[i],x=c.rows[i].pos+a*(m+g)-a*(a-1)*g/(n-1||1);return {j,cycle:c.k,i,a,n,m,g,x,rate:m+g-2*g*a/(n-1||1)};}
const vr=all.find(r=>r[0]==="金"),mer=all.find(r=>r[0]==="水"),vv=[];
for(const mode of ["linear","borrow","guard"]){let cs=cyclesOf(vr,1,2,mode),pts=venusObs.map(([mo,d,s,k])=>{let j=starts[mo]+d-1,r=pred(cs,j),target=sum(widths.slice(0,names.indexOf(s)))+k,err=wrap(r.x-target),local=k+err,hit=local>=0&&local<widths[names.indexOf(s)]&&Math.floor(local)===k;return {...r,mo,d,s,k,err,hit}}),events=venusEvents.map(([mo,d,i])=>{let j=starts[mo]+d-1,c=cs.map(c=>({cycle:c.k,t:c.rows[i].dt})).sort((a,b)=>Math.abs(a.t-j)-Math.abs(b.t-j))[0];return {mo,d,i,j,...c,hit:Math.floor(c.t)===j,err:c.t-j}});let near=cs.flatMap(c=>[6,13].flatMap(i=>{let a=c.rows[i],b=c.rows[i+1];if(b.day<starts[0]||a.day>=starts.at(-1))return [];return Array.from({length:b.day-a.day},(_,k)=>pred(cs,a.day+k));}));vv.push({mode,pts,events,near,hits:pts.filter(p=>p.hit).length,nearHits:pts.filter(p=>[6,13].includes(p.i)&&p.hit).length,nearN:pts.filter(p=>[6,13].includes(p.i)).length,rmse:Math.sqrt(sum(pts.map(p=>p.err*p.err))/pts.length),negativeNear:near.filter(p=>p.rate<0).length});}
const mc=cyclesOf(mer,1,3,"guard");let water=waterNew.map(([d,s,k])=>{let j=starts[1]+d-1,r=pred(mc,j),target=sum(widths.slice(0,names.indexOf(s)))+k,err=wrap(r.x-target),hit=k+err>=0&&k+err<widths[names.indexOf(s)]&&Math.floor(k+err)===k,rev=k-(d===2?1:0);return {...r,d,s,k,err,hit,rev,revErr:err+(k-rev),revHit:Math.floor(k+err)===rev&&k+err>=0&&k+err<widths[names.indexOf(s)]};});
// 400-year extrapolation only, not historical ephemeris: same frozen origin and segment sums.
const long=all.map(row=>{let [p,si,li,ri,ao,bo,an,bn,f,half]=row,S=si/1e4,N=147*Y*1e4,pc=(si-mod(N+an,si))/1e4,span=[0,1,2].map(i=>2*sum(half.map(z=>z[i]))),records=[],K=Math.ceil(400*Y/S),max=0;for(let k=0;k<K;k++){let t=pc+k*S,q=mod(N+bn+t*1e4,li)/ri,q1=mod(N+bn+(t+S)*1e4,li)/ri,a=win+t+span[0]+EE(p,q+span[2]),b=win+t+S+EE(p,q1);if(b>=win+400*Y)continue;let gap=Math.floor(b)-Math.floor(a);max=Math.max(max,Math.abs(b-a));if(gap)records.push({k,a,b,gap,minutes:(b-a)*1440});}return {p,seams:K,records,maxMinutes:max*1440}});
const result={venusObs,venusEvents,audits,vv,water,long};
if(vv.map(x=>x.hits).join()!=="3,11,14"||vv.map(x=>x.nearHits).join()!=="1,3,6"||water.filter(x=>x.revHit).length!==11||audits.some(x=>x.cover.zero.length||x.cover.multiple.length))throw Error("regression");

console.log(JSON.stringify(result,null,2));
