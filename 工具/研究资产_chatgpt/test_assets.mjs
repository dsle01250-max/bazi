// Default tests are cache-only. --regression explicitly exercises cold disk replay (no modern ephemeris).
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import {fileURLToPath} from "node:url";
import {spawnSync} from "node:child_process";
import assert from "node:assert/strict";
const cli=fileURLToPath(new URL("./cli.mjs",import.meta.url));
const temp=fs.mkdtempSync(path.join(os.tmpdir(),"bazi-assets-"));
const tests=[];
function run(...args){return spawnSync(process.execPath,[cli,...args],{encoding:"utf8",maxBuffer:4*1024*1024})}
function ok(name,b){assert.ok(b,name);tests.push(name)}
const expected={
 raw:["15cc90300bc7c259fd01cd8526098bfec606b469da0a50a5d0a663cd96b929ac","f6e5b5cdd53f9d547d0d67585c0156d348955e351a36ec47f115ab5799cf8a34"],
 small:["1e508fba9a4a9d9b003b93f2453321059f81df6b7ba0477a0116a4048a7ddcc2","39ad3a46a9b235ac72992a0e3775492a562b7698e4e88fee105be1ec6d0e9a0e"],
 whole:["a4ca83274eebc1edef9e38a4b910bd0d4b69d614a8d198f0b3dc4a68879b7b02","94c4f35f9acc28d0ecc1546f9b7d1d007e3c75987a76102c50671c70872959ae"]
};
try{
 for(let [preset,[key,hash]] of Object.entries(expected)){let r=run("run","gt.node.compare.v1",preset,"--cache-dir",temp);assert.equal(r.status,0,r.stderr);let a=JSON.parse(r.stdout);ok("seed reuse "+preset,a.key===key&&a.resultHash===hash&&a.newNodes.length===0)}
 let r=run("run","gt.node.compare.v1","raw","--no-seed","--cache-dir",temp);ok("empty cache blocked",r.status===2&&r.stderr.includes("BLOCKED"));
 r=run("run","gt.node.compare.v1","raw","--no-seed","--allow-new","--cache-dir",temp);ok("reason mandatory",r.status===2&&r.stderr.includes("requires --reason"));
 r=run("impact","solarSign");assert.equal(r.status,0,r.stderr);let i=JSON.parse(r.stdout);ok("impact isolation",i.includes("gt.true.phase.v1")&&!i.includes("modern.phases.v1"));
 r=run("lookup","平交");assert.equal(r.status,0,r.stderr);ok("topic lookup",JSON.parse(r.stdout).some(x=>x.id==="gt.node.crossing"&&x.assets.length>0));
 r=run("gate");let g=JSON.parse(r.stdout);ok("gate returns consistent status",r.status===(g.mode==="RESEARCH_ALLOWED"?0:2));
 if(process.argv.includes("--regression")){
  const args=["--no-seed","--cache-dir",temp],reason=["--allow-new","--reason","explicit cache infrastructure regression"];
  r=run("run","gt.node.compare.v1","raw",...args,...reason);assert.equal(r.status,0,r.stderr);ok("cold raw seven producers",JSON.parse(r.stdout).newNodes.length===7);
  r=run("run","gt.node.compare.v1","raw",...args);ok("process restart zero",r.status===0&&JSON.parse(r.stdout).newNodes.length===0);
  r=run("run","gt.node.compare.v1","small",...args,...reason);ok("new J two producers",r.status===0&&JSON.parse(r.stdout).newNodes.sort().join()==="gt.node.compare.v1,gt.node.phase.v1");
  let p=path.join(temp,expected.raw[0]+".json"),a=JSON.parse(fs.readFileSync(p,"utf8"));a.value.holdout.mae=0;fs.writeFileSync(p,JSON.stringify(a));r=run("run","gt.node.compare.v1","raw",...args);ok("corrupt cache rejected",r.status===2&&r.stderr.includes("cache integrity failure"));
 }
 console.log(JSON.stringify({passed:tests.length,tests,runtime:process.version,mode:process.argv.includes("--regression")?"REGRESSION":"REUSE_ONLY"},null,2));
}finally{fs.rmSync(temp,{recursive:true,force:true})}
