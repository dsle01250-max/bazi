import {readFileSync} from 'node:fs';
function run(najia,qi){
const mod=(x,m)=>(x%m+m)%m,sum=a=>a.reduce((s,v)=>s+v,0),range=a=>[Math.min(...a),Math.max(...a)];let checks=0;const check=v=>{if(!v)throw Error("check "+checks);checks++};
const tr=["乾","兑","离","震","巽","坎","艮","坤"];
const names=[["乾","夬","大有","大壮","小畜","需","大畜","泰"],["履","兑","睽","归妹","中孚","节","损","临"],["同人","革","离","丰","家人","既济","贲","明夷"],["无妄","随","噬嗑","震","益","屯","颐","复"],["姤","大过","鼎","恒","巽","井","蛊","升"],["讼","困","未济","解","涣","坎","蒙","师"],["遁","咸","旅","小过","渐","蹇","艮","谦"],["否","萃","晋","豫","观","比","剥","坤"]];
const lookup=Object.fromEntries(names.flatMap((row,i)=>row.map((n,j)=>[n,[tr[i],tr[j]]])));check(Object.keys(lookup).length===64);
const vset=new Set(najia.virtual.map(x=>x.idx)),active=new Set(najia.rows.map(x=>x.idx));check(vset.size===12&&active.size===48);
const sourceMonths=[["小过","蒙","益","渐","泰"],["需","随","晋","解","大壮"],["豫","讼","蛊","革","夬"],["旅","师","比","小畜","乾"],["大有","家人","井","咸","姤"],["鼎","丰","涣","履","遁"],["恒","节","同人","损","否"],["巽","萃","大畜","贲","观"],["归妹","无妄","明夷","困","剥"],["艮","既济","噬嗑","大过","坤"],["未济","蹇","颐","中孚","复"],["屯","谦","睽","升","临"]];
check(sourceMonths.every((m,i)=>m.join()===qi.months[(i+2)%12].join()));
let seq=qi.months.flat();seq=seq.slice(3).concat(seq.slice(0,3));check(seq[0]==="中孚"&&seq[59]==="颐");
const card={颐:"坎",晋:"震",井:"离",大畜:"兑"};
function makeLine(n,i){let pair=lookup[n],trig=pair[i<3?0:1],row=najia.rows.find(x=>x.name===trig&&x.i===i+1);check(!!row&&active.has(row.idx)&&!vset.has(row.idx));return {n,i:i+1,trig,idx:row.idx,pillar:row.pillar,line:row.line,lineWeight:row.lineWeight,stemWeight:row.stemWeight}}
const full=Object.keys(lookup).flatMap(n=>Array.from({length:6},(_,i)=>makeLine(n,i)));check(full.length===384&&new Set(full.map(x=>x.idx)).size===48);
const uniform=seq.flatMap(n=>Array.from({length:6},(_,i)=>({...makeLine(n,i),ticks:487})));
const variant=seq.flatMap(n=>{let z=Array.from({length:6},(_,i)=>({...makeLine(n,i),ticks:card[n]?414:487}));if(card[n])z.push(...Array.from({length:6},(_,i)=>({...makeLine(card[n],i),ticks:73})));return z}); // each hex duration /6, 480 ticks/day; a cardinal block follows its donor, cyclic winter start moved below
const start=variant.findIndex(x=>x.n==="坎");const v=variant.slice(start).concat(variant.slice(0,start));
const metrics=rows=>{let count=Array(60).fill(0),ticks=Array(60).fill(0);for(let x of rows){count[x.idx]++;ticks[x.idx]+=x.ticks||0}let yang=rows.filter(x=>x.line===1),yin=rows.filter(x=>x.line===0),t=sum(rows.map(x=>x.ticks||0));return {length:rows.length,count,ticks,total:t,unique:count.filter(x=>x>0).length,virtualCount:sum(najia.virtual.map(x=>count[x.idx])),virtualTicks:sum(najia.virtual.map(x=>ticks[x.idx])),yang:yang.length,yin:yin.length,yangTicks:sum(yang.map(x=>x.ticks||0)),yinTicks:sum(yin.map(x=>x.ticks||0)),lineRodTicks:sum(rows.map(x=>(x.ticks||0)*x.lineWeight)),stemRodTicks:sum(rows.map(x=>(x.ticks||0)*x.stemWeight))}};
const U=metrics(uniform),V=metrics(v),F=metrics(full);
check(U.total===175320&&V.total===175320);check(F.unique===48&&U.unique===48&&V.unique===48&&U.virtualCount===0&&V.virtualCount===0);
check(U.yang===180&&U.yin===180&&F.yang===192&&F.yin===192);
check(U.count.filter(x=>x>0&&x===7).length===24&&U.count.filter(x=>x===8).length===24);
check(F.count.filter(x=>x===8).length===48);check(V.yangTicks-U.yangTicks===73);
const trans=qi.months.flatMap(m=>Array.from({length:6},(_,i)=>m.map(n=>makeLine(n,i))).flat());
check(trans.length===360&&metrics(trans).virtualCount===0);
const phase=[];for(let p=0;p<60;p++){let matches=0,virtual=0,stem=0,branch=0;for(let d=0;d<360;d++){let x=uniform[d],civil=mod(p+d,60);matches+=+(x.idx===civil);stem+=+(x.idx%10===civil%10);branch+=+(x.idx%12===civil%12);virtual+=+vset.has(civil)}check(virtual===72);phase.push({p,matches,stem,branch,virtual})}
let donor=Object.entries(card).map(([n,c])=>({n,c,donorYang:uniform.filter(x=>x.n===n&&x.line===1).length,cardYang:v.filter(x=>x.n===c&&x.line===1).length}));
check(sum(donor.map(x=>x.cardYang-x.donorYang))===1);
return {scope:"GZ647 source months and GZ710 48 explicit/12 virtual addresses reused. Hexagram names to upper/lower lookup explicitly encoded, verified source month order. Native uniform 487/80 days and Jing variant 414/80 and 73/80 days per hexagram; equal six-line division diagnostic only, 480 ticks/day. Variant inserts cardinal after donor, not claim exact historical sub-line boundaries; Yu Yue 73+7 mixed first civil day distinct. 360-day civil phase comparison normalized, not actual historical day allocation.",checks,sourceMonths,seq,lookup,uniform,variant:v,trans,U,V,F,donor,phase,summary:{uniformYear:U.total/480,variantYear:V.total/480,virtual:[F.virtualCount,U.virtualCount,V.virtualCount],counts7:U.count.filter(x=>x===7).length,counts8:U.count.filter(x=>x===8).length,uniformYang:U.yangTicks/480,variantYang:V.yangTicks/480,deltaYangTicks:V.yangTicks-U.yangTicks,uniformLineWeight:U.lineRodTicks/480,variantLineWeight:V.lineRodTicks/480,stemWeightUniform:U.stemRodTicks/480,stemWeightVariant:V.stemRodTicks/480,phaseMatch:range(phase.map(x=>x.matches)),stemMatch:range(phase.map(x=>x.stem)),branchMatch:range(phase.map(x=>x.branch))}};
}
console.log(JSON.stringify(run(...process.argv.slice(2,4).map(x=>JSON.parse(readFileSync(x,'utf8'))))));
