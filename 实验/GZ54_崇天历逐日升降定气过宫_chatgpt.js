// GZ54 Node-compatible V8; frozen GZ53 coordinates, no fitting
const F=10590,Y=3867940/F,L=Y/24,C=3868065.02/F,N=97556350,S="角亢氐房心尾箕斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸",m=(n,d)=>(n%d+d)%d,R=[12,9,15,5,5,18,11,26,8,12,10+C-365,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17],r0=R.map((_,i)=>R.slice(0,i).reduce((a,b)=>a+b,0)),rd=m(r0[10]+7-Number(BigInt(N)*12502n%386806502n)/1059000,C),q=C/4,gen=r0.map(r=>{let x=m(r-rd,C),k=Math.floor(x/q),t=x%q,z=Math.min(t,q-t);return x+(k%2===0?-1:1)*z*(125-z)/1200});
const obs=[["斗",6.26],["斗",22.22],["女",6.77],["危",.97],["危",16.53],["室",14.2],["奎",2.5],["娄",.4],["胃",2.4],["昴",2.52],["毕",6.28],["参",3.89],["井",9.13],["井",23.66],["柳",5.4],["星",5.98],["张",13.86],["翼",10.12],["轸",6.01],["角",2.54],["亢",4.98],["氐",11.05],["尾",1.48],["箕",.3]],E=[0,7347,13568,18064,21460,23530,24287,23530,21460,18064,13367,7347,0,-7347,-13368,-18064,-21460,-23530,-24287,-23530,-21460,-18064,-12368,-7347,0],U=[7347,6021,4696,3396,2070,775,-757,-2070,-3396,-4696,-6021,-7347,-7347,-6021,-4696,-3396,-2070,-757,757,2070,3396,4696,6021,7347,7347],A=U.map(v=>v*32/487);
const phase=Number(BigInt(N)*3867940n%635400n)/F;
const rate=(i,d)=>{let delta=A[i+1]-A[i];return A[i]-delta/2+delta*32/487*(d+.5)};
const integral=(i,t)=>{let delta=A[i+1]-A[i];return (A[i]-delta/2)*t+delta*32/487*t*t/2};
const defects=U.slice(0,24).map((u,i)=>({i,table:E[i+1]-E[i]-u,integral:integral(i,L)-u,anchorGap:(integral(i,L)-E[i+1]+E[i])/F}));
const rows=obs.map(([s,v],i)=>{let frac=m(phase+i*L,1),x=i*L+E[i]/F,target=gen[S.indexOf(s)]+v,base=m(x-target+C/2,C)-C/2,vel=1+rate(i,0)/10000;return {i,frac,base,before:base-frac*vel,after:base+(1-frac)*vel,definedTime:i*L-E[i]/F}});
const rms=k=>Math.sqrt(rows.reduce((a,r)=>a+r[k]**2,0)/24);
const pos=(i,t)=>i*L+E[i]/F+t+integral(i,t)/F;
const B=[["斗",12],["女",8],["危",16],["奎",5],["胃",7],["毕",12],["井",16],["柳",9],["张",17],["轸",12],["氐",5],["尾",10]];
const crossings=B.map(([s,v],k)=>{let x=m(gen[S.indexOf(s)]+v,C),hits=[];for(let i=0;i<24;i++)if(pos(i,0)<=x&&x<=pos(i,L)){let lo=0,hi=L;for(let j=0;j<50;j++){let t=(lo+hi)/2;if(pos(i,t)<x)lo=t;else hi=t}hits.push(i*L+(hi+lo)/2)}let t=hits[0];return {s,roots:hits.length,constantDelta:t-k*2*L,definedDelta:t-k*2*L+E[2*k]/F}});
const phases=[1034,1035,1036,1193,1194].map(y=>{let n=97556340+y-1024,p=Number(BigInt(n)*3867940n%635400n)/F,d=Math.floor(p);return {y,n,p,pillar:"甲乙丙丁戊己庚辛壬癸"[d%10]+"子丑寅卯辰巳午未申酉戌亥"[d%12],hour:(p-d)*24}});
const stats={rms:{base:rms("base"),before:rms("before"),after:rms("after")},maxIntegrationDefect:Math.max(...defects.map(r=>Math.abs(r.integral))),annual:U.slice(0,24).reduce((a,_,i)=>a+integral(i,L),0)/F,maxAnchorGap:Math.max(...defects.map(r=>Math.abs(r.anchorGap)))};
console.log(JSON.stringify({stats,defects,rows,crossings,phases},null,2));
if(defects.filter(r=>r.table!==0).length!==7||Math.abs(stats.rms.base-.2769261)>1e-6||Math.abs(stats.rms.before-.42211097)>1e-6||crossings.some(x=>x.roots!==1||x.definedDelta<=0)||crossings.filter(x=>x.constantDelta<0).length!==1||phases[4].pillar!=="癸未")throw Error("GZ54 regression");
