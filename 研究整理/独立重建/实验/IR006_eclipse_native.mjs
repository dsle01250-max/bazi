import {readFileSync} from 'node:fs';
import {up} from "../../../实验/GZ1144_丁卯距算至月食五限与日出入原生复装_chatgpt.mjs";
function finish(p,r){
const tr=(x,n)=>Math.floor(x*10**n+1e-7)/10**n,fix=(x,n=6)=>+x.toFixed(n),mod=(x,m)=>((x%m)+m)%m;
const widths=[['角',12.81],['亢',9.50],['氐',16.30],['房',5.45],['心',6.24],['尾',17.88],['箕',9.58],['斗',23.54],['牛',6.94],['女',11.18],['虚',9.0575],['危',16.04],['室',18.39],['壁',9.34],['奎',17.80],['娄',12.30],['胃',15.72],['昴',11.01],['毕',16.42],['觜',.05],['参',10.26],['井',31.12],['鬼',2.12],['柳',13.08],['星',6.35],['张',17.90],['翼',20.16],['轸',18.72]];
const total=fix(widths.reduce((s,x)=>s+x[1],0)),ring=widths.slice(6).concat(widths.slice(0,6));
const e=fix(r.solarPhase+Math.floor(r.real)+r.G/10000-r.mean),l=fix(p.halfYear-e),n=Math.floor(l),add=510.8569-(.0093*n+4.9293)*n,acc=(513.32-(.0031*n+2.46)*n)*n,corr=tr((acc+tr((l-n)*add,4))/10000,6),fixed=fix(e-corr),ra=fix(mod(r.middle+7.555,365.2575)),lon=6+tr((ra-6.513727)*.9231,6),raw=fix(fixed+365.25+lon);
function locate(z){let rest=fix(mod(z,total)),trace=[];for(const [name,w] of ring){if(rest<w)return{name,degree:rest,trace};trace.push({name,w});rest=fix(rest-w)}throw Error('ring')}
const lodge=locate(raw);
const time=r.five.map(t=>{const z=Math.round(t*100)*12,half=Math.floor(z/500000),remainder=z%500000,k=Math.floor(remainder/120000),rem=(remainder%120000)/100;return{t,label:'子丑寅卯辰巳午未申酉戌亥'[Math.floor((half+1)/2)%12]+(half%2?'初':'正')+(k===0?'初':k)+'刻',rem}});
const dawn=fix(r.sunrise-250,2),dusk=fix(10000-dawn,2),watch=tr(dawn*2/5,2),point=tr(watch/5,2);
const classify=t=>{if(t>dawn&&t<dusk)return null;let v=fix(t>=dusk?t-dusk:t+dawn,2),g=Math.floor(v/watch),rem=fix(v-g*watch,2);return [g+1,Math.floor(rem/point)+1]};
const testWatch=[9555,2222].map(t=>({t,value:classify(t)}));
const band=r.sunset<r.five[0]?'before':r.sunset<=r.G?'eclipsing':r.sunset<=r.five[4]?'recovering':'after';
const direction=r.M>=8?['正东','正西']:null;
const checks={oldTargets:Object.entries({middle:1095.7275,real:10.6214625,G:6302.47,M:11.011,sunrise:2568.94,sunset:7431.06}).every(([k,v])=>Math.abs(r[k]-v)<1e-7),time:time.map(x=>x.label).join()==='未初2刻,未正2刻,申初初刻,申初2刻,申正3刻',remainders:time.map(x=>x.rem).join()==='74.32,1108.64,629.64,350.64,184.96',dawn:dawn===2318.94,dusk:dusk===7681.06,watch:watch===927.57,point:point===185.51,noWatch:r.five.every(t=>classify(t)===null),watchExamples:JSON.stringify(testWatch.map(x=>x.value))==='[[3,1],[5,5]]',direction:direction?.join()==='正东,正西',band:band==='after',ra:ra===7.51,lon:fix(lon)===6.919659,e:e===102.693997,corr:corr===2.372978,fixed:fixed===100.321019,raw:raw===472.490678,lodge:lodge.name==='奎'&&lodge.degree===3.165678,total:total===365.2575};
return {scope:'native worked example only, not an independent eclipse observation; boundary classification not generalized',widths,total,e,l,corr,fixed,ra,lon,raw,lodge,time,dawn,dusk,watch,point,testWatch,band,direction,checks}
}
const d=JSON.parse(readFileSync("原始证据/GZ1144_丁卯距算至月食五限与日出入原生复装输入_chatgpt.json",'utf8'));const r=up(d.input),result=finish(d.input,r);console.log(JSON.stringify({upstream:r,...result},null,2));if(!Object.values(result.checks).every(Boolean))process.exitCode=1;
