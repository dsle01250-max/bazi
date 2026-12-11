// IR050 reproducible local runner. This file is a replay recipe, not the actual environment used for V8 above.
// Run node 研究整理/独立重建/实验/IR050_replay.mjs in a checkout containing all nine pinned sources.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import {spawnSync} from 'node:child_process';
const dir=path.dirname(fileURLToPath(import.meta.url));
const expected=[
  {
    "name": "IR042_periods",
    "ext": "mjs",
    "src": "3145629920237097535126a6b7390009c65914ae",
    "out": "ccd622119071031c129b522857861449ae94fbc3",
    "exit": 0,
    "checks_false": []
  },
  {
    "name": "IR044_nested_gates",
    "ext": "mjs",
    "src": "d4fb78343b76d23ff79d5a46d53ccb17000ba0a9",
    "out": "a46dc8f86bf910b40aab8c9d6ebd2990ece887dd",
    "exit": 0,
    "checks_false": []
  },
  {
    "name": "IR045_hadda",
    "ext": "mjs",
    "src": "c05947ddb0eb34c7abaff1695f41d7a8e6221ef5",
    "out": "5aa95c93d7767035e2c469d0f58503c889a6407c",
    "exit": 0,
    "checks_false": []
  },
  {
    "name": "IR046_aspect_weights",
    "ext": "mjs",
    "src": "a8a67c589f49547391a887b00526e13a3b166d1e",
    "out": "d17db0ed77d1dab48028599e2bf73504fd308ada",
    "exit": 0,
    "checks_false": []
  },
  {
    "name": "IR047_ht_latitude",
    "ext": "mjs",
    "src": "143b3639aafe96bc078d1318cca6f42c1802cdf1",
    "out": "887d9a95653d1a8140a7e8fb499b4521d314bcb4",
    "exit": 0,
    "checks_false": []
  },
  {
    "name": "IR049_ht_downstream",
    "ext": "mjs",
    "src": "e3a95c7802179d3c8a597f98a98d9eb5affa4ad9",
    "out": "51698f2e36c5bf232fab45a4f1ceffe9a06a71a8",
    "exit": 0,
    "checks_false": [
      "bothTableFractionCloserThanHT"
    ]
  },
  {
    "name": "IR041_roles",
    "ext": "py",
    "src": "c1e5bb86791bad4cb96efe91a2dfd5f77e8d69fb",
    "out": "171c0d12afe6ab9e0f0b7cabe7d702e010743e8f",
    "exit": 0,
    "checks_false": []
  },
  {
    "name": "IR043_clocks",
    "ext": "py",
    "src": "3a428fffe99f9b34d61c39b966d423eafd0d7bf8",
    "out": "673095e523a48702e9c9703119b5d37ff0ee1679",
    "exit": 0,
    "checks_false": []
  },
  {
    "name": "IR048_ht_geometry",
    "ext": "py",
    "src": "22e824154c4e133ae57239551bb2a85843b90492",
    "out": "31a5ca3df83999ecb3d8391467a8bb9a1c41fecb",
    "exit": 1,
    "checks_false": [
      "saturn_geometry_does_not_close_HT_gap"
    ]
  }
];
const gitBlob=b=>createHash('sha1').update(Buffer.from('blob '+b.length+'\0')).update(b).digest('hex');
const canonical=x=>x===null||typeof x!=='object'?x:Array.isArray(x)?x.map(canonical):Object.fromEntries(Object.keys(x).sort().map(k=>[k,canonical(x[k])]));
const res=expected.map(e=>{const source=path.join(dir,e.name+'.'+e.ext),archive=path.join(dir,'../原始结果',e.name+'.json');const src=gitBlob(fs.readFileSync(source)),out=gitBlob(fs.readFileSync(archive));if(src!==e.src||out!==e.out)throw Error('pinned input mismatch '+e.name);const run=spawnSync(e.ext==='py'?'python3':process.execPath,[source],{encoding:'utf8'});let a=JSON.parse(run.stdout),b=JSON.parse(fs.readFileSync(archive,'utf8'));const falseChecks=Object.entries(a.checks??a.check??{}).filter(([k,v])=>v===false).map(([k])=>k);return {name:e.name,exit:run.status,expectedExit:e.exit,sourceBlob:src,archiveBlob:out,stdoutBlob:gitBlob(Buffer.from(run.stdout)),jsonEqual:JSON.stringify(canonical(a))===JSON.stringify(canonical(b)),falseChecks,expectedFalseChecks:e.checks_false,ok:run.status===e.exit&&JSON.stringify(canonical(a))===JSON.stringify(canonical(b))&&JSON.stringify(falseChecks)===JSON.stringify(e.checks_false)}});
console.log(JSON.stringify(res,null,2));if(res.some(x=>!x.ok))process.exitCode=1;
