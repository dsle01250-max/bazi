// GZ250 ChatGPT-Web; node compatible; actual equivalent V8 experiment executed.
const A=[["土5","火5","木20"],["木7","木23"],["木7","水5","土18"],["土7","金5","火18"],["火7","火23"],["火7","木5","土18"],["土5","水5","金20"],["金7","金23"],["金7","火5","土18"],["土5","木5","水20"],["水7","水23"],["水7","金5","土18"]];
const B=[[7,5,18],[18,9,3],[18,9,3],[18,7,5],[18,9,3],[18,5,7],[17,7,3,3],[20,7,5],[18,7,5],[18,5,7],[18,5,3],[18,7,5]];
const totals={},cuts=[];for(let m=0;m<12;m++){let s=0;for(let j=0;j<A[m].length;j++){let [e,...n]=A[m][j];n=+n.join("");totals[e]=(totals[e]||0)+n;s+=n;if(j<A[m].length-1)cuts.push([m,s])}if(s!==30)throw Error("A month")}
const grid=[[3,9,15,21,27],[6,12,18,24],[5,10,15,20,25]];
const seq="小过 蒙 益 渐 泰 需 随 晋 解 大壮 豫 讼 蛊 革 夬 旅 师 比 小畜 乾 大有 家人 井 咸 姤 鼎 丰 涣 履 遁 恒 节 同人 损 否 巽 萃 大畜 贲 观 归妹 无妄 明夷 困 剥 艮 既济 噬嗑 大过 坤 未济 蹇 颐 中孚 复 屯 谦 睽 升 临".split(" ");
const start=seq.indexOf("中孚"),rot=seq.slice(start).concat(seq.slice(0,start));const m=rot.map((g,i)=>({g,i,t:i*487}));const k=[];let t=0;for(let i=0;i<60;i++){if(i%15===0){k.push({g:"坎震离兑"[i/15],t});t+=73}k.push({g:rot[i],t});t+=["颐","晋","井","大畜"].includes(rot[i])?414:487}
console.log(JSON.stringify({totals,cuts,gridHits:grid.map(a=>cuts.filter(([m,c])=>a.includes(c))),Bmonth:B.map(x=>x.reduce((a,b)=>a+b,0)),unique:new Set(seq).size,quarter:m.filter(x=>x.i%15===0),kQuarter:k.filter(x=>"坎震离兑".includes(x.g)),end:t,deltaMonth:487/160,period80:(1461*20)%60},null,2));
