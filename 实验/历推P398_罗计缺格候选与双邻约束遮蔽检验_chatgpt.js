// P398 | Node.js. No corrections to source. Fixed P397 widths.
const fs=require('node:fs'),path=require('node:path');
const src=fs.readFileSync(path.join(__dirname,'历推P393_罗计全表逐月差分_chatgpt.js'),'utf8');
const raw=id=>JSON.parse(src.match(new RegExp('const '+id+'=(.*);'))[1]);
function run(R,K){
const names=[..."奎娄胃昴毕觜参井鬼柳星张翼轸角亢氐房心尾箕斗牛女虚危室壁"],w=[17,13,15,11,16,1,9,30,3,14,7,19,19,19,13,9,16,5,5,17,10,23,8,11,10,18,17,10],C=365;
const starts=w.map((_,i)=>w.slice(0,i).reduce((s,x)=>s+x,0)),mod=(x,c=C)=>(x%c+c)%c,wrap=x=>mod(x+C/2)-C/2,decode=u=>{u=mod(u);let n=starts.findLastIndex(x=>x<=u);return names[n]+(u-starts[n]+1);};
function parse(raw){let n=-1,a=[];for(const line of raw.split("\n")){let cells=line.split(" "),bad=cells.length!==12;if(bad)a.push(...Array.from({length:12},()=>({n:-1,d:null,token:"ROW_AMBIGUOUS"})));for(const token of cells){let [,h,d]=token.match(/^([^\d初]*)(初\d*|\d+)?$/)||[];if(h)n=names.indexOf(({风:"箕",昂:"昴"}[h]||h));let v=d==="初"||d==="初1"?1:/^\d+$/.test(d||"")?+d:null;if(!bad)a.push({n,d:v,token});}}return a;}
let result={};
for(const [id,raw,dir,period,turn] of [["R",R,-1,1116,5],["K",K,1,743,7]]){
const a=parse(raw),N=a.length,step=C*turn/period,valid=z=>z.n>=0&&z.d!==null,legal=z=>valid(z)&&z.d<=w[z.n]&&z.d>=1,coord=z=>mod(starts[z.n]+z.d-1),p0=starts[a[0].n]+a[0].d;
const pred=i=>mod(Math.ceil(p0+dir*step*i-1e-9)-1),range=(x)=>[Math.floor(x+1e-9),Math.ceil(x-1e-9)];
const rows=[],pairs={same:{n:0,ok:0},adjacent:{n:0,ok:0},other:{n:0,ok:0}},other=[];
for(let i=1;i<N;i++){if(!valid(a[i-1])||!valid(a[i]))continue;let p=a[i-1],q=a[i],n=mod(dir*(q.n-p.n),28),delta=dir*wrap(coord(q)-coord(p)),ok=range(step).includes(delta),kind=n===0?"same":n===1?"adjacent":"other";pairs[kind].n++;if(ok)pairs[kind].ok++;if(kind==="other")other.push({i:i+1,from:names[p.n]+p.d,to:names[q.n]+q.d,delta,n,ok});}
function near(i){let l=i-1,h=i+1;while(l>=0&&!legal(a[l]))l--;while(h<N&&!legal(a[h]))h++;return [l,h];}
function candidates(i,l,h){return Array.from({length:C},(_,u)=>u).filter(u=>(l<0||range((i-l)*step).includes(dir*wrap(u-coord(a[l]))))&&(h>=N||range((h-i)*step).includes(dir*wrap(coord(a[h])-u))));}
for(let i=0;i<N;i++){let z=a[i];if(legal(z))continue;let [l,h]=near(i),c=candidates(i,l,h);rows.push({index:i+1,year:Math.floor(i/12)+1,month:i%12+1,raw:z.token,observed:valid(z)?names[z.n]+z.d:null,left:l<0?null:[l+1,names[a[l].n]+a[l].d],right:h>=N?null:[h+1,names[a[h].n]+a[h].d],global:decode(pred(i)),local:c.map(decode),agreement:c.includes(pred(i)),localCount:c.length});}
// Mask each legal observed cell that has legal immediate neighbors; no altering original. Score local set and global prediction.
let masked={n:0,zero:0,one:0,multi:0,contains:0,uniqueCorrect:0,globalCorrect:0,bothUniqueAgree:0,bothUniqueCorrect:0};
for(let i=1;i<N-1;i++){if(!legal(a[i-1])||!legal(a[i])||!legal(a[i+1]))continue;let c=candidates(i,i-1,i+1),actual=coord(a[i]),g=pred(i);masked.n++;masked[c.length===0?"zero":c.length===1?"one":"multi"]++;if(c.includes(actual))masked.contains++;if(c.length===1&&c[0]===actual)masked.uniqueCorrect++;if(g===actual)masked.globalCorrect++;if(c.length===1&&c[0]===g){masked.bothUniqueAgree++;if(g===actual)masked.bothUniqueCorrect++;}}
result[id]={step,pairs,other,masked,rows,summary:{missing:rows.filter(x=>!x.observed).length,illegal:rows.filter(x=>x.observed).length,localZero:rows.filter(x=>x.localCount===0).length,localOne:rows.filter(x=>x.localCount===1).length,localMulti:rows.filter(x=>x.localCount>1).length,globalInLocal:rows.filter(x=>x.agreement).length,uniqueAgreement:rows.filter(x=>x.localCount===1&&x.agreement).length}};
}
return result;
}
console.log(JSON.stringify(run(raw('R'),raw('K')),null,2));
