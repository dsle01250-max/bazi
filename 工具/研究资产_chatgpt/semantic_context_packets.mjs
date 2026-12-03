// Evidence extraction only. Never marks review complete, never authorizes a run.
import fs from "node:fs";
import path from "node:path";
import {spawnSync} from "node:child_process";
import {sha256} from "./core.mjs";
const out=process.argv[2], read=n=>JSON.parse(fs.readFileSync(path.join(out,n),"utf8"));
const inv=read("permanent-search-inventory.json"), prep=read("GZ583-full-preflight-unreviewed.json");
if(inv.head!==prep.head) throw Error("snapshot mismatch");
const groups=new Map();
for(const r of inv.rows){if(!groups.has(r.blob))groups.set(r.blob,[]);groups.get(r.blob).push(r)}
if(groups.size!==inv.uniqueBlobs||inv.rows.length!==inv.uniquePaths)throw Error("inventory count mismatch");
const list=[], summaries=[], unresolved=[];
const has=(s,k)=>s.toLowerCase().includes(k.toLowerCase());
for(const [blob,rows] of groups){
 const p=spawnSync("git",["cat-file","blob",blob],{maxBuffer:128*1024*1024});
 if(p.status!==0)throw Error("cat-file failed "+blob);
 const verify=spawnSync("git",["hash-object","--stdin"],{input:p.stdout,encoding:"utf8"});
 if(verify.status!==0||verify.stdout.trim()!==blob)throw Error("blob integrity "+blob);
 const binary=p.stdout.includes(0), content=p.stdout.toString("utf8"), keywords=[...new Set(rows.flatMap(r=>r.keywords))];
 const hits=Object.fromEntries(keywords.map(k=>[k,[]]));
 if(!binary)for(const [i,line] of content.split("\n").entries()){
   const lo=line.toLowerCase();
   for(const k of keywords){
     const needle=k.toLowerCase();let start=0,idx;
     while((idx=lo.indexOf(needle,start))!==-1){
       start=idx+needle.length;
       let token=null;
       if(k==="5453"){
         for(const mm of line.matchAll(/[+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?/g)){
           if(mm.index<=idx&&mm.index+mm[0].length>=start){token=mm[0];break}
         }
       }
       hits[k].push({line:i+1,column:idx+1,context:line.slice(Math.max(0,idx-72),Math.min(line.length,start+72)),numericToken:token,embeddedNumber:token!==null&&token!=="5453"&&token!=="+5453"&&token!=="-5453"});
     }
   }
 }
 const paths=rows.map(r=>({path:r.path,keywords:r.keywords,pathHits:r.keywords.filter(k=>has(r.path,k))}));
 for(const p of paths)for(const k of p.keywords)if(!p.pathHits.includes(k)&&hits[k].length===0)unresolved.push({blob,path:p.path,keyword:k,binary});
 const record={blob,bytes:p.stdout.length,binary,paths,hits};
 list.push(record);
 const counts=Object.fromEntries(keywords.map(k=>[k,hits[k].length]));
 const numericOnly=keywords.length===1&&keywords[0]==="5453"&&paths.every(p=>p.pathHits.length===0)&&hits["5453"].length>0&&hits["5453"].every(h=>h.embeddedNumber);
 summaries.push({blob,paths,bytes:p.stdout.length,binary,counts,all5453EmbeddedNumericOnly:numericOnly,samples:Object.fromEntries(keywords.map(k=>[k,hits[k].slice(0,2)])),nonEmbedded5453:(hits["5453"]||[]).filter(x=>!x.embeddedNumber).slice(0,4)});
}
const packet={schema:1,head:inv.head,inventoryHash:sha256(fs.readFileSync(path.join(out,"permanent-search-inventory.json"),"utf8")),scope:"mechanical all literal match contexts, not semantic verdicts",unresolved,records:list};
const full=JSON.stringify(packet)+"\n";
fs.writeFileSync(path.join(out,"semantic-context-packets.json"),full);
const index={schema:1,head:inv.head,fullSha256:sha256(full),paths:inv.uniquePaths,blobs:groups.size,unresolved,rows:summaries};
const compact=JSON.stringify(index);
fs.writeFileSync(path.join(out,"semantic-context-index.json"),compact+"\n");
console.log("SEMANTIC_CONTEXT_META "+JSON.stringify({head:inv.head,paths:inv.uniquePaths,blobs:groups.size,unresolved:unresolved.length,numericOnlyBlobs:summaries.filter(s=>s.all5453EmbeddedNumericOnly).length,fullSha256:sha256(full),indexSha256:sha256(compact+"\n")}));
for(let i=0;i<compact.length;i+=10000)console.log("SEMANTIC_CONTEXT_CHUNK "+JSON.stringify({i:i/10000,text:compact.slice(i,i+10000)}));
