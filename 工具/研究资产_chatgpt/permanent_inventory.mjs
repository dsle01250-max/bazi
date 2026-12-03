// Persistable full snapshot and search triage; no automated semantic verdicts.
import fs from "node:fs";
import path from "node:path";
import {spawnSync} from "node:child_process";
import {sha256,canonical} from "./core.mjs";
const out=process.argv[2],read=n=>JSON.parse(fs.readFileSync(path.join(out,n),"utf8"));
const prep=read("GZ583-full-preflight-unreviewed.json");
const report=read("acceptance-report.json");
if(report.status!=="PASS"||report.head!==prep.head)throw Error("BLOCKED acceptance report mismatch");
const git=(...args)=>{let r=spawnSync("git",args,{encoding:"utf8",maxBuffer:128*1024*1024});if(r.status!==0)throw Error(r.stderr);return r.stdout};
const tree=new Map(git("ls-tree","-rz","--full-tree",prep.head).split("\0").filter(Boolean).map(s=>{let [meta,p]=s.split("\t");let [mode,type,blob]=meta.split(" ");return [p,{mode,type,blob}]}));
const candidates=new Map();
for(const m of prep.matches)for(const p of m.paths){if(!tree.has(p))throw Error("missing path "+p);if(!candidates.has(p))candidates.set(p,[]);candidates.get(p).push(m.keyword)}
const groups=new Map();
const rows=[...candidates.entries()].sort(([a],[b])=>a<b?-1:a>b?1:0).map(([p,keywords])=>{const t=tree.get(p);if(!groups.has(t.blob))groups.set(t.blob,[]);groups.get(t.blob).push(p);let category=p.startsWith("工具/研究资产_chatgpt/")?"asset-metadata":p.startsWith("实验/")?"experiment":p.startsWith("原始证据/")?"source":p.startsWith("研究整理/")?"report":p.startsWith("凭证/")?"handoff":p.startsWith("问题树/")?"ledger":"other";return {path:p,blob:t.blob,keywords,category,review:"UNREVIEWED"}});
const baseline=new Map(git("ls-tree","-rz","--full-tree","71931f60a8a1369cb6b4945e9077ccc806631b69").split("\0").filter(Boolean).map(s=>{let [meta,p]=s.split("\t");return [p,meta]}));
const delta=[];for(const [p,v] of tree){let meta=[v.mode,v.type,v.blob].join(" ");if(baseline.get(p)!==meta)delta.push({path:p,...v,status:baseline.has(p)?"MODIFIED":"ADDED"})}
for(const [p,meta] of baseline)if(!tree.has(p))delta.push({path:p,prior:meta,status:"DELETED"});
const snapshot={schema:1,head:prep.head,baseline:"71931f60a8a1369cb6b4945e9077ccc806631b69",tracked:tree.size,uniquePaths:rows.length,uniqueBlobs:groups.size,duplicateGroups:[...groups].filter(([k,v])=>v.length>1).map(([blob,paths])=>({blob,paths})),rows,delta,scope:"complete literal candidate paths, exact blob deduplication and mechanical path class; no semantic review or authorization",preflightHash:report.preflight.sha256};
const text=JSON.stringify(snapshot,null,2)+"\n";fs.writeFileSync(path.join(out,"permanent-search-inventory.json"),text);
// Logs are a read-back channel to the repository connector; reconstruct JSON and verify SHA before permanent publication.
console.log("PERMANENT_INVENTORY_META "+JSON.stringify({head:prep.head,tracked:tree.size,uniquePaths:rows.length,uniqueBlobs:groups.size,delta:delta.length,sha256:sha256(text)}));
const compact=JSON.stringify(snapshot);
for(let i=0;i<compact.length;i+=10000)console.log("PERMANENT_INVENTORY_CHUNK "+JSON.stringify({i:i/10000,text:compact.slice(i,i+10000)}));
