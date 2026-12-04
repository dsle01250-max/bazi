// Full-checkout acceptance for the research asset system. No historical calculation.
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import assert from 'node:assert/strict';
import {fileURLToPath} from 'node:url';
import {spawnSync} from 'node:child_process';
import {canonical,sha256,defs} from './core.mjs';
import './operators_v2.mjs';
import {syntheticContractChecks} from './jiyuan_anchor_v1.mjs';
import {solarEventSourceChecks} from './jiyuan_solar_event_v1.mjs';
import {historicalSolarSliceSourceChecks} from './jiyuan_historical_solar_slice_v1.mjs';
import {solarFrameBridgeSourceChecks} from './jiyuan_solar_frame_bridge_v1.mjs';
const here=path.dirname(fileURLToPath(import.meta.url)), repo=path.resolve(here,'../..');
const out=path.resolve(process.argv[2]||path.join(os.tmpdir(),'research-acceptance'));
fs.mkdirSync(out,{recursive:true});
const report={schema:1,status:'RUNNING',scope:'full Git checkout, research asset CLI and lifecycle; no new historical ephemeris or global historical semantic adjudication',runtime:process.version,checks:[],preflight:null};
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),'asset-ci-'));
const json=(p,v)=>fs.writeFileSync(p,JSON.stringify(v,null,2)+'\n');
const run=(exe,args,allowed=[0])=>{const r=spawnSync(exe,args,{cwd:repo,encoding:'utf8',maxBuffer:128*1024*1024});if(r.error||!allowed.includes(r.status))throw Error(exe+' '+args.join(' ')+' exit '+r.status+'\n'+(r.error||r.stderr||r.stdout).toString().slice(-5000));return r};
const git=(...args)=>run('git',['-C',repo,...args]).stdout;
const read=n=>JSON.parse(fs.readFileSync(path.join(here,n),'utf8'));
const cli=(args,code=0)=>run(process.execPath,[path.join(here,'cli.mjs'),...args],[code]);
const parse=(args)=>JSON.parse(cli(args).stdout);
const check=(name,fn)=>{try{const details=fn();report.checks.push({name,status:'PASS',details:details??null});console.log('PASS '+name)}catch(e){report.checks.push({name,status:'FAIL',error:String(e)});console.error('FAIL '+name+': '+String(e));}};
const artifact=(n,v)=>json(path.join(out,n+'.json'),v);
const reject=(args,expected)=>{const r=cli(args,2);assert.match(r.stderr,expected);return r.stderr.trim().slice(0,350)};
const records=()=>['cache_seed.json','cache_m02.json','cache_m02_variants.json'].flatMap(read);
const snapshotRuns=()=>{let p=path.join(here,'runs');return fs.existsSync(p)?fs.readdirSync(p).sort().map(f=>[f,sha256(fs.readFileSync(path.join(p,f),'utf8'))]):[]};
let seed, before, prep, current,next,registry;
try{
 check('complete checkout identity and tracked tree',()=>{
  report.head=git('rev-parse','HEAD').trim();report.git=git('--version').trim();
  assert.equal(git('rev-parse','--is-shallow-repository').trim(),'false');
  assert.equal(git('status','--porcelain','--untracked-files=no').trim(),'');
  if(process.env.GITHUB_SHA)assert.equal(report.head,process.env.GITHUB_SHA);
  const entries=git('ls-tree','-rz','--full-tree','HEAD').split('\0').filter(Boolean);
  const baseline=git('ls-tree','-rz','--full-tree','71931f60a8a1369cb6b4945e9077ccc806631b69').split('\0').filter(Boolean);
  assert.ok(entries.length>=12513);assert.equal(baseline.length,12513);
  const manifestPath=process.env.RESEARCH_CHECKOUT_MANIFEST;
  const manifest=manifestPath?JSON.parse(fs.readFileSync(manifestPath,'utf8')):{mapped:[]};
  if(manifestPath)assert.equal(manifest.head,report.head);
  const mapped=new Map(manifest.mapped.map(m=>[m.path,m]));
  let missing=[],mappedCount=0;
  for(const row of entries){const tab=row.indexOf('\t'),p=row.slice(tab+1),[mode,type,blob]=row.slice(0,tab).split(' ');
   let exists=true;try{fs.lstatSync(path.join(repo,p))}catch(e){exists=false}
   if(exists){assert.ok(!mapped.has(p),'unexpected original for mapped '+p);continue}
   if(!mapped.has(p)){missing.push(p);continue}
   const m=mapped.get(p);assert.equal(type,'blob');assert.equal(m.blob,blob);assert.ok(p.split('/').some(s=>Buffer.byteLength(s)>255));assert.equal(git('hash-object',path.join(path.dirname(manifestPath),m.file)).trim(),blob);mappedCount++;
  }
  assert.deepEqual(missing,[]);assert.equal(mappedCount,mapped.size);
  const skipped=git('ls-files','-t','-z').split('\0').filter(s=>s.startsWith('S ')).map(s=>s.slice(2)).sort();
  assert.deepEqual(skipped,[...mapped.keys()].sort());
  const objects=git('rev-list','--objects','--missing=print','HEAD').split('\n');assert.ok(!objects.some(s=>s.startsWith('?')),'missing Git objects');
  report.tracked=entries.length;report.baselineTracked=baseline.length;report.checkout={originalPaths:entries.length-mappedCount,mappedPaths:mappedCount,missing:0,reachableObjects:objects.filter(Boolean).length,fullHistory:true,fullOriginalPathCheckout:mappedCount===0};
  fs.writeFileSync(path.join(out,'tracked-tree.txt'),entries.join('\n')+'\n');return {head:report.head,tracked:entries.length,baseline:baseline.length,...report.checkout};
 });
 check('registry and all 51 seed hashes and dependency DAG',()=>{
  registry=read('registry.json');const registered=Object.keys(registry.operators).sort();assert.deepEqual(Object.keys(defs).sort(),registered);
  seed=new Map(records());assert.equal(seed.size,records().length);assert.ok(seed.size>=51);
  const visited=new Set(),active=new Set();
  const visit=k=>{assert.ok(seed.has(k),'missing dependency '+k);if(visited.has(k))return;assert.ok(!active.has(k),'cycle '+k);active.add(k);const r=seed.get(k);assert.equal(k,r.key);assert.equal(sha256(canonical(r.signature)),k);assert.equal(sha256(canonical(r.value)),r.resultHash);assert.ok(registry.operators[r.signature.id]);for(const d of r.signature.dependencies)visit(d);active.delete(k);visited.add(k)};
  for(const k of seed.keys())visit(k);
  const csv=fs.readFileSync(path.join(repo,registry.dataset.path),'utf8');assert.equal(sha256(csv),registry.dataset.sha256);assert.equal(csv.trimEnd().split('\n').length-1,registry.dataset.rows);
  before=snapshotRuns();return {operators:registered.length,cacheRecords:seed.size,dagVisited:visited.size,datasetRows:registry.dataset.rows,publishedBefore:before.length};
 });
 check('real lifecycle selftest',()=>{const r=run(process.execPath,[path.join(here,'lifecycle_selftest.mjs')]);const v=JSON.parse(r.stdout);artifact('lifecycle-selftest',v);assert.ok(v.passed>=15);return {passed:v.passed}});
 check('lifecycle audit committed prefix and evidence',()=>{const a=parse(['lifecycle-audit','3e513317767421e2405ca7dfb75c7cca35075c33']);artifact('lifecycle-audit',a);assert.deepEqual(a.pending,[]);assert.ok(a.events>=4);assert.deepEqual(parse(['lifecycle-index']),a.index);const parent=git('rev-parse','HEAD^').trim();parse(['lifecycle-audit',parent]);return {events:a.events,stale:Object.keys(a.index.stale).length,pending:a.pending.length}});
 check('gate and registry CLI',()=>{assert.equal(parse(['gate']).mode,'RESEARCH_ALLOWED');assert.deepEqual(parse(['list']),read('registry.json'));return {operators:Object.keys(read('registry.json').operators).length}});
 check('cache-only conditional chart current',()=>{current=parse(['run','chart.conditional.v1','raw','--full','--cache-dir',tmp]);assert.deepEqual(current.newNodes,[]);assert.ok(current.reuseCount>0);assert.equal(current.key,'bec8e4e8f3517db904cd710b85a2c5ad3f4a4637a9ac6a917cfbb41281f6a138');artifact('chart-current',current);return {key:current.key,reuse:current.reuseCount}});
 check('cache-only conditional chart next',()=>{const p=path.join(tmp,'next.json');json(p,{leapPolicy:'next'});next=parse(['run','chart.conditional.v1','raw','--full','--params',p,'--cache-dir',tmp]);assert.deepEqual(next.newNodes,[]);assert.equal(next.key,'ce24074e3788cc8edce1d139c97bac029c26a175867d3dbef99783601ccc8ef0');artifact('chart-next',next);return {key:next.key,reuse:next.reuseCount}});
 check('leap policy leaves physical chart positions unchanged',()=>{assert.ok(current&&next);const find=(x)=>{if(!x||typeof x!=='object')return [];return [...(Object.hasOwn(x,'sun')&&Object.hasOwn(x,'moon')?[{sun:x.sun,moon:x.moon}]:[]),...Object.values(x).flatMap(find)]};const a=find(current.result),b=find(next.result);assert.ok(a.length>0);assert.deepEqual(a,b);return a});
 for(const preset of ['raw','small','whole','old'])check('cached node comparison '+preset,()=>{const v=parse(['plan','gt.node.compare.v1',preset,'--cache-dir',tmp]);assert.deepEqual(v.newNodes,[]);assert.ok(seed.has(v.key));assert.equal(v.resultHash,seed.get(v.key).resultHash);return {key:v.key,reuse:v.reuseCount}});
 check('cached-only miss refuses execution',()=>reject(['plan','gt.node.compare.v1','raw','--no-seed','--cache-dir',tmp],/BLOCKED cache miss/));
 check('unknown parameter refused',()=>{const p=path.join(tmp,'bad.json');json(p,{unregistered_ci_parameter:1});return reject(['run','gt.node.compare.v1','raw','--params',p,'--cache-dir',tmp],/unregistered parameter/)});
 check('new execution without publish refused',()=>reject(['run','gt.node.compare.v1','raw','--allow-new','--reason','CI negative control','--cache-dir',tmp],/requires --publish/));
 check('new execution without reviewed preflight refused',()=>reject(['run','gt.node.compare.v1','raw','--allow-new','--reason','CI negative control','--publish'],/preflight/));
 check('all archived results hashes and failed archive retained',()=>{let n=0,b=0;for(const a of read('archive_index.json').entries){const blocked=a.status==='BLOCKED_ARCHIVE_REPLAY';const r=cli(['archive',a.id],blocked?2:0);const d=JSON.parse(r.stdout);assert.equal(d.outputSha256,a.resultHash);assert.equal(sha256(JSON.stringify(d.output)),a.resultHash);n++;if(blocked)b++}assert.ok(n>=15);assert.ok(b>=1);return {archives:n,blocked:b}});
 check('lookup and lifecycle search actual indexes',()=>{let a=parse(['lookup','正交']),b=parse(['lifecycle-lookup','正交']);assert.ok(a.some(x=>x.type==='claim_version'));assert.ok(b.some(x=>x.claimId==='jiyuan.node.longitude-interface'));artifact('lookup-zhengjiao',a);artifact('lifecycle-lookup-zhengjiao',b);return {lookup:a.length,lifecycle:b.length}});
 check('data index lookup',()=>{let a=parse(['data','历推P45']);assert.ok(a.length>0);artifact('data-lookup',a);return {matches:a.length}});
 check('legacy textsearch and preflight CLI',()=>{let a=parse(['textsearch','正交']),b=parse(['preflight','纪元']);assert.ok(a.length>0);assert.ok(b.contentMatchCount>0);assert.equal(b.status,'LOOKUP_COMPLETE_NOT_AUTHORIZATION');artifact('textsearch-zhengjiao',a);artifact('legacy-preflight-jiyuan',b);return {textHits:a.length,preflightHits:b.contentMatchCount}});
 check('full repository literal text/path prepare and independent Git comparison',()=>{
  const planPath=path.join(repo,'凭证/GZ583_纪元正交与月度全文预检计划_chatgpt.json');prep=parse(['prepare',planPath]);
  assert.equal(prep.head,report.head);assert.equal(prep.status,'SEARCH_COMPLETE_NOT_AUTHORIZED');assert.deepEqual(prep.reviews,{});assert.equal(prep.plan.disposition,'UNDECIDED');
  const tracked=git('ls-tree','-rz','--name-only',report.head).split('\0').filter(Boolean);
  const metrics=[];for(const q of prep.plan.keywords){const r=run('git',['-C',repo,'grep','-l','-z','-I','-F','-i','-e',q,report.head],[0,1]);const texts=r.stdout.split('\0').filter(Boolean).map(s=>s.startsWith(report.head+':')?s.slice(report.head.length+1):s);const pathHits=tracked.filter(p=>p.toLowerCase().includes(q.toLowerCase()));const expected=[...new Set([...texts,...pathHits])].sort();const m=prep.matches.find(x=>x.keyword===q);assert.deepEqual(m.paths,expected);metrics.push({keyword:q,textHits:texts.length,pathHits:pathHits.length,union:expected.length})}
  artifact('GZ583-full-preflight-unreviewed',prep);
  report.preflight={head:report.head,metrics,uniquePaths:new Set(prep.matches.flatMap(x=>x.paths)).size,status:'SEARCH_COMPLETE_UNREVIEWED_NOT_AUTHORIZED',sha256:sha256(fs.readFileSync(path.join(out,'GZ583-full-preflight-unreviewed.json'),'utf8'))};return report.preflight;
 });
 check('unreviewed preflight remains blocked',()=>{assert.ok(prep);const p=path.join(tmp,'unreviewed.json');const alteredPlan={...prep.plan,request:{operator:'gt.node.compare.v1',preset:'raw',params:{},input:{}},disposition:'NEW'};const unreviewed={...prep,plan:alteredPlan,planHash:sha256(canonical(alteredPlan))};json(p,unreviewed);return reject(['run','gt.node.compare.v1','raw','--allow-new','--reason',prep.plan.delta,'--publish','--preflight',p],/unreviewed\/extra search hits/)});

 check('AGENTS compact instruction entry and preserved historical blob',()=>{
  const a=fs.readFileSync(path.join(repo,'AGENTS.md'),'utf8');assert.ok(a.startsWith('# AGENTS.md'));assert.ok(Buffer.byteLength(a)<24000);assert.ok(!a.includes('[ChatGPT-Web GZ'));assert.ok(a.includes('有限任务验收与增量预检防复发'));
  assert.equal(git('rev-parse','HEAD:原证/AGENTS_历史接续原件_20261204_chatgpt.md').trim(),'b7023cb77cb8daf3f4c97ef490cc7e9b46bb54b1');return {bytes:Buffer.byteLength(a),archive:'exact original blob'};
 });
 check('registered conditional Ji Yuan source QA and fail-closed CLI',()=>{
  const v=syntheticContractChecks();assert.ok(Object.values(v.checks).every(Boolean));assert.ok(Object.keys(v.checks).length>=11);
  const p=path.join(tmp,'jiyuan-fixture.json'),id='jiyuan.node.anchor.v1';
  const fixture={jiyuanAnchor:{frame:'jiyuan.S79.L477_L482.same_epoch_ancient_degrees',d:'1',A:'20',W:'5',P:'0'}};
  json(p,fixture);assert.ok(read('registry.json').operators[id]);
  reject(['plan',id,'raw','--cache-dir',tmp],/explicit Ji Yuan/);
  reject(['plan',id,'raw','--input',p,'--no-seed','--cache-dir',tmp],/BLOCKED cache miss/);
  reject(['run',id,'raw','--input',p,'--allow-new','--reason','CI negative control','--publish'],/preflight/);
  artifact('jiyuan-synthetic-source-qa',v);return {passed:Object.keys(v.checks).length,productionRun:false};
 });
 check('registered Ji Yuan solar event source QA and fail-closed CLI',()=>{
  const v=solarEventSourceChecks();assert.ok(Object.values(v.checks).every(Boolean));assert.equal(Object.keys(v.checks).length,15);
  const id='jiyuan.solar.event.anchor.v1',p=path.join(tmp,'jiyuan-solar-fixture.json');json(p,{"jiyuanSolarEvent":{"frame":"jiyuan.S79.L473.printed_ecliptic_lodge.same_year.conditional","physicalDay":"0","calendarDay":"1","fraction":"3/4","midnightAngle":"45/2","signedDailyYingSuo":"450","nextMidnightAngle":"4709/200","nextSignedDailyYingSuo":"400","phaseIndex":0,"table":"S79_L313_L325_printed_3652572"}});assert.ok(read('registry.json').operators[id]);
  reject(['plan',id,'raw','--cache-dir',tmp],/explicit Ji Yuan solar event/);
  reject(['plan',id,'raw','--input',p,'--no-seed','--cache-dir',tmp],/BLOCKED cache miss/);
  reject(['run',id,'raw','--input',p,'--allow-new','--reason','CI negative control','--publish'],/preflight/);
  artifact('jiyuan-solar-event-source-qa',v);return {passed:Object.keys(v.checks).length,productionRun:false};
 });
 check('GZ585 bounded civil slice synthetic source QA and default guard',()=>{const v=historicalSolarSliceSourceChecks();assert.ok(Object.values(v.checks).every(Boolean));assert.equal(Object.keys(v.checks).length,16);assert.ok(read('registry.json').operators['jiyuan.solar.historical.civil.slice.v1']);artifact('gz585-synthetic-source-qa',v);return {passed:Object.keys(v.checks).length,productionRun:false};});
 check('GZ586 continuous bridge synthetic source QA',()=>{const v=solarFrameBridgeSourceChecks();assert.ok(Object.values(v.checks).every(Boolean));assert.equal(Object.keys(v.checks).length,15);assert.ok(read('registry.json').operators['jiyuan.solar.frame.bridge.conditional.v1']);artifact('gz586-synthetic-source-qa',v);return {passed:Object.keys(v.checks).length,productionRun:false};});
 check('active exact request full search and object inventory',()=>{
  const active=read('migration_status.json').lifecycle.currentRequest;
  assert.ok(active.taskId&&active.plan&&active.operator);const planPath=path.join(repo,active.plan),v=parse(['prepare',planPath]);
  assert.equal(v.head,report.head);assert.equal(v.plan.request.operator,active.operator);assert.deepEqual(v.reviews,{});
  const tree=new Map(git('ls-tree','-rz','--full-tree',report.head).split('\0').filter(Boolean).map(s=>{const t=s.indexOf('\t');return [s.slice(t+1),s.slice(0,t)]}));
  const rows=new Map();for(const m of v.matches){const r=run('git',['-C',repo,'grep','-l','-z','-I','-F','-i','-e',m.keyword,report.head],[0,1]);const hits=r.stdout.split('\0').filter(Boolean).map(s=>s.startsWith(report.head+':')?s.slice(report.head.length+1):s);const expected=[...new Set([...hits,...[...tree.keys()].filter(p=>p.toLowerCase().includes(m.keyword.toLowerCase()))])].sort();assert.deepEqual(m.paths,expected);for(const p of m.paths){assert.ok(tree.has(p));if(!rows.has(p))rows.set(p,{path:p,object:tree.get(p),keywords:[]});rows.get(p).keywords.push(m.keyword)}}
  artifact('active-request-preflight-unreviewed',v);const inv={head:report.head,taskId:active.taskId,plan:v.plan,paths:rows.size,rows:[...rows.values()].sort((a,b)=>a.path.localeCompare(b.path)),status:'SEARCH_COMPLETE_UNREVIEWED_NOT_AUTHORIZED'};
  artifact('active-request-inventory',inv);let raw=JSON.stringify(inv);
  console.log('ACTIVE_REQUEST_META '+JSON.stringify({head:inv.head,taskId:inv.taskId,paths:inv.paths,hash:sha256(raw),status:inv.status}));for(let i=0;i<raw.length;i+=10000)console.log('ACTIVE_REQUEST_CHUNK '+JSON.stringify({i:i/10000,text:raw.slice(i,i+10000)}));return {paths:inv.paths,taskId:inv.taskId,productionRun:false};
 });

 check('no new published runs or tracked changes',()=>{assert.ok(before);assert.deepEqual(snapshotRuns(),before);assert.equal(git('status','--porcelain','--untracked-files=no').trim(),'');return {publishedBefore:before.length,publishedAfter:snapshotRuns().length}});
}finally{
 report.passed=report.checks.filter(x=>x.status==='PASS').length;report.failed=report.checks.filter(x=>x.status==='FAIL').length;
 report.status=report.failed===0?'PASS':'FAIL';artifact('acceptance-report',report);
 console.log('ACCEPTANCE_SUMMARY '+JSON.stringify({head:report.head,status:report.status,passed:report.passed,failed:report.failed,tracked:report.tracked,baselineTracked:report.baselineTracked,checkout:report.checkout,preflight:report.preflight,failedChecks:report.checks.filter(x=>x.status==='FAIL')}));
 fs.rmSync(tmp,{recursive:true,force:true});if(report.failed)process.exitCode=1;
}
