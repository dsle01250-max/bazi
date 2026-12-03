import fs from "node:fs";
import path from "node:path";
import {spawnSync} from "node:child_process";
import {canonical,sha256} from "./core.mjs";
import {buildIndex,validateReceipt,assertAppendOnly} from "./lifecycle.mjs";
const json=p=>JSON.parse(fs.readFileSync(p,"utf8"));
const git=(repo,args,allowEmpty=false)=>{let g=spawnSync("git",["-C",repo,...args],{encoding:"utf8",maxBuffer:64*1024*1024});if(allowEmpty&&g.status===1)return "";if(g.status!==0)throw Error("BLOCKED git "+args[0]+": "+g.stderr);return g.stdout};
const files=(repo,head)=>git(repo,["ls-tree","-rz","--name-only",head]).split("\0").filter(Boolean);
export function prepare(repo,plan){
 if(!plan||!Array.isArray(plan.keywords)||plan.keywords.length<2||plan.keywords.some(x=>typeof x!=="string"||!x.trim())||new Set(plan.keywords).size!==plan.keywords.length)throw Error("BLOCKED need distinct search terms");
 let head=git(repo,["rev-parse","HEAD"]).trim(),paths=files(repo,head);
 let matches=plan.keywords.map(keyword=>{let hits=git(repo,["grep","-l","-z","-I","-F","-i","-e",keyword,head],true).split("\0").filter(Boolean).map(p=>p.startsWith(head+":")?p.slice(head.length+1):p);let k=keyword.toLowerCase();return {keyword,paths:[...new Set([...hits,...paths.filter(p=>p.toLowerCase().includes(k))])].sort()}});
 return {schema:1,status:"SEARCH_COMPLETE_NOT_AUTHORIZED",head,plan,matches,reviews:{}};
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
 if(cmd==="prepare"){if(!argv[1])throw Error("prepare <plan.json>");console.log(JSON.stringify(prepare(repo,json(argv[1])),null,2));return true}
 if(cmd==="lifecycle-index"){console.log(JSON.stringify(buildIndex(json(path.join(here,"lifecycle_events.json"))),null,2));return true}
 if(cmd==="lifecycle-audit"){const r=ledgerAudit(repo,here,argv[1]||"HEAD");console.log(JSON.stringify(r,null,2));if(r.pending.length)process.exitCode=2;return true}
 if(cmd==="lifecycle-lookup"){let q=argv.slice(1).join(" ").toLowerCase();if(!q)throw Error("keyword required");console.log(JSON.stringify(json(path.join(here,"lifecycle_events.json")).filter(e=>JSON.stringify(e).toLowerCase().includes(q)),null,2));return true}
 return false;
}
