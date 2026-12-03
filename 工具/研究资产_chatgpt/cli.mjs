// Research asset CLI; cached-only by default. Node 22+.
import fs from "node:fs";
import path from "node:path";
import {fileURLToPath} from "node:url";
import {spawnSync} from "node:child_process";
import {engine,impact,makeContext,params,defs,canonical,sha256} from "./core.mjs";
import {extraParams,fixture} from "./operators_v2.mjs";
import {authorizeNew,lifecycleCommand} from "./lifecycle_cli.mjs";
const here=path.dirname(fileURLToPath(import.meta.url)),repo=path.resolve(here,"../..");
const registry=JSON.parse(fs.readFileSync(path.join(here,"registry.json"),"utf8"));
const presets={raw:{},small:{J:"3273619954"},whole:{J:"3273629944",orientation:180},old:{solarSign:"GZ571_old"},whole0:{J:"3273629944"}};
export function diskStore(seed,dir,reason,publishedDir=null,runMeta=null){
 const m=new Map(seed);fs.mkdirSync(dir,{recursive:true});
 for(const [key,value] of m){if(key!==value.key||! /^[a-f0-9]{64}$/.test(key))throw Error("invalid seed key")}
 const file=k=>{if(!/^[a-f0-9]{64}$/.test(k))throw Error("invalid key");return path.join(dir,k+".json")};
 return {get(k){let f=file(k),records=[m.get(k)];for(const p of [publishedDir?path.join(publishedDir,k+".json"):null,f])if(p&&fs.existsSync(p)){let r=JSON.parse(fs.readFileSync(p,"utf8"));if(r.key!==k)throw Error("invalid cached key "+k);records.push(r)}let found=records.filter(Boolean);for(let r of found)if(canonical(r.value)!==canonical(found[0].value)||canonical(r.signature)!==canonical(found[0].signature)||r.resultHash!==found[0].resultHash)throw Error("cache conflict "+k);return found[0]},set(k,r){let f=file(k);if(fs.existsSync(f))throw Error("concurrent cache write; retry");fs.writeFileSync(f,JSON.stringify({...r,receipt:{reason,runtime:process.version,v8:process.versions.v8,...(runMeta||{})}})+"\n",{flag:"wx"})}};
}
function main(argv){
 const [cmd,id,preset="raw",...opts]=argv;
 if(lifecycleCommand(cmd,argv,repo,here))return;
 if(cmd==="gate"){let g=JSON.parse(fs.readFileSync(path.join(here,"migration_status.json"),"utf8"));console.log(JSON.stringify(g,null,2));if(g.mode!=="RESEARCH_ALLOWED")process.exitCode=2;return}
 function textHits(q){let g=spawnSync("git",["-C",repo,"grep","-l","-I","-F","-i","-e",q,"HEAD","--","实验","原始证据","研究整理","凭证","问题树","备忘","数据","工具",":(exclude)工具/研究资产_chatgpt/**"],{encoding:"utf8",maxBuffer:32*1024*1024});if(g.status===1)return [];if(g.status!==0)throw Error("BLOCKED git content search failed: "+g.stderr);return g.stdout.split("\n").filter(Boolean)}
 if(cmd==="textsearch"){let q=argv.slice(1).join(" ");if(!q)throw Error("textsearch requires exact keyword");console.log(JSON.stringify(textHits(q),null,2));return}
 if(cmd==="lookup"||cmd==="preflight"){
  let q=argv.slice(1).join(" ").toLowerCase();if(!q)throw Error("lookup needs topic or round");
  const read=n=>JSON.parse(fs.readFileSync(path.join(here,n),"utf8")),matches=x=>JSON.stringify(x).toLowerCase().includes(q),semantic=read("semantic_index.json"),rounds=read("inventory/GZ563-582.json"),archives=read("archive_index.json"),external=read("external_registry.json");
  let out=semantic.topics.filter(matches).map(t=>({...t,assets:t.rounds.flatMap(x=>(rounds.recent||rounds)[x]||[])}));
  out.push(...read("lifecycle_events.json").filter(matches).map(e=>({type:"claim_version",...e})));
  out.push(...Object.entries(registry.operators).filter(([k,v])=>matches({id:k,...v})).map(([id,v])=>({id,type:"registered_operator",...v})));
  out.push(...archives.entries.filter(matches).map(x=>({type:"archived_result",...x})),...archives.rounds.filter(matches).map(x=>({type:"round_result_index",...x})));
  out.push(...Object.entries(external.operators).filter(([k,v])=>matches({id:k,...v})).map(([id,v])=>({id,type:"existing_engine",...v})));
  const legacy=read("legacy/summary.json");for(const s of legacy.sources){let a=read("legacy/"+s.group+".json").records.filter(matches);out.push(...a.slice(0,30).map(x=>({type:"legacy_candidate",...x})));if(a.length>30)out.push({id:s.group,type:"more_legacy_matches",count:a.length-30})}
  let d=read("existing_data_index.json"),found=new Map();for(let x of [...d.structured,...d.resultNamed])if(matches(x))found.set(x.path,x);out.push(...[...found.values()].slice(0,35).map(x=>({type:"existing_file",...x})));if(found.size>35)out.push({type:"more_existing_files",count:found.size-35});
  let r=spawnSync("git",["-C",repo,"ls-tree","-rz","--name-only","HEAD"],{encoding:"utf8",maxBuffer:32*1024*1024});if(r.status===0){let a=r.stdout.split("\0").filter(s=>s&&s.toLowerCase().includes(q));out.push(...a.slice(0,35).map(path=>({type:"live_path",path})));if(a.length>35)out.push({type:"more_live_paths",count:a.length-35})}
  if(cmd==="preflight"){let content=textHits(q);console.log(JSON.stringify({query:q,status:"LOOKUP_COMPLETE_NOT_AUTHORIZATION",matches:out,contentMatchCount:content.length,contentMatches:content.slice(0,50),required:["identify existing result/version","declare specific NEW/REUSE/REGRESSION/BLOCKED","persist results before next GZ","unresolved historical evidence remains OPEN"]},null,2));return}
  console.log(JSON.stringify(out,null,2));return
 }
 if(cmd==="archive"){let ix=JSON.parse(fs.readFileSync(path.join(here,"archive_index.json"),"utf8")),r=ix.entries.find(x=>x.id===id||x.id==="archive."+id+".v1");if(!r)throw Error("BLOCKED archive not registered");let d=JSON.parse(fs.readFileSync(path.join(repo,r.path),"utf8"));if(d.outputSha256!==r.resultHash||sha256(JSON.stringify(d.output))!==r.resultHash)throw Error("archive checksum mismatch");console.log(JSON.stringify(d,null,2));if(d.status==="BLOCKED_ARCHIVE_REPLAY")process.exitCode=2;return}
 if(cmd==="data"){let ix=JSON.parse(fs.readFileSync(path.join(here,"existing_data_index.json"),"utf8")),q=argv.slice(1).join(" ").toLowerCase();if(!q)throw Error("data requires path or blob");let m=new Map();for(let x of [...ix.structured,...ix.resultNamed])if(JSON.stringify(x).toLowerCase().includes(q))m.set(x.path,x);console.log(JSON.stringify([...m.values()],null,2));return}
 if(cmd==="list"){console.log(JSON.stringify(registry,null,2));return}
 if(cmd==="impact"){console.log(JSON.stringify(impact(argv.slice(1)),null,2));return}
 if(cmd==="search"){let q=argv.slice(1).join(" ").toLowerCase();if(!q)throw Error("search needs keyword");let r=spawnSync("git",["-C",repo,"ls-tree","-rz","--name-only","HEAD"],{encoding:"utf8",maxBuffer:32*1024*1024});if(r.status!==0)throw Error(r.stderr);console.log(r.stdout.split("\0").filter(s=>s.toLowerCase().includes(q)).join("\n"));return}
 if(!["run","plan"].includes(cmd)||!defs[id]||!(preset in presets))throw Error("usage: gate | lookup <topic> | preflight <topic> | archive <id> | data <keyword> | list | impact <parameter> | search <keyword> | textsearch <keyword> | run <operator> [raw|small|whole|whole0|old] [--allow-new --reason <why>] [--publish] [--full]");
 const arg=k=>{let i=opts.indexOf(k);if(i<0)return null;if(!opts[i+1]||opts[i+1].startsWith("--"))throw Error("missing "+k);return opts[i+1]};
 const allowNew=cmd==="run"&&opts.includes("--allow-new"),reason=arg("--reason");if(allowNew&&!reason?.trim())throw Error("--allow-new requires --reason");
 const seed=opts.includes("--no-seed")?[]:["cache_seed.json","cache_m02.json","cache_m02_variants.json"].flatMap(n=>JSON.parse(fs.readFileSync(path.join(here,n),"utf8")));if(new Set(seed.map(x=>x[0])).size!==seed.length)throw Error("duplicate seed keys");
 const publish=opts.includes("--publish");if(publish&&!allowNew)throw Error("--publish requires --allow-new and --reason");
 const publishedDir=path.join(here,"runs");const dir=arg("--cache-dir")||(publish?publishedDir:path.join(here,"local-cache"));if(publish&&arg("--cache-dir"))throw Error("--publish cannot override cache directory");
 const csv=fs.readFileSync(path.join(repo,registry.dataset.path),"utf8"),ctx={...makeContext(csv),allowNew};
 if(sha256(csv)!==registry.dataset.sha256)throw Error("registry dataset mismatch");
 const overrides=arg("--params")?JSON.parse(fs.readFileSync(arg("--params"),"utf8")):{},extraInput=arg("--input")?JSON.parse(fs.readFileSync(arg("--input"),"utf8")):{};
 const base={...params,...extraParams};for(let k of Object.keys(overrides))if(!Object.hasOwn(base,k))throw Error("BLOCKED unregistered parameter "+k);for(let k of Object.keys(extraInput))if(!Object.hasOwn(fixture,k))throw Error("BLOCKED unknown input "+k);
 let runMeta=null;if(allowNew){if(!publish)throw Error("BLOCKED new execution requires --publish");const auth=authorizeNew(repo,here,arg("--preflight"),{operator:id,preset,params:overrides,input:extraInput},reason);if(opts.includes("--no-seed")&&auth.receipt.plan.disposition!=="REGRESSION")throw Error("BLOCKED --no-seed only for reviewed REGRESSION");runMeta={preflightHash:auth.preflightHash,preflightHead:auth.preflightHead}}
 const e=engine(ctx,diskStore(seed,dir,reason,opts.includes("--no-seed")?null:publishedDir,runMeta)),r=e.get(id,{...base,...presets[preset],...overrides},{...fixture,...extraInput});
 const result=opts.includes("--full")?r.value:Array.isArray(r.value)?{rows:r.value.length}:r.value?.holdout?{train:r.value.train,holdout:r.value.holdout}:r.value;
 console.log(JSON.stringify({id,preset,key:r.key,resultHash:r.resultHash,newNodes:e.log.filter(x=>x.status==="NEW").map(x=>({id:x.id,key:x.key})),reuseCount:e.log.filter(x=>x.status==="REUSE").length,result},null,2));
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){try{main(process.argv.slice(2))}catch(e){console.error(String(e));process.exitCode=2}}
