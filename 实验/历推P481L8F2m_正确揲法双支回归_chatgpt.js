// P481L8F2m. Usage: node this.js P481L8E.js frozen-P479B1.js
// Frozen blobs: P479B1 d4ae605b4f345152b7f598c1698abed303e5b8db; P481L8E d8ed18385c60e685fd893630340a40f7a5f779fc
// Actual V8 replay; this standalone CLI not separately executed.
const fs=require('fs');
const source=fs.readFileSync(process.argv[3],'utf8');
const orig=fs.readFileSync(process.argv[2],'utf8');
const body=orig.slice(0,orig.lastIndexOf('console.log(JSON.stringify(audit('))+'return audit(source);';
let r={};
for(const M of [89973,89773])r[M]=new Function('source',body.replaceAll('89973',String(M)))(source);
if(r[89973].moonCount!==1610||r[89773].moonCount!==1614||r[89773].events!==795||r[89773].unique!==373)throw Error('regression');
console.log(JSON.stringify(r,null,2));
