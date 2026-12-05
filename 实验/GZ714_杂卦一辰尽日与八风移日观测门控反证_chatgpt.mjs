import {readFileSync} from 'node:fs';
function run(w,qi,najia){
let checks=0;const ck=v=>{if(!v)throw Error("check "+checks);checks++};
const sum=a=>a.reduce((s,v)=>s+v,0),over=(a,b,c,d)=>Math.max(0,Math.min(b,d)-Math.max(a,c)),D=2880,Q=365.25/4*D,C=D/12;
const msg=new Set("复临泰大壮夬乾姤遁否观剥坤".split(/(?=复|临|泰|大壮|夬|乾|姤|遁|否|观|剥|坤)/).filter(Boolean)),card=new Set(["坎","震","离","兑"]);
ck(msg.size===12&&card.size===4);
const models=w.schemes.filter(x=>x.name==="Jing73"||x.name==="Yu80");
const uni=qi.seq.map((n,i)=>({n,s:Math.floor(i/15),a:i*1461,b:(i+1)*1461}));
models.push({name:"Uniform60",rows:uni});
let out=[];for(let model of models){
let rows=model.rows.map(r=>{let a=r.a*12,b=r.b*12,len=b-a,kind=msg.has(r.n)?"message":card.has(r.n)?"cardinal":"mixed",soilA=r.s*Q+3*Q/10,soilB=r.s*Q+Q/2;
let [l,u]=qi.lookup[r.n],three=najia.rows.find(x=>x.name===l&&x.i===3).line,six=najia.rows.find(x=>x.name===u&&x.i===6).line;
let intersection=over(a,b,soilA,soilB);let c0=a+2*len/6,c1=a+3*len/6;
ck(Number.isInteger(c0)&&Number.isInteger(c1));
let starts=[c0,Math.floor((c0+c1-C)/2),c1-C];if(kind==="mixed")ck(c1-c0>=C);
let gate=kind==="mixed"?C:len,low=kind==="mixed"?Math.max(0,C-(len-intersection)):intersection,high=kind==="mixed"?Math.min(C,intersection):intersection;
let strict=kind==="mixed"?starts.map(t=>over(t,t+C,soilA,soilB)):[intersection,intersection,intersection];
ck(low<=high&&strict.every(x=>x>=low&&x<=high));
return {n:r.n,s:r.s,a,b,kind,three,six,gate,intersection,low,high,strict};
});
ck(rows.filter(x=>x.kind==="message").length===12&&rows.filter(x=>x.kind==="mixed").length===48);
ck(rows.filter(x=>x.kind==="cardinal").length===(model.name==="Uniform60"?0:4));
ck(sum(rows.map(x=>x.b-x.a))===365.25*D);
ck(sum(rows.map(x=>x.intersection))===73.05*D);
let groups=["message","cardinal","mixed"].map(k=>{let rs=rows.filter(x=>x.kind===k);return {k,n:rs.length,residence:sum(rs.map(x=>x.b-x.a))/D,gate:sum(rs.map(x=>x.gate))/D,soilResidence:sum(rs.map(x=>x.intersection))/D,soilGateMin:sum(rs.map(x=>x.low))/D,soilGateMax:sum(rs.map(x=>x.high))/D}});
let by36={};for(let x of rows.filter(x=>x.kind==="mixed")){let key=""+x.three+x.six;by36[key]=(by36[key]||0)+1}ck(sum(Object.values(by36))===48);
let totals={gate:sum(rows.map(x=>x.gate))/D,soilMin:sum(rows.map(x=>x.low))/D,soilMax:sum(rows.map(x=>x.high))/D,soilStrict:[0,1,2].map(i=>sum(rows.map(x=>x.strict[i]))/D)};
out.push({name:model.name,rows,groups,by36,totals});
}
ck(out[0].totals.gate===80.7&&out[1].totals.gate===81.05&&out[2].totals.gate===77.05);
const base=w.winds.find(x=>x.name==="Quarter365.25"),windTests=[];
for(let m of w.winds.filter(x=>x.name!=="Quarter365.25"))for(let reset of [true,false]){
let counts=Array.from({length:3},()=>Array(3).fill(0)),offsets=[];
for(let phase=0;phase<80;phase++)for(let y=0;y<4;y++)for(let k=0;k<8;k++){
let actual=365.25*y+base.rows[k].a,model=(reset?365.25:m.total)*y+m.rows[k].a;
let actualDay=Math.floor(actual+phase/80),modelDay=Math.floor(model+phase/80);
let offset=modelDay-actualDay;offsets.push(offset);
for(let j=-1;j<=1;j++){let label=Math.sign(actualDay+j-modelDay);counts[j+1][label+1]++}
}
ck(sum(counts.flat())===80*4*8*3);windTests.push({name:m.name,reset,counts,offset:[Math.min(...offsets),Math.max(...offsets)],same:counts[1][1],total:80*4*8});
}
return {scope:"Historical observation rules, not validated meteorology. 12 message + 4 cardinal full-block gates, 48 mixed one-chen conditional minimum; no historical placement of chen inside equal third-line subdivision asserted. Full-block and existential one-chen semantics differ; bounds refer to possible exposure times, not actual weather. Wind event days synthetic relative to proportional 365.25/8 grid, four-year comparison with phase samples and yearly reanchor or continuous model. No new actual weather samples.",checks,models:out,windTests,summary:{models:out.map(({name,groups,by36,totals})=>({name,groups,by36,totals})),windTests}};
}
console.log(JSON.stringify(run(...process.argv.slice(2,5).map(x=>JSON.parse(readFileSync(x,'utf8'))))));
