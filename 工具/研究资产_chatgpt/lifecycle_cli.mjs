import fs from "node:fs";
import path from "node:path";
import {spawnSync} from "node:child_process";
import {canonical,sha256} from "./core.mjs";
import {buildIndex,validateReceipt,assertAppendOnly} from "./lifecycle.mjs";
const json=p=>JSON.parse(fs.readFileSync(p,"utf8"));
const git=(repo,args,allowEmpty=false)=>{let g=spawnSync("git",["-C",repo,...args],{encoding:"utf8",maxBuffer:64*1024*1024});if(allowEmpty&&g.status===1)return "";if(g.status!==0)throw Error("BLOCKED git "+args[0]+": "+g.stderr);return g.stdout};
const files=(repo,head)=>git(repo,["ls-tree","-rz","--name-only",head]).split("\0").filter(Boolean);
export function prepare(repo,plan,revision=null){
 if(!plan||!Array.isArray(plan.keywords)||plan.keywords.length<2||plan.keywords.some(x=>typeof x!=="string"||!x.trim())||new Set(plan.keywords).size!==plan.keywords.length)throw Error("BLOCKED need distinct search terms");
 let head=revision===null?git(repo,["rev-parse","HEAD"]).trim():revision;if(!/^[a-f0-9]{40}$/.test(head))throw Error("BLOCKED invalid fixed HEAD");if(git(repo,["rev-parse",head+"^{commit}"]).trim()!==head)throw Error("BLOCKED invalid commit");let paths=files(repo,head);
 let matches=plan.keywords.map(keyword=>{let hits=git(repo,["grep","-l","-z","-I","-F","-i","-e",keyword,head],true).split("\0").filter(Boolean).map(p=>p.startsWith(head+":")?p.slice(head.length+1):p);let k=keyword.toLowerCase();return {keyword,paths:[...new Set([...hits,...paths.filter(p=>p.toLowerCase().includes(k))])].sort()}});
 return {schema:1,status:"SEARCH_COMPLETE_NOT_AUTHORIZED",head,plan,planHash:sha256(canonical(plan)),matches,reviews:{}};
}

// Prepare an exact same-plan delta, never an authorization. All current candidates remain in matches.
const reviewPaths=r=>[...new Set(r.matches.flatMap(m=>m.paths))].sort();
const objectTree=(repo,head)=>new Map(git(repo,["ls-tree","-rz","--full-tree",head]).split("\0").filter(Boolean).map(row=>{let tab=row.indexOf("\t");if(tab<0)throw Error("BLOCKED malformed tree");return [row.slice(tab+1),row.slice(0,tab)]}));
const validReview=x=>x&&["REUSE","RELATED","IRRELEVANT"].includes(x.disposition)&&typeof x.reason==="string"&&x.reason.trim().length>0;
const contractFile=p=>p.startsWith("工具/研究资产_chatgpt/")&&(/(?:\.mjs|\.py)$/.test(p)||/(?:registry|lifecycle_events|lifecycle_index|semantic_index)\.json$/.test(p));
export function rebasePreflight(repo,prior){
 if(!prior||prior.schema!==1||prior.status!=="SEARCH_COMPLETE_NOT_AUTHORIZED"||!prior.plan||!prior.reviews||Array.isArray(prior.reviews))throw Error("BLOCKED invalid prior receipt");
 const old=prepare(repo,prior.plan,prior.head),live=prepare(repo,prior.plan);
 if(prior.planHash!==old.planHash||canonical(old.matches)!==canonical(prior.matches)||old.head!==prior.head)throw Error("BLOCKED prior plan hash/search does not match fixed HEAD");
 git(repo,["merge-base","--is-ancestor",old.head,live.head]);
 const before=objectTree(repo,old.head),after=objectTree(repo,live.head),a=new Set(reviewPaths(old)),b=new Set(reviewPaths(live));
 for(const p of Object.keys(prior.reviews))if(!a.has(p))throw Error("BLOCKED extra prior review "+p);
 const contractChanges=[...new Set([...before.keys(),...after.keys()])].filter(p=>contractFile(p)&&before.get(p)!==after.get(p)).sort();
 const delta={priorHead:old.head,head:live.head,added:[],changed:[],removed:[],carried:[],reopened:[],unreviewed:[],contractChanges};
 for(const p of [...b].sort()){
  if(!after.has(p))throw Error("BLOCKED current hit not tracked "+p);
  if(!a.has(p)){delta.added.push(p);continue}
  if(before.get(p)!==after.get(p)){delta.changed.push(p);continue}
  const r=prior.reviews[p];
  if(!validReview(r)){delta.unreviewed.push(p);continue}
  if(contractChanges.length&&r.disposition!=="IRRELEVANT"){delta.reopened.push(p);continue}
  live.reviews[p]=r;delta.carried.push(p);
 }
 delta.removed=[...a].filter(p=>!b.has(p)).sort();
 delta.pending=[...b].filter(p=>!Object.hasOwn(live.reviews,p)).sort();
 // Original request/plan remains exact; changed plan must use prepare, not this command.
 return {...live,reviewDelta:delta};
}


// Finalize only the disposition of a fully reviewed same-HEAD draft.
// This resolves the UNDECIDED -> NEW review-loop without changing the reviewed request.
export function finalizePreflight(repo,prior,disposition,decisionReason){
 if(!prior||prior.schema!==1||prior.status!=="SEARCH_COMPLETE_NOT_AUTHORIZED"||prior.plan?.disposition!=="UNDECIDED")throw Error("BLOCKED only an UNDECIDED receipt can be finalized");
 if(!["NEW","REGRESSION"].includes(disposition)||typeof decisionReason!=="string"||!decisionReason.trim())throw Error("BLOCKED explicit NEW/REGRESSION decision and rationale required");
 const current=prepare(repo,prior.plan);
 if(prior.head!==current.head||prior.planHash!==current.planHash||canonical(prior.matches)!==canonical(current.matches))throw Error("BLOCKED stale draft, plan hash or search; rebase/review first");
 const plan={...prior.plan,disposition},live=prepare(repo,plan);
 if(live.head!==current.head||canonical(live.matches)!==canonical(current.matches))throw Error("BLOCKED HEAD/search changed during finalization");
 const result={...live,reviews:prior.reviews||{},decision:{fromPlanHash:prior.planHash,head:current.head,disposition,reason:decisionReason}};
 validateReceipt(result,live,plan.request);
 return result;
}

export function ledgerAudit(repo,here,baseRev="HEAD"){
 let events=json(path.join(here,"lifecycle_events.json")),index=buildIndex(events);
 if(canonical(index)!==canonical(json(path.join(here,"lifecycle_index.json"))))throw Error("BLOCKED stale lifecycle index");
 if(baseRev){let raw=git(repo,["show",baseRev+":工具/研究资产_chatgpt/lifecycle_events.json"]);assertAppendOnly(JSON.parse(raw),events)}
 for(const e of events)for(const a of e.artifacts){let body=a.rev?git(repo,["show",a.rev+":"+a.path]):fs.readFileSync(path.join(repo,a.path),"utf8");if(sha256(body)!==a.sha256)throw Error("BLOCKED artifact hash "+a.path)}
 let runs=path.join(here,"runs"),pending=[],stored=new Map(),published=new Set();
 for(const shard of ["cache_seed.json","cache_m02.json","cache_m02_variants.json"])for(const [key,r] of json(path.join(here,shard))){if(stored.has(key)||r.key!==key||sha256(canonical(r.signature))!==key||sha256(canonical(r.value))!==r.resultHash)throw Error("BLOCKED invalid seed result "+key);stored.set(key,r)}
 const byId=new Map(events.map(e=>[e.id,e]));
 if(fs.existsSync(runs))for(const f of fs.readdirSync(runs).filter(x=>x.endsWith(".json"))){if(!/^[a-f0-9]{64}\.json$/.test(f))throw Error("BLOCKED malformed published result filename "+f);let r=json(path.join(runs,f)),key=f.slice(0,-5);if(r.key!==key||sha256(canonical(r.signature))!==key||sha256(canonical(r.value))!==r.resultHash)throw Error("BLOCKED invalid result "+f);let o=index.resultOwners[key];if(stored.has(key)&&stored.get(key).resultHash!==r.resultHash)throw Error("BLOCKED run/seed conflict "+f);stored.set(key,r);published.add(key);if(!o)pending.push(key);else {if(o.hash!==r.resultHash)throw Error("BLOCKED indexed result mismatch "+f);const newOwners=o.events.map(id=>byId.get(id)).filter(e=>e.origin==="NEW_RUN");if(!newOwners.some(e=>e.artifacts.some(a=>a.role==="preflight"&&a.sha256===r.receipt?.preflightHash)))throw Error("BLOCKED run not bound to reviewed receipt "+f)}}
 const legacyDir=path.join(here,"runs_legacy");
 if(fs.existsSync(legacyDir)&&fs.readdirSync(legacyDir).some(x=>x.endsWith(".json"))){
  const r=spawnSync(process.env.RESEARCH_PYTHON||"python3",[path.join(here,"legacy_bridge.py"),"audit-results"],{encoding:"utf8",maxBuffer:32*1024*1024});
  if(r.status!==0)throw Error("BLOCKED legacy result audit "+r.stderr);
  for(const lr of JSON.parse(r.stdout)){const key=lr.key;if(stored.has(key))throw Error("BLOCKED legacy key conflict "+key);stored.set(key,lr);published.add(key);const o=index.resultOwners[key];if(!o)pending.push(key);else if(o.hash!==lr.resultHash||!o.events.map(id=>byId.get(id)).some(e=>e.origin==="NEW_RUN"&&e.artifacts.some(a=>a.role==="preflight"&&a.sha256===lr.receipt?.preflightHash)))throw Error("BLOCKED legacy result/receipt mismatch "+key)}
 }
 for(const [key,o] of Object.entries(index.resultOwners)){if(!stored.has(key)||stored.get(key).resultHash!==o.hash)throw Error("BLOCKED missing indexed result "+key);if(o.events.some(id=>byId.get(id).origin==="NEW_RUN")&&!published.has(key))throw Error("BLOCKED missing published run "+key)}
 return {events:events.length,index,pending};
}
export function authorizeNew(repo,here,receiptFile,request,reason){
 if(!receiptFile)throw Error("BLOCKED --preflight <reviewed receipt> required");
 if(json(path.join(here,"migration_status.json")).mode!=="RESEARCH_ALLOWED")throw Error("BLOCKED migration gate");
 const audit=ledgerAudit(repo,here);if(audit.pending.length)throw Error("BLOCKED unpublished lifecycle results "+audit.pending.join(","));
 if(git(repo,["status","--porcelain","--untracked-files=no"]).trim())throw Error("BLOCKED tracked working tree differs from preflight HEAD");
 const r=json(receiptFile);if(r.plan.delta!==reason)throw Error("BLOCKED reason differs from reviewed plan");
 const live=prepare(repo,r.plan);validateReceipt(r,live,request);return {receipt:r,preflightHash:sha256(fs.readFileSync(receiptFile,"utf8")),preflightHead:r.head};
}
export function lifecycleCommand(cmd,argv,repo,here){
 if(cmd==="authorize-external"){const request=JSON.parse(argv[2]||"null"),registry=json(path.join(here,"external_registry.json"));if(!request||request.preset!=="legacy"||!Object.hasOwn(registry.operators,request.operator)||!Array.isArray(request.input)||Object.keys(request.params||{}).length)throw Error("BLOCKED invalid external request");const r=authorizeNew(repo,here,argv[1],request,argv[3]);console.log(JSON.stringify({preflightHash:r.preflightHash,preflightHead:r.preflightHead}));return true}
 if(cmd==="finalize-preflight"){if(!argv[1]||!argv[2]||!argv[3])throw Error("finalize-preflight <reviewed-draft.json> NEW|REGRESSION <decision rationale>");console.log(JSON.stringify(finalizePreflight(repo,json(argv[1]),argv[2],argv.slice(3).join(" ")),null,2));return true}
 if(cmd==="rebase-preflight"){if(!argv[1])throw Error("rebase-preflight <prior-receipt.json>");console.log(JSON.stringify(rebasePreflight(repo,json(argv[1])),null,2));return true}
 if(cmd==="prepare"){if(!argv[1])throw Error("prepare <plan.json>");console.log(JSON.stringify(prepare(repo,json(argv[1])),null,2));return true}
 if(cmd==="lifecycle-index"){console.log(JSON.stringify(buildIndex(json(path.join(here,"lifecycle_events.json"))),null,2));return true}
 if(cmd==="lifecycle-audit"){const r=ledgerAudit(repo,here,argv[1]||"HEAD");console.log(JSON.stringify(r,null,2));if(r.pending.length)process.exitCode=2;return true}
 if(cmd==="lifecycle-lookup"){let q=argv.slice(1).join(" ").toLowerCase();if(!q)throw Error("keyword required");console.log(JSON.stringify(json(path.join(here,"lifecycle_events.json")).filter(e=>JSON.stringify(e).toLowerCase().includes(q)),null,2));return true}
 return false;
}
