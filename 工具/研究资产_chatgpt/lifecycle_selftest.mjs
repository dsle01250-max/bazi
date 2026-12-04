// Isolated real Node/Git regression; does not execute any historical calculator.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {canonical,sha256} from './core.mjs';
import {buildIndex,validateReceipt,assertAppendOnly} from './lifecycle.mjs';
import {prepare,ledgerAudit,authorizeNew,rebasePreflight,finalizePreflight} from './lifecycle_cli.mjs';
const temp=fs.mkdtempSync(path.join(os.tmpdir(),'research-lifecycle-'));
const repo=path.join(temp,'repo'),here=path.join(repo,'工具/研究资产_chatgpt'),checks=[];
const write=(p,s)=>{fs.mkdirSync(path.dirname(p),{recursive:true});fs.writeFileSync(p,s)};
const json=(p,v)=>write(p,JSON.stringify(v,null,2)+'\n');
const git=(...args)=>execFileSync('git',['-C',repo,...args],{encoding:'utf8'}).trim();
const check=(name,fn)=>{fn();checks.push(name)};
const fail=(name,fn)=>check(name,()=>assert.throws(fn,/BLOCKED|invalid|REUSE|unknown/));
try{
 fs.mkdirSync(here,{recursive:true});git('init','-q');git('config','user.name','research-fixture');git('config','user.email','fixture@example.invalid');
 const evidence='NODE_TOKEN_ALPHA\n',a={path:'a.md',role:'evidence',rev:null,sha256:sha256(evidence)};
 write(path.join(repo,'a.md'),evidence);write(path.join(repo,'NODE_TOKEN_BETA.md'),'path only\n');
 const first={id:'fixture.parent@1',claimId:'fixture.parent',version:1,prev:null,action:'SUPPORT',status:'SUPPORTED',origin:'SOURCE_REVIEW',round:'fixture',statement:'synthetic parent',scope:'fixture',discriminator:'synthetic',reason:'fixture',levels:['E2'],dependsOn:[],results:[],artifacts:[a]};
 const second={...first,id:'fixture.child@1',claimId:'fixture.child',dependsOn:[first.id]};
 const initial=[first,second],publish=events=>{json(path.join(here,'lifecycle_events.json'),events);json(path.join(here,'lifecycle_index.json'),buildIndex(events))};
 publish(initial);for(const shard of ['cache_seed.json','cache_m02.json','cache_m02_variants.json'])json(path.join(here,shard),[]);
 json(path.join(here,'migration_status.json'),{mode:'RESEARCH_ALLOWED'});git('add','.');git('commit','-qm','fixture');
 const request={operator:'fixture.test.v1',preset:'raw',params:{},input:{}},plan={request,keywords:['NODE_TOKEN_ALPHA','NODE_TOKEN_BETA'],delta:'fixture only',scope:'fixture',reused:[],disposition:'NEW'};
 const receipt=prepare(repo,plan);check('real Git text + path search',()=>assert.deepEqual(receipt.matches.map(x=>x.paths),[['a.md'],['NODE_TOKEN_BETA.md']]));
 receipt.reviews=Object.fromEntries(receipt.matches.flatMap(x=>x.paths).map(p=>[p,{disposition:'RELATED',reason:'fixture'}]));
 const receiptFile=path.join(temp,'preflight.json');json(receiptFile,receipt);
 check('real disk ledger audit',()=>assert.equal(ledgerAudit(repo,here).events,2));
 const auth=authorizeNew(repo,here,receiptFile,request,plan.delta);check('real receipt hash binding',()=>assert.equal(auth.preflightHash,sha256(fs.readFileSync(receiptFile,'utf8'))));
 fail('missing review',()=>validateReceipt({...receipt,reviews:{}},prepare(repo,plan),request));
 fail('changed request',()=>validateReceipt(receipt,prepare(repo,plan),{...request,preset:'other'}));
 const corrected={...first,id:'fixture.parent@2',version:2,prev:first.id,action:'CORRECT',status:'CANDIDATE'};
 check('correction invalidates consumer',()=>assert.ok(buildIndex([...initial,corrected]).stale[second.id]));
 fail('history rewrite',()=>assertAppendOnly(initial,[{...first,statement:'rewrite'},second]));
 fail('reuse changes verdict',()=>buildIndex([...initial,{...corrected,action:'REUSE',status:'REFUTED'}]));
 const signature={id:'synthetic'},value={x:1},key=sha256(canonical(signature)),resultHash=sha256(canonical(value));
 const runFile=path.join(here,'runs',key+'.json'),record={key,signature,value,resultHash,receipt:{preflightHash:auth.preflightHash}};json(runFile,record);
 check('unindexed run found',()=>assert.ok(ledgerAudit(repo,here).pending.includes(key)));
 fail('unindexed run blocks next',()=>authorizeNew(repo,here,receiptFile,request,plan.delta));
 const savedReceipt='saved-preflight.json';write(path.join(repo,savedReceipt),fs.readFileSync(receiptFile,'utf8'));
 const artifacts=[...['evidence','experiment','report','status','handoff'].map(role=>({...a,role})),{path:savedReceipt,role:'preflight',rev:null,sha256:auth.preflightHash}];
 const runEvent={...first,id:'fixture.run@1',claimId:'fixture.run',origin:'NEW_RUN',artifacts,results:[{key,resultHash}]};publish([...initial,runEvent]);
 check('publication clears pending',()=>assert.equal(ledgerAudit(repo,here).pending.length,0));
 json(runFile,{...record,receipt:{preflightHash:'0'.repeat(64)}});fail('wrong receipt hash',()=>ledgerAudit(repo,here));
 fs.unlinkSync(runFile);fail('indexed result missing',()=>ledgerAudit(repo,here));
 json(runFile,record);write(path.join(repo,'a.md'),'changed\n');fail('evidence hash changed',()=>ledgerAudit(repo,here));
 write(path.join(repo,'a.md'),evidence);json(path.join(here,'migration_status.json'),{mode:'RESEARCH_BLOCKED'});fail('migration gate blocks',()=>authorizeNew(repo,here,receiptFile,request,plan.delta));

 // Independent delta-review fixture; no historical calculation.
 const r2=path.join(temp,'delta-repo');fs.mkdirSync(r2);const g2=(...args)=>execFileSync('git',['-C',r2,...args],{encoding:'utf8'}).trim();
 g2('init','-q');g2('config','user.name','fixture');g2('config','user.email','fixture@example.invalid');
 write(path.join(r2,'a.md'),'NODE_TOKEN_ALPHA\n');write(path.join(r2,'b.md'),'NODE_TOKEN_BETA\n');write(path.join(r2,'c.md'),'NODE_TOKEN_BETA\n');g2('add','.');g2('commit','-qm','start');
 const old=prepare(r2,plan);old.reviews={'a.md':{disposition:'RELATED',reason:'synthetic'},'b.md':{disposition:'REUSE',reason:'synthetic'},'c.md':{disposition:'IRRELEVANT',reason:'synthetic'}};
 write(path.join(r2,'noise.md'),'unrelated\n');g2('add','.');g2('commit','-qm','unrelated');
 const stable=rebasePreflight(r2,old);
 check('delta same plan unchanged blob retains exact reviews',()=>{assert.deepEqual(stable.reviewDelta.carried,['a.md','b.md','c.md']);assert.equal(stable.reviewDelta.pending.length,0);assert.equal(validateReceipt(stable,prepare(r2,plan),request),true)});
 fail('stale original receipt still rejected',()=>validateReceipt(old,prepare(r2,plan),request));
 fail('tampered prior match list rejected',()=>rebasePreflight(r2,{...old,matches:[]}));
 fail('extra prior review rejected',()=>rebasePreflight(r2,{...old,reviews:{...old.reviews,'noise.md':{disposition:'RELATED',reason:'bad'}}}));
 write(path.join(r2,'b.md'),'NODE_TOKEN_BETA changed\n');fs.unlinkSync(path.join(r2,'c.md'));write(path.join(r2,'d.md'),'NODE_TOKEN_ALPHA new\n');g2('add','-A');g2('commit','-qm','delta');
 const delta=rebasePreflight(r2,stable);
 check('delta changed added removed exact',()=>{assert.deepEqual(delta.reviewDelta.carried,['a.md']);assert.deepEqual(delta.reviewDelta.changed,['b.md']);assert.deepEqual(delta.reviewDelta.added,['d.md']);assert.deepEqual(delta.reviewDelta.removed,['c.md']);assert.deepEqual(delta.reviewDelta.pending,['b.md','d.md'])});
 fail('partial delta cannot authorize',()=>validateReceipt(delta,prepare(r2,plan),request));
 delta.reviews['b.md']={disposition:'IRRELEVANT',reason:'synthetic review'};delta.reviews['d.md']={disposition:'REUSE',reason:'synthetic review'};
 write(path.join(r2,'工具/研究资产_chatgpt/registry.json'),'{}\n');g2('add','.');g2('commit','-qm','contract change');
 const reopened=rebasePreflight(r2,delta);
 check('contract change reopens reuse related only',()=>{assert.deepEqual(reopened.reviewDelta.carried,['b.md']);assert.deepEqual(reopened.reviewDelta.reopened,['a.md','d.md']);assert.equal(reopened.reviewDelta.contractChanges.length,1)});
 fail('contract change pending blocks',()=>validateReceipt(reopened,prepare(r2,plan),request));


 fail('same keyword but altered request cannot carry reviews',()=>rebasePreflight(r2,{...old,plan:{...old.plan,request:{...old.plan.request,preset:'other'}}}));
 const undecided=prepare(r2,{...plan,disposition:'UNDECIDED'});undecided.reviews=Object.fromEntries(undecided.matches.flatMap(m=>m.paths).map(p=>[p,{disposition:'RELATED',reason:'synthetic complete review'}]));
 fail('undecided is not authorized',()=>validateReceipt(undecided,prepare(r2,undecided.plan),request));
 const decided=finalizePreflight(r2,undecided,'NEW','synthetic contract verified new');
 check('finalize only disposition same request and complete reviews',()=>{assert.deepEqual(decided.plan,{...undecided.plan,disposition:'NEW'});assert.deepEqual(decided.reviews,undecided.reviews);assert.equal(decided.decision.fromPlanHash,undecided.planHash);assert.equal(validateReceipt(decided,prepare(r2,decided.plan),request),true)});
 fail('finalization refuses partial review',()=>finalizePreflight(r2,{...undecided,reviews:{}},'NEW','synthetic'));
 fail('finalization refuses missing rationale',()=>finalizePreflight(r2,undecided,'NEW',''));
 fail('finalization refuses false terminal new authorization',()=>finalizePreflight(r2,undecided,'BLOCKED','synthetic'));
 fail('finalization refuses changed draft input same matches',()=>finalizePreflight(r2,{...undecided,plan:{...undecided.plan,request:{...request,input:{changed:true}}}},'NEW','synthetic'));
 fail('finalization cannot be repeated on decided receipt',()=>finalizePreflight(r2,decided,'REGRESSION','synthetic'));
 write(path.join(r2,'later.md'),'unrelated\n');g2('add','.');g2('commit','-qm','later');
 fail('finalization refuses stale HEAD',()=>finalizePreflight(r2,undecided,'NEW','synthetic'));

 console.log(JSON.stringify({runtime:process.version,git:execFileSync('git',['--version'],{encoding:'utf8'}).trim(),passed:checks.length,checks,scope:'isolated real disk/Git fixture; no historical calculation'},null,2));
}finally{fs.rmSync(temp,{recursive:true,force:true})}
