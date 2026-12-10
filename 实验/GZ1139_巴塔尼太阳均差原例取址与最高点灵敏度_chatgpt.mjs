export function experiment(data){
const vals=[0,...data.map(x=>x.q)];const q=x=>{let i=Math.floor(x),f=x-i;return vals[i]*(1-f)+vals[i+1]*f};const e=(2+4.75/60)/60;const g=m=>Math.atan2(e*Math.sin(m*Math.PI/180),1+e*Math.cos(m*Math.PI/180))*180/Math.PI*3600;
const examples=[{m:30,reported:3469,v:30-3469/3600},{m:150,reported:3684,v:150+3684/3600}].map(x=>({...x,table:q(x.m),atTextTrue:q(x.v),atGeometricTrue:q(x.m-g(x.m)/3600),geometric:g(x.m),geometricTrue:x.m-g(x.m)/3600}));
const slope=Math.max(...vals.slice(1).map((x,i)=>Math.abs(x-vals[i])));const rawBound=slope/30,inverseBound=rawBound/(1-slope/3600);
return {examples,slope,apShiftArcsec:120,rawBound,inverseBound,neighbors:data.filter(x=>[28,29,30,31,148,149,150,151,152].includes(x.n)),checks:{input180:data.length===180,firstExact:examples[0].table===3469,secondExact:examples[1].table===3684,geometryFirst:Math.abs(examples[0].geometric-3469)<1,geometrySecond:Math.abs(examples[1].geometric-3684)<1,firstTrueFails:Math.abs(examples[0].atTextTrue-3469)>100,secondTrueFails:Math.abs(examples[1].atGeometricTrue-3684)>100,apBound:inverseBound<5,secondTextDirectionDisagrees:examples[1].v>150&&examples[1].geometricTrue<150}}}

import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){const data=JSON.parse(readFileSync(new URL('../原始证据/GZ1094_巴塔尼太阳均差原表留出及古度双轴变换输入_chatgpt.json',import.meta.url),'utf8')).data;const result=experiment(data);console.log(JSON.stringify(result,null,2));if(!Object.values(result.checks).every(Boolean))process.exitCode=1;}
