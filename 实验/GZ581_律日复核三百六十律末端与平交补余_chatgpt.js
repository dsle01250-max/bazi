// GZ581 consolidated V8 experiments; independent CLI/CI NOT_RUN.
const names="黄钟 林钟 太蔟 南吕 姑洗 应钟 蕤宾 大吕 夷则 夹钟 无射 中吕 执始 去灭 时息 结躬 变虞 迟内 盛变 分否 解形 开时 闭掩 南中 丙盛 安度 屈齐 归期 路时 未育 离宫 凌阴 去南 族嘉 邻齐 内负 分动 归嘉 随期 未卯 形始 迟时 制时 少出 分积 争南 期保 物应 质末 否与 形晋 夷汗 依行 色育 谦待 未知 白吕 南授 分乌 南事".split(" ");
const old=[1,1,1,1,1,1,1,8,8,1,8,8,6,7,6,6,6,8,7,6,8,8,8,7,6,6,6,6,6,8,7,8,8,8,7,8,6,6,6,6,5,6,8,6,7,8,8,7,6,5,6,7,7,6,5,6,5,6,7,7];
const days=old.slice();days[9]=6;days[19]=8;
const sum=a=>a.reduce((s,x)=>s+x,0),mod=(x,b)=>((x%b)+b)%b;
let H=177147n,N=H,D=1n,rows=[],steps=[];
for(let i=0;i<360;i++){let x=Number(N)/Number(D);rows.push({i,x,p:1200*Math.log2(Number(H)/x)});if(i===359)break;let d=4n*N>=3n*H*D?2:4;steps.push(d);N*=BigInt(d);D*=3n}
let anchors=rows.slice(0,12).sort((a,b)=>a.p-b.p),expected=[34,27,34,27,34,27,27,34,27,34,27,28];
function groups(rr,upper){return anchors.map((a,i)=>{let ids=rr.filter(x=>x.p>=a.p&&x.p<(anchors[i+1]?.p??upper)).map(x=>x.i);return {name:names[a.i],count:ids.length,expected:expected[i],n60:ids.filter(j=>j<60).length,sum60:sum(ids.filter(j=>j<60).map(j=>days[j])),ids60:ids.filter(j=>j<60).sort((a,b)=>rows[a].p-rows[b].p).map(j=>names[j]),duration:365.25/12/ids.length}})}
let g=groups(rows,1200),alt=rows[359].x/2,p=1200*Math.log2(Number(H)/alt),altRows=rows.map(x=>x.i===359?{i:359,x:alt,p}:x),galt=groups(altRows,1202);
let sorted=rows.slice(0,60).sort((a,b)=>a.p-b.p).map(x=>x.i),grouped=sorted.map(i=>days[i]),eq=365.25/60;
function edges(ds){let x=0;return [0,...ds.map(d=>x+=d)]}
let ends=edges(grouped),norm=ends.map(x=>x*365.25/sum(days)),err=norm.map((x,i)=>x-i*eq),e2=edges(days).map(x=>x*365.25/sum(days)).map((x,i)=>x-i*eq);
let overlap=sum(grouped.map((_,i)=>Math.max(0,Math.min(norm[i+1],(i+1)*eq)-Math.max(norm[i],i*eq))));
let rawOverlap=sum(grouped.map((_,i)=>Math.max(0,Math.min(ends[i+1],(i+1)*eq)-Math.max(ends[i],i*eq))));
let hist=Object.fromEntries([1,5,6,7,8,9].map(x=>[x,days.filter(y=>y===x).length]));
console.log({sumOld:sum(old),sumNew:sum(days),closed9:sum(days)+1,hist,sumNon1:sum(days)-hist[1],g,galt,normal:{down:steps.filter(x=>x===2).length,up:steps.filter(x=>x===4).length,last:rows[359],lastStep:steps.at(-1)},alt:{last:alt,inch:alt/19683,p,down:steps.filter(x=>x===2).length+1,up:steps.filter(x=>x===4).length-1},normBoundaryMAE:sum(err.map(Math.abs))/61,normBoundaryMax:Math.max(...err.map(Math.abs)),genOrderMAE:sum(e2.map(Math.abs))/61,genOrderMax:Math.max(...e2.map(Math.abs)),overlap,rawOverlap,firstSorted:sorted.slice(0,8).map((j,i)=>[names[j],days[j],ends[i]]),months:g.map((d,i)=>sum(g.slice(0,i+1).map(r=>r.sum60))-(i+1)*365.25/12),rows,steps});
// B. Original 观天 36 seconds denominator, exact annual closure and mean-node complement.
const U=12030,A=5944808,Y=4393880/U,Q=Y/24,M=Y/12,S=355253/U,GI=BigInt(A)*4393880n,R=GI%355253n,B=GI-R,t0=-Number(R)/U;
const parts=[[5,876,4,72],[6,1051,12,60],[3,525,24,120],[15,2628,12,24]];
let calendar=parts.map(([d,r,s,n])=>({n,days:d+(r+s/36)/U,exact:BigInt(d*U*36+r*36+s)*BigInt(n)===4393880n*36n,total:(d+(r+s/36)/U)*n,deltaFromJulian:(d+(r+s/36)/U)-365.25/n}));
let results=[];for(let [model,J] of [["raw",3273619944n],["small",3273619954n],["whole",3273629944n]]){let D=Number(J)/10000/U,rr=[];for(let k=0;k<39;k++){let t=t0+k*S,mg=Math.floor((t+M)/M)*M,rm=mg-t,p=Number((B+BigInt(k)*355253n)*10000n%J)/10000/U,first=t+mod(-p,D),r=mod(rm+p,D),dt=mod(-r,D),next=mg+dt,n=Math.ceil((mg-first)/D),direct=first+n*D,lit=mg+r,ph=z=>Math.min(mod(z,D),D-mod(z,D));rr.push({k,t,mg,rm,p,r,dt,next,n,direct,qi:Math.floor(dt/Q),res:ph(next-t+p),wrong:ph(lit-t+p)})}results.push({model,maxDirect:Math.max(...rr.map(r=>Math.abs(r.next-r.direct))),maxResidual:Math.max(...rr.map(r=>r.res)),wrongMAE:rr.reduce((s,r)=>s+r.wrong,0)/39,wrapTwice:rr.filter(r=>r.n>1).map(r=>r.k),qi:[0,1].map(q=>rr.filter(r=>r.qi===q).length),rows:rr})}
console.log({calendar,results});
