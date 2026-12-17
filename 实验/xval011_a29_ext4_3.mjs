#!/usr/bin/env node
// XVAL-011-A29-EXT-4.3. No network or third-party libraries.
// Run without arguments to validate. --out <fresh-directory> also exports the audit tables.
import {createHash} from 'node:crypto';
import {readFileSync,mkdirSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
const hash=s=>createHash('sha256').update(s,'utf8').digest('hex');
const input=file=>readFileSync(new URL('./xval011_a29_ext4_3/'+file,import.meta.url),'utf8').replace(/\r\n/g,'\n');

function* grid(cfg) {
  const K = Array.from({length:28}, (_,i)=>i+1);
  for (const q of cfg.reset_period) {
    for (let d=cfg.step_arcseconds[0]; d<=cfg.step_arcseconds[1]; d++) {
      const v=K.map(k=>{const r=q ? k%q : k; return (k-r)*324000 + 7*r*d});
      yield {id:'q'+q+'d'+d,v};
    }
  }
  for (const id of cfg.controls) {
    const v=K.map(k=>id==='exact' ? k*324000 : 7*Math[id==='nearest'?'round':id](k*324000/7));
    yield {id,v};
  }
}
function digestGrid(cfg,hash) {
  // Hash 100-row chunks in order and then the LF-terminated list of digests.
  let segment='', hashes='', count=0;
  for (const row of grid(cfg)) {
    segment+=JSON.stringify(row)+'\n';
    if (++count%100===0) { hashes+=hash(segment)+'\n'; segment=''; }
  }
  if (segment) hashes+=hash(segment)+'\n';
  return {count,sha256:hash(hashes)};
}

const range = n => Array.from({length:n},(_,i)=>i);
const mod = (x,n) => ((x%n)+n)%n;
function arc(x) {
  if (x==='?') return null;
  if (!/^\d{1,3}(:[0-5]\d:[0-5]\d)?$/.test(x)) throw Error(x);
  const [d,m=0,s=0]=x.split(':').map(Number);
  if (d*3600+m*60+s>1296000) throw Error('past full turn');
  return d*3600+m*60+s;
}
function readTable(str) {
  const lines=str.trim().split(/\r?\n/).slice(1);
  if (lines.length!==28) throw Error('incomplete table');
  return lines.map((line,i)=>{
    const cols=line.split(',');
    if (cols.length!==10 || +cols[0]!==i+1) throw Error(line);
    return cols.slice(1,5).map(arc);
  });
}
function score(v,a,left=0,right=a.length) {
  let n=0,matched=0,abs7=0,exceptions=[];
  for (let i=left;i<right;i++) if (a[i]!==null) {
    n++;
    const diff=a[i]*7-v[i];
    if(diff===0) matched++;
    else {abs7+=Math.abs(diff);exceptions.push([i+1,diff]);}
  }
  return {matched,n,abs7,exceptions};
}
function solve(cfg,a) {
  let best=null,ids=[],reference=[],all=[];
  const refs=['q0d43760','q0d46280','q7d46280','q7d46284','q7d46286',
      'q14d46286','q28d46286','q0d46286',...cfg.controls];
  for (const {id,v} of grid(cfg)) {
    const s=score(v,a,0,8), h=score(v,a,8,28);
    if (!best || s.matched>best.matched || (s.matched===best.matched && s.abs7<best.abs7)) {
      best=s; ids=[];
    }
    if (s.matched===best.matched && s.abs7===best.abs7) ids.push({id,hold:h});
    if (refs.includes(id)) reference.push({id,train:s.matched,hold:h.matched,total:s.matched+h.matched});
    all.push([id,s.matched,s.n,s.abs7,h.matched,h.n,h.abs7]);
  }
  return {best,ids,reference,all};
}
function sideCheck(rows,j,v) {
  const ends=rows.map(r=>r[j+1]), starts=rows.map(r=>r[j]);
  const internal=range(27).filter(i=>ends[i]!==null && starts[i+1]!==null);
  const adjacent=internal.filter(i=>ends[i]!==starts[i+1]).map(i=>[i+1,starts[i+1]-ends[i]]);
  return {adjacent,compared:internal.length,unread:range(28).filter(i=>ends[i]===null).map(i=>i+1),
    startVsModel:score([0,...v.slice(0,-1)],starts),endVsModel:score(v,ends),
    bothAgree:score(v,ends.slice(0,27).map((e,i)=>e===starts[i+1]?e:null))};
}
function z28() {
  const I=range(28),Y=range(12),affine=[],mixed=[],parts=[];
  const address=I.map(k=>Math.floor(3*k/7));
  for (const a of I) for (const b of I) {
    const f=I.map(k=>mod(a*k+b,28));
    const fibers=I.map(y=>I.filter(x=>f[x]===y));
    const size=new Set(f).size;
    if(!I.every(x=>fibers[f[x]].includes(x))) throw Error('inverse');
    const dir=I.every(x=>f[(x+1)%28]===(f[x]+1)%28)?1:
      I.every(x=>f[(x+1)%28]===(f[x]+27)%28)?-1:0;
    const inv=size===28 ? I.find(t=>t*a%28===1) : null;
    if (inv!==null && !I.every(x=>mod(inv*(f[x]-b),28)===x)) throw Error('affine');
    affine.push([a,b,size,28/size,dir,+(!b),inv,inv===null?null:mod(-inv*b,28)]);
  }
  for(const a of Y) if (28*a%12===0) {
    for(const b of Y) {
      const f=I.map(k=>(a*k+b)%12);
      mixed.push([a,b,new Set(f).size,I.filter(k=>f[k]===address[k]).length]);
    }
    for (const d of [1,2,4,7,14,28]) {
      const groups=range(d).map(r=>new Set(I.filter(k=>k%d===r).map(k=>mod(address[k]-a*k,12))));
      const ok=groups.every(s=>s.size===1);
      parts.push([a,d,+ok,ok?groups.map(s=>[...s][0]).join('/'):null]);
    }
  }
  const bins=Y.map(y=>I.filter(k=>address[k]===y));
  const fine=I.map(k=>[k,address[k],3*k%7,k%4,k%7]);
  if(!fine.every(([k,y,r,i,j])=>7*y+r===3*k && (21*i+8*j)%28===k)) throw Error('CRT');
  const C=range(84).map(t=>[t,Math.floor(t/3),Math.floor(t/7)]);
  const pairs=[...new Set(C.map(([t,i,j])=>i+','+j))];
  const sizes=pairs.map(key=>C.filter(([t,i,j])=>key===i+','+j).length);
  return {affine,mixed,parts,bins,fine,certificate:{
    affine:affine.length,bijective:affine.filter(r=>r[2]===28).length,
    groupAut:affine.filter(r=>r[2]===28&&r[1]===0).length,forward:affine.filter(r=>r[4]===1).length,
    reverse:affine.filter(r=>r[4]===-1).length,mixed:mixed.length,
    bestAffineHits:Math.max(...mixed.map(x=>x[3])),conditions:parts.filter(r=>r[2]).map(([a,d])=>[a,d]),
    maxBin:Math.max(...bins.map(b=>b.length)),minSideBits:Math.ceil(Math.log2(Math.max(...bins.map(b=>b.length)))),
    pairs:pairs.length,pairFibers:[1,2,3].map(s=>sizes.filter(r=>r===s).length)}};
}

// Independent JS port of the limited precession model of A29-EXT-4.2.
// ICRS treated as mean J2000; no radial motion, parallax, or binary orbit.
function ecl(star,year,pm=true) {
  const {PI,sin,cos,asin,atan2,tan}=Math, R=PI/180;
  const val=([h,m,s])=>h+m/60+s/3600, dt=year-2000, t=dt/100;
  const d0=R*val(star.dec), u=pm?dt*R/3600000:0;
  const a0=R*15*val(star.ra)+u*star.pm[0]/cos(d0), d=d0+u*star.pm[1];
  const zeta=R*(2306.2181*t+0.30188*t*t+0.017998*t**3)/3600;
  const z=R*(2306.2181*t+1.09468*t*t+0.018203*t**3)/3600;
  const th=R*(2004.3109*t-0.42665*t*t-0.041833*t**3)/3600;
  const eps=R*(23+26/60+(21.448-46.815*t-0.00059*t*t+0.001813*t**3)/3600);
  const a=atan2(cos(d)*sin(a0+zeta),cos(th)*cos(d)*cos(a0+zeta)-sin(th)*sin(d))+z;
  const b=asin(sin(th)*cos(d)*cos(a0+zeta)+cos(th)*sin(d));
  const x=cos(b)*cos(a), y=cos(b)*sin(a)*cos(eps)+sin(b)*sin(eps);
  return [x,y,mod(atan2(y,x)/R,360)];
}
function centroid(stars,names,year,method,pm=true) {
  const p=names.map(n=>ecl(stars[n],year,pm));
  const sum=j=>p.reduce((s,w)=>s+w[j],0);
  if (method==='vector') return mod(Math.atan2(sum(1),sum(0))*180/Math.PI,360);
  if (method!=='arithmetic'||Math.max(...p.map(a=>a[2]))-Math.min(...p.map(a=>a[2]))>180)
    throw Error('arithmetic mean not valid across wrap');
  return sum(2)/p.length;
}
function epoch(stars,target,method) {
  let lo=400,hi=550;
  const f=y=>centroid(stars,['bet','gam'],y,method)*3600-target;
  if(f(lo)>0 || f(hi)<0) throw Error('bracket');
  for(let j=0;j<50;j++){const mid=(lo+hi)/2; if(f(mid)<0)lo=mid;else hi=mid;}
  return (lo+hi)/2;
}
function abjad(s) {
  const a=Array.from('ابجدهوزحطيكلمن');
  return Array.from(s).reduce((v,c)=>{
    const i=a.indexOf(c);
    if(i<0)throw Error('unsupported numeral');
    return v+(i<9?i+1:10*(i-8));
  },0);
}
const fix = x=>Number(x.toFixed(6));
function simulate(stars) {
  const output=[];
  for(const m of ['arithmetic','vector']){
    const y0=centroid(stars,['bet','gam'],461,m);
    for(const mm of range(60)){
      const target=43200+60*mm+20;
      const y=epoch(stars,target,m);
      const f=names=>centroid(stars,names,y,m);
      output.push([m,mm,fix(y),fix(y0),fix(y0*3600-target),fix(f(['eps','del','rho03'])),
        fix(f(['eps','del','tau'])),fix(f(['eps','del','tau02'])),fix(f(['alf']))]);
    }
  }
  return output;
}
function register(deg) {
  // θ_i observed in degrees, label x=0..27. Compare to n=a*x+b, angle n*360/28.
  if(deg.length!==28) throw Error('need 28 marks');
  const I=range(28), scored=[];
  for(const a of I)for(const b of I){
    const v=I.map(i=>mod(7*deg[i]*3600-324000*mod(a*i+b,28)+4536000,9072000)-4536000);
    const L1=v.reduce((n,r)=>n+Math.abs(r),0);
    scored.push({a,b,distinct:new Set(I.map(i=>mod(a*i+b,28))).size,L1,withinHalf:v.filter(r=>Math.abs(r)<=12600).length,
      maxArcsec:fix(Math.max(...v.map(Math.abs))/7),meanArcsec:fix(L1/(7*28)),residualsSec:v.map(r=>fix(r/7))});
  }
  scored.sort((x,y)=>x.L1-y.L1);
  const best=scored[0], count=scored.filter(x=>x.L1===best.L1).length;
  const start=scored.find(x=>x.a===1&&x.b===0);
  const end=scored.find(x=>x.a===1&&x.b===1);
  return {best,count,runnerUp:scored[1].meanArcsec,start:start.meanArcsec,end:end.meanArcsec};
}

function design(choices,tolerance) {
  // Distinguish *every* pair, assuming independent errors bounded by tolerance.
  const pairs=choices.flatMap((x,i)=>choices.slice(i+1).map(y=>[x,y]));
  const masks=range(28).map(k=>pairs.reduce((m,[x,y],j)=>
    m | (Math.abs(x.v[k]-y.v[k])>14*tolerance ? 1<<j : 0),0));
  const full=(1<<pairs.length)-1;
  const counts=new Map([[0,{n:0,set:[],ways:1}]]);
  for(let i=1;i<28;i++) {
    const states=[...counts.entries()];
    for(const [key,{n,set,ways}] of states){
      const m=key|masks[i],old=counts.get(m);
      if (!old||old.n>n+1) counts.set(m,{n:n+1,set:[...set,i+1],ways});
      else if(old.n===n+1) counts.set(m,{...old,ways:old.ways+ways});
    }
  }
  const t=choices.find(x=>x.id.startsWith('q7d'));
  return {tolArcsec:tolerance,allPairs:counts.get(full)??null,
    singlesForQ7:range(28).filter(i=>i>0 && choices.every(x=>x===t||Math.abs(x.v[i]-t.v[i])>14*tolerance)).map(i=>i+1)};
}
function controls(cfg,rows,v,math) {
  let seed=20261217;
  function random(n) {seed=(Math.imul(seed,1664525)+1013904223)>>>0; return Math.floor(seed*n/4294967296)}
  function shuffle(z){const u=[...z]; for(let i=u.length-1;i>0;i--){const j=random(i+1); [u[i],u[j]]=[u[j],u[i]];} return u;}
  const u=range(28), f=range(12), phase=1+random(1295999);
  const v0=[0,...v.slice(0,-1)];
  const angles=u.map(i=>v0[i]);
  const displacements=math.affine.map(([a,b])=>u.filter(i=>angles[(a*i+b)%28]===angles[i]).length);
  const counts=a=>[1,3].map(j=>score(a,rows.map(r=>r[j])).matched);
  const cut=i=>Math.floor(i*3/7);
  const lut=math.parts.find(([a,d,ok])=>a===9&&d===7&&ok)[3].split('/').map(Number);
  const cond=shuffle(lut), randomLabel=shuffle(f), randomOrder=shuffle(u);
  const hits=g=>u.filter(k=>cut(k)===g(k)).length;
  const randomPhase=range(1000).map(()=>random(1296000));
  const sampleNull=randomPhase.map(x=>Math.min(arc('12:51:20')>x?arc('12:51:20')-x:x-arc('12:51:20'),
    1296000-Math.abs(arc('12:51:20')-x)));
  return {seed:20261217,phase,shifted:counts(v.map(x=>mod(x+phase*7,9072000))),
    reversedOrder:counts([...v].reverse()),reflected:counts(v.map(x=>9072000-x)),
    shuffledOutput:counts(shuffle(v)),wrongN:[27,29].map(n=>[n,...counts(u.map(i=>(i+1)*9072000/n))]),
    nonidentityMaxUnchanged:Math.max(...displacements.filter(n=>n!==28)),
    permutedCondition:hits(k=>(9*k+cond[k%7])%12),permutedLabels:hits(k=>randomLabel[cut(k)]),
    permutedInputs:hits(k=>cut(randomOrder[k])),uniformPhaseSampleWithin10arcsec:sampleNull.filter(x=>x<=10).length,
    baseline:[...v].filter((x,i)=>x===(i+1)*324000).length};
}
function classify(bounds,t) {
  // Left-closed bins. The terminal mark is identified with zero only on closed tables.
  if(bounds.length!==28||bounds[27]!==9072000) throw Error('open cycle');
  return bounds.findIndex(x=>x>mod(t,9072000));
}
function analyze(cfg,rows,meta){
  const family=[...grid(cfg)];
  const w=id=>family.find(x=>x.id===id).v;
  const m=abjad(meta.target.minutes), target=meta.target.degree*3600+m*60+meta.target.second;
  const choices=family.filter(x=>x.v[0]===target*7);
  const tables=[1,3].map(j=>solve(cfg,rows.map(r=>r[j])));
  const v=w(tables[0].ids[0].id), exact=w('exact'), tick=w('q7d46280');
  const math=z28(),stars=simulate(meta.stars);
  const compare=degrees=>{const r=register(degrees); return {a:r.best.a,b:r.best.b,ties:r.count,
    withinHalf:r.best.withinHalf,maeSec:r.best.meanArcsec,maxSec:r.best.maxArcsec,nextSec:r.runnerUp}};
  const reported=meta.reported.map(s=>arc(s)/3600);
  const offsets=meta.globe.map((g,i)=>mod(Math.round(28*g/360)-i,28));
  const l1=(a,b)=>a.reduce((sum,x,i)=>sum+Math.abs(b[i]-x),0)/7;
  const summary={
    input:{m,target,minusExact7:target*7-324000,legacyMinusExact7:43760*7-324000,observedRows:1,
      interpretations:choices.map(x=>x.id),role:meta.target.role,verified:meta.target.facsimileChecked,
      orphanExtractions:meta.target.otherCoordinates.length},
    design:[0,0.5,1,2,3,5,10,30,60].map(t=>design(choices,t)),
    B:{...tables[0],...sideCheck(rows,0,v)},P:{...tables[1],...sideCheck(rows,2,v)},
    transfer:{vsExactArcsec:l1(v,exact),vs20Arcsec:l1(v,tick),quarterWidths:v.slice(0,7).map((u,i)=>(u-(v[i-1]||0))/7),
       lostPerTurn20:1296000-28*target,excessPerTurn26:28*46286-1296000},
    labeling:{G:compare(meta.globe),H:compare(reported),Halt9:compare(reported.map((x,i)=>i===8?arc('102:15:26')/3600:x)),
      uniformG:offsets.every(x=>x===1),uniformH:reported.every((x,i)=>Math.round(x*28/360)===i)},
    algebra:math.certificate,controls:controls(cfg,rows,v,math),
    starSensitivity:stars.filter(s=>[9,51].includes(s[1])),
    rangeOfArithmeticEpoch:[stars[0][2],stars[59][2]],
    status:'EXHAUSTIVE_WITHIN_DECLARED_GRAMMAR for grid and affine layers; conditional source predictions only; Or 5591 second read NOT_RUN'
  };
  delete summary.B.all; delete summary.P.all;
  const predictions=range(28).map(i=>[i+1,...choices.map(c=>c.v[i]),exact[i],v[i],...rows[i].map(u=>u===null?'':u*7)]);
  return {summary,tables,math,predictions,stars,v,tick,exact};
}

function extra(a,rows,meta) {
  const {v,exact,tick,math}=a;
  const nearest=exact.map(n=>7*Math.round(n/7));
  const sensitivities=[0,1,2,5,10,30,60].map(t=>[t,...[1,3].flatMap(j=>[v,nearest,exact,tick].map(w=>
    rows.filter((r,i)=>r[j]!==null && Math.abs(7*r[j]-w[i])<=7*t).length))]);
  const G=register(meta.globe),H=register(meta.reported.map(x=>arc(x)/3600));
  const allMarks=range(28).map(i=>[i+1,meta.globe[i],meta.reported[i],G.best.residualsSec[i],H.best.residualsSec[i]]);
  const errors=range(28).map(i=>[i+1,...[1,3].flatMap(j=>[rows[i][j]===null?'':rows[i][j]-v[i]/7,
    i===27||rows[i][j]===null?'':rows[i+1][j-1]-rows[i][j]])]);
  const inverse=range(28).map(k=>{
    const y=Math.floor(3*k/7),index=math.bins[y].indexOf(k);
    const key=7*Math.floor(y/3)+[0,3,5][y%3]+index;
    if (key!==k) throw Error('side information');
    return [k,y,index,key,math.bins[y].join('/')];
  });
  return {sensitivities,allMarks,errors,inverse};
}
function check(a,rows,meta,freeze) {
  const {summary:s,v,tick,exact,stars,math}=a;
  const {sensitivities,allMarks,errors,inverse}=extra(a,rows,meta);
  const checks=[];
  function test(name,b) {if (!b) throw Error(name); checks.push(name);}
  test('full-grid hash',freeze.count===21604 && freeze.sha256==='205809181f352644c40a1a4f035c3ac4ca15951391bb5001f033a32556da289f');
  test('incipit only',s.input.m===51 && abjad('ط')===9 && s.input.target===46280 && meta.target.otherCoordinates.length===0);
  test('folio map',new Set(meta.target.folioIndex.map(x=>x.url)).size===31 && meta.target.folioIndex[1].url.endsWith('000010') && meta.target.folioIndex[23].url.endsWith('000026'));
  test('no force fit',s.input.minusExact7===-40 && s.input.legacyMinusExact7===-17680 && s.input.interpretations.length===6);
  test('interrogation design',s.design[0].allPairs.n===2 && s.design[0].allPairs.ways===4 && s.design[6].singlesForQ7.join()==='12,13');
  test('unique minima',[s.B,s.P].every(t=>t.ids.length===1 && t.ids[0].id==='q7d46286'));
  test('B mask and holdout',s.B.best.matched===7 && s.B.best.n===7 && s.B.ids[0].hold.matched===18 && s.B.ids[0].hold.n===19);
  test('P anomalies',s.P.best.matched===7 && s.P.ids[0].hold.matched===15 && s.P.endVsModel.exceptions.map(x=>x[0]).join()==='3,9,12,17,20,24');
  test('no boundary repair',s.B.unread.join()==='2,11' && s.B.adjacent.flat().join()==='12,120,23,27' && s.P.adjacent.length===0);
  test('start/end independence',s.B.startVsModel.matched===27 && s.B.endVsModel.matched===25 && s.P.startVsModel.matched===22);
  test('quarter closure',s.transfer.quarterWidths.join()==='46286,46286,46286,46286,46286,46286,46284' && v[27]===9072000);
  test('all boundaries', [v,tick,exact].every(b=>b.every((t,i)=>classify(b,t-1)===i && classify(b,t)===(i+1)%28 && classify(b,t+1)===(i+1)%28)));
  test('continuous disagreement',s.transfer.vsExactArcsec===24 && s.transfer.vs20Arcsec===504);
  test('resolution check',sensitivities[2][1]===sensitivities[2][2] && errors[22][1]===-27);
  test('globe phase',s.labeling.G.a===1&&s.labeling.G.b===1&&s.labeling.G.ties===1&&s.labeling.uniformG && allMarks.length===28);
  test('reference phase',s.labeling.H.a===1&&s.labeling.H.b===0&&s.labeling.H.ties===1&&s.labeling.uniformH&&s.labeling.Halt9.b===0);
  test('C28 group',s.algebra.affine===784&&s.algebra.bijective===336&&s.algebra.groupAut===12&&s.algebra.forward===28&&s.algebra.reverse===28);
  test('mixed map',s.algebra.mixed===48&&s.algebra.bestAffineHits===4&&s.algebra.conditions.filter(z=>z[1]<=7).flat().join()==='9,7');
  test('inverse and cover',inverse.length===28&&s.algebra.minSideBits===2&&s.algebra.pairFibers.join()==='8,8,20');
  test('phase & order controls',s.controls.shifted.join()==='0,0'&&s.controls.reversedOrder.join()==='0,0');
  test('all 60 minutes',stars.length===120&&stars.every(([method,mm,y])=>Math.abs(centroid(meta.stars,['bet','gam'],y,method)*3600-(43220+mm*60))<0.001));
  test('epoch instability',Math.abs(stars[9][2]-461.12406)<0.001 && Math.abs(stars[51][2]-511.579495)<0.001 && stars[51][4]<-2526);
  test('future predictions',stars[51][5]>27.99 && stars[51][6]>30.17 && stars[51][8]>49.04);
  test('row reconstruction',math.fine.every(([k,y,r])=>7*y+r===3*k && Math.floor((k?v[k-1]:0)/756000)===y));
  return checks;
}
function execute(config,csv,meta,hash) {
  const cfg=JSON.parse(config),rows=readTable(csv);
  const freeze=digestGrid(cfg,hash);
  const a=analyze(cfg,rows,meta);
  const passed=check(a,rows,meta,freeze), aux=extra(a,rows,meta);
  const metrics={freeze,configSHA:hash(config),dataSHA:hash(csv),registrySHA:hash(JSON.stringify(meta)),
    ...a.summary,tolerance:aux.sensitivities,passed};
  return {metrics,a,aux};
}

const {metrics,a,aux}=execute(input('exhaustive_search_config.json'),input('witnesses.csv'),JSON.parse(input('registry.json')),hash);
if (JSON.stringify(metrics)!==JSON.stringify(JSON.parse(input('metrics.json')))) throw Error('metrics mismatch');
if(process.argv[2]==='--out') {
  const dir=process.argv[3]; mkdirSync(dir);
  function write(file,data) { writeFileSync(join(dir,file),data,{flag:'wx'}); }
  const table=(f,h,r)=>write(f+'.csv',h+'\n'+r.map(z=>z.join(',')).join('\n')+'\n');
  const obj=(f,d)=>write(f+'.json',JSON.stringify(d,null,2)+'\n');
  const {math,tables,stars,predictions}=a;
  table('candidate_maps','a,b,image,fiber,direction,additive,inverse_a,inverse_b',math.affine);
  table('mixed_affine','a,b,image,matches',math.mixed);
  table('condition_partition_search','a,period,exact,offsets_by_residue',math.parts);
  table('kernel_image_fibers','k,sign,rank,inverse,preimage',aux.inverse);
  table('common_cover','k,y,subphase,k_mod4,k_mod7',math.fine);
  table('epoch_sensitivity','method,minute,year,lon461,res461_as,II_rho,II_tau1,II_tau2,IV',stars);
  table('registration','k,G_deg,H_dms,G_delta_arcsec,H_delta_arcsec',aux.allMarks);
  table('boundary_errors','k,B_residual,B_next_gap,P_residual,P_next_gap',aux.errors);
  table('predictions','k,q0,q2,q4,q7,q14,q28,exact,q7d46286,Bstart,Bend,Pstart,Pend',predictions);
  table('tolerance','arcsec,Bq7,Bnear,Bexact,B20,Pq7,Pnear,Pexact,P20',aux.sensitivities);
  table('arithmetic_operator_search','source,id,nfit_correct,nfit,fit_l1_x7,ntest_correct,ntest,test_l1_x7',
    tables.flatMap((t,i)=>t.all.map(r=>[i?'P':'B',...r])));
  obj('isomorphism_certificate',math.certificate); obj('inverse_reconstruction',aux.inverse);
  obj('negative_controls',metrics.controls); obj('minimal_counterexamples',{B:metrics.B.endVsModel.exceptions,P:metrics.P.endVsModel.exceptions});
  obj('metrics',metrics);
}
console.log('A29-EXT-4.3 PASS '+metrics.passed.length+'/'+metrics.passed.length+
  ' checks; '+metrics.freeze.count+' models per source; SHA-256 '+metrics.freeze.sha256);
