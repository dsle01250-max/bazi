// P394 ChatGPT-Web, Node.js. All rates frozen before test; source P393 transcription.
const fs=require('node:fs'),path=require('node:path');
const src=fs.readFileSync(path.join(__dirname,'历推P393_罗计全表逐月差分_chatgpt.js'),'utf8');
const raw=id=>JSON.parse(src.match(new RegExp('const '+id+'=(.*);'))[1]);
function run(R,K){
const names="奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女虚危室壁".split("");
const ch=[17,13,14,11,16,1,10,30,3,14,7,19,19,19,13,9,16,5,5,17,10,23,8,11,10,18,17,10],g=[17,13,14,11,16,1,10,29,2,14,7,19,18,19,13,9,16,5,4,17,10,23,8,11,10,17,17,10];
const M=365.2422/12, mod=(x,c=360)=>(x%c+c)%c,wrap=x=>mod(x+180)-180,avg=x=>x.reduce((a,b)=>a+b,0)/x.length;
function parse(raw){let n=null,out=[];for(const line of raw.split("\n")){const cells=line.split(" "),bad=cells.length!==12;if(bad)out.push(...Array(12).fill(null));for(const cell of cells){let [,h,d]=cell.match(/^([^\d初]*)(初\d*|\d+)?$/)||[];if(h)n=({风:"箕",昂:"昴"}[h]||h);let v=d==="初"||d==="初1"?1:/^\d+$/.test(d||"")?Number(d):null;if(!bad)out.push(names.includes(n)&&v!==null?{n:names.indexOf(n),d:v}:null);}}return out;}
let out={};
for(const [id,raw,dir,days,wait,turns,period,annual] of [["R",R,-1,19,3,5,1116,58/3],["K",K,1,9,1,7,743,40.7]]){
const a=parse(raw),N=a.length,T=period*M;let o={n:N,valid:a.filter(Boolean).length,periodDays:T,pauses:28*turns*wait,rawDayRate:1/days,models:[]};
for(const [coord,w,unit] of [["G360",g,1],["ChScaled",ch,360/365]]){
const starts=w.map((_,i)=>w.slice(0,i).reduce((s,x)=>s+x,0)*unit);
const v=a.map(z=>z?mod(starts[z.n]+z.d*unit):null),p0=v[0];
const boundaries=[];for(let k=0;k<20;k++)for(const q of starts){let d=mod(dir*(q-p0));if(d<1e-8)d=360;boundaries.push(d+360*k);}boundaries.sort((a,b)=>a-b);
const speedCycle=360*turns/T, speedComp=360*turns/(T-o.pauses);
function phase(t,speed,pause){let passed=0;for(const d of boundaries){let begin=d/speed+passed*pause;if(t<begin)return {d:speed*(t-passed*pause),hold:false};if(t<begin+pause)return {d,hold:true};passed++;}throw Error("boundary list");}
for(const [model,speed,pause] of [["literalDay",unit/days,0],["literalDayPause",unit/days,wait],["cycleUniform",speedCycle,0],["cyclePlusPause",speedCycle,wait],["cycleCompensated",speedComp,wait],["annualUniform",annual/365.2422,0]]){
const errs=[],errsQ={floor:[],nearest:[],ceil:[]};let hs=0;
function quant(p,kind){const x=mod(p), idx=starts.findLastIndex(q=>q<=x+1e-9),local=(x-starts[idx])/unit;const d=kind==="floor"?Math.floor(local+1e-8):kind==="ceil"?Math.ceil(local-1e-8):Math.round(local);return mod(starts[idx]+d*unit);}
for(let i=0;i<N;i++){let st=phase(i*M,speed,pause);if(st.hold)hs++;if(v[i]===null){errs.push(null);for(const k of Object.keys(errsQ))errsQ[k].push(null);continue;}let p=p0+dir*st.d;errs.push(Math.abs(wrap(p-v[i])));for(const k of Object.keys(errsQ))errsQ[k].push(Math.abs(wrap(quant(p,k)-v[i])));}
const stat=e=>({mae:avg(e.filter(x=>x!==null)),first:avg(e.slice(0,Math.floor(N/2)).filter(x=>x!==null)),second:avg(e.slice(Math.floor(N/2)).filter(x=>x!==null)),exact:e.filter(x=>x!==null&&x<1e-6).length});
let end=phase(T,speed,pause);
o.models.push({coord,model,speed,pause,holdSamples:hs,endTravel:end.d,endGap:end.d-360*turns,continuous:stat(errs),quant:Object.fromEntries(Object.entries(errsQ).map(([k,e])=>[k,stat(e)]))});
}
}
out[id]=o;
}
return out;
}
console.log(JSON.stringify(run(raw('R'),raw('K')),null,2));
