const run=()=>{
const pairs=[{m:1,s:0,y:1},{m:0,s:1,y:1},{m:1,s:1,y:1},{m:0,s:0,y:0}];const score=(rows,key,target)=>{let a=new Map;for(let v of rows){let k=key(v),t=target(v);if(!a.has(k))a.set(k,new Map);let b=a.get(k);b.set(t,(b.get(t)||0)+1)}return [...a.values()].reduce((s,b)=>s+Math.max(...b.values()),0)};
const mixture={identity:score(pairs,()=>0,v=>v.y),mars:score(pairs,v=>v.m,v=>v.y),saturn:score(pairs,v=>v.s,v=>v.y),both:score(pairs,v=>`${v.m}/${v.s}`,v=>v.y),eitherWet:pairs.filter(v=>+(v.m||v.s)===v.y).length};
const climate=[{planet:"土",context:"寒北冬",direction:-1,baseline:-1,y:0},{planet:"土",context:"炎热地区",direction:-1,baseline:1,y:1},{planet:"火",context:"寒北冬",direction:1,baseline:-1,y:1},{planet:"火",context:"南方夏",direction:1,baseline:1,y:0}];
const region={identity:score(climate,v=>v.planet,v=>v.y),joint:score(climate,v=>`${v.planet}/${v.context}`,v=>v.y),moderation:climate.filter(v=>+(v.baseline!==v.direction)===v.y).length};
const rad=Math.PI/180,solar=(lat,dec,h)=>Math.asin(Math.sin(lat*rad)*Math.sin(dec*rad)+Math.cos(lat*rad)*Math.cos(dec*rad)*Math.cos((h-12)*15*rad))/rad;
const geometry=[-45,0,15,45].map(lat=>{let altitude=solar(lat,-23.44,7);return{lat,altitude,day:altitude>0}});
const chinese=[{source:"火",target:"金",state:"衰",effect:0},{source:"火",target:"金",state:"盛",effect:1}];const china={identity:score(chinese,v=>v.source+v.target,v=>v.effect),state:score(chinese,v=>v.state,v=>v.effect)};
const checks=[mixture.identity===3,mixture.mars===3,mixture.saturn===3,mixture.both===4,mixture.eitherWet===4,region.identity===2,region.joint===4,region.moderation===4,geometry[2].day&&!geometry[3].day,china.identity===1,china.state===2];if(checks.some(x=>!x))throw Error(JSON.stringify({checks,mixture,region,geometry,china}));return{pairs,mixture,climate,region,geometry,chinese,china,checks};
};
console.log(JSON.stringify(run(),null,2));
