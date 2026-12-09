import fs from "node:fs";
function experiment(B, f){
let checks=0;const check=(v,m)=>{if(!v)throw Error(m);checks++},ord=["土","木","火","金","水"],cn={Sun:"日",Venus:"金",Mercury:"水",Moon:"月",Saturn:"土",Jupiter:"木",Mars:"火",North:"罗",South:"计"};
const S=875, C=360*S;let terms=[],pairs={};
for(let z=0;z<12;z++){let a=z*30*S;for(const [p,w] of B[z]){let i=ord.indexOf(p);check(i>=0,"planet");for(let j=0;j<5;j++){let g=ord[(i+j)%5],start=a+j*w*S/5,end=a+(j+1)*w*S/5;terms.push({z,p,g,j,start,end});let k=p+"/"+g;pairs[k]=(pairs[k]??0)+1}a+=w*S}check(a===(z+1)*30*S,"sign closure")}
check(terms.length===300,"300");check(terms.every((r,i)=>i===0||r.start===terms[i-1].end),"continuous");check(Object.keys(pairs).length===25&&Object.values(pairs).every(v=>v===12),"pair fibers");check(terms[0].end===1050&&terms[0].p==="木","Aries 1;12");
let normalized=[];const full=["土","木","火","日","金","水","月"];
for(const p of ord){let n={p,same:0,different:0,excluded:0};for(let x=0;x<35;x++){let a=full[(full.indexOf(p)+Math.floor(x/5))%7],b=ord[(ord.indexOf(p)+Math.floor(x/7))%5];if(!ord.includes(a))n.excluded++;else if(a===b)n.same++;else n.different++}normalized.push(n)}
check(normalized.every(r=>r.same+r.different+r.excluded===35&&r.excluded===10),"normalized partition");
let overlay={};for(const [sect,m] of Object.entries(f.models)){let rows=[];for(let z=0;z<12;z++){let count={anchor:z,main:0,guest:0,both:0,eligible:0,noGuest:0,n:0};let k=0;for(let t=0;t<75*f.unitsPerYear;t++){while(t>=m.subperiods[k].end)k++;let r=m.subperiods[k];let x=(t*24+z*30*S)%C;let lo=0,hi=terms.length-1;while(lo<hi){let mid=(lo+hi)>>1;if(x<terms[mid].end)hi=mid;else lo=mid+1}let q=terms[lo],a=cn[r.major],b=cn[r.minor];count.n++;if(!b)count.noGuest++;if(ord.includes(a)&&ord.includes(b))count.eligible++;if(a===q.p)count.main++;if(b===q.g)count.guest++;if(a===q.p&&b===q.g)count.both++}check(count.n===13125&&count.noGuest===875,"coverage");check(count.both<=count.main&&count.both<=count.guest,"role joint");rows.push(count)}overlay[sect]=rows}
return {unitsPerDegree:S,order:ord,terms,pairs,normalized,overlay,checks};
}
const B=JSON.parse(fs.readFileSync(process.argv[2]??"原始证据/GZ1032_埃及界限全表与昼夜见证权重及传本异文实际输出_chatgpt.json","utf8")).B;
const f=JSON.parse(fs.readFileSync(process.argv[3]??"原始证据/GZ1043_九曜时权删节点与周期缩放及连续中限分层实际输出_chatgpt.json","utf8"));
console.log(JSON.stringify(experiment(B,f),null,2));
