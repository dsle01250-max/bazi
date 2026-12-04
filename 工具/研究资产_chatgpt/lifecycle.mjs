function buildIndex(events){
 const all={},latest={},resultOwners={},stale={};
 const valid=["CANDIDATE","SUPPORTED","REFUTED","BLOCKED"];
 const nonempty=x=>typeof x==="string"&&x.trim().length>0;
 for(const e of events){
  if(!e||!(/^[a-z][a-z0-9._-]+$/.test(e.claimId))||!Number.isInteger(e.version)||e.version<1||!valid.includes(e.status)||!["PROPOSE","SUPPORT","REFUTE","CORRECT","BLOCK","REUSE","IMPORT"].includes(e.action))throw Error("invalid event");
  const id=e.claimId+"@"+e.version,old=latest[e.claimId];
  if(e.id!==id||all[id]||e.version!==(old?all[old].version+1:1)||e.prev!==(old||null))throw Error("invalid version/prev "+id);
  if((e.action==="CORRECT"||e.action==="REUSE")&&!old)throw Error("requires prior version "+id);
  if(e.action==="REUSE"&&["status","statement","scope","levels"].some(k=>JSON.stringify(e[k])!==JSON.stringify(all[old][k])))throw Error("REUSE cannot change a verdict "+id);
  if(e.action==="SUPPORT"&&e.status!=="SUPPORTED"||e.action==="REFUTE"&&e.status!=="REFUTED"||e.action==="BLOCK"&&e.status!=="BLOCKED"||e.action==="PROPOSE"&&e.status!=="CANDIDATE")throw Error("action/status mismatch "+id);
  for(const k of ["statement","scope","discriminator","reason","round","origin"])if(!nonempty(e[k]))throw Error("missing "+k+" "+id);
  if(!["LEGACY_IMPORT","SOURCE_REVIEW","NEW_RUN","ADMIN"].includes(e.origin))throw Error("unknown origin "+id);
  if(!Array.isArray(e.levels)||!e.levels.length||e.levels.some(k=>!["E1","E2","E3","E4","E5","S1","NONE"].includes(k)))throw Error("bad levels "+id);
  if(!Array.isArray(e.artifacts)||!e.artifacts.length||!Array.isArray(e.dependsOn)||!Array.isArray(e.results))throw Error("missing arrays "+id);
  for(const a of e.artifacts){if(!a||!nonempty(a.path)||a.path.startsWith("/")||a.path.split("/").some(x=>x===".."||x==="")||!nonempty(a.role)||!(/^[a-f0-9]{64}$/.test(a.sha256))||a.rev!==null&&!(/^[a-f0-9]{40}$/.test(a.rev)))throw Error("bad artifact "+id)}
  if(!e.artifacts.some(a=>a.role==="evidence"||a.role==="report"))throw Error("missing evidence "+id);
  for(const d of e.dependsOn)if(!all[d]||d===id)throw Error("unknown dependency "+d);
  if(e.origin==="NEW_RUN"){for(const role of ["preflight","evidence","experiment","report","status","handoff"])if(!e.artifacts.some(a=>a.role===role))throw Error("missing new-run role "+role);if(!e.results.length)throw Error("missing run results")}
  for(const r of e.results){if(!/^[a-f0-9]{64}$/.test(r.key)||! /^[a-f0-9]{64}$/.test(r.resultHash))throw Error("bad result "+id);if(resultOwners[r.key]&&resultOwners[r.key].hash!==r.resultHash)throw Error("result conflict "+r.key);if(!resultOwners[r.key])resultOwners[r.key]={hash:r.resultHash,events:[]};resultOwners[r.key].events.push(id)}
  all[id]=e;latest[e.claimId]=id;
 }
 let changed=true;
 while(changed){changed=false;for(const id of Object.values(latest)){if(stale[id])continue;let bad=all[id].dependsOn.filter(d=>latest[all[d].claimId]!==d||["REFUTED","BLOCKED"].includes(all[d].status)||stale[d]);if(bad.length){stale[id]=bad;changed=true}}}
 return {schema:1,latest,stale,resultOwners,events:Object.values(all).map(e=>({id:e.id,status:e.status,statement:e.statement,scope:e.scope,levels:e.levels,round:e.round,artifacts:e.artifacts.map(a=>a.path),dependsOn:e.dependsOn}))};
}

function validateReceipt(receipt,live,request){
 const ordered=x=>Array.isArray(x)?x.map(ordered):x&&typeof x==="object"?Object.fromEntries(Object.keys(x).sort().map(k=>[k,ordered(x[k])])):x;
 const eq=(a,b)=>JSON.stringify(ordered(a))===JSON.stringify(ordered(b));
 if(!receipt||receipt.schema!==1||receipt.status!=="SEARCH_COMPLETE_NOT_AUTHORIZED"||!eq(receipt.plan,live.plan)||(live.planHash!==undefined&&receipt.planHash!==live.planHash)||!eq(receipt.head,live.head)||!eq(receipt.matches,live.matches)||!eq(receipt.plan.request,request))throw Error("BLOCKED stale/mismatched preflight");
 if(!Array.isArray(receipt.plan.keywords)||receipt.plan.keywords.length<2||receipt.plan.keywords.some(x=>typeof x!=="string"||!x.trim())||!receipt.plan.delta?.trim()||!receipt.plan.scope?.trim()||!Array.isArray(receipt.plan.reused))throw Error("BLOCKED incomplete plan");
 const reviews=receipt.reviews||{},paths=[...new Set(live.matches.flatMap(x=>x.paths))].sort();
 if(!eq(Object.keys(reviews).sort(),paths))throw Error("BLOCKED unreviewed/extra search hits");
 for(const p of paths){const x=reviews[p];if(!x||!["REUSE","RELATED","IRRELEVANT"].includes(x.disposition)||typeof x.reason!=="string"||!x.reason.trim())throw Error("BLOCKED unresolved hit "+p)}
 if(receipt.plan.disposition!=="NEW"&&receipt.plan.disposition!=="REGRESSION")throw Error("BLOCKED no new-run disposition");
 return true;
}

function assertAppendOnly(previous,next){
 if(next.length<previous.length||previous.some((x,i)=>JSON.stringify(x)!==JSON.stringify(next[i])))throw Error("BLOCKED historical ledger rewrite");
 return true;
}
export {buildIndex,validateReceipt,assertAppendOnly};
