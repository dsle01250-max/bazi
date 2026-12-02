// Actual V8 formula blocks consolidated; standalone CLI not run.
const U=10590,Y=3867940/U,C=3868065.02/U,P=125.02/U,A=97556360;
const f=Number((BigInt(A)*3867940n)%10590n)/U;
const mod=(a,b)=>((a%b)+b)%b;
const E=[0,13568,21460,24287,21460,13367,0,-13368,-21460,-24287,-21460,-12368],Es=[0,13568,21460,24287,21460,13568,0,-13568,-21460,-24287,-21460,-13568];
const d1=[4,1,1,3,5,5,6,3,4,8,10,8],d2=[4,1,2,3,5,5,6,3,7,8,10,8];
const x=mod(128-A*P,C)-75,D=x=>x*(125-x)/1200;
const r=[12,9,15,5,5,18,11,26,8,12,10+C-365,17,16,9,16,12,14,11,17,1,10,33,3,15,7,18,18,17];
let R=[0];for(const a of r)R.push(R.at(-1)+a);
const Z=x+75,Q=91.3111;
function G(a,q){let u=mod(a-Z,C),j=Math.floor(u/q),d=u-j*q;if(d>(q===Q?45.66:q/2))d=(q===Q?91.31:q)-d;return a+(j%2===0?-1:1)*D(d)}
const idx=[7,9,11,14,16,18,21,23,25,27,1,5],v=[5.84,5.92,15.49,2.04,1.53,5.96,8.4,5.28,12.23,4.93,4.46,.5];
const mae=a=>a.reduce((s,x)=>s+Math.abs(x),0)/a.length;
let models=[];for(const q of [Q,C/4]){const H=R.map(a=>G(a,q)-G(0,q));let obs=idx.map((j,i)=>H[7]+v[0]+mod(H[j]+v[i]-H[7]-v[0],C));for(const [tag,e] of [["raw",E],["sym",Es]])for(const annual of [false,true]){let res=obs.map((a,i)=>H[7]+x-D(x)+i*Y/12+e[i]/U+(annual?(D(x)-D(x-P))*i/12:0)-a);models.push({q,tag,annual,mae:mae(res),max:Math.max(...res.map(Math.abs))})}}
let rows=E.map((e,i)=>({i,commonFrac:mod(f+i*Y/12,1),fixedShift:-e/U,d1fromFixed:d1[i]+e/U,d2fromFixed:d2[i]+e/U,civilDayShift:Math.floor(f+i*Y/12-e/U)-Math.floor(f+i*Y/12)}));
console.log(JSON.stringify({x,win:x-D(x),annual:D(x)-D(x-P),f,models,rows,changed:rows.filter(r=>r.civilDayShift!==0).length},null,2));
