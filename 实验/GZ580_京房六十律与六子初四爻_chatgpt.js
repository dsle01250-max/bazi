// GZ580 V8 actual blocks consolidated; standalone CLI/CI NOT_RUN.
// 60 names and next pointers followed from Song? NO: Hou Hanshu vol91 L127–357.
// Raw data in traversal order; each next name is original pointer, final 南事 terminates.
const mod=(x,b)=>((x%b)+b)%b,H=177147;
const names="黄钟 林钟 太蔟 南吕 姑洗 应钟 蕤宾 大吕 夷则 夹钟 无射 中吕 执始 去灭 时息 结躬 变虞 迟内 盛变 分否 解形 开时 闭掩 南中 丙盛 安度 屈齐 归期 路时 未育 离宫 凌阴 去南 族嘉 邻齐 内负 分动 归嘉 随期 未卯 形始 迟时 制时 少出 分积 争南 期保 物应 质末 否与 形晋 夷汗 依行 色育 谦待 未知 白吕 南授 分乌 南事".split(" ");
const raw=[177147,118098,157464,104976,139968,93312,124416,165888,110592,147456,98304,131072,174762,116508,155344,103563,138084,92056,122741,163654,119103,145470,96980,129308,172410,114940,153253,102169,136225,90817,121819,161452,107635,143513,95675,127567,170089,113393,151190,100794,134392,89595,119460,159280,106188,141582,94388,125850,167800,111867,149155,99437,132582,176776,117851,157134,104756,139670,93117,124154];
const fix={解形:109103,离宫:121089,南授:139674,分积:106187,分乌:93116,形晋:149156};
const days=[1,1,1,1,1,1,1,8,8,1,8,8,6,7,6,6,6,8,7,6,8,8,8,7,6,6,6,6,6,8,7,8,8,8,7,8,6,6,6,6,5,6,8,6,7,8,8,7,6,5,6,7,7,6,5,6,5,6,7,7];
let N=BigInt(H),D=1n,rows=[],direction=[],closure=[];
for(let i=0;i<=60;i++){let x=Number(N)/Number(D);if([0,12,15,30,53,60].includes(i))closure.push({i,L:x,pitch:1200*Math.log2(H/x),fraction:[String(N),String(D)]});if(i===60)break;rows.push({i,name:names[i],x,raw:raw[i],fix:fix[names[i]]??raw[i],pitch:1200*Math.log2(H/x),days:days[i]});let down=4n*N>=3n*BigInt(H)*D;direction.push(down?2:4);N*=BigInt(down?2:4);D*=3n;}
let metric=k=>({MAE:rows.reduce((s,r)=>s+Math.abs(r[k]-r.x),0)/60,max:Math.max(...rows.map(r=>Math.abs(r[k]-r.x))),within1:rows.filter(r=>Math.abs(r[k]-r.x)<=1).length});
let quasi=[["解形",55,8465],["离宫",61,10227],["南授",70,18930],["分积",53,18681],["分乌",47,6059],["形晋",75,15325],["南事",63,1531]].map(([n,a,b])=>({n,fromQuasi:(a*19683+b)/10,old:raw[names.indexOf(n)],new:fix[n]??raw[names.indexOf(n)]}));
let approx=rows.reduce((a,r)=>{let bin=mod(7*r.i,12);a[bin]=(a[bin]||0)+1;return a},{}),sorted=rows.slice().sort((a,b)=>b.x-a.x);
const child=["震","巽","坎","离","艮","兑"],st=[6,7,4,5,2,3],truth="金火木土金火水土金木水土火木水",count={1:"土",3:"火",5:"水",7:"金",9:"木"};
let lines=child.map((g,j)=>({g,s:st[j],b:Array.from({length:6},(_,k)=>mod(j+2*(j%2?-1:1)*k,12))})),hits=Array.from({length:6},(_,l)=>{let m={};for(let a of lines)m[a.b[l]]=m[a.b[mod(l+3,6)]]=a.s;return Array.from({length:60},(_,i)=>count[mod(m[i%12]-i%10,10)+1]===truth[Math.floor(i/2)%15]).filter(Boolean).length});
let degrees=Array.from({length:12},(_,b)=>lines.filter(g=>g.b.includes(b)).length);
console.log({metricRaw:metric("raw"),metricFix:metric("fix"),quasi,rows,closure,days:days.reduce((a,b)=>a+b,0),altDays:days.reduce((a,b)=>a+b,0)+5+1,one:days.filter(x=>x===1).length,steps:direction.slice(0,59).reduce((a,b)=>(a[b]=(a[b]||0)+1,a),{}),fold:approx,firstSorted:sorted.slice(0,6).map(r=>[r.name,r.i,r.pitch]),directPlus8Match:rows.slice(0,59).filter(r=>mod(7*(r.i+1),12)===mod(7*r.i+8,12)).length,lines,hits,degrees});
console.log({mingtian:{g:976*976/271,minutes:976*976/271/39000*1440},guantian:{g:4900*(9800-4900)/250/100,minutes:4900*(9800-4900)/250/100/12030*1440},periods:{symbolic:60/4,physicalNominal:12,step15:15*7%12}});
