// Static source table QA only.
function audit(raw){
 const b=5.453,m=1336.8775,valid=x=>!Array.isArray(x[3]),sign=x=>x[0]>=15?-1:1;
 const joint=(a,V,P)=>({a:[a-.5,a+.5],speed:[V-.5-m,V+.5-m],time:[(P-.5)/b,(P+.5)/b],intersection:[Math.max(a-.5,V-.5-m,(P-.5)/b),Math.min(a+.5,V+.5-m,(P+.5)/b)]});
 const rates=raw.rows.filter(valid).map(x=>({day:x[0],...joint(sign(x)*x[3],x[2],sign(x)*x[5])}));
 const pairs=raw.rows.flatMap((x,i)=>{const y=raw.rows[(i+1)%28];if(!valid(x)||!valid(y))return [];const d=sign(y)*y[5]-sign(x)*x[5],lo=(d-1)/b,hi=(d+1)/b,g=x[1];return [{day:x[0],g,lo,hi,ok:Math.max(lo,g-.5)<=Math.min(hi,g+.5)}]});
 const cyclic=raw.rows.map((x,i)=>({day:x[0],g:x[1],diff:raw.rows[(i+1)%28][2]-x[2]})),e=cyclic.map((_,i)=>i===0?-.3:i===1?.3:0);
 const witness=cyclic.map((x,i)=>({...x,latent:x.diff+e[(i+1)%28]-e[i],round:Math.round(x.diff+e[(i+1)%28]-e[i])}));
 const day19={previous:-2490-(-2061-431),next:-2797-(-2490-305),maxIndependentNearest:1.5};
 const oldBridge={lhs:String(80n*67447n*215278n),rhs:String(5453n*213018017n),difference:String(80n*67447n*215278n-5453n*213018017n),mTimes5453:13.368775*5453,JTimes5453:363.7944*5453};
 if(rates.filter(x=>x.intersection[0]>x.intersection[1]).map(x=>x.day).join()!=="13"||pairs.filter(x=>!x.ok).map(x=>x.day).join()!=="1"||!witness.every(x=>x.round===x.g))throw Error("QA regression");
 return {scope:"Frozen source QA; necessary pairwise compatibility, not global latent solution or historical ephemeris",b,m,rates,pairs,cyclicProgressSum:cyclic.reduce((s,x)=>s+x.g,0),witness,candidate13:joint(-123,1214,-670),day19,oldBridge};
}
if(typeof require!=="undefined"&&require.main===module){const fs=require('node:fs');console.log(JSON.stringify(audit(JSON.parse(fs.readFileSync(process.argv[2]||"原始证据/GZ583_纪元月离二十八行电子原表结构化_chatgpt.json",'utf8'))),null,2));}
