// P356 V8 numerical core executed; saved consolidated script not independently rerun.
const names="斗牛女虚危室壁奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕".split("");
const R=[25,7.25,11.25,9.2567,15.5,17,8.75,16.5,12,15,11.25,17.25,.5,10.5,33.25,2.5,13.75,6.75,17.25,18.75,17,12,9.25,16,5.75,6.25,19.25,10.5];
const H=[23,7,11,9.2567,16,18.25,9.5,17.75,12.75,15.5,11,16.5,.5,9.75,30.5,2.5,13.25,6.75,17.75,20,18.5,12.75,9.75,16.25,5.75,6,18.25,9.5];
const br="丑子亥戌酉申未午巳辰卯寅".split(""),starts="斗女危奎胃毕井柳张轸氐尾".split("");
const z=[4,2,12,1,3,6,8,3,15,10,1,3],w=[3,1,12,1,3,6,8,3,14,9,1,3],y=[4.3666,2.9191,13.3959,2.3585,4.2433,7.952,9.471,4.9516,15.5635,10.4405,1.7777,3.9772];
const dec=(n,a,b)=>Array.from({length:a-b+1},(_,i)=>n+(a-i));
const observed={子:[...dec("危",11,1),...dec("虚",9,1),...dec("女",11,2)],丑:["女1","女0",...dec("牛",6,0),...dec("斗",23,3)],巳:[...dec("轸",9,1),...dec("翼",19,1),"张16","张15"],午:[...dec("张",14,1),...dec("星",6,1),...dec("柳",13,4)]};
function sys(widths,bs){let accum=[0];for(let a of widths)accum.push(accum.at(-1)+a);let T=accum.at(-1),bound=bs.map((x,i)=>accum[names.indexOf(starts[i])]+x);let mod=x=>(x%T+T)%T;
function label(x,round){x=mod(x);let j=accum.findIndex((a,i)=>i>0&&a>x)-1;return names[j]+round(x-accum[j]+1e-8)}
function co(n,k){return accum[names.indexOf(n)]+k}
return {T,bound,mod,label,co}}
for(let [tag,widths,bs] of [["R_Z",R,z],["R_W",R,w],["H_Z",H,z],["H_W",H,w],["H_Y",H,y]]){let s=sys(widths,bs);let res={};for(let [key,round] of [["floor",Math.floor],["ceil",x=>Math.ceil(x-2e-8)],["near",Math.round]])for(let mode of ["tail_k","tail_kminus1","tail_khalf"]){let n=0,by={};for(let [b,obs] of Object.entries(observed)){let i=br.indexOf(b),end=s.bound[(i+1)%12];let ct=obs.filter((v,j)=>s.label(end-(j+1)+(mode==="tail_kminus1"?1:mode==="tail_khalf"?.5:0),round)===v).length;by[b]=ct;n+=ct}res[key+"_"+mode]={n,by}}
let tests=[["子","虚",6,"午","星",5],["子","女",3,"午","柳",4],["丑","斗",19,"午","张",1]];
let cc=tests.map(([a,n,k,b,tn,tk])=>{let i=br.indexOf(a),j=br.indexOf(b),x=s.co(n,k),target=s.co(tn,tk),start=s.bound[i],dest=s.bound[j],width=s.mod(s.bound[(i+1)%12]-start),width2=s.mod(s.bound[(j+1)%12]-dest),u=s.mod(x-start);let vals=[dest+u,dest+width2-width+u,dest+u*width2/width];return {a,b,u,width,width2,residual:vals.map(x=>{let d=s.mod(x-target);return d>s.T/2?d-s.T:d}),labels:vals.map(x=>s.label(x,Math.round))}});
console.log(JSON.stringify({tag,T:s.T,widths:bs.map((_,i)=>s.mod(s.bound[(i+1)%12]-s.bound[i])),res,cc},null,2))}
