// Research asset CLI; cached-only by default. Node 22+.
import fs from "node:fs";
import path from "node:path";
import {fileURLToPath} from "node:url";
import {spawnSync} from "node:child_process";
import {engine,impact,makeContext,params,defs,canonical,sha256} from "./core.mjs";
const here=path.dirname(fileURLToPath(import.meta.url)),repo=path.resolve(here,"../..");
const registry=JSON.parse(fs.readFileSync(path.join(here,"registry.json"),"utf8"));
const presets={raw:{},small:{J:"3273619954"},whole:{J:"3273629944",orientation:180},old:{solarSign:"GZ571_old"},whole0:{J:"3273629944"}};
export function diskStore(seed,dir,reason,publishedDir=null){
 const m=new Map(seed);fs.mkdirSync(dir,{recursive:true});
 for(const [key,value] of m){if(key!==value.key||! /^[a-f0-9]{64}$/.test(key))throw Error("invalid seed key")}
 const file=k=>{if(!/^[a-f0-9]{64}$/.test(k))throw Error("invalid key");return path.join(dir,k+".json")};
 return {get(k){let f=file(k),records=[m.get(k)];for(const p of [publishedDir?path.join(publishedDir,k+".json"):null,f])if(p&&fs.existsSync(p)){let r=JSON.parse(fs.readFileSync(p,"utf8"));if(r.key!==k)throw Error("invalid cached key "+k);records.push(r)}let found=records.filter(Boolean);for(let r of found)if(canonical(r.value)!==canonical(found[0].value)||canonical(r.signature)!==canonical(found[0].signature)||r.resultHash!==found[0].resultHash)throw Error("cache conflict "+k);return found[0]},set(k,r){let f=file(k);if(fs.existsSync(f))throw Error("concurrent cache write; retry");fs.writeFileSync(f,JSON.stringify({...r,receipt:{reason,runtime:process.version,v8:process.versions.v8}})+"\n",{flag:"wx"})}};
}
function main(argv){
 const [cmd,id,preset="raw",...opts]=argv;
 if(cmd==="gate"){let g=JSON.parse(fs.readFileSync(path.join(here,"migration_status.json"),"utf8"));console.log(JSON.stringify(g,null,2));if(g.mode!=="RESEARCH_ALLOWED")process.exitCode=2;return}
 if(cmd==="lookup"){let q=argv.slice(1).join(" ").toLowerCase();if(!q)throw Error("lookup needs topic or round");let s=JSON.parse(fs.readFileSync(path.join(here,"semantic_index.json"),"utf8")),r=JSON.parse(fs.readFileSync(path.join(here,"inventory/GZ563-582.json"),"utf8")),topics=s.topics.filter(t=>JSON.stringify(t).toLowerCase().includes(q));console.log(JSON.stringify(topics.map(t=>({...t,assets:t.rounds.flatMap(x=>r[x]||[])})),null,2));return}
 if(cmd==="list"){console.log(JSON.stringify(registry,null,2));return}
 if(cmd==="impact"){console.log(JSON.stringify(impact(argv.slice(1)),null,2));return}
 if(cmd==="search"){let q=argv.slice(1).join(" ").toLowerCase();if(!q)throw Error("search needs keyword");let r=spawnSync("git",["-C",repo,"ls-tree","-rz","--name-only","HEAD"],{encoding:"utf8",maxBuffer:32*1024*1024});if(r.status!==0)throw Error(r.stderr);console.log(r.stdout.split("\0").filter(s=>s.toLowerCase().includes(q)).join("\n"));return}
 if(cmd!=="run"||!defs[id]||!(preset in presets))throw Error("usage: gate | lookup <topic> | list | impact <parameter> | search <keyword> | run <operator> [raw|small|whole|whole0|old] [--allow-new --reason <why>] [--publish] [--full]");
 const arg=k=>{let i=opts.indexOf(k);if(i<0)return null;if(!opts[i+1]||opts[i+1].startsWith("--"))throw Error("missing "+k);return opts[i+1]};
 const allowNew=opts.includes("--allow-new"),reason=arg("--reason");if(allowNew&&!reason?.trim())throw Error("--allow-new requires --reason");
 const seed=opts.includes("--no-seed")?[]:JSON.parse(fs.readFileSync(path.join(here,"cache_seed.json"),"utf8"));
 const publish=opts.includes("--publish");if(publish&&!allowNew)throw Error("--publish requires --allow-new and --reason");
 const publishedDir=path.join(here,"runs");const dir=arg("--cache-dir")||(publish?publishedDir:path.join(here,"local-cache"));if(publish&&arg("--cache-dir"))throw Error("--publish cannot override cache directory");
 const csv=fs.readFileSync(path.join(repo,registry.dataset.path),"utf8"),ctx={...makeContext(csv),allowNew};
 if(sha256(csv)!==registry.dataset.sha256)throw Error("registry dataset mismatch");
 const e=engine(ctx,diskStore(seed,dir,reason,opts.includes("--no-seed")?null:publishedDir)),r=e.get(id,{...params,...presets[preset]},{js:Array.from({length:226},(_,i)=>96+2*i)});
 const result=opts.includes("--full")?r.value:Array.isArray(r.value)?{rows:r.value.length}:r.value?.holdout?{train:r.value.train,holdout:r.value.holdout}:r.value;
 console.log(JSON.stringify({id,preset,key:r.key,resultHash:r.resultHash,newNodes:e.log.filter(x=>x.status==="NEW").map(x=>x.id),reuseCount:e.log.filter(x=>x.status==="REUSE").length,result},null,2));
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){try{main(process.argv.slice(2))}catch(e){console.error(String(e));process.exitCode=2}}
