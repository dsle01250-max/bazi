// P393 second experiment, independently parse sibling transcription, no fitted rates
const fs=require('node:fs'); const path=require('node:path');
const src=fs.readFileSync(path.join(__dirname,'历推P393_罗计全表逐月差分_chatgpt.js'),'utf8');
const raw=(id)=>JSON.parse(src.match(new RegExp('const '+id+'=(.*);'))[1]);
function test(R,K){
const names="奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女虚危室壁".split("");
const ch=[17,13,14,11,16,1,10,30,3,14,7,19,19,19,13,9,16,5,5,17,10,23,8,11,10,18,17,10];
const g=[17,13,14,11,16,1,10,29,2,14,7,19,18,19,13,9,16,5,4,17,10,23,8,11,10,17,17,10];
const polar=[361.21,13.84,26.16,42.61,53.19,70.13,70.50,79.80,110.49,113.22,126.54,132.87,150.43,170.23,189,201.92,211.62,227.84,233.35,239.03,257.44,267.09,290.92,297.85,308.96,317.97,334.01,352.10];
const C=365+328/1340;
const cum=w=>w.map((_,i)=>w.slice(0,i).reduce((a,b)=>a+b,0));
const wrap=(x,c)=>(x%c+c*1.5)%c-c/2;
const mean=a=>a.reduce((x,y)=>x+y,0)/a.length;
const parse=str=>{let n=null,a=[]; for(const line of str.split("\n")){let cells=line.split(" "),bad=cells.length!==12;if(bad)a.push(...Array(12).fill(null));for(const cell of cells){let [,h,d]=cell.match(/^([^\d初]*)(初\d*|\d+)?$/)||[];if(h)n=({风:"箕",昂:"昴"}[h]||h);let val=d==="初"||d==="初1"?1:/^\d+$/.test(d||"")?Number(d):null;if(!bad)a.push(names.includes(n)&&val!==null?[names.indexOf(n),val]:null);}}return a;};
const o={};
for(const [id,str,sgn,slope,turns] of [["R",R,-1,(19+1/3)/12,5],["K",K,1,40.7/12,7]]){
const a=parse(str),N=a.length;
o[id]={valid:a.filter(Boolean).length,first:a[0],last:a.at(-1),models:{}};
for(const [name,c,x,unit] of [["Ch365",365,cum(ch),1],["G360",360,cum(g),1],["polar",C,polar,1],["ChScaled360",360,cum(ch).map(v=>v*360/365),360/365],["polarScaled360",360,polar.map(v=>v*360/C),360/C]]){
const v=a.map(z=>z?x[z[0]]+unit*z[1]:null);
const s=[slope,c*turns/N,c*turns/(N-1)];
const stats=s.map(rate=>{const err=v.map((p,i)=>p===null?null:Math.abs(wrap(p-v[0]-sgn*rate*i,c)));return{rate,MAE:mean(err.filter(z=>z!==null)),secondHalf:mean(err.slice(N/2).filter(z=>z!==null))};});
let prev=null,unwrapped=0,maxGap=0;
for(let i=0;i<N;i++){if(v[i]===null)continue;if(prev!==null){unwrapped+=sgn*wrap(v[i]-v[prev],c);maxGap=Math.max(maxGap,i-prev);}prev=i;}
o[id].models[name]={stats,unwrapped,maxGap};
}
}
const a=parse(K);
const f=(i)=>{let n=a[(i%743+743)%743];return[names[n[0]],n[1]]};
o.K.phase={first3:a.slice(0,3).map(z=>[names[z[0]],z[1]]),last:a.at(-1).map((z,i)=>i===0?names[z]:z),after62:f(744),after124:f(1488),qAt1113:f((1112-806)*12+11),qAt1268Jie:f((1268-806)*12+6),qAt1268Qi:f((1268-806)*12+5),annual743:743*40.7/12,annual744:744*40.7/12};
return o;
}
console.log(JSON.stringify(test(raw('R'),raw('K')),null,2));
