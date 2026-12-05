import fs from 'node:fs';
function run(prev,omen){
 const E=["木","火","土","金","水"],months=prev.months,mod=(n,m)=>(n%m+m)%m;
 const rules=[
 ["木","木","土","王相","囚死","妻妾","财吉","740–741"],
 ["木","木","金","王相","休废","官","疾病","742–744"],
 ["木","水","木","王相","休废","愁行","不动","816–819"],
 ["火","火","金","王相","休废","生财","死财","857–859"],
 ["火","火","水","王相","休废","忧官","疾病","860–863"],
 ["火","水","木","王相","休废","迁官益职","不失官","909–913"],
 ["火","木","火","王相","休废","吉","平或移徙","928–930"],
 ["土","土","水","王相","休废","财与生气类","离别类","967–970"],
 ["金","金","火","王相","休废","官事","疾病","1070–1072"],
 ["水","土","金","王相","休废","得官","自如（残）","1214–1216"]
 ];
 const roles=["兄弟","子孙","妻财","官鬼","父母"],rawRead=(element,month)=>prev.raw[element][month];
 function classify(state,r){if(state==="王"||state==="相")return r[5];if(r[4]==="休废"&&["休","废"].includes(state))return r[6];if(r[4]==="囚死"&&["囚","死"].includes(state))return r[6];return null}
 const rows=[];let by={root:{known:0,strong:0,weak:0},xiang:{known:0,strong:0,weak:0},zhi:{known:0,strong:0,weak:0}},comparisons={};
 for(let [x,y] of [["root","xiang"],["root","zhi"],["xiang","zhi"]])comparisons[x+"-"+y]={bothKnown:0,different:0,oneKnown:0,bothUnknown:0,sameKnown:0};
 let ruleStats=[];
 for(let i=0;i<rules.length;i++){const r=rules[i],local={i,role:roles[mod(E.indexOf(r[1])-E.indexOf(r[0]),5)],branchRole:roles[mod(E.indexOf(r[2])-E.indexOf(r[0]),5)],known:{root:0,xiang:0,zhi:0},strong:{root:0,xiang:0,zhi:0},weak:{root:0,xiang:0,zhi:0}};
 for(let m=0;m<12;m++){const v={root:rawRead(r[0],m),xiang:rawRead(r[1],m),zhi:rawRead(r[2],m)},out={};
 for(let k of Object.keys(v)){out[k]=classify(v[k],r);if(out[k]!==null){by[k].known++;local.known[k]++;let type=out[k]===r[5]?"strong":"weak";by[k][type]++;local[type][k]++;}}
 for(let [x,y] of [["root","xiang"],["root","zhi"],["xiang","zhi"]]){let c=comparisons[x+"-"+y],a=out[x],b=out[y];if(a===null&&b===null)c.bothUnknown++;else if(a===null||b===null)c.oneKnown++;else{c.bothKnown++;if(a===b)c.sameKnown++;else c.different++;}}
 rows.push({i,month:months[m],states:v,out});}ruleStats.push(local)}
 const named=[{month:"申",element:"金",literal:"临官",note:"七月求官例末句"},{month:"亥",element:"金",literal:"休",note:"十月金兆火支例"},{month:"亥",element:"火",literal:"受气",note:"同例火始受柔，条件校读为受气"}].map(x=>({...x,raw:prev.raw[x.element][months.indexOf(x.month)],std:prev.std[x.element][months.indexOf(x.month)]}));
 const hosts=["木","火","金","水"],state5=["王","相","死","囚","休"];
 let model={root:{known:0,strong:0,weak:0},xiang:{known:0,strong:0,weak:0},zhi:{known:0,strong:0,weak:0}},dayRows=[];
 for(let i=0;i<rules.length;i++){let r=rules[i];for(let d=0;d<360;d++){let host=d%90>=72?"土":hosts[Math.floor(d/90)];let out={};for(let [k,e] of [["root",r[0]],["xiang",r[1]],["zhi",r[2]]]){let st=state5[mod(E.indexOf(e)-E.indexOf(host),5)],o=classify(st,r);out[k]=o;if(o!==null){model[k].known++;model[k][o===r[5]?"strong":"weak"]++;}}dayRows.push([i,d,...["root","xiang","zhi"].map(k=>out[k]===null?0:out[k]===r[5]?1:2)]);}}
 const checks=[rules.length===10,rows.length===120,dayRows.length===3600,Object.values(by).every(x=>x.known===x.strong+x.weak),Object.values(comparisons).every(x=>x.bothKnown+x.oneKnown+x.bothUnknown===120&&x.sameKnown+x.different===x.bothKnown),rules.every(r=>r[5]!==r[6]),ruleStats.every((s,i)=>s.role===omen.roleMatrix.find(x=>x.root===rules[i][0]).fields.find(x=>x.xiang===rules[i][1]).role),named[0].raw==="王",named[0].std==="临官",named[1].raw==="衰",named[1].std==="病",named[2].raw==="受气",named[2].std==="受气",Object.values(model).every(x=>x.known===x.strong+x.weak)];
 if(!checks.every(Boolean))throw Error(JSON.stringify({checks,named,by,comparisons}));return {scope:"Ten explicit two-branch source rows; literal state membership only, unknown remains unknown. Conditional comparison of root/xiang/zhi referents, not validated divination or complete source selection. P3646 electronic noisy examples separate. Five-state 360-day model counterfactual.",checks:checks.length,rules,by,comparisons,ruleStats,rows,named,model,dayRows};
}
const paths=["原始证据/GZ671_敦煌五兆十二气与四土双王状态反证实际输出_chatgpt.json","原始证据/GZ670_敦煌五兆取余与五乡寻址龟经四土反证实际输出_chatgpt.json"];console.log(JSON.stringify(run(...paths.map((path,i)=>JSON.parse(fs.readFileSync(process.argv[i+2]??path,'utf8'))))));
